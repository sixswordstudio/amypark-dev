"""Render the small Markdown dialect used by reviewed briefs."""

import html
import re

IMAGE = r"!\[([^\]\n]*)\]\((<[^>\n]+>|[^\s()]+)\)"
LINK = r"\[([^\]\n]+)\]\((<[^>\n]+>|[^\s()]+)\)"
INLINE = re.compile(r"`([^`\n]+)`|" + IMAGE + "|" + LINK)
HEADING = re.compile(r"^(#{1,6})\s+(.+)$")
LIST = re.compile(r"^([-*+]|\d+[.)])\s+(.+)$")
RULE = re.compile(r"(-{3,}|\*{3,}|_{3,})$")
TABLE_RULE = re.compile(r"\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?")
FENCE = re.compile(r"^(`{3,}|~{3,})\s*(\S*)\s*$")


def emphasis(text):
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*|__([^_]+)__",
                  lambda m: f"<strong>{m[1] or m[2]}</strong>", text)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)


def render_inline(text, link, image_sizes):
    parts = []
    previous = 0
    for token in INLINE.finditer(text):
        parts.append(emphasis(text[previous:token.start()]))
        code, alt, image_url, label, href = token.groups()
        if code is not None:
            parts.append(f"<code>{html.escape(code)}</code>")
        elif image_url is not None:
            if not alt.strip():
                raise ValueError("Provide alternative text for each image")
            src = link(image_url.strip("<>"), image=True)
            dimensions = ""
            if size := image_sizes.get(src):
                width, height = size
                dimensions = f' width="{width}" height="{height}"'
            parts.append(f'<img src="{html.escape(src)}" alt="{html.escape(alt)}" loading="lazy"{dimensions}>')
        else:
            dest = link(href.strip("<>"))
            text_label = emphasis(label)
            parts.append(f'<a href="{html.escape(dest)}">{text_label}</a>' if dest else text_label)
        previous = token.end()
    parts.append(emphasis(text[previous:]))
    return "".join(parts)


def cells(row, tag, inline):
    return "<tr>" + "".join(
        f"<{tag}>{inline(cell.strip())}</{tag}>" for cell in row.strip("|").split("|")
    ) + "</tr>"


def render(markdown, link, *, margin_notes=None, image_sizes=None):
    """Render blocks and escape raw HTML. Asset resolution belongs to the caller."""
    lines = [line.strip() for line in markdown.splitlines()]
    originals = markdown.splitlines()
    out = []
    headings = set()
    unused_notes = dict(margin_notes or {})
    linked_notes = set()
    if image_sizes is None:
        image_sizes = {}

    def inline(text):
        return render_inline(text, link, image_sizes)

    def table_at(index):
        return index + 1 < len(lines) and "|" in lines[index] and TABLE_RULE.fullmatch(lines[index + 1])

    def starts_block(index):
        line = lines[index]
        return (not line or line.startswith(">") or HEADING.fullmatch(line)
                or FENCE.fullmatch(line) or RULE.fullmatch(line) or LIST.fullmatch(line)
                or re.fullmatch(IMAGE, line) or table_at(index))

    i = 0
    while i < len(lines):
        line = lines[i]
        i += 1
        if not line:
            continue
        if fence := FENCE.fullmatch(line):
            marker, language = fence.groups()
            if language.lower() == "mermaid":
                raise ValueError("Export Mermaid diagrams to a reviewed static SVG or PNG")
            end = i
            close = re.compile(re.escape(marker[0]) + r"{" + str(len(marker)) + r",}")
            while end < len(lines) and not close.fullmatch(lines[end]):
                end += 1
            if end == len(lines):
                raise ValueError("Unclosed code fence")
            code = html.escape("\n".join(originals[i:end]))
            out.append(f"<pre><code>{code}</code></pre>")
            i = end + 1
        elif heading := HEADING.fullmatch(line):
            marks, title = heading.groups()
            level = max(2, len(marks))
            title_html = inline(title)
            plain = html.unescape(re.sub(r"<[^>]+>", "", title_html)).lower()
            plain = re.sub(r"[^\w\s-]", "", plain).strip()
            base = re.sub(r"[\s_-]+", "-", plain).strip("-") or "section"
            anchor = base
            suffix = 2
            while anchor in headings or anchor == "main":
                anchor = f"{base}-{suffix}"
                suffix += 1
            headings.add(anchor)
            out.append(f'<h{level} id="{anchor}">{title_html}</h{level}>')
        elif match := re.fullmatch(IMAGE, line):
            caption = html.escape(match[1])
            out.append(f"<figure>{inline(line)}<figcaption>{caption}</figcaption></figure>")
        elif RULE.fullmatch(line):
            out.append("<hr>")
        elif table_at(i - 1):
            head = cells(line, "th", inline)
            rows = []
            i += 1
            while i < len(lines) and "|" in lines[i]:
                rows.append(cells(lines[i], "td", inline))
                i += 1
            out.append(f'<div class="table-wrap"><table><thead>{head}</thead>'
                       f'<tbody>{"".join(rows)}</tbody></table></div>')
        elif item := LIST.fullmatch(line):
            ordered = item[1][0].isdigit()
            tag = "ol" if ordered else "ul"
            start = f' start="{int(item[1][:-1])}"' if ordered and item[1][:-1] != "1" else ""
            items = [f"<li>{inline(item[2])}</li>"]
            while i < len(lines) and (other := LIST.fullmatch(lines[i])) and other[1][0].isdigit() == ordered:
                items.append(f"<li>{inline(other[2])}</li>")
                i += 1
            out.append(f'<{tag}{start}>{"".join(items)}</{tag}>')
        elif line.startswith(">"):
            quote = [line[1:].lstrip()]
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i][1:].lstrip())
                i += 1
            out.append(f'<blockquote>{render(chr(10).join(quote), link, image_sizes=image_sizes)}</blockquote>')
        else:
            paragraph = [line]
            while i < len(lines) and not starts_block(i):
                paragraph.append(lines[i])
                i += 1
            plain = " ".join(paragraph)
            paragraph_html = f"<p>{inline(plain)}</p>"
            if plain in unused_notes:
                note = unused_notes.pop(plain)
                attributes = ""
                if isinstance(note, dict):
                    note_id = note.get("id")
                    if not isinstance(note_id, str) or not re.fullmatch(r"[a-z0-9-]+", note_id):
                        raise ValueError("A linked margin note needs a lowercase ID")
                    anchor = f"margin-note-{note_id}"
                    if anchor in linked_notes or f'href="#{anchor}"' not in paragraph_html:
                        raise ValueError(f"Margin note ID must be unique and linked from its paragraph: {note_id!r}")
                    linked_notes.add(anchor)
                    attributes = f' id="{anchor}" tabindex="-1"'
                    note = note.get("text")
                if not isinstance(note, str) or not note.strip():
                    raise ValueError("Margin notes need nonempty text")
                paragraph_html = (
                    f'<div class="annotated-paragraph">{paragraph_html}'
                    f'<aside class="margin-note"{attributes} aria-label="In plain English">{html.escape(note)}</aside></div>'
                )
            out.append(paragraph_html)
    if unused_notes:
        missing = next(iter(unused_notes))
        raise ValueError(f"Margin note paragraph does not match the article: {missing!r}")
    return "\n".join(out)
