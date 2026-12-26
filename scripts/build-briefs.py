#!/usr/bin/env python3
"""Build The Dev Brief homepage and archive using Python 3 only."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from html import escape, unescape
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit, urlunsplit
from xml.etree import ElementTree

from brief_markdown import render
from site_seo import update_knowledge_metadata, write_discovery_files

ROOT = Path(__file__).resolve().parents[1]
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
IMAGE_FILE = r"[A-Za-z0-9][A-Za-z0-9._-]*\.(?:svg|png|jpe?g|webp|gif|avif)"
MANAGED = ".dev-brief-generated"
DESCRIPTION = "Writing on software development, documentation systems, deployment, and security."
BRIEF_SEARCH_TITLE = "The Dev Brief: Software & Documentation"
BRIEF_SEARCH_DESCRIPTION = (
    "The Dev Brief is Amy Park’s publication on software development, documentation engineering, deployment, "
    "and security. Read the latest issue or browse the archive."
)
KB_PATH = "/KnowledgeBase/Programming"
RESUME_PATH = "/resume/"
SITE_NAV = (("brief", "/briefs/", "The Dev Brief"), ("ideas", "/ideas/", "Ideas"), ("kb", f"{KB_PATH}/", "Knowledge Base"))
SEARCH_LABEL = '<span class="search-label">Search concepts…</span><span class="search-label-short">Search</span>'
SVG_NS = "{http://www.w3.org/2000/svg}"
SVG_TAGS = set("svg g defs title desc path rect circle ellipse line polyline polygon text tspan "
               "marker clipPath linearGradient radialGradient stop use pattern mask".split())
SVG_ATTRS = set("id version viewBox preserveAspectRatio x y x1 x2 y1 y2 cx cy r rx ry d width height "
                "points transform fill fill-opacity fill-rule stroke stroke-width stroke-opacity "
                "stroke-dasharray stroke-dashoffset stroke-linecap stroke-linejoin stroke-miterlimit "
                "color opacity clip-path clip-rule marker-start marker-mid marker-end markerUnits "
                "refX refY markerWidth markerHeight orient font-family font-size font-weight "
                "font-style text-anchor dominant-baseline alignment-baseline dx dy rotate "
                "offset stop-color stop-opacity gradientUnits gradientTransform fx fy fr href "
                "patternUnits patternContentUnits patternTransform maskUnits maskContentUnits mask "
                "clipPathUnits".split())


@dataclass(frozen=True)
class Article:
    slug: str
    title: str
    date: date
    summary: str
    tags: tuple[str, ...]
    markdown: str
    source: Path
    description: str
    margin_notes: dict[str, str | dict[str, str]]
    homepage_deck: str
    homepage_jumps: dict[str, str]
    homepage_feature: str
    section: str

    @property
    def url(self):
        return f"/{self.section}/{self.slug}/"


class ArticleCatalog:
    def __init__(self, articles):
        self._by_slug = articles
        self.ordered = tuple(sorted(articles.values(), key=lambda article: (article.date, article.slug),
                                    reverse=True))
        self.tags = tuple(sorted({tag for article in self.ordered for tag in article.tags}, key=str.casefold))
        self._positions = {article.slug: index for index, article in enumerate(self.ordered)}

    @property
    def latest(self):
        return self.ordered[0] if self.ordered else None

    def find(self, slug):
        return self._by_slug.get(slug)

    def tagged(self, tag):
        return tuple(article for article in self.ordered if tag in article.tags)

    def neighbors(self, article):
        position = self._positions[article.slug]
        older = self.ordered[position + 1] if position + 1 < len(self.ordered) else None
        newer = self.ordered[position - 1] if position else None
        return older, newer


def tag_slug(tag):
    return re.sub(r"[^a-z0-9]+", "-", tag.casefold()).strip("-")


def read_article(path, section):
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---\n"):
        return None
    head, separator, body = text[4:].partition("\n---\n")
    if not separator:
        raise ValueError("Front matter needs a closing --- line")
    fields = {}
    for line in head.splitlines():
        key, colon, value = line.partition(":")
        if not colon or key in fields:
            raise ValueError(f"Invalid or repeated front matter field {key!r}")
        fields[key] = value.strip()
    if fields.get("status") != "published":
        return None
    if section == "ideas":
        fields.setdefault("tags", '["Ideas"]')
    required = {"status", "date", "title", "summary", "tags"}
    optional = {"description", "homepage_deck", "homepage_jumps", "homepage_feature"}
    if not required <= fields.keys() or fields.keys() - required - optional:
        raise ValueError("Published front matter requires status, date, title, summary and tags")
    jumps = json.loads(fields.get("homepage_jumps", "{}"))
    feature = fields.get("homepage_feature", "")
    if not isinstance(jumps, dict) or any(
        not re.fullmatch(SLUG, anchor) or not isinstance(label, str) or not label.strip()
        for anchor, label in jumps.items()
    ):
        raise ValueError("Homepage jumps must map heading IDs to nonempty labels")
    if feature and feature not in jumps:
        raise ValueError("The homepage feature must be one of the jump targets")
    published = date.fromisoformat(fields["date"])
    if published.isoformat() != fields["date"] or not all((fields["title"], fields["summary"], body.strip())):
        raise ValueError("Use YYYY-MM-DD and provide a title, summary and body")
    tags = json.loads(fields["tags"])
    if not isinstance(tags, list) or not tags or any(
        not isinstance(tag, str) or tag != tag.strip() or not tag_slug(tag) for tag in tags
    ):
        raise ValueError("Provide a nonempty JSON array of tag labels")
    if len(set(map(tag_slug, tags))) != len(tags):
        raise ValueError("Each tag in an article needs a unique URL slug")
    notes_file = path.with_name("margin-notes.json")
    margin_notes = {}
    if notes_file.exists():
        if notes_file.is_symlink():
            raise ValueError("Margin notes must be a local JSON file")
        margin_notes = json.loads(notes_file.read_text(encoding="utf-8"))
        if not isinstance(margin_notes, dict) or not all(paragraph.strip() for paragraph in margin_notes):
            raise ValueError("Margin notes must map matching paragraphs to note text or linked notes")

    return Article(path.parent.name, fields["title"], published, fields["summary"], tuple(tags),
                   body, path, fields.get("description") or fields["summary"], margin_notes,
                   fields.get("homepage_deck", ""), jumps, feature, section)


def load_articles(source, section="briefs"):
    if source.is_symlink():
        raise ValueError(f"Use a real directory for {source}")
    articles = {}
    tags = {}
    for folder in sorted(source.iterdir()):
        if not re.fullmatch(SLUG, folder.name) or not folder.is_dir():
            continue
        path = folder / "article.md"
        if folder.is_symlink() or path.is_symlink():
            raise ValueError(f"Symlink in published sources: {path}")
        if not path.is_file():
            continue
        try:
            article = read_article(path, section)
            if article is None:
                continue
            if article.slug in {"tags", "assets", "archive"}:
                raise ValueError(f"Reserved article slug {article.slug}")
            for tag in article.tags:
                key = tag_slug(tag)
                if key in tags and tags[key] != tag:
                    raise ValueError(f"Use a consistent tag label for {tags[key]!r} and {tag!r}")
                tags[key] = tag
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc
        articles[article.slug] = article
    return articles


def validate_svg(source):
    data = source.read_bytes()
    if re.search(rb"<\s*!\s*(?:DOCTYPE|ENTITY)|<\?xml-stylesheet", data.replace(b"\0", b""), re.I):
        raise ValueError(f"Use a standalone static SVG: {source.name}")
    root = ElementTree.fromstring(data)
    if root.tag != SVG_NS + "svg":
        raise ValueError(f"Invalid SVG root in {source.name}")
    for element in root.iter():
        if not element.tag.startswith(SVG_NS) or element.tag.removeprefix(SVG_NS) not in SVG_TAGS:
            raise ValueError(f"Unsupported SVG element in {source.name}")
        for key, value in element.attrib.items():
            key = key.removeprefix("{http://www.w3.org/1999/xlink}")
            reference = re.fullmatch(r"#[\w.-]+", value)
            if (key not in SVG_ATTRS or (key == "href" and not reference)
                    or ("url" in value.lower() and not re.fullmatch(r"url\(#[\w.-]+\)", value))):
                raise ValueError(f"Unsupported SVG attribute in {source.name}: {key}")


def png_dimensions(path):
    with path.open("rb") as image:
        header = image.read(24)
    if len(header) == 24 and header.startswith(b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR"):
        width = int.from_bytes(header[16:20], "big")
        height = int.from_bytes(header[20:24], "big")
        if width and height:
            return width, height
    return None


def render_body(article, catalog, output, public, domain):
    image_sizes = {}

    def resolve(target, image=False):
        if any(char.isspace() or ord(char) < 32 for char in target) or "\\" in target:
            raise ValueError(f"Use URL encoding for spaces in {target!r}")
        url = urlsplit(target)
        path = unquote(url.path)
        own_host = url.hostname and url.hostname.lower() in {domain, f"www.{domain}"}
        if url.scheme and (url.scheme not in {"https", "http"} or not url.hostname):
            raise ValueError(f"Unsupported link {target!r}")
        if url.netloc and (not own_host or url.username or url.password):
            if image or not url.scheme:
                raise ValueError(f"Use a reviewed article asset for {target!r}")
            return target
        asset = re.fullmatch(rf"(?:\./)?assets/({IMAGE_FILE})", path, re.I)
        other = re.fullmatch(rf"(?:\.\./|/{article.section}/)({SLUG})(?:/(?:article\.md|index\.html)?)?", path)
        if asset and not url.netloc:
            name = asset[1]
            source = article.source.parent / "assets" / name
            if source.is_symlink() or source.parent.is_symlink() or not source.is_file():
                raise ValueError(f"Missing or linked asset {name!r}")
            dest = output / "assets" / name
            if not dest.exists():
                if source.suffix.lower() == ".svg":
                    validate_svg(source)
                dest.parent.mkdir(exist_ok=True)
                shutil.copyfile(source, dest)
            resolved = article.url + "assets/" + name
        elif image:
            raise ValueError(f"Images must live under this article's assets/: {target!r}")
        elif not path or path in {"./article.md", "article.md", "./", "."}:
            resolved = ""
        elif other:
            target_article = catalog.find(other[1])
            if target_article is None:
                return None
            resolved = target_article.url
        elif path in {"/", "/briefs/", "/briefs", "/briefs/archive/", "/ideas/", "/ideas", "/resume/", "/site-map/"}:
            resolved = path.rstrip("/") + "/"
        elif re.fullmatch(r"/KnowledgeBase/Programming/(?:[\w.-]+/)*", path) and not any(
            segment in {".", ".."} for segment in path.split("/")
        ) and (public / path.lstrip("/") / "index.html").is_file():
            resolved = path
        else:
            raise ValueError(f"Link must target a public page or approved asset: {target!r}")
        destination = urlunsplit(("", "", resolved, url.query, url.fragment))
        if image and source.suffix.lower() == ".png" and destination not in image_sizes:
            image_sizes[destination] = png_dimensions(source)
        return destination

    try:
        body = render(article.markdown, resolve, margin_notes=article.margin_notes, image_sizes=image_sizes)
    except (ValueError, ElementTree.ParseError) as exc:
        raise ValueError(f"{article.source}: {exc}") from exc
    intro = f"<p>{escape(article.summary)}</p>"
    if article.section == "briefs" and body.startswith(intro + "\n"):
        body = body.removeprefix(intro + "\n")
    return body


def render_article(article, body, catalog, *, featured=False):
    breadcrumb = ("Latest issue" if featured else
                  '<span>The Dev Brief</span><span>/</span><span>Issue</span>')
    permalink = (f'<span aria-hidden="true">·</span><a href="{article.url}" rel="bookmark">Issue permalink</a>'
                 if featured else "")
    deck = (article.homepage_deck if featured else "") or article.summary
    jumps = ""
    if featured and article.homepage_jumps:
        links = []
        for anchor, link_label in article.homepage_jumps.items():
            heading = f'<h2 id="{anchor}">'
            if heading not in body:
                raise ValueError(f"{article.source}: Missing homepage heading {anchor!r}")
            if anchor == article.homepage_feature:
                body = body.replace(heading, f'<h2 id="{anchor}" class="issue-feature-heading">', 1)
            links.append(f'<a href="#{anchor}">{escape(link_label)}</a>')
        jumps = f'<nav class="issue-jumps" aria-label="In this issue">{"".join(links)}</nav>'
    return f'''
    <article>
      <header>
        <div class="breadcrumbs">{breadcrumb}</div>
        <h1 class="page-title">{escape(article.title)}</h1>
        <div class="page-meta">{date_label(article)}{permalink}</div>
        <p class="issue-deck">{escape(deck)}</p>
        {jumps}
      </header>
      <div class="prose">{body}</div>
      <footer class="issue-footer">
        {tag_list(article.tags)}
        {issue_navigation(*catalog.neighbors(article))}
      </footer>
    </article>'''


def issue_navigation(older, newer):
    links = []
    for label, issue in (("Older issue", older), ("Newer issue", newer)):
        if issue:
            links.append(f'<a href="{issue.url}"><span>{label}</span>{escape(issue.title)}</a>')
    links.append('<a class="all-issues" href="/briefs/archive/">Past issues</a>')
    return f'<nav class="issue-nav" aria-label="Issue navigation">{"".join(links)}</nav>'


RESUME_EDITIONS = (
    ("career", "Career"), ("chronological", "Chronological"),
    ("passion-projects", "Passion projects"), ("side-quests", "Side quests"),
)
RESUME_TOPICS = (
    ("technical", "Technical"),
    ("documentation", "Documentation"), ("compliance", "Audit &amp; compliance"),
)


@dataclass(frozen=True)
class ResumePage:
    content: dict

    @property
    def intro(self):
        return self.content["intro"]

    @property
    def search_title(self):
        return self.content.get("search", {}).get("title", "Résumé")

    @property
    def search_description(self):
        return self.content.get("search", {}).get("description", self.intro)

    def structured_data(self, canonical, person_id):
        search = self.content.get("search")
        if not search:
            return None

        person = {
            "@type": "Person",
            "@id": person_id,
            "name": self.content["title"],
            "description": self.search_description,
        }
        if topics := search.get("topics"):
            person["knowsAbout"] = topics
        profiles = [contact["url"] for contact in self.content.get("contacts", ())
                    if contact["url"].startswith("https://")]
        if profiles:
            person["sameAs"] = profiles
        return {
            "@context": "https://schema.org",
            "@type": "ProfilePage",
            "url": canonical,
            "name": f"{self.search_title} | {person['name']}",
            "description": self.search_description,
            "mainEntity": person,
        }

    @property
    def sections(self):
        return self.content.get("sections", ())

    def contents(self):
        links = "".join(f'<li><a href="#{profile_anchor(section)}">{escape(section["title"])}</a></li>'
                        for section in self.sections)
        return f'''<details class="resume-contents">
          <summary>On this page</summary>
          <nav aria-label="Résumé contents">
            <p class="resume-contents-title" aria-hidden="true">On this page</p>
            <ul class="toc-list">{links}</ul>
          </nav>
        </details>'''

    def controls(self):
        editions = "".join(
            f'<button type="button" data-edition="{key}">{label}</button>'
            for key, label in RESUME_EDITIONS
        )
        topics = (
            '<button type="button" data-topic="all" aria-pressed="true">All</button>'
            + "".join(
                f'<button type="button" data-topic="{key}" aria-pressed="false">{label}'
                '<span class="resume-topic-count" aria-hidden="true"></span></button>'
                for key, label in RESUME_TOPICS
            )
        )
        return f'''<div class="resume-controls" hidden>
          <div class="resume-control-row">
            <span class="resume-control-label" id="resume-edition-label">View by</span>
            <div class="resume-editions" aria-labelledby="resume-edition-label">{editions}</div>
          </div>
          <div class="resume-control-row">
            <span class="resume-control-label" id="resume-topic-label">Highlight</span>
            <div class="resume-topics" role="group" aria-labelledby="resume-topic-label">{topics}</div>
          </div>
          <p class="resume-filter-status" role="status" aria-atomic="true"></p>
        </div>'''

    def render_section(self, section):
        heading = escape(section["title"])
        anchor = profile_anchor(section)
        body = render_profile_text(section)
        entries = "".join(render_profile_entry(entry, timeline=anchor == "professional-experience")
                          for entry in section.get("entries", ()))
        return f'<section data-resume-group><h2 id="{anchor}">{heading}</h2>{body}{entries}</section>'

    def render(self):
        experience, education, skills, *other_sections = self.sections
        reference = self.render_section(education) + self.render_section(skills)
        supplemental = "".join(map(self.render_section, other_sections))
        meta = [f'<span>{escape(self.content.get("meta", "Amy Park"))}</span>']
        for contact in self.content.get("contacts", ()):
            meta.append(f'<a href="{escape(contact["url"])}" aria-label="{escape(contact["accessibility"])}">'
                        f'{escape(contact["label"])}</a>')
        return f'''<header class="resume-intro">
          <div class="breadcrumbs"><span>Résumé</span></div>
          <h1 class="page-title">{escape(self.content["title"])}</h1>
          <p class="issue-deck">{escape(self.intro)}</p>
          <div class="page-meta profile-meta">{"".join(meta)}</div>
        </header>
        {self.controls()}
        <div id="resume-edition-panel">
          {self.contents()}
          <div class="prose resume-prose">
            <div class="resume-columns" data-resume-group>
              {self.render_section(experience)}
              <div class="resume-reference" data-resume-group>{reference}</div>
            </div>
            <div class="resume-supplemental" data-resume-group>{supplemental}</div>
          </div>
        </div>'''


def profile_anchor(section):
    return section.get("id") or tag_slug(section["title"])


def resume_edition_attributes(editions):
    return f' data-resume-item data-editions="{escape(" ".join(editions))}"'


def render_profile_statement(tag, statement):
    attributes = ""
    if isinstance(statement, dict):
        if editions := statement.get("editions"):
            attributes += resume_edition_attributes(editions)
        if topics := statement.get("topics"):
            attributes += f' data-evidence="{escape(" ".join(topics))}"'
        statement = statement["text"]
    return f"<{tag}{attributes}>{escape(statement)}</{tag}>"


def render_profile_text(content):
    paragraphs = "".join(render_profile_statement("p", paragraph) for paragraph in content.get("paragraphs", ()))
    bullets = "".join(render_profile_statement("li", bullet) for bullet in content.get("bullets", ()))
    listing = f"<ul>{bullets}</ul>" if bullets else ""
    return paragraphs + listing


def render_profile_entry(entry, *, timeline=False):
    attributes = resume_edition_attributes(entry.get("editions", ("career",)))
    metadata = " · ".join(escape(entry[field]) for field in ("organization", "period") if field in entry)
    detail = f'<p class="profile-entry-meta">{metadata}</p>' if metadata else ""
    anchor = f' id="{escape(entry["id"])}"' if "id" in entry else ""
    heading = f'<h3{anchor}>{escape(entry["title"])}</h3>'
    body = render_profile_text(entry)
    if timeline:
        if career_order := entry.get("career_order"):
            attributes += f' data-career-order="{escape(str(career_order))}"'
        classes = "resume-role resume-role-compact" if entry.get("compact") else "resume-role"
        period = escape(entry["period"])
        company, separator, location = entry["organization"].partition(" | ")
        organization = escape(company)
        if career_order:
            organization = f'<strong class="resume-role-company">{organization}</strong>'
        organization += escape(separator + location)
        return (
            f'<article class="{classes}"{attributes}>{heading}'
            f'<p class="resume-role-period">{period}</p>'
            f'<p class="profile-entry-meta">{organization}</p>'
            f'<div class="resume-role-body">{body}</div></article>'
        )
    return f'<div{attributes}>{heading}{detail}{body}</div>'


def navigation_link(href, label, css, *, active=False, current=False):
    css = " ".join(filter(None, (css, "active" if active else "")))
    classes = f' class="{css}"' if css else ""
    state = ' aria-current="page"' if current else ""
    return f'<a href="{href}"{classes}{state}>{label}</a>'


def render_sidebar(catalog, section, selected):
    if section in ("resume", "map", "ideas", "idea"):
        return '<aside id="kb-sidebar" class="sidebar resume-sidebar" aria-label="Site navigation"></aside>'
    links = []
    for href, label, active in (("/briefs/", "Latest issue", section == "home"),
                                ("/briefs/archive/", "All issues", section == "archive" and not selected)):
        links.append(navigation_link(href, label, "sidebar-home", active=active, current=active))
    tags = []
    for tag in catalog.tags:
        state = ' class="active" aria-current="page"' if tag == selected else ""
        tags.append(f'<li><a href="/briefs/tags/{tag_slug(tag)}/"{state}>{escape(tag)}'
                    f'<span class="topic-count">{len(catalog.tagged(tag))}</span></a></li>')
    topics = ('<ul class="note-list brief-site-topics">' + "".join(tags) + "</ul>" if tags
              else '<p class="brief-empty-topics">Topics appear with the first article.</p>')
    return f'''<aside id="kb-sidebar" class="sidebar" aria-label="The Dev Brief navigation">
      <div class="sidebar-eyebrow">The Dev Brief</div>
      {"".join(links)}
      <div class="sidebar-eyebrow brief-topics-heading">Browse by tag</div>
      {topics}
      <a class="sidebar-home brief-rss" href="/briefs/feed.xml">RSS feed</a>
      <a class="sidebar-home" href="/">Home</a>
    </aside>'''


def page(title, description, section, body, catalog, *, canonical="", selected="",
         structured_data=None, title_suffix="Amy Park", margin_notes=False):
    canonical_link = f'<link rel="canonical" href="{escape(canonical)}">' if canonical else ""
    if structured_data:
        payload = json.dumps(structured_data).replace("<", "\\u003c")
        canonical_link += f'\n  <script type="application/ld+json">{payload}</script>'
    active = "brief" if section in ("home", "issue", "archive") else section
    if section == "idea":
        active = "ideas"
    nav = "".join(navigation_link(href, label, "", active=key == active,
                                  current=(section == "home" and key == "brief") or section == key)
                  for key, href, label in SITE_NAV)
    resume = section == "resume"
    banner = ""
    if section == "home":
        banner = masthead("The Dev Brief", "Software development and documentation",
                          "dev-brief.webp", section=True, page_title=False)
    layout = {
        "resume": "resume-site",
        "map": "directory-site",
        "idea": "ideas-site",
        "ideas": "ideas-site ideas-index-site",
    }.get(section, "")
    resume_link = navigation_link(RESUME_PATH, "Résumé", "resume-link", current=resume)
    note_script = '<script src="/assets/margin-notes.js?v=3" defer></script>' if margin_notes else ""
    resume_assets = """<link rel="stylesheet" href="/assets/resume.css?v=5">
  <script src="/assets/resume.js?v=6" defer></script>""" if resume else ""
    rail = '<aside class="right-rail" aria-hidden="true"></aside>'
    return f'''<!doctype html>
<html lang="en" data-base-path="{KB_PATH}" data-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {THEME_INIT}
  <title>{escape(title)} | {escape(title_suffix)}</title>
  <meta name="description" content="{escape(description)}">
  {canonical_link}
  <link rel="stylesheet" href="{KB_PATH}/assets/kb.css?v=neutral-nav">
  {SHARED_STYLE}
  <link rel="stylesheet" href="/assets/site.css?v=18">
  <link rel="alternate" type="application/rss+xml" title="The Dev Brief" href="/briefs/feed.xml">
  <script src="{KB_PATH}/assets/kb.js?v=dark-default" defer></script>
  {note_script}{resume_assets}
</head>
<body class="brief-site{" " + layout if layout else ""}">
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <div class="brand-group">
        <button id="menu-toggle" class="menu-btn" type="button" aria-controls="kb-sidebar" aria-label="Toggle navigation">☰</button>
        <a class="wordmark" href="/">amypark<span class="wordmark-dot">.</span>dev</a>
      </div>
      <nav class="primary-nav" aria-label="Primary">
        {nav}
      </nav>
      <div class="header-actions">
        <button id="search-trigger" class="search-trigger" type="button" aria-label="Search Knowledge Base">
          {SEARCH_LABEL}
          <span class="kbd">⌘K</span>
        </button>
        <button id="theme-toggle" class="theme-btn" type="button">Light</button>
        {resume_link}
      </div>
    </div>
  </header>
  {banner}
  <div class="shell{" margin-notes-shell" if margin_notes else ""}">
    {render_sidebar(catalog, section, selected)}
    {rail}
    <main class="content-col" id="main">{body}</main>
  </div>
  <div id="search-backdrop" class="search-backdrop" role="dialog" aria-modal="true" aria-label="Search Knowledge Base">
    <div class="search-modal">
      <div class="search-input-row">
        <input id="search-input" type="search" aria-label="Search concepts" placeholder="Search concepts…" autocomplete="off">
        <span class="kbd">ESC</span>
      </div>
      <div id="search-results" class="search-results"></div>
    </div>
  </div>
</body>
</html>
'''


def date_label(article):
    date_text = f"{article.date:%b} {article.date.day}, {article.date.year}"
    return f'<time datetime="{article.date.isoformat()}">{date_text}</time>'


def tag_list(tags):
    items = []
    for tag in tags:
        items.append(f'<li><a href="/briefs/tags/{tag_slug(tag)}/">{escape(tag)}</a></li>')
    return '<ul class="tag-list">' + "".join(items) + "</ul>"


def render_archive(articles, selected=""):
    title = escape(selected) if selected else "Past issues"
    rows = []
    for article in articles:
        rows.append(f'''<li class="archive-item">
          {date_label(article)}
          <div>
            <h3><a href="{article.url}">{escape(article.title)}</a></h3>
            <p>{escape(article.summary)}</p>
            {tag_list(article.tags)}
          </div>
        </li>''')
    listing = ('<ol class="archive-items">' + "".join(rows) + "</ol>" if rows
               else '<p class="empty">No articles have been published yet.</p>')
    return f'''<div class="breadcrumbs"><span>The Dev Brief</span><span>/</span><span>Archive</span></div>
    <h1 class="page-title">{title}</h1>
    <div class="page-meta">Issues by date</div>
    {listing}'''


def feed(articles, domain):
    origin = f"https://{domain}"
    items = []
    for article in articles:
        stamp = format_datetime(datetime.combine(article.date, time(), timezone.utc), usegmt=True)
        url = origin + article.url
        items.append(f"""<item><title>{escape(article.title)}</title><link>{url}</link><guid>{url}</guid>
        <pubDate>{stamp}</pubDate><description>{escape(article.summary)}</description></item>""")
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>The Dev Brief</title><link>{origin}/briefs/</link>
<description>{escape(DESCRIPTION)}</description>{"".join(items)}</channel></rss>
'''


def blog_post_data(article, origin, author):
    canonical = origin + article.url
    return {
        "@type": "BlogPosting",
        "@id": f"{canonical}#article",
        "url": canonical,
        "headline": article.title,
        "description": article.description,
        "author": author,
        "keywords": article.tags,
        "mainEntityOfPage": canonical,
        "isPartOf": {"@id": f"{origin}/briefs/#the-dev-brief"},
    }


def archive_page(catalog, origin, selected=""):
    if selected:
        title = f"Articles Tagged {selected}"
        description = f"Browse articles tagged {selected} in The Dev Brief archive, listed newest first."
        path = f"/briefs/tags/{tag_slug(selected)}/"
        articles = catalog.tagged(selected)
    else:
        title = "Past Issues"
        description = (
            "Browse The Dev Brief archive by date or topic, with past issues on software development, "
            "documentation engineering, deployment, and security."
        )
        path = "/briefs/archive/"
        articles = catalog.ordered

    canonical = origin + path
    collection = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "url": canonical,
        "name": f"{title} | The Dev Brief",
        "description": description,
        "about": {"@id": f"{origin}/briefs/#the-dev-brief"},
        "mainEntity": {
            "@type": "ItemList",
            "itemListOrder": "https://schema.org/ItemListOrderDescending",
            "numberOfItems": len(articles),
            "itemListElement": [
                {
                    "@type": "ListItem",
                    "position": position,
                    "name": article.title,
                    "url": origin + article.url,
                }
                for position, article in enumerate(articles, start=1)
            ],
        },
    }
    return path, page(title, description, "archive", render_archive(articles, selected), catalog,
                      canonical=canonical, selected=selected, structured_data=collection, title_suffix="The Dev Brief")


def render_brief_landing(catalog, latest_body, origin, author):
    canonical = f"{origin}/briefs/"
    blog = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "@id": f"{canonical}#the-dev-brief",
        "url": canonical,
        "name": "The Dev Brief",
        "description": BRIEF_SEARCH_DESCRIPTION,
        "author": author,
    }
    latest = catalog.latest
    if latest:
        blog["blogPost"] = blog_post_data(latest, origin, {"@id": author["@id"]})
        body = render_article(latest, latest_body, catalog, featured=True)
    else:
        body = render_archive(catalog.ordered)
    return page(BRIEF_SEARCH_TITLE, BRIEF_SEARCH_DESCRIPTION, "home", body, catalog,
                canonical=canonical, structured_data=blog,
                margin_notes=bool(latest and latest.margin_notes))


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


SHARED_STYLE = '<link rel="stylesheet" href="/assets/theme.css?v=2">'


THEME_INIT = """<script>
    try {
      if (localStorage.getItem('kb-theme') === 'light') document.documentElement.dataset.theme = 'light';
    } catch {}
  </script>"""


def refresh_knowledge_base_header(public):
    """Apply site navigation and theme defaults to current and freshly exported KB pages."""
    knowledge_base = public / KB_PATH.lstrip("/")
    resume_link = navigation_link(RESUME_PATH, "Résumé", "resume-link")
    for path in knowledge_base.rglob("*.html"):
        html = path.read_text(encoding="utf-8")
        header, separator, content = html.partition("</header>")
        old_resume = '<a href="/resume">Résumé</a>'
        if not separator:
            continue
        if 'data-theme=' not in header:
            header = header.replace('<html ', '<html data-theme="dark" ', 1)
            header = header.replace('<title>', THEME_INIT + '\n  <title>', 1)
        header = header.replace('theme-btn" type="button">Dark</button>', 'theme-btn" type="button">Light</button>')
        if 'href="/ideas/"' not in header and '<nav class="primary-nav"' in header:
            brief_link = '<a href="/">The Dev Brief</a>'
            header = header.replace(brief_link, brief_link + '\n        <a href="/ideas/">Ideas</a>', 1)
        header = header.replace('<a href="/">The Dev Brief</a>', '<a href="/briefs/">The Dev Brief</a>')
        header = header.replace(f'<a class="wordmark" href="{KB_PATH}/">', '<a class="wordmark" href="/">')
        content = content.replace('/assets/kb.js"', '/assets/kb.js?v=dark-default"')
        if old_resume in header:
            for link in ('<a href="/projects">Projects</a>', '<a href="/about">About</a>', old_resume):
                header = header.replace(f"        {link}\n", "")
            theme = '<button id="theme-toggle" class="theme-btn" type="button">Light</button>'
            header = header.replace(theme, f"{theme}\n        {resume_link}", 1)
            header = header.replace('<span>Search concepts…</span>', SEARCH_LABEL, 1)
            header = header.replace('id="search-trigger" class="search-trigger" type="button"',
                                    'id="search-trigger" class="search-trigger" type="button" aria-label="Search Knowledge Base"',
                                    1)
            header = header.replace(f'{KB_PATH}/assets/kb.css"', f'{KB_PATH}/assets/kb.css?v=neutral-nav"', 1)
        if path == knowledge_base / "index.html":
            # The export supplies its own heading and breadcrumb above the topic counts.
            content, replaced = re.subn(
                r'(<main\b[^>]*>)\s*<div class="breadcrumbs">.*?</div>\s*<h1 class="page-title">[^<]*</h1>',
                r"\1", content, count=1, flags=re.S,
            )
            if replaced:
                banner = masthead("Knowledge Base", "Programming", "knowledge-base.webp", section=True)
                content = f"\n{banner}{content}"
        header = header.replace("/assets/theme.css?v=1", "/assets/theme.css?v=2")
        if "/assets/theme.css" not in header:
            header = header.replace("</head>", SHARED_STYLE + "\n</head>", 1)
        if header + separator + content != html:
            write(path, header + separator + content)

    script = knowledge_base / "assets/kb.js"
    if script.exists():
        js = script.read_text(encoding="utf-8")
        start = js.find("  const saved = localStorage.getItem('kb-theme');")
        if start >= 0:
            js = js[:start] + js[js.index("  const themeBtn", start):]
        js = js.replace("      localStorage.setItem('kb-theme', next);",
                        "      try { localStorage.setItem('kb-theme', next); } catch {}")
        write(script, js)


def masthead(title, subtitle, image, *, section=False, page_title=True):
    tag = "h1" if page_title else "div"
    style = "masthead section-masthead" if section else "masthead"
    return f'''<header class="{style}">
      <img src="/assets/{image}" alt="" fetchpriority="high">
      <div>
        <{tag} class="masthead-title">{escape(title)}</{tag}>
        <p>{escape(subtitle)}</p>
      </div>
    </header>'''


def build_ideas(catalog, stage, public, domain, origin):
    rows = []
    for idea in catalog.ordered:
        folder = stage / "ideas" / idea.slug
        folder.mkdir(parents=True)
        prose = render_body(idea, catalog, folder, public, domain)
        body = f'''<article>
          <div class="breadcrumbs"><a href="/ideas/">Ideas</a></div>
          <h1 class="page-title">{escape(idea.title)}</h1>
          <div class="page-meta">{date_label(idea)}</div>
          <div class="prose">{prose}</div>
          <footer class="issue-footer"><a href="/ideas/">All ideas</a></footer>
        </article>'''
        write(folder / "index.html", page(idea.title, idea.description, "idea", body, catalog,
                                          canonical=origin + idea.url))
        rows.append(f'''<li class="archive-item">
          {date_label(idea)}
          <h2><a href="{idea.url}">{escape(idea.title)}</a></h2>
          <p>{escape(idea.summary)}</p>
        </li>''')

    description = "Short posts, prose and images"
    listing = ('<ol class="archive-items">' + "".join(rows) + "</ol>" if rows else
               '<p class="empty">No posts yet. <a href="/briefs/">Read The Dev Brief</a></p>')
    body = masthead("Ideas", description, "notebook.webp")
    body += f'<div class="ideas-list">{listing}</div>'
    write(stage / "ideas/index.html", page("Ideas", description, "ideas", body, catalog,
                                           canonical=origin + "/ideas/"))
    write(stage / "ideas" / MANAGED, "")


def render_directory(briefs, ideas, origin, public, profile):
    def links(items):
        return "<ul>" + "".join(f'<li><a href="{escape(url)}">{escape(label)}</a></li>'
                                 for url, label in items) + "</ul>"

    def entries(articles):
        return '<ol>' + "".join(
            f'<li><a href="{item.url}">{date_label(item)}<span>{escape(item.title)}</span></a></li>'
            for item in articles
        ) + '</ol>'

    def more(label, listing):
        return f'<details><summary>{label}</summary>{listing}</details>'

    topics = []
    for index in sorted((public / KB_PATH.lstrip("/")).glob("*/index.html")):
        title = re.search(r"<title>(.*?)</title>", index.read_text(encoding="utf-8"))
        if title:
            label = unescape(re.split(r" [·|] ", title[1])[0])
            topics.append((f"{KB_PATH}/{index.parent.name}/", label))

    writing = entries(briefs.ordered[:3])
    if len(briefs.ordered) > 3:
        writing += more("Earlier issues", entries(briefs.ordered[3:]))
    if briefs.tags:
        writing += more("Browse by tag", links((f"/briefs/tags/{tag_slug(tag)}/", tag) for tag in briefs.tags))
    prose = entries(ideas.ordered[:2]) if ideas.ordered else ""
    if len(ideas.ordered) > 2:
        prose += more("Earlier posts", entries(ideas.ordered[2:]))
    body = f'''<div class="directory">
      {masthead(profile["title"], profile["intro"], "toronto-dusk.webp")}
      <div class="directory-columns">
        <section class="writing">
          <h2><a href="/briefs/">The Dev Brief</a></h2>
          {writing}
          <div class="directory-links"><a href="/briefs/archive/">All issues</a>
          <a href="/briefs/feed.xml">RSS feed</a></div>
        </section>
        <section class="reference">
          <h2><a href="{KB_PATH}/">Knowledge Base</a></h2>
          {links(topics)}
        </section>
        <section class="ideas-index">
          <h2><a href="/ideas/">Ideas</a></h2>
          <p>Short posts, prose and images</p>{prose}
        </section>
        <section class="career">
          <h2><a href="{RESUME_PATH}">Résumé</a></h2>
          <p>Experience, education and skills</p>
        </section>
      </div>
    </div>'''
    return page(profile["title"], "Writing on software and documentation, programming notes and prose by Amy Park.",
                "map", body, briefs, canonical=origin + "/", title_suffix="amypark.dev")


def build(source, public):
    briefs = public / "briefs"
    ideas = public / "ideas"
    idea_source = source.parent / "ideas"
    ideas_catalog = ArticleCatalog(load_articles(idea_source, "ideas") if idea_source.exists() else {})
    for directory in (briefs, ideas):
        if public.is_symlink() or directory.is_symlink() or (
            directory.exists() and not (directory / MANAGED).is_file()
        ):
            raise ValueError(f"Archive any existing public/{directory.name} tree before generating it")
    map_index = public / "site-map/index.html"
    if map_index.parent.is_symlink() or map_index.is_symlink():
        raise ValueError("Use a real directory for the site map")
    cname = public / "CNAME"
    domain = cname.read_text().strip() if cname.is_file() else "amypark.dev"
    if not re.fullmatch(r"[a-z0-9.-]+", domain):
        raise ValueError("Invalid site domain")
    catalog = ArticleCatalog(load_articles(source))
    public.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".brief-build-", dir=public.parent) as tmp:
        stage = Path(tmp)
        canonical_origin = f"https://{domain}"
        portfolio = json.loads((ROOT / "content/portfolio.json").read_text(encoding="utf-8"))
        resume = ResumePage(portfolio["resume"])
        resume_url = f"{canonical_origin}{RESUME_PATH}"
        person_id = f"{resume_url}#amy-park"
        author = {"@type": "Person", "@id": person_id, "name": resume.content["title"], "url": resume_url}

        build_ideas(ideas_catalog, stage, public, domain, canonical_origin)
        directory_page = render_directory(catalog, ideas_catalog, canonical_origin, public, resume.content)
        write(stage / "index.html", directory_page)
        write(stage / "site-map/index.html",
              f'<!doctype html><html lang="en"><head><meta charset="utf-8">'
              f'<meta http-equiv="refresh" content="0;url=/"><link rel="canonical" href="{canonical_origin}/">'
              '<title>Amy Park | amypark.dev</title></head><body><a href="/">Home</a></body></html>')
        latest_body = ""
        for article in catalog.ordered:
            folder = stage / "briefs" / article.slug
            folder.mkdir(parents=True)
            article_body = render_body(article, catalog, folder, public, domain)
            body = render_article(article, article_body, catalog)
            if article is catalog.latest:
                latest_body = article_body
            post = blog_post_data(article, canonical_origin, author)
            post["@context"] = "https://schema.org"
            write(folder / "index.html",
                  page(article.title, article.description, "issue", body, catalog, canonical=post["url"],
                       structured_data=post, title_suffix="The Dev Brief", margin_notes=bool(article.margin_notes)))
        for tag in ("", *catalog.tags):
            path, archive = archive_page(catalog, canonical_origin, tag)
            write(stage / path.lstrip("/") / "index.html", archive)
        write(stage / "briefs" / MANAGED, "")
        write(stage / "briefs" / "feed.xml", feed(catalog.ordered, domain))
        write(stage / "briefs/index.html", render_brief_landing(catalog, latest_body, canonical_origin, author))
        write(stage / "resume/index.html",
              page(resume.search_title, resume.search_description, "resume", resume.render(), catalog,
                   canonical=resume_url,
                   structured_data=resume.structured_data(resume_url, person_id)))

        for directory in (briefs, ideas):
            previous = stage / f"previous-{directory.name}"
            if directory.exists():
                directory.rename(previous)
            try:
                (stage / directory.name).rename(directory)
            except OSError:
                if previous.exists():
                    previous.rename(directory)
                raise
        map_index.parent.mkdir(exist_ok=True)
        (stage / "site-map/index.html").replace(map_index)
        (stage / "index.html").replace(public / "index.html")
        destination = public / "resume"
        destination.mkdir(exist_ok=True)
        (stage / "resume/index.html").replace(destination / "index.html")
        refresh_knowledge_base_header(public)
        knowledge_pages = update_knowledge_metadata(public, public / KB_PATH.lstrip("/"), canonical_origin)
        published_pages = [public / "index.html", destination / "index.html", *briefs.rglob("index.html"),
                           *ideas.rglob("index.html"),
                           *knowledge_pages]
        write_discovery_files(public, canonical_origin, published_pages)
    return len(catalog.ordered)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT / "content/published")
    parser.add_argument("--public", type=Path, default=ROOT / "public")
    options = parser.parse_args()
    try:
        count = build(options.source, options.public)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Build failed: {exc}\n")
    print(f"Built {count} published Dev Brief article(s).")


if __name__ == "__main__":
    main()
