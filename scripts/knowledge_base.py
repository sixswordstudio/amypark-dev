"""Import the content slots of a programming export into the shared site layout."""

from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re

from site_layout import KB_PATH, SitePage, masthead
from site_seo import canonical_url, knowledge_description


class KnowledgeExport(HTMLParser):
    """Keep original HTML inside the export's landmarks, including code, SVG and graph data."""

    def __init__(self, html):
        super().__init__()
        self.html = html
        self.offsets = [0] + [m.end() for m in re.finditer("\n", html)]
        self.slots = {}
        self.landmarks = []
        self.description = ""
        self.feed(html)
        self.close()

    def source_position(self):
        line, column = self.getpos()
        return self.offsets[line - 1] + column

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("name") == "description":
            self.description = attrs.get("content", "")
        if tag not in ("title", "main", "aside", "nav"):
            return
        slot = None
        if tag == "title" and not self.landmarks:
            slot = "title"
        elif tag == "main":
            slot = "main"
        elif tag == "aside" and attrs.get("id") == "kb-sidebar":
            slot = "sidebar"
        elif tag == "aside" and "right-rail" in (attrs.get("class") or "").split():
            slot = "rail"
        elif (tag == "nav" and attrs.get("class") == "section-nav"
              and self.landmarks and self.landmarks[-1][1] == "sidebar"):
            # On repeat builds, exclude the shared mobile menu from the programming sidebar.
            slot = "section-nav"
        start = self.source_position() + len(self.get_starttag_text())
        self.landmarks.append((tag, slot, start))

    def handle_endtag(self, tag):
        if self.landmarks and self.landmarks[-1][0] == tag:
            _, slot, start = self.landmarks.pop()
            if slot:
                self.slots[slot] = self.html[start:self.source_position()].strip()


def render_knowledge_pages(public: Path, origin: str) -> list[Path]:
    root = public / KB_PATH.lstrip("/")
    pages = sorted(root.rglob("index.html"))
    changes = {}
    for path in pages:
        html = path.read_text(encoding="utf-8")
        export = KnowledgeExport(html)
        if "main" not in export.slots:
            raise ValueError(f"Missing main content in {path}")
        body = export.slots["main"]
        landing = path == root / "index.html"
        banner = ""
        if landing:
            banner = masthead("Knowledge Base", "Programming", "knowledge-base.webp", section=True)
            # The shared masthead supplies the landing page title.
            body = re.sub(r'^<div class="breadcrumbs">.*?</div>\s*<h1 class="page-title">[^<]*</h1>',
                          "", body, count=1, flags=re.S).lstrip()
        section = "kb" if landing else "topic"
        title = unescape(export.slots.get("title", "Knowledge Base"))
        description = knowledge_description(body) or export.description
        sidebar = export.slots.get("section-nav", export.slots.get("sidebar", ""))
        page = SitePage(title, description, section, body, canonical_url(public, path, origin),
                        banner=banner, sidebar=sidebar, rail=export.slots.get("rail", ""), title_suffix="")
        rendered = page.render()
        if rendered != html:
            changes[path] = rendered
    for path, rendered in changes.items():
        path.write_text(rendered, encoding="utf-8")
    return pages
