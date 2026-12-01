#!/usr/bin/env python3
"""Generate a Microsoft Word .docx version of the Spring Boot Senior Master Guide.

Reuses the same dark editor palette / syntax-highlighting intent as build_guide_html.py.
Code blocks are rendered as single-cell tables with a dark fill (#0d1017), a monospace
font (Consolas / JetBrains Mono), and per-token coloring for keywords, types, strings,
numbers, annotations and comments.

Requires python-docx:  pip install python-docx
Usage:                 python build_guide_docx.py
Output:                Spring_Boot_Senior_Master_Guide.docx (next to this script)
"""
import re
from pathlib import Path

from docx import Document
from docx.shared import Pt, RGBColor, Twips
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = Path(__file__).with_name("Spring_Boot_Senior_Master_Guide.md")
OUT = Path(__file__).with_name("Spring_Boot_Senior_Master_Guide.docx")

# --- Dark palette (mirrors build_guide_html.py) ----------------------------
PAGE_BG = "0a0c10"
CODE_BG = "0d1017"
COL = {
    "fg":   RGBColor(0xC9, 0xD1, 0xD9),
    "kw":   RGBColor(0xFF, 0x7B, 0x72),  # keyword red
    "type": RGBColor(0xE3, 0xB3, 0x41),  # type gold
    "str":  RGBColor(0x7E, 0xE7, 0x87),  # string green
    "num":  RGBColor(0xD2, 0xA8, 0xFF),  # number purple
    "ann":  RGBColor(0xFF, 0xA6, 0x57),  # annotation orange
    "com":  RGBColor(0x6A, 0x73, 0x7D),  # comment gray
    "var":  RGBColor(0x79, 0xC0, 0xFF),
    "op":   RGBColor(0xFF, 0x9B, 0xCE),
    "lit":  RGBColor(0xFF, 0x7B, 0x72),
    "key":  RGBColor(0x7E, 0xE7, 0x87),
    "val":  RGBColor(0xA5, 0xD6, 0xFF),
}
H1 = RGBColor(0x58, 0xA6, 0xFF)
H2 = RGBColor(0xE6, 0xED, 0xF3)
H3 = RGBColor(0x58, 0xA6, 0xFF)
H4 = RGBColor(0xBC, 0x8C, 0xFF)
BODY = RGBColor(0xC9, 0xD1, 0xD9)
STRONG = RGBColor(0xF0, 0xF6, 0xFC)
EM = RGBColor(0xD2, 0xA8, 0xFF)
INLINE_CODE = RGBColor(0xFF, 0xA6, 0x57)
MONO = "Consolas"

JAVA_KEYWORDS = {
    "abstract", "assert", "boolean", "break", "byte", "case", "catch", "char",
    "class", "const", "continue", "default", "do", "double", "else", "enum",
    "extends", "final", "finally", "float", "for", "goto", "if", "implements",
    "import", "instanceof", "int", "interface", "long", "native", "new",
    "package", "private", "protected", "public", "return", "short", "static",
    "strictfp", "super", "switch", "synchronized", "this", "throw", "throws",
    "transient", "try", "void", "volatile", "while", "var", "record", "yield",
    "sealed", "permits", "non-sealed",
}
JAVA_LITERALS = {"true", "false", "null"}


# --- Tokenizers: return list of (text, color_key) --------------------------
def tok_java(code):
    token_re = re.compile(
        r"(?P<comment>//[^\n]*|/\*.*?\*/)"
        r"|(?P<string>\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])')"
        r"|(?P<annotation>@[A-Za-z_][\w.]*)"
        r"|(?P<number>\b\d[\d_]*\.?\d*[fFdDlL]?\b)"
        r"|(?P<ident>[A-Za-z_$][\w$]*)"
        r"|(?P<op>[{}()\[\];,.<>:?=+\-*/%!&|^~])",
        re.DOTALL,
    )
    out, pos = [], 0
    for m in token_re.finditer(code):
        if m.start() > pos:
            out.append((code[pos:m.start()], "fg"))
        kind, val = m.lastgroup, m.group()
        if kind == "comment":
            out.append((val, "com"))
        elif kind == "string":
            out.append((val, "str"))
        elif kind == "annotation":
            out.append((val, "ann"))
        elif kind == "number":
            out.append((val, "num"))
        elif kind == "ident":
            if val in JAVA_KEYWORDS:
                out.append((val, "kw"))
            elif val in JAVA_LITERALS:
                out.append((val, "lit"))
            elif val[:1].isupper():
                out.append((val, "type"))
            else:
                out.append((val, "var"))
        elif kind == "op":
            out.append((val, "op"))
        else:
            out.append((val, "fg"))
        pos = m.end()
    if pos < len(code):
        out.append((code[pos:], "fg"))
    return out


