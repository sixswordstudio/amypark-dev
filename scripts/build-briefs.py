#!/usr/bin/env python3
"""Build The Dev Brief homepage and archive using Python 3 only."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import date, datetime, time, timezone
from email.utils import format_datetime
from html import escape
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from urllib.parse import unquote, urlsplit, urlunsplit
from xml.etree import ElementTree

from brief_markdown import render

ROOT = Path(__file__).resolve().parents[1]
SLUG = r"[a-z0-9]+(?:-[a-z0-9]+)*"
IMAGE_FILE = r"[A-Za-z0-9][A-Za-z0-9._-]*\.(?:svg|png|jpe?g|webp|gif|avif)"
MANAGED = ".dev-brief-generated"
DESCRIPTION = "Writing on software development, documentation systems, deployment, and security."
NAV = (
    ("home", "/", "The Dev Brief"),
    ("briefs", "/briefs/", "Past issues"),
    ("kb", "/KnowledgeBase/Programming/", "Knowledge Base"),
)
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


    @property
    def url(self):
        return f"/briefs/{self.slug}/"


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


def read_article(path):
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
    if set(fields) != {"status", "date", "title", "summary", "tags"}:
        raise ValueError("Published front matter requires status, date, title, summary and tags")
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
    return Article(path.parent.name, fields["title"], published, fields["summary"], tuple(tags), body, path)


def load_articles(source):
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
            article = read_article(path)
            if article is None:
                continue
            if article.slug in {"tags", "assets"}:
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


def render_body(article, catalog, output, public, domain):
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
        other = re.fullmatch(rf"(?:\.\./|/briefs/)({SLUG})(?:/(?:article\.md|index\.html)?)?", path)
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
        elif path in {"/", "/briefs/", "/briefs"}:
            resolved = path.rstrip("/") + "/"
        elif re.fullmatch(r"/KnowledgeBase/Programming/(?:[\w.-]+/)*", path) and not any(
            segment in {".", ".."} for segment in path.split("/")
        ) and (public / path.lstrip("/") / "index.html").is_file():
            resolved = path
        else:
            raise ValueError(f"Link must target a public page or approved asset: {target!r}")
        return urlunsplit(("", "", resolved, url.query, url.fragment))

    try:
        body = render(article.markdown, resolve)
    except (ValueError, ElementTree.ParseError) as exc:
        raise ValueError(f"{article.source}: {exc}") from exc
    intro = f"<p>{escape(article.summary)}</p>"
    if body.startswith(intro + "\n"):
        body = body.removeprefix(intro + "\n")
    return body


def render_article(article, body, catalog, *, featured=False):
    label = "Latest issue" if featured else "The Dev Brief"
    heading_class = "page-heading issue-heading featured" if featured else "page-heading issue-heading"
    headline = escape(article.title)
    if featured and ": " in article.title:
        main_title, subtitle = article.title.split(": ", 1)
        headline = f'{escape(main_title)}: <span>{escape(subtitle)}</span>'
    permalink = f'<a href="{article.url}" rel="bookmark">Issue permalink</a>' if featured else ""
    return f'''
    <article>
      <header class="{heading_class}">
        <p class="issue-label">{label}<span aria-hidden="true">·</span>{date_label(article)}</p>
        <h1>{headline}</h1>
        <p class="issue-deck">{escape(article.summary)}</p>
        {permalink}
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
    links.append('<a class="all-issues" href="/briefs/">Past issues</a>')
    return f'<nav class="issue-nav" aria-label="Issue navigation">{"".join(links)}</nav>'


def page(title, description, section, body, reading=False, canonical=""):
    nav = []
    for item, href, label in NAV:
        if section == "home" and item == "briefs":
            label = "Archive"
        current = ' aria-current="page"' if item == section else ""
        nav.append(f'<a href="{href}"{current}>{label}</a>')
    main_class = "wrap reading" if reading else "wrap"
    canonical_link = f'<link rel="canonical" href="{escape(canonical)}">' if canonical else ""
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | Amy Park</title>
  <meta name="description" content="{escape(description)}">
  {canonical_link}
  <script src="/assets/brief-theme.js"></script>
  <link rel="stylesheet" href="/assets/site.css?v=2">
  <link rel="alternate" type="application/rss+xml" title="The Dev Brief" href="/briefs/feed.xml">
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-row">
      <a class="wordmark" href="/">amypark<span>.</span>dev</a>
      <nav class="primary-nav" aria-label="Primary">{" ".join(nav)}</nav>
      <button class="theme-button" type="button" hidden>Dark</button>
    </div>
  </header>
  <main class="{main_class}" id="main">
    {body}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-row"><span>Amy Park</span><a href="/briefs/feed.xml">RSS feed</a></div>
  </footer>
</body>
</html>
'''


def date_label(article):
    date_text = f"{article.date:%b} {article.date.day}, {article.date.year}"
    return f'<time datetime="{article.date.isoformat()}">{date_text}</time>'


def tag_list(tags, current=""):
    items = []
    for tag in tags:
        active = ' aria-current="page"' if tag == current else ""
        items.append(f'<li><a href="/briefs/tags/{tag_slug(tag)}/"{active}>{escape(tag)}</a></li>')
    return '<ul class="tag-list">' + "".join(items) + "</ul>"


def render_archive(catalog, selected=""):
    title = escape(selected) if selected else "Past issues"
    all_issues = '<a class="return-link" href="/briefs/">All issues</a>' if selected else ""
    topics = tag_list(catalog.tags, selected) if catalog.tags else "<p>Topics appear with the first article.</p>"
    articles = catalog.tagged(selected) if selected else catalog.ordered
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
    return f'''<header class="page-heading archive-heading">{all_issues}<h1>{title}</h1></header>
    <div class="archive">
      <aside class="topics" aria-labelledby="topics-title"><h2 id="topics-title">Browse by tag</h2>{topics}</aside>
      <section aria-labelledby="archive-title"><h2 id="archive-title">Issues by date</h2>{listing}</section>
    </div>'''


def render_issue_drawer(catalog):
    issues = "".join(
        f'<li><a href="{article.url}">{date_label(article)}<span>{escape(article.title)}</span></a></li>'
        for article in catalog.ordered[1:]
    )
    listing = f'<ol class="drawer-issues">{issues}</ol>' if issues else ""
    return f'''
    <aside class="issue-rail" aria-label="Past issues">
      <details class="issue-drawer">
        <summary>Past issues</summary>
        <div class="drawer-content">
          <a class="drawer-archive" href="/briefs/">Full archive and tags</a>
          {listing}
        </div>
      </details>
    </aside>'''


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


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build(source, public):
    briefs = public / "briefs"
    if public.is_symlink() or briefs.is_symlink() or (
        briefs.exists() and not (briefs / MANAGED).is_file()
    ):
        raise ValueError("Archive any existing public/briefs tree before generating it")
    cname = public / "CNAME"
    domain = cname.read_text().strip() if cname.is_file() else "amypark.dev"
    if not re.fullmatch(r"[a-z0-9.-]+", domain):
        raise ValueError("Invalid site domain")
    catalog = ArticleCatalog(load_articles(source))
    public.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix=".brief-build-", dir=public.parent) as tmp:
        stage = Path(tmp)
        canonical_origin = f"https://{domain}"
        latest_body = ""
        for article in catalog.ordered:
            folder = stage / "briefs" / article.slug
            folder.mkdir(parents=True)
            article_body = render_body(article, catalog, folder, public, domain)
            body = render_article(article, article_body, catalog)
            if article is catalog.latest:
                latest_body = article_body
            write(folder / "index.html", page(article.title, article.summary, "briefs", body, reading=True,
                                               canonical=canonical_origin + article.url))
        for tag in catalog.tags:
            body = render_archive(catalog, tag)
            write(stage / "briefs" / "tags" / tag_slug(tag) / "index.html",
                  page(tag, f"Issues tagged {tag}", "briefs", body, reading=True))
        write(stage / "briefs" / "index.html",
              page("Past issues", DESCRIPTION, "briefs", render_archive(catalog), reading=True))
        write(stage / "briefs" / MANAGED, "")
        write(stage / "briefs" / "feed.xml", feed(catalog.ordered, domain))
        if latest := catalog.latest:
            feature = render_article(latest, latest_body, catalog, featured=True)
            body = f'<div class="feature-layout">{render_issue_drawer(catalog)}{feature}</div>'
            home = page("The Dev Brief", latest.summary, "home", body, reading=True,
                        canonical=canonical_origin + latest.url)
        else:
            home = page("The Dev Brief", DESCRIPTION, "home", render_archive(catalog), reading=True)
        write(stage / "index.html", home)

        if briefs.exists():
            briefs.rename(stage / "previous")
        try:
            (stage / "briefs").rename(briefs)
        except OSError:
            if (stage / "previous").exists():
                (stage / "previous").rename(briefs)
            raise
        (stage / "index.html").replace(public / "index.html")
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
