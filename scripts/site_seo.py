"""Generate the published site's crawl files and Knowledge Base search metadata."""

from html import escape, unescape
from pathlib import Path
import re
from urllib.parse import quote
from xml.etree import ElementTree

SITEMAP_NAMESPACE = "http://www.sitemaps.org/schemas/sitemap/0.9"
MAX_DESCRIPTION_LENGTH = 160
MAIN = re.compile(r"<main\b[^>]*>(.*?)</main>", re.I | re.S)
PARAGRAPH = re.compile(r"<p(?:\s[^>]*)?>(.*?)</p>", re.I | re.S)
CONCEPT_ANCHOR = re.compile(
    r'<h[2-6]\b[^>]*\bid="concept-anchor(?:-[^"]+)?"[^>]*>.*?</h[2-6]>', re.I | re.S,
)
NEXT_HEADING = re.compile(r"<h[1-6]\b", re.I)
DESCRIPTION_META = re.compile(r'<meta\b[^>]*\bname="description"[^>]*>', re.I)
CANONICAL_LINK = re.compile(r'<link\b[^>]*\brel="canonical"[^>]*>', re.I)


def canonical_url(public: Path, index: Path, origin: str) -> str:
    parent = index.parent.relative_to(public)
    path = quote(parent.as_posix(), safe="/") if parent.parts else ""
    return f"{origin}/{path}/" if path else f"{origin}/"


def knowledge_description(html: str) -> str:
    main = MAIN.search(html)
    if not main:
        return ""

    body = main[1]
    if anchor := CONCEPT_ANCHOR.search(body):
        lead = NEXT_HEADING.split(body[anchor.end():], maxsplit=1)[0]
    else:
        lead = ""

    for section in (lead, body):
        for match in PARAGRAPH.finditer(section):
            plain = unescape(re.sub(r"<[^>]+>", "", match[1]))
            plain = " ".join(plain.split())
            if len(plain) < 30:
                continue
            if len(plain) <= MAX_DESCRIPTION_LENGTH:
                return plain
            return plain[:MAX_DESCRIPTION_LENGTH - 1].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    return ""


def update_knowledge_metadata(public: Path, knowledge_base: Path, origin: str) -> list[Path]:
    pages = sorted(knowledge_base.rglob("index.html"))
    for page in pages:
        html = page.read_text(encoding="utf-8")
        head, close, body = html.partition("</head>")
        if not close:
            continue

        description = knowledge_description(body)
        if description:
            meta = f'<meta name="description" content="{escape(description, quote=True)}" />'
            if DESCRIPTION_META.search(head):
                head = DESCRIPTION_META.sub(lambda _: meta, head, count=1)
            else:
                head += f"  {meta}\n"

        canonical = f'<link rel="canonical" href="{canonical_url(public, page, origin)}" />'
        if CANONICAL_LINK.search(head):
            head = CANONICAL_LINK.sub(lambda _: canonical, head, count=1)
        else:
            head += f"  {canonical}\n"
        updated = head + close + body
        if updated != html:
            page.write_text(updated, encoding="utf-8")
    return pages


def write_discovery_files(public: Path, origin: str, pages: list[Path]) -> None:
    urls = sorted({canonical_url(public, page, origin) for page in pages if page.is_file()})
    sitemap = ElementTree.Element("urlset", xmlns=SITEMAP_NAMESPACE)
    for url in urls:
        entry = ElementTree.SubElement(sitemap, "url")
        ElementTree.SubElement(entry, "loc").text = url
    ElementTree.indent(sitemap)
    ElementTree.ElementTree(sitemap).write(public / "sitemap.xml", encoding="utf-8", xml_declaration=True)
    (public / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {origin}/sitemap.xml\n",
                                        encoding="utf-8")