def tok_yaml_line(line):
    m = re.match(r"^(\s*)(#.*)$", line)
    if m:
        return [(m.group(1), "fg"), (m.group(2), "com")]
    parts, comment = [], None
    cm = re.search(r"(\s+#.*)$", line)
    if cm:
        comment = (cm.group(1), "com")
        line = line[: cm.start()]
    m = re.match(r"^(\s*-?\s*)([\w.\-/$]+)(\s*:)(.*)$", line)
    if m:
        indent, key, colon, rest = m.groups()
        parts = [(indent, "fg"), (key, "key"), (colon, "op")]
        sv = rest.strip()
        if sv:
            if re.match(r'^["\'].*["\']$', sv) or re.match(r"^[\d.]+\w*$", sv) or sv in ("true", "false"):
                parts.append((" " + sv, "str"))
            else:
                parts.append((" " + sv, "val"))
    else:
        parts = [(line, "fg")]
    if comment:
        parts.append(comment)
    return parts


def tok_bash_line(line):
    if line.strip().startswith("#"):
        return [(line, "com")]
    m = re.match(r"^(\s*)(\S+)(.*)$", line)
    if not m:
        return [(line, "fg")]
    indent, cmd, rest = m.groups()
    parts = [(indent, "fg"), (cmd, "kw")]
    last = 0
    for fm in re.finditer(r"(--?[\w-]+)", rest):
        if fm.start() > last:
            parts.append((rest[last:fm.start()], "fg"))
        parts.append((fm.group(1), "ann"))
        last = fm.end()
    if last < len(rest):
        parts.append((rest[last:], "fg"))
    return parts


def tok_props_line(line):
    if line.strip().startswith("#"):
        return [(line, "com")]
    return [(line, "type")]


def tokenize(code, lang):
    lang = (lang or "").lower()
    if lang == "java":
        return tok_java(code)
    spans = []
    lines = code.split("\n")
    for i, line in enumerate(lines):
        if lang in ("yaml", "yml"):
            spans.extend(tok_yaml_line(line))
        elif lang in ("bash", "sh", "shell"):
            spans.extend(tok_bash_line(line))
        else:
            spans.extend(tok_props_line(line))
        if i < len(lines) - 1:
            spans.append(("\n", "fg"))
    return spans


# --- docx low-level helpers ------------------------------------------------
def shade(element, fill):
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), fill)
    element.append(sh)


def set_cell_bg(cell, fill):
    shade(cell._tc.get_or_add_tcPr(), fill)


def page_background(doc, color):
    bg = OxmlElement("w:background")
    bg.set(qn("w:color"), color)
    doc.element.insert(0, bg)
    settings = doc.settings.element
    dbg = OxmlElement("w:displayBackgroundShape")
    settings.append(dbg)


def add_mono_run(paragraph, text, color):
    # split on newlines, inserting explicit line breaks so code wrapping is preserved
    chunks = text.split("\n")
    for i, chunk in enumerate(chunks):
        if i > 0:
            paragraph.add_run().add_break()
        if chunk == "":
            continue
        # preserve leading spaces explicitly with no-break behaviour via xml:space
        run = paragraph.add_run(chunk)
        run.font.name = MONO
        rpr = run._element.get_or_add_rPr()
        rfonts = rpr.find(qn("w:rFonts"))
        if rfonts is None:
            rfonts = OxmlElement("w:rFonts")
            rpr.append(rfonts)
        rfonts.set(qn("w:ascii"), MONO)
        rfonts.set(qn("w:hAnsi"), MONO)
        rfonts.set(qn("w:cs"), MONO)
        run.font.size = Pt(9)
        run.font.color.rgb = COL[color]
        # keep whitespace
        t = run._element.find(qn("w:t"))
        if t is not None:
            t.set(qn("xml:space"), "preserve")


