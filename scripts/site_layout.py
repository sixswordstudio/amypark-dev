"""One static HTML layout for every section of amypark.dev."""

from dataclasses import dataclass
from html import escape
import json
from urllib.parse import urlsplit

KB_PATH = "/KnowledgeBase/Programming"
RESUME_PATH = "/resume/"
SITE_NAV = (
    ("/briefs/", "The Dev Brief"),
    ("/ideas/", "Ideas"),
    (f"{KB_PATH}/", "Knowledge Base"),
    (RESUME_PATH, "Résumé"),
)
SEARCH_LABEL = '<span class="search-label">Search concepts…</span><span class="search-label-short">Search</span>'

THEME_INIT = """<script>
    try {
      if (localStorage.getItem('kb-theme') === 'light') document.documentElement.dataset.theme = 'light';
    } catch {}
  </script>"""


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


def navigation_link(href, label, css, *, active=False, current=False):
    css = " ".join(filter(None, (css, "active" if active else "")))
    classes = f' class="{css}"' if css else ""
    state = ' aria-current="page"' if current else ""
    return f'<a href="{escape(href)}"{classes}{state}>{escape(label)}</a>'


def site_links(path, css=""):
    return "".join(
        navigation_link(href, label, css, active=path.startswith(href), current=path == href)
        for href, label in SITE_NAV
    )


def site_header(path):
    return f'''<header class="site-header">
    <div class="header-inner">
      <div class="brand-group">
        <button id="menu-toggle" class="menu-btn" type="button" aria-controls="kb-sidebar" aria-expanded="false" aria-label="Toggle navigation">☰</button>
        <a class="wordmark" href="/" aria-label="amypark.dev home">amypark<span class="wordmark-dot">.</span>dev</a>
      </div>
      <nav class="primary-nav" aria-label="Primary">
        {site_links(path)}
      </nav>
      <div class="header-actions">
        <button id="search-trigger" class="search-trigger" type="button" aria-label="Search Knowledge Base" aria-haspopup="dialog">
          {SEARCH_LABEL}
          <span class="kbd">⌘K</span>
        </button>
        <button id="theme-toggle" class="theme-btn" type="button">Light</button>
      </div>
    </div>
  </header>'''


def site_footer(path):
    return f'''<footer class="site-footer">
    <div class="footer-inner">
      <a href="/" class="footer-home">Amy Park</a>
      <nav aria-label="Footer">{site_links(path)}</nav>
      <a class="back-to-top" href="#top">Back to top <span aria-hidden="true">↑</span></a>
    </div>
  </footer>'''


SEARCH_DIALOG = '''<div id="search-backdrop" class="search-backdrop" role="dialog" aria-modal="true" aria-label="Search Knowledge Base">
    <div class="search-modal">
      <div class="search-input-row">
        <input id="search-input" type="search" aria-label="Search concepts" placeholder="Search concepts…" autocomplete="off">
        <span class="kbd">ESC</span>
      </div>
      <div id="search-results" class="search-results"></div>
    </div>
  </div>'''


@dataclass(frozen=True)
class SitePage:
    """Page-specific content slots. All sections share the same document and navigation."""

    title: str
    description: str
    section: str
    body: str
    canonical: str
    title_suffix: str = "Amy Park"
    banner: str = ""
    sidebar: str = ""
    rail: str = ""
    structured_data: dict | None = None
    margin_notes: bool = False
    redirect: str = ""

    def head(self):
        title = f"{self.title} | {self.title_suffix}" if self.title_suffix else self.title
        metadata = f'<link rel="canonical" href="{escape(self.canonical)}">'
        if self.redirect:
            metadata += f'\n  <meta http-equiv="refresh" content="0;url={escape(self.redirect)}">'
        if self.structured_data:
            payload = json.dumps(self.structured_data).replace("<", "\\u003c")
            metadata += f'\n  <script type="application/ld+json">{payload}</script>'
        note_script = '<script src="/assets/margin-notes.js?v=3" defer></script>' if self.margin_notes else ""
        resume_assets = """<link rel="stylesheet" href="/assets/resume.css?v=5">
      <script src="/assets/resume.js?v=6" defer></script>""" if self.section == "resume" else ""
        return f'''<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {THEME_INIT}
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(self.description)}">
  {metadata}
  <link rel="stylesheet" href="{KB_PATH}/assets/kb.css?v=shared-layout">
  <link rel="stylesheet" href="/assets/theme.css?v=4">
  <link rel="stylesheet" href="/assets/site.css?v=19">
  <link rel="alternate" type="application/rss+xml" title="The Dev Brief" href="/briefs/feed.xml">
  <script src="/assets/site.js?v=1" defer></script>
  {note_script}{resume_assets}
</head>'''

    def body_classes(self):
        layout = {
            "resume": "resume-site",
            "map": "directory-site",
            "redirect": "directory-site",
            "idea": "ideas-site",
            "ideas": "ideas-site ideas-index-site",
        }.get(self.section, "")
        family = "knowledge-site" if self.section in ("kb", "topic") else "brief-site"
        return " ".join(filter(None, ("site", family, layout)))

    def shell(self, path):
        local_nav = ""
        if self.sidebar:
            label = "Knowledge Base" if self.section in ("kb", "topic") else "The Dev Brief"
            local_nav = f'<nav class="section-nav" aria-label="{label} navigation">{self.sidebar.strip()}</nav>'
        sidebar_class = "sidebar" if self.sidebar else "sidebar mobile-only-sidebar"
        rail_state = 'aria-label="Page context"' if self.rail else 'aria-hidden="true"'
        return f'''<div class="shell{" margin-notes-shell" if self.margin_notes else ""}">
    <aside id="kb-sidebar" class="{sidebar_class}" aria-label="Navigation menu">
      <nav class="mobile-site-nav" aria-label="Mobile">
        <a class="sidebar-eyebrow" href="/">amypark.dev</a>
        {site_links(path, "sidebar-home")}
      </nav>
      {local_nav}
    </aside>
    <main class="content-col" id="main">{self.body}</main>
    <aside class="right-rail" {rail_state}>{self.rail}</aside>
  </div>'''

    def render(self):
        path = urlsplit(self.canonical).path
        return f'''<!doctype html>
<html lang="en" data-base-path="{KB_PATH}" data-theme="dark">
{self.head()}
<body id="top" class="{self.body_classes()}">
  <a class="skip-link" href="#main">Skip to content</a>
  {site_header(path)}
  {self.banner}
  {self.shell(path)}
  {site_footer(path)}
  {SEARCH_DIALOG}
</body>
</html>
'''
