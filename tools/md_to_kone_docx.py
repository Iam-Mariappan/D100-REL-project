"""Convert the D10 cable test plan (Markdown) into a Word document laid out like a KONE LAB test plan/report.

Usage: python md_to_kone_docx.py <input.md> <output.docx> [document-number]
Requires python-docx.
"""
import re
import sys

from docx import Document
from docx.enum.section import WD_ORIENT  # noqa: F401  (kept for easy landscape switch)
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

DOC_NO = "LAB-xx.xx.xxx"  # to be assigned in PDM
ISSUE = "(-)"
DATE = "2026-12-22"
YEAR = "2026"
FONT = "Arial"


def set_cell_shading(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tc_pr.append(shd)


def add_field(run, instr):
    for tag, text in (("begin", None), (None, instr), ("separate", None), (None, "1"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
            run._r.append(el)
        elif text == instr:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = instr
            run._r.append(el)
        else:
            el = OxmlElement("w:t")
            el.text = text
            run._r.append(el)


def add_inline(par, text, bold=False, size=None):
    parts = re.split(r"(\*\*[^*]+\*\*)", text)
    for part in parts:
        if not part:
            continue
        is_bold = part.startswith("**") and part.endswith("**")
        run = par.add_run(part[2:-2] if is_bold else part)
        run.bold = bold or is_bold
        run.font.name = FONT
        if size:
            run.font.size = Pt(size)
    return par


def setup_styles(doc):
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(10)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    st.paragraph_format.space_after = Pt(4)
    for name, size in (("Heading 1", 12), ("Heading 2", 11), ("Heading 3", 10), ("Heading 4", 10)):
        h = doc.styles[name]
        h.font.name = FONT
        h.font.size = Pt(size)
        h.font.bold = True
        h.font.color.rgb = RGBColor(0, 0, 0)
        h.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
        h.element.rPr.rFonts.set(qn("w:ascii"), FONT)
        h.element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
        h.paragraph_format.space_before = Pt(12 if name == "Heading 1" else 8)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True


def setup_page(doc, title, doc_type):
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin = sec.right_margin = Cm(2.0)
    sec.top_margin = Cm(3.2)
    sec.bottom_margin = Cm(2.0)
    sec.header_distance = Cm(1.0)

    header = sec.header
    p = header.paragraphs[0]
    add_inline(p, title, bold=True, size=10)
    p2 = header.add_paragraph()
    add_inline(p2, doc_type, size=9)
    tbl = header.add_table(rows=3, cols=3, width=Cm(17))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cells = [
        (f"© {YEAR} KONE Corporation", None, DOC_NO),
        ("All rights reserved.", None, f"{ISSUE} {DATE}"),
        ("KONE Internal", "", ""),
    ]
    for r, (a, b, c) in enumerate(cells):
        row = tbl.rows[r].cells
        for cell in row:
            cell.paragraphs[0].paragraph_format.space_after = Pt(0)
        add_inline(row[0].paragraphs[0], a, size=8)
        if r == 0:
            mid = row[1].paragraphs[0]
            mid.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for instr, sep in (("PAGE", " / "), ("NUMPAGES", "")):
                run = mid.add_run()
                run.font.size = Pt(8)
                add_field(run, instr)
                if sep:
                    s = mid.add_run(sep)
                    s.font.size = Pt(8)
        rp = row[2].paragraphs[0]
        rp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        add_inline(rp, c, size=8)

    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_inline(fp, "KONE Internal", size=8)


def add_table(doc, rows, caption, table_no):
    cap = doc.add_paragraph()
    add_inline(cap, f"Table {table_no}. {caption}", size=9)
    cap.paragraph_format.keep_with_next = True
    ncols = len(rows[0])
    t = doc.add_table(rows=len(rows), cols=ncols)
    t.style = "Table Grid"
    for i, row in enumerate(rows):
        for j in range(ncols):
            text = row[j] if j < len(row) else ""
            cell = t.cell(i, j)
            par = cell.paragraphs[0]
            par.paragraph_format.space_after = Pt(0)
            add_inline(par, text, bold=(i == 0), size=9)
            if i == 0:
                set_cell_shading(cell, "D9E2F3")
    # repeat header row on page breaks
    tr_pr = t.rows[0]._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)
    doc.add_paragraph()


def add_toc(doc):
    h = doc.add_paragraph()
    add_inline(h, "CONTENTS", bold=True, size=12)
    p = doc.add_paragraph()
    add_field(p.add_run(), 'TOC \\o "1-3" \\h \\z \\u')
    note = doc.add_paragraph()
    add_inline(note, "(Right-click and choose Update Field if the table of contents is empty.)", size=8)


def page_break(doc):
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def convert(md_path, out_path):
    lines = open(md_path, encoding="utf-8").read().splitlines()
    title = lines[0].lstrip("# ").strip()
    doc_type = lines[2].strip() if len(lines) > 2 else "Test Plan"

    doc = Document()
    setup_styles(doc)
    setup_page(doc, title, doc_type)
    # Ask Word to refresh fields (TOC, page numbers) when the file is opened.
    upd = OxmlElement("w:updateFields")
    upd.set(qn("w:val"), "true")
    doc.settings.element.append(upd)

    table_no = 0
    section_title, label = "Test description", None
    i = 3
    seen_summary = False
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = split_row(lines[i])
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in r if c):
                    rows.append(r)
                i += 1
            table_no += 1
            caption = (f"{label}: {section_title}" if label == "Test procedure" else label) if label else section_title
            add_table(doc, rows, caption, table_no)
            label = None
            continue
        if s.startswith("#"):
            level = len(s) - len(s.lstrip("#"))
            text = s.lstrip("# ").strip()
            if level == 2 and text == "SUMMARY":
                page_break(doc)
                seen_summary = True
            elif level == 2 and seen_summary and text.startswith("1 "):
                p = doc.add_paragraph()
                add_inline(p, "NOTE! Following KONE policy, it is strictly forbidden to send this document outside KONE.", bold=True, size=9)
                page_break(doc)
                add_toc(doc)
                page_break(doc)
                seen_summary = False
            elif level == 2 and text[0].isdigit() and text.split()[0] in {"8", "9", "10", "11"}:
                page_break(doc)
            if text in ("TEST DESCRIPTION", "SUMMARY"):
                hp = doc.add_paragraph()
                hp.paragraph_format.keep_with_next = True
                add_inline(hp, text, bold=True, size=12)
            else:
                doc.add_heading(text, level=min(level - 1, 4))
            sect = re.sub(r"^[\d.]+\s+", "", text)
            if sect.isupper():
                sect = sect.capitalize().replace("dut", "DUT")
            section_title, label = sect, None
            i += 1
            continue
        if not s:
            i += 1
            continue
        m_b = re.match(r"^(\s*)- (.*)", line)
        m_n = re.match(r"^(\s*)(\d+)\. (.*)", line)
        if m_b:
            p = doc.add_paragraph(style="List Bullet")
            add_inline(p, m_b.group(2))
        elif m_n:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.8)
            p.paragraph_format.first_line_indent = Cm(-0.6)
            add_inline(p, f"{m_n.group(2)}.\t{m_n.group(3)}")
        else:
            p = doc.add_paragraph()
            if s.startswith("**") and s.endswith("**"):
                label = s.strip("*")
                p.paragraph_format.keep_with_next = True
            elif s.endswith(":"):
                label = s.rstrip(":")
                p.paragraph_format.keep_with_next = True
            add_inline(p, s)
        i += 1

    doc.save(out_path)


if __name__ == "__main__":
    if len(sys.argv) > 3:
        DOC_NO = sys.argv[3]
    convert(sys.argv[1], sys.argv[2])