def add_code_block(doc, code, lang):
    label = (lang.upper() if lang else "TEXT")
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # remove default borders, add subtle ones could be skipped; keep clean dark box
    cell = table.cell(0, 0)
    set_cell_bg(cell, CODE_BG)
    # language label paragraph
    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_after = Pt(4)
    lr = p0.add_run(label)
    lr.font.name = MONO
    lr.font.size = Pt(7)
    lr.font.bold = True
    lr.font.color.rgb = COL["com"]
    # code paragraph
    p = cell.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    for text, color in tokenize(code, lang):
        add_mono_run(p, text, color)
    # spacing paragraph after the table
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


# --- inline markdown -> runs ----------------------------------------------
INLINE_RE = re.compile(
    r"(?P<code>`[^`]+`)"
    r"|(?P<bold>\*\*[^*]+\*\*)"
    r"|(?P<italic>(?<!\*)\*[^*]+\*(?!\*))"
    r"|(?P<link>\[[^\]]+\]\([^)]+\))"
)


def add_inline(paragraph, text, base_color=BODY):
    pos = 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            r = paragraph.add_run(text[pos:m.start()])
            r.font.color.rgb = base_color
        kind = m.lastgroup
        val = m.group()
        if kind == "code":
            r = paragraph.add_run(val[1:-1])
            r.font.name = MONO
            rpr = r._element.get_or_add_rPr()
            rfonts = OxmlElement("w:rFonts")
            rfonts.set(qn("w:ascii"), MONO)
            rfonts.set(qn("w:hAnsi"), MONO)
            rfonts.set(qn("w:cs"), MONO)
            rpr.append(rfonts)
            r.font.color.rgb = INLINE_CODE
            shade(rpr, "161b22")
        elif kind == "bold":
            r = paragraph.add_run(val[2:-2])
            r.bold = True
            r.font.color.rgb = STRONG
        elif kind == "italic":
            r = paragraph.add_run(val[1:-1])
            r.italic = True
            r.font.color.rgb = EM
        elif kind == "link":
            lm = re.match(r"\[([^\]]+)\]\(([^)]+)\)", val)
            r = paragraph.add_run(lm.group(1))
            r.font.color.rgb = H1
            r.underline = True
        pos = m.end()
    if pos < len(text):
        r = paragraph.add_run(text[pos:])
        r.font.color.rgb = base_color


def add_heading(doc, level, text):
    p = doc.add_paragraph()
    sizes = {1: 22, 2: 16, 3: 13, 4: 12}
    colors = {1: H1, 2: H2, 3: H3, 4: H4}
    p.paragraph_format.space_before = Pt(10 if level <= 2 else 6)
    p.paragraph_format.space_after = Pt(4)
    clean = re.sub(r"`", "", text)
    # strip markdown link syntax in headings/TOC, keep label
    clean = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", clean)
    run = p.add_run(clean)
    run.bold = True
    run.font.size = Pt(sizes.get(level, 12))
    run.font.color.rgb = colors.get(level, BODY)


def render(doc, md):
    lines = md.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        fence = re.match(r"^```(\w*)\s*$", line)
        if fence:
            lang = fence.group(1)
            i += 1
            buf = []
            while i < len(lines) and not re.match(r"^```\s*$", lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1
            add_code_block(doc, "\n".join(buf), lang)
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        if h:
            add_heading(doc, len(h.group(1)), h.group(2))
            i += 1
            continue
        if re.match(r"^\s*---\s*$", line):
            doc.add_paragraph().add_run("").add_break()
            i += 1
            continue
        li = re.match(r"^[-*]\s+(.*)$", line)
        if li:
            p = doc.add_paragraph(style=None)
            p.paragraph_format.left_indent = Pt(18)
            p.paragraph_format.space_after = Pt(2)
            br = p.add_run("\u2022  ")
            br.font.color.rgb = H4
            add_inline(p, li.group(1))
            i += 1
            continue
        ol = re.match(r"^(\d+)\.\s+(.*)$", line)
        if ol:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(18)
            p.paragraph_format.space_after = Pt(2)
            nr = p.add_run(ol.group(1) + ".  ")
            nr.font.color.rgb = H4
            nr.bold = True
            add_inline(p, ol.group(2))
            i += 1
            continue
        if line.strip() == "":
            i += 1
            continue
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        add_inline(p, line)
        i += 1


def main():
    md = SRC.read_text(encoding="utf-8")
    doc = Document()
    # base style: light text on dark page
    normal = doc.styles["Normal"]
    normal.font.name = "Segoe UI"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = BODY
    page_background(doc, PAGE_BG)
    render(doc, md)
    doc.save(OUT)
    print(f"Wrote {OUT} ({OUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
