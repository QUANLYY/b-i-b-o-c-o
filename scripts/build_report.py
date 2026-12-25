#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Two-pass Microsoft Word (.docx), PDF, and Markdown builder following the official
Vietnamese University / Long An University of Economics & Industry (DLA) Word standard
(Mr. Ngo Linh - Computer Science format):
  - Formal DLA Cover & Subcover with Logo + double border (no page numbers)
  - 2-member co-author block & Team Work Allocation table
  - Page Setup A4 (Left 3.5cm, Right 2.0cm, Top/Bottom 2.2cm) & Times New Roman 13pt
  - Section breaks with Lower Roman (i, ii, ...) for front matter & Arabic (1, 2, ...) for body
  - Native Word Heading 1 / Heading 2 / Heading 3 styles (Navigation Pane ready)
  - Native Word Caption style with SEQ Hình & SEQ Bảng auto-numbering fields
  - Native Word TOC (Table of Contents), TOF (List of Figures), LOT (List of Tables)
    with Two-Pass exact page numbers & dotted right-aligned tab leaders + updateFields=true
"""

import os
import re
import subprocess
import docx
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

from report_chapters_1_2 import get_front_and_ch1_ch2
from report_chapter_3 import get_chapter_3
from report_chapters_4_5_6 import get_ch4_ch5_ch6_appendix

REPO_DIR = "/home/antigravity/QUANLYY/b-i-b-o-c-o"
REPORT_DIR = os.path.join(REPO_DIR, "report")
DIAGRAM_DIR = os.path.join(REPORT_DIR, "diagrams")
LOGO_DLA_PATH = os.path.join(DIAGRAM_DIR, "logo_dla.png")
DOCX_PATH = os.path.join(REPORT_DIR, "BaoCao_QuanLy_KhachSan_Homestay.docx")
MD_PATH = os.path.join(REPORT_DIR, "BaoCao_QuanLy_KhachSan_Homestay.md")
PDF_PATH = os.path.join(REPORT_DIR, "BaoCao_QuanLy_KhachSan_Homestay.pdf")

# Times New Roman in DOCX (maps 1:1 to Liberation Serif in LibreOffice PDF export)
FONT_SERIF = "Times New Roman"
FONT_MONO = "DejaVu Sans Mono"

NAVY_HEX = "1B365D"
GOLD_HEX = "C59B27"
LIGHT_BG_HEX = "F1F5F9"
CODE_BG_HEX = "F8FAFC"
BORDER_HEX = "CBD5E1"

NAVY_RGB = RGBColor(0x1B, 0x36, 0x5D)
DARK_RGB = RGBColor(0x1F, 0x29, 0x37)
MUTED_RGB = RGBColor(0x47, 0x55, 0x69)
GOLD_RGB = RGBColor(0x9A, 0x74, 0x12)


def strip_caption_prefix(text):
    """Remove hardcoded 'Hình 3.1:' / 'Bảng 3.2:' / 'Bảng PL.1:' prefixes so SEQ fields number cleanly."""
    return re.sub(r"^(Hình|Bảng)\s+[A-Za-z0-9.\-]+:\s*", "", text.strip())


def enable_update_fields_on_open(doc):
    """Tell Microsoft Word to automatically update TOC/TOF/SEQ fields when opened."""
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)


def configure_word_styles(doc):
    """Configure native Word Normal, Heading 1, Heading 2, Heading 3, and Caption styles."""
    def set_font(style, name, size_pt, bold=False, italic=False, color=DARK_RGB):
        style.font.name = name
        rPr = style.element.get_or_add_rPr()
        rFonts = rPr.find(qn("w:rFonts"))
        if rFonts is None:
            rFonts = OxmlElement("w:rFonts")
            rPr.insert(0, rFonts)
        for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rFonts.set(qn(attr), name)
        style.font.size = Pt(size_pt)
        style.font.bold = bold
        style.font.italic = italic
        style.font.color.rgb = color

    normal = doc.styles["Normal"]
    set_font(normal, FONT_SERIF, 13, bold=False, italic=False, color=DARK_RGB)
    normal.paragraph_format.line_spacing = 1.35

    h1 = doc.styles["Heading 1"]
    set_font(h1, FONT_SERIF, 15.5, bold=True, italic=False, color=NAVY_RGB)
    h1.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    h1.paragraph_format.space_before = Pt(4)
    h1.paragraph_format.space_after = Pt(10)
    h1.paragraph_format.keep_with_next = True

    h2 = doc.styles["Heading 2"]
    set_font(h2, FONT_SERIF, 13.5, bold=True, italic=False, color=NAVY_RGB)
    h2.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h2.paragraph_format.space_before = Pt(11)
    h2.paragraph_format.space_after = Pt(4)
    h2.paragraph_format.keep_with_next = True

    h3 = doc.styles["Heading 3"]
    set_font(h3, FONT_SERIF, 13, bold=True, italic=True, color=DARK_RGB)
    h3.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(3)
    h3.paragraph_format.keep_with_next = True

    cap = doc.styles["Caption"]
    set_font(cap, FONT_SERIF, 11, bold=True, italic=True, color=NAVY_RGB)
    cap.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=50, bottom=50, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_table_borders(table, color=BORDER_HEX, sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def set_page_border(section):
    sectPr = section._sectPr
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="double" w:sz="12" w:space="24" w:color="{NAVY_HEX}"/>'
        f'<w:left w:val="double" w:sz="12" w:space="24" w:color="{NAVY_HEX}"/>'
        f'<w:bottom w:val="double" w:sz="12" w:space="24" w:color="{NAVY_HEX}"/>'
        f'<w:right w:val="double" w:sz="12" w:space="24" w:color="{NAVY_HEX}"/>'
        f'</w:pgBorders>'
    )
    sectPr.append(pgBorders)


def remove_page_border(section):
    sectPr = section._sectPr
    for child in list(sectPr):
        if child.tag == qn("w:pgBorders"):
            sectPr.remove(child)


def add_simple_field(p, instr_str, cached_text="", size=11, bold=True, italic=True, color=NAVY_RGB):
    """Insert a proper Word complex field (PAGE, SEQ Hình, SEQ Bảng) with cached value."""
    r1 = add_styled_run(p, "", size=size, bold=bold, italic=italic, color=color)
    r1._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
    r2 = add_styled_run(p, "", size=size, bold=bold, italic=italic, color=color)
    it = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> {instr_str} </w:instrText>')
    r2._r.append(it)
    r3 = add_styled_run(p, "", size=size, bold=bold, italic=italic, color=color)
    r3._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>'))
    if cached_text:
        add_styled_run(p, cached_text, size=size, bold=bold, italic=italic, color=color)
    r4 = add_styled_run(p, "", size=size, bold=bold, italic=italic, color=color)
    r4._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))


def set_page_number_format(section, fmt="decimal", start=1):
    sectPr = section._sectPr
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), fmt)
    pgNumType.set(qn("w:start"), str(start))
    sectPr.append(pgNumType)


def configure_section_a4(section, top=2.1, bottom=2.1, left=3.5, right=2.0):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)


def add_styled_run(p, text, size=13, bold=False, italic=False, color=DARK_RGB, font_name=FONT_SERIF):
    r = p.add_run(text)
    r.font.name = font_name
    rPr = r._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), font_name)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.color.rgb = color
    return r


def add_toc_field_block(doc, field_instr, entries):
    """
    Insert a genuine Microsoft Word TOC / List of Figures / List of Tables field
    wrapping pre-computed dotted-leader entries so both PDF & Word display exact page numbers
    immediately AND Word 'Update Field' (F9) updates dynamically!
    entries: list of (label_text, page_str, indent_cm, is_bold, font_size)
    """
    # Opening paragraph holding fldChar begin + instrText + separate
    p_start = doc.add_paragraph()
    p_start.paragraph_format.space_before = Pt(0)
    p_start.paragraph_format.space_after = Pt(2)
    p_start.paragraph_format.line_spacing = 1.0
    r_b = add_styled_run(p_start, "", size=10)
    r_b._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin" w:dirty="true"/>'))
    r_i = add_styled_run(p_start, "", size=10)
    r_i._r.append(parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> {field_instr} </w:instrText>'))
    r_s = add_styled_run(p_start, "", size=10)
    r_s._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="separate"/>'))

    for idx, (label, pg, indent_cm, is_bold, fsize) in enumerate(entries):
        p = p_start if idx == 0 else doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(indent_cm)
        p.paragraph_format.space_before = Pt(3 if is_bold and idx > 0 else 0)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.tab_stops.add_tab_stop(Cm(15.4), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
        add_styled_run(p, label, size=fsize, bold=is_bold, color=NAVY_RGB if is_bold else DARK_RGB)
        add_styled_run(p, "\t" + str(pg), size=fsize, bold=is_bold, color=DARK_RGB)

    # Closing fldChar end
    p_end = p if entries else p_start
    r_e = add_styled_run(p_end, "", size=10)
    r_e._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))


def add_dla_cover_page(doc, is_subcover=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.25
    add_styled_run(p, "BỘ GIÁO DỤC VÀ ĐÀO TẠO\n", 13, bold=True, color=NAVY_RGB)
    add_styled_run(p, "TRƯỜNG ĐẠI HỌC KINH TẾ CÔNG NGHIỆP LONG AN\n", 14, bold=True, color=NAVY_RGB)
    add_styled_run(p, "KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True, color=DARK_RGB)

    # DLA Logo centered
    if os.path.exists(LOGO_DLA_PATH):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(12)
        p_logo.paragraph_format.space_after = Pt(12)
        p_logo.add_run().add_picture(LOGO_DLA_PATH, width=Cm(3.6))

    p_type = doc.add_paragraph()
    p_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_type.paragraph_format.space_before = Pt(8)
    p_type.paragraph_format.space_after = Pt(8)
    add_styled_run(
        p_type,
        "BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH" if not is_subcover else "BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH\n(TRANG BÌA PHỤ)",
        16, bold=True, color=NAVY_RGB
    )

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(6)
    add_styled_run(p_sub, "ĐỀ TÀI:", 13, bold=True, color=MUTED_RGB)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing = 1.32
    p_title.paragraph_format.space_after = Pt(8)
    add_styled_run(
        p_title,
        "PHÂN TÍCH, THIẾT KẾ HỆ THỐNG\nQUẢN LÝ KHÁCH SẠN & HOMESTAY LUXSTAY",
        17.5, bold=True, color=NAVY_RGB
    )

    p_en = doc.add_paragraph()
    p_en.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_en.paragraph_format.space_after = Pt(22)
    add_styled_run(
        p_en,
        "(Analysis and Design of LuxStay Hotel & Homestay Management System\nwith ASP.NET Core MVC, SQL Server & Functional UI Wireframes)",
        11.2, italic=True, color=MUTED_RGB
    )

    # Co-author Info table (2 members working together)
    tbl = doc.add_table(rows=6, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    info_rows = [
        ("Ngành đào tạo:", "Công nghệ thông tin"),
        ("Môn học / Học phần:", "[Điền tên học phần — VD: Đồ án Chuyên ngành / PTTK Hệ thống]"),
        ("Giảng viên hướng dẫn:", "[Học vị. Họ và tên Giảng viên hướng dẫn]"),
        ("Sinh viên thực hiện 1:", "[Họ và tên SV 1]  —  MSSV: [MSSV 1]\n(Tài khoản GitHub: phucnh24th-crypto)"),
        ("Sinh viên thực hiện 2:", "[Họ và tên SV 2]  —  MSSV: [MSSV 2]\n(Tài khoản GitHub: [Điền tài khoản thành viên 2])"),
        ("Lớp / Khóa học:", "Lớp: [Tên lớp]  —  Khóa: [Khóa]"),
    ]
    for idx, (k, v) in enumerate(info_rows):
        c0, c1 = tbl.rows[idx].cells
        set_cell_width_dxa(c0, 5.4)
        set_cell_width_dxa(c1, 9.6)
        set_cell_margins(c0, 50, 50, 70, 70)
        set_cell_margins(c1, 50, 50, 70, 70)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        add_styled_run(p0, k, 12.2, bold=True, color=NAVY_RGB)
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.line_spacing = 1.2
        add_styled_run(p1, v, 12.2, bold=(idx in (3, 4)), color=DARK_RGB)

    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(34)
    add_styled_run(p_foot, "Long An, năm 2026", 13, bold=True, color=NAVY_RGB)


def compute_col_widths_cm(headers, rows, total_cm=15.5):
    ncols = len(headers)
    if ncols == 2:
        return [3.6, total_cm - 3.6]
    scores = []
    for c in range(ncols):
        lengths = [len(str(headers[c]))]
        for r in rows:
            txt = str(r[c]) if c < len(r) else ""
            lengths.append(min(len(txt), 140))
        avg_len = sum(lengths) / len(lengths)
        max_len = max(lengths)
        score = max(4.0, 0.65 * avg_len + 0.35 * max_len)
        scores.append(score)
    total_s = sum(scores)
    widths = [total_cm * (s / total_s) for s in scores]
    for i in range(ncols):
        min_w = 2.6 if "Kiểu dữ liệu" in str(headers[i]) else 1.4
        if widths[i] < min_w:
            widths[i] = min_w
    scale = total_cm / sum(widths)
    return [round(w * scale, 2) for w in widths]


def set_cell_width_dxa(cell, cm_val):
    dxa = int(round(cm_val * 567))
    tcPr = cell._tc.get_or_add_tcPr()
    for child in list(tcPr):
        if child.tag == qn("w:tcW"):
            tcPr.remove(child)
    tcW = OxmlElement("w:tcW")
    tcW.set(qn("w:w"), str(dxa))
    tcW.set(qn("w:type"), "dxa")
    tcPr.append(tcW)


def add_table_block(doc, caption_text, headers, rows, font_size=9.8, table_num=None):
    if caption_text:
        clean_cap = strip_caption_prefix(caption_text)
        pc = doc.add_paragraph(style="Caption")
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_before = Pt(7)
        pc.paragraph_format.space_after = Pt(3)
        pc.paragraph_format.keep_with_next = True
        add_styled_run(pc, "Bảng ", 11, bold=True, italic=True, color=NAVY_RGB)
        add_simple_field(pc, "SEQ Bảng \\* ARABIC", str(table_num or 1), size=11, bold=True, italic=True, color=NAVY_RGB)
        add_styled_run(pc, ": " + clean_cap, 11, bold=True, italic=True, color=NAVY_RGB)

    col_widths = compute_col_widths_cm(headers, rows, total_cm=15.5)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{int(round(15.5 * 567))}" w:type="dxa"/>'))
    set_table_borders(tbl)

    tblGrid = tbl._tbl.tblGrid
    if tblGrid is not None:
        for child in list(tblGrid):
            tblGrid.remove(child)
        for w_cm in col_widths:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), str(int(round(w_cm * 567))))
            tblGrid.append(gc)

    hdr_row = tbl.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))

    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        set_cell_width_dxa(cell, col_widths[c_idx])
        set_cell_shading(cell, NAVY_HEX)
        set_cell_margins(cell, 48, 48, 75, 75)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.1
        add_styled_run(p, h_text, font_size, bold=True, color=RGBColor(0xFF, 0xFF, 0xFF))

    for r_idx, r_data in enumerate(rows):
        row = tbl.rows[r_idx + 1]
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        bg = LIGHT_BG_HEX if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(r_data):
            cell = row.cells[c_idx]
            set_cell_width_dxa(cell, col_widths[c_idx])
            if bg != "FFFFFF":
                set_cell_shading(cell, bg)
            set_cell_margins(cell, 40, 40, 75, 75)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            is_bold = (c_idx == 0 and len(str(val)) <= 24)
            add_styled_run(p, str(val), font_size, bold=is_bold, color=DARK_RGB)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(2)


def add_code_block(doc, code, caption="", lang=""):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(6)
        pc.paragraph_format.space_after = Pt(2)
        pc.paragraph_format.keep_with_next = True
        add_styled_run(pc, caption, 10.8, bold=True, italic=True, color=NAVY_RGB)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="94A3B8", sz="6")
    cell = tbl.rows[0].cells[0]
    set_cell_width_dxa(cell, 15.5)
    set_cell_shading(cell, CODE_BG_HEX)
    set_cell_margins(cell, 75, 75, 110, 110)

    lines = code.strip("\n").split("\n")
    for idx, line in enumerate(lines):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.08
        add_styled_run(p, line if line else " ", size=8.4, color=DARK_RGB, font_name=FONT_MONO)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(3)


def add_figure_block(doc, img_filename, caption_text, fig_num):
    img_path = os.path.join(DIAGRAM_DIR, img_filename)
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(7)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Cm(14.8))

    clean_cap = strip_caption_prefix(caption_text)
    p_cap = doc.add_paragraph(style="Caption")
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    add_styled_run(p_cap, "Hình ", 11, bold=True, italic=True, color=NAVY_RGB)
    add_simple_field(p_cap, "SEQ Hình \\* ARABIC", str(fig_num), size=11, bold=True, italic=True, color=NAVY_RGB)
    add_styled_run(p_cap, ": " + clean_cap, 11, bold=True, italic=True, color=NAVY_RGB)


def add_front_matter(doc, all_blocks, toc_pages, fig_pages, tbl_pages):
    # Section 2: Front matter with Lower Roman numerals (i, ii, iii...)
    sec = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    configure_section_a4(sec)
    remove_page_border(sec)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False
    set_page_number_format(sec, fmt="lowerRoman", start=1)

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_styled_run(hp, "Trường Đại học Kinh tế Công nghiệp Long An — Báo cáo Đồ án Chuyên ngành", 9.5, italic=True, color=MUTED_RGB)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_simple_field(fp, "PAGE", "", size=10.5, bold=False, italic=False, color=MUTED_RGB)

    # 1. LỜI CẢM ƠN
    p_h = doc.add_paragraph()
    p_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h.paragraph_format.space_before = Pt(4)
    p_h.paragraph_format.space_after = Pt(14)
    add_styled_run(p_h, "LỜI CẢM ƠN", 16, bold=True, color=NAVY_RGB)

    thanks = [
        "Lời đầu tiên, nhóm chúng em xin bày tỏ lòng biết ơn sâu sắc tới Quý Thầy/Cô Khoa Công nghệ Thông tin, Trường Đại học Kinh tế Công nghiệp Long An (DLA) đã tận tình giảng dạy, trang bị những kiến thức nền tảng vững chắc về phân tích thiết kế hệ thống, cơ sở dữ liệu quan hệ, công nghệ phần mềm và thiết kế giao diện ứng dụng trong suốt quá trình học tập tại trường.",
        "Nhóm chúng em xin gửi lời cảm ơn chân thành nhất tới Giảng viên hướng dẫn [Tên Giảng viên] đã luôn định hướng khoa học, góp ý chi tiết về mặt kiến trúc hệ thống, chuẩn hóa cơ sở dữ liệu, xây dựng bộ khung giao diện chức năng cũng như phương pháp trình bày báo cáo chuẩn mực để đề tài “Phân tích, thiết kế Hệ thống Quản lý Khách sạn và Homestay LuxStay” được hoàn thiện đúng tiến độ.",
        "Chúng em cũng xin cảm ơn gia đình, bạn bè và các anh/chị đang công tác trong lĩnh vực kinh doanh khách sạn – homestay đã nhiệt tình hỗ trợ thông tin khảo sát nghiệp vụ thực tế, giúp bài báo cáo bám sát yêu cầu vận hành tại Việt Nam.",
        "Dù nhóm đã nỗ lực nghiên cứu và phối hợp thực hiện nghiêm túc, báo cáo khó tránh khỏi những thiếu sót nhất định. Nhóm chúng em rất mong nhận được những ý kiến đóng góp quý báu từ Quý Thầy/Cô để hoàn thiện đề tài tốt hơn nữa.\n\nNhóm chúng em xin chân thành cảm ơn!"
    ]
    for t in thanks:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Cm(1.27)
        p.paragraph_format.line_spacing = 1.4
        p.paragraph_format.space_after = Pt(6)
        add_styled_run(p, t, 13)

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(16)
    add_styled_run(p_sig, "Long An, ngày ..... tháng ..... năm 2026\nNhóm sinh viên thực hiện\n\n[Sinh viên 1]  &  [Sinh viên 2]", 12.2, italic=True, color=DARK_RGB)

    # 2. LỜI CAM ĐOAN, PHÂN CÔNG NHÓM & NHẬN XÉT GVHD
    doc.add_page_break()
    p_h2 = doc.add_paragraph()
    p_h2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h2.paragraph_format.space_after = Pt(10)
    add_styled_run(p_h2, "LỜI CAM ĐOAN", 15, bold=True, color=NAVY_RGB)
    p_cd = doc.add_paragraph()
    p_cd.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cd.paragraph_format.first_line_indent = Cm(1.27)
    p_cd.paragraph_format.line_spacing = 1.38
    p_cd.paragraph_format.space_after = Pt(12)
    add_styled_run(p_cd, (
        "Nhóm chúng em xin cam đoan báo cáo đồ án với đề tài “Phân tích, thiết kế Hệ thống Quản lý Khách sạn "
        "và Homestay LuxStay” là kết quả nghiên cứu, thiết kế và biên soạn chung của hai thành viên dưới sự hướng "
        "dẫn của Giảng viên hướng dẫn. Mọi tài liệu tham khảo và dữ liệu mô phỏng trong báo cáo đều được trích dẫn "
        "đầy đủ, trung thực và rõ ràng."
    ), 13)

    p_pc = doc.add_paragraph()
    p_pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_pc.paragraph_format.space_before = Pt(6)
    p_pc.paragraph_format.space_after = Pt(6)
    add_styled_run(p_pc, "PHÂN CÔNG CÔNG VIỆC NHÓM THỰC HIỆN (2 THÀNH VIÊN)", 13.5, bold=True, color=NAVY_RGB)

    team_rows = [
        ["1", "[Họ tên SV 1]\n(phucnh24th-crypto)", "Khảo sát hiện trạng, Cơ sở lý thuyết, Thiết kế Kiến trúc & CSDL 13 bảng (ERD), Cài đặt đặc tả tầng dữ liệu (Core.Database) & Quản trị kho GitHub.", "50%"],
        ["2", "[Họ tên SV 2]\n([Tài khoản GitHub SV 2])", "Phân tích yêu cầu FR/NFR, Sơ đồ Use Case & đặc tả chi tiết, Sơ đồ động (Activity, Sequence, State), Bộ 6 khung giao diện chức năng (UI Mockups), Kịch bản kiểm thử & Hoàn thiện định dạng Word.", "50%"],
    ]
    add_table_block(doc, "", ["STT", "Thành viên", "Nội dung phụ trách chính", "Đóng góp"], team_rows, font_size=10)

    p_h3 = doc.add_paragraph()
    p_h3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h3.paragraph_format.space_before = Pt(14)
    p_h3.paragraph_format.space_after = Pt(8)
    add_styled_run(p_h3, "NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN", 14, bold=True, color=NAVY_RGB)
    for _ in range(6):
        pl = doc.add_paragraph()
        pl.paragraph_format.space_after = Pt(8)
        add_styled_run(pl, "........................................................................................................................................", 11.5, color=MUTED_RGB)
    p_gv = doc.add_paragraph()
    p_gv.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_gv.paragraph_format.space_before = Pt(8)
    add_styled_run(p_gv, "Long An, ngày ..... tháng ..... năm 2026\nGiảng viên hướng dẫn (Ký và ghi rõ họ tên)", 12, italic=True)

    # 3. MỤC LỤC TỰ ĐỘNG (True Word TOC field)
    doc.add_page_break()
    p_toc = doc.add_paragraph()
    p_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc.paragraph_format.space_after = Pt(10)
    add_styled_run(p_toc, "MỤC LỤC", 16, bold=True, color=NAVY_RGB)

    toc_entries = []
    for b in all_blocks:
        if b["type"] == "chapter":
            t = b["title"]
            toc_entries.append((t, toc_pages.get(t, "1"), 0.0, True, 11.5))
        elif b["type"] == "h2":
            t = b["text"]
            toc_entries.append((t, toc_pages.get(t, "1"), 0.6, False, 11.0))
        elif b["type"] == "h3":
            t = b["text"]
            toc_entries.append((t, toc_pages.get(t, "1"), 1.2, False, 10.5))
    add_toc_field_block(doc, 'TOC \\o "1-3" \\h \\z \\u', toc_entries)

    # 4. DANH MỤC HÌNH ẢNH TỰ ĐỘNG (True Word TOF field for "Hình")
    doc.add_page_break()
    p_lf = doc.add_paragraph()
    p_lf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lf.paragraph_format.space_after = Pt(10)
    add_styled_run(p_lf, "DANH MỤC HÌNH ẢNH VÀ SƠ ĐỒ", 15, bold=True, color=NAVY_RGB)

    fig_entries = []
    f_idx = 0
    for b in all_blocks:
        if b["type"] == "figure":
            f_idx += 1
            lbl = f"Hình {f_idx}: {strip_caption_prefix(b['caption'])}"
            fig_entries.append((lbl, fig_pages.get(f_idx, "1"), 0.0, False, 11.0))
    add_toc_field_block(doc, 'TOC \\h \\z \\c "Hình"', fig_entries)

    # 5. DANH MỤC BẢNG BIỂU TỰ ĐỘNG (True Word TOF field for "Bảng")
    doc.add_page_break()
    p_lt = doc.add_paragraph()
    p_lt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lt.paragraph_format.space_after = Pt(10)
    add_styled_run(p_lt, "DANH MỤC BẢNG BIỂU", 15, bold=True, color=NAVY_RGB)

    tbl_entries = []
    t_idx = 0
    for b in all_blocks:
        if b["type"] == "table" and b.get("caption"):
            t_idx += 1
            lbl = f"Bảng {t_idx}: {strip_caption_prefix(b['caption'])}"
            tbl_entries.append((lbl, tbl_pages.get(t_idx, "1"), 0.0, False, 10.8))
    add_toc_field_block(doc, 'TOC \\h \\z \\c "Bảng"', tbl_entries)

    # 6. DANH MỤC TỪ VIẾT TẮT
    doc.add_page_break()
    p_ab = doc.add_paragraph()
    p_ab.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ab.paragraph_format.space_after = Pt(10)
    add_styled_run(p_ab, "DANH MỤC TỪ VIẾT TẮT VÀ THUẬT NGỮ", 15, bold=True, color=NAVY_RGB)

    abbrs = [
        ["ACID", "Atomicity, Consistency, Isolation, Durability", "4 thuộc tính đảm bảo tính toàn vẹn giao dịch cơ sở dữ liệu"],
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
        ["CCU", "Concurrent Users", "Số lượng người dùng truy cập hệ thống đồng thời"],
        ["CRUD", "Create, Read, Update, Delete", "4 thao tác dữ liệu cơ bản: Thêm, Đọc, Sửa, Xóa"],
        ["CSDL", "Cơ sở dữ liệu", "Tập hợp dữ liệu có cấu trúc lưu trữ trên SQL Server"],
        ["CSRF", "Cross-Site Request Forgery", "Tấn công giả mạo yêu cầu liên trang"],
        ["DI", "Dependency Injection", "Kỹ thuật tiêm phụ thuộc quản lý vòng đời đối tượng trong .NET"],
        ["DLA", "Long An University of Economics & Industry", "Trường Đại học Kinh tế Công nghiệp Long An"],
        ["DTO", "Data Transfer Object", "Đối tượng truyền tải dữ liệu giữa các tầng ứng dụng"],
        ["EF Core", "Entity Framework Core", "Thư viện ánh xạ đối tượng – quan hệ (ORM) của .NET"],
        ["ERD", "Entity-Relationship Diagram", "Sơ đồ thực thể kết hợp mô hình hóa cơ sở dữ liệu"],
        ["FK / PK", "Foreign Key / Primary Key", "Khóa ngoại / Khóa chính trong cơ sở dữ liệu quan hệ"],
        ["MVC", "Model – View – Controller", "Mẫu kiến trúc phân tách mô hình dữ liệu, giao diện và điều khiển"],
        ["ORM", "Object-Relational Mapping", "Kỹ thuật ánh xạ đối tượng lập trình sang bảng cơ sở dữ liệu"],
        ["OTA", "Online Travel Agency", "Đại lý du lịch trực tuyến (Airbnb, Booking.com, Agoda...)"],
        ["PMS", "Property Management System", "Hệ thống phần mềm quản trị vận hành khách sạn / lưu trú"],
        ["RBAC", "Role-Based Access Control", "Kiểm soát truy cập và phân quyền dựa trên vai trò người dùng"],
        ["RevPAR", "Revenue Per Available Room", "Chỉ số doanh thu bình quân trên mỗi phòng sẵn có"],
        ["SLA", "Service Level Agreement", "Cam kết mức độ dịch vụ (hiệu năng, độ sẵn sàng)"],
        ["UI / UX", "User Interface / User Experience", "Giao diện người dùng / Trải nghiệm người dùng"],
        ["UML", "Unified Modeling Language", "Ngôn ngữ mô hình hóa thống nhất dùng thiết kế phần mềm"],
        ["VAT / XSS", "Value Added Tax / Cross-Site Scripting", "Thuế giá trị gia tăng / Tấn công chèn mã kịch bản Web"],
    ]
    add_table_block(doc, "", ["Từ viết tắt", "Tên đầy đủ (Tiếng Anh / Việt)", "Giải thích ý nghĩa"], abbrs, font_size=10.5)


def render_blocks_to_docx(doc, blocks):
    # Section 3: Main body starting at Arabic page 1
    sec = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    configure_section_a4(sec)
    remove_page_border(sec)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False
    set_page_number_format(sec, fmt="decimal", start=1)

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_styled_run(hp, "Hệ thống Quản lý Khách sạn & Homestay LuxStay — Khoa CNTT (DLA)", 9.5, italic=True, color=MUTED_RGB)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_styled_run(fp, "Trang ", 10.5, color=MUTED_RGB)
    add_simple_field(fp, "PAGE", "", size=10.5, bold=True, italic=False, color=NAVY_RGB)

    first_chapter = True
    fig_counter = 0
    tbl_counter = 0

    for b in blocks:
        btype = b["type"]
        if btype == "chapter":
            if not first_chapter:
                doc.add_page_break()
            first_chapter = False
            p = doc.add_paragraph(style="Heading 1")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(8)
            p.paragraph_format.keep_with_next = True
            add_styled_run(p, b["title"], 15.5, bold=True, color=NAVY_RGB)
            pd = doc.add_paragraph()
            pd.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pd.paragraph_format.space_after = Pt(8)
            pd.paragraph_format.keep_with_next = True
            add_styled_run(pd, "━━━━━━━━━━━━━━━", 10.5, color=GOLD_RGB)

        elif btype == "h2":
            p = doc.add_paragraph(style="Heading 2")
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.keep_with_next = True
            add_styled_run(p, b["text"], 13.5, bold=True, color=NAVY_RGB)

        elif btype == "h3":
            p = doc.add_paragraph(style="Heading 3")
            p.paragraph_format.space_before = Pt(8)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            add_styled_run(p, b["text"], 13, bold=True, italic=True, color=DARK_RGB)

        elif btype == "p":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Cm(1.27)
            p.paragraph_format.line_spacing = 1.32
            p.paragraph_format.space_after = Pt(4)
            add_styled_run(p, b["text"], 13, color=DARK_RGB)

        elif btype == "bullets":
            for item in b["items"]:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Cm(1.1)
                p.paragraph_format.first_line_indent = Cm(-0.42)
                p.paragraph_format.line_spacing = 1.3
                p.paragraph_format.space_after = Pt(2.5)
                if ":" in item and item.index(":") < 75:
                    prefix, rest = item.split(":", 1)
                    add_styled_run(p, "•  ", 13, bold=True, color=GOLD_RGB)
                    add_styled_run(p, prefix + ":", 13, bold=True, color=DARK_RGB)
                    add_styled_run(p, rest, 13, color=DARK_RGB)
                else:
                    add_styled_run(p, "•  ", 13, bold=True, color=GOLD_RGB)
                    add_styled_run(p, item, 13, color=DARK_RGB)

        elif btype == "table":
            if b.get("caption"):
                tbl_counter += 1
            add_table_block(doc, b.get("caption", ""), b["headers"], b["rows"], table_num=tbl_counter)

        elif btype == "figure":
            fig_counter += 1
            add_figure_block(doc, b["path"], b["caption"], fig_counter)

        elif btype == "code":
            add_code_block(doc, b["code"], b.get("caption", ""), b.get("lang", ""))


def build_docx(all_blocks, toc_pages, fig_pages, tbl_pages):
    doc = Document()
    configure_word_styles(doc)
    enable_update_fields_on_open(doc)

    # Section 0: Main cover (DLA standard with double border, no page number)
    sec0 = doc.sections[0]
    configure_section_a4(sec0, top=2.2, bottom=2.2, left=3.0, right=2.5)
    set_page_border(sec0)
    add_dla_cover_page(doc, is_subcover=False)

    # Section 1: Subcover (with double border, no page number)
    sec1 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    configure_section_a4(sec1, top=2.2, bottom=2.2, left=3.0, right=2.5)
    set_page_border(sec1)
    add_dla_cover_page(doc, is_subcover=True)

    # Section 2: Front matter (Roman numerals i, ii, ...)
    add_front_matter(doc, all_blocks, toc_pages, fig_pages, tbl_pages)

    # Section 3: Main body (Arabic 1, 2, ...)
    render_blocks_to_docx(doc, all_blocks)

    doc.save(DOCX_PATH)


def convert_to_pdf():
    res = subprocess.run(
        ["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", REPORT_DIR, DOCX_PATH],
        capture_output=True, text=True
    )
    if res.returncode != 0:
        raise RuntimeError(f"LibreOffice conversion failed: {res.stderr}")


def extract_exact_page_numbers(all_blocks):
    """Parse the Pass-1 PDF via pdftotext to map every Heading, Figure, and Table to its exact body Arabic page."""
    txt = subprocess.run(["pdftotext", PDF_PATH, "-"], capture_output=True, text=True).stdout
    raw_pages = txt.split("\x0c")
    # Identify where body starts ("Trang 1" footer)
    body_start_idx = 0
    for idx, content in enumerate(raw_pages):
        if re.search(r"Trang\s+1\b", content) and "MỞ ĐẦU" in content:
            body_start_idx = idx
            break

    body_pages = raw_pages[body_start_idx:]

    def find_page_for_text(needle, min_pg=1):
        norm_needle = re.sub(r"\s+", " ", needle).strip()
        short_needle = norm_needle[:45]
        for offset, ptxt in enumerate(body_pages):
            pg_num = offset + 1
            if pg_num < min_pg:
                continue
            norm_page = re.sub(r"\s+", " ", ptxt)
            if norm_needle in norm_page or short_needle in norm_page:
                return str(pg_num)
        return str(min_pg)

    toc_pages = {}
    last_pg = 1
    for b in all_blocks:
        if b["type"] in ("chapter", "h2", "h3"):
            title = b["title"] if b["type"] == "chapter" else b["text"]
            pg = find_page_for_text(title, min_pg=last_pg)
            toc_pages[title] = pg
            last_pg = int(pg)

    fig_pages = {}
    f_idx = 0
    last_fpg = 1
    for b in all_blocks:
        if b["type"] == "figure":
            f_idx += 1
            needle = f"Hình {f_idx}: {strip_caption_prefix(b['caption'])[:32]}"
            pg = find_page_for_text(needle, min_pg=last_fpg)
            fig_pages[f_idx] = pg
            last_fpg = int(pg)

    tbl_pages = {}
    t_idx = 0
    last_tpg = 1
    for b in all_blocks:
        if b["type"] == "table" and b.get("caption"):
            t_idx += 1
            needle = f"Bảng {t_idx}: {strip_caption_prefix(b['caption'])[:32]}"
            pg = find_page_for_text(needle, min_pg=last_tpg)
            tbl_pages[t_idx] = pg
            last_tpg = int(pg)

    return toc_pages, fig_pages, tbl_pages


def render_blocks_to_markdown(blocks):
    lines = [
        "# BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH: HỆ THỐNG QUẢN LÝ KHÁCH SẠN & HOMESTAY LUXSTAY",
        "",
        "> **Trường:** Trường Đại học Kinh tế Công nghiệp Long An (DLA) — Khoa Công nghệ Thông tin  ",
        "> **Đề tài:** Phân tích, thiết kế Hệ thống Quản lý Khách sạn & Homestay LuxStay  ",
        "> **Nhóm thực hiện:** 2 thành viên (đồng tác giả)  ",
        "> **Tài liệu đính kèm:** [Bản Word chuẩn DLA (.docx)](BaoCao_QuanLy_KhachSan_Homestay.docx) | [Bản PDF (.pdf)](BaoCao_QuanLy_KhachSan_Homestay.pdf)",
        "",
        "---",
        "",
        "## MỤC LỤC",
        "",
    ]
    for b in blocks:
        if b["type"] == "chapter":
            lines.append(f"- **{b['title']}**")
        elif b["type"] == "h2":
            lines.append(f"  - {b['text']}")
    lines.append("")
    lines.append("---")
    lines.append("")

    fig_i = 0
    tbl_i = 0
    for b in blocks:
        btype = b["type"]
        if btype == "chapter":
            lines.append(f"\n# {b['title']}\n")
        elif btype == "h2":
            lines.append(f"\n## {b['text']}\n")
        elif btype == "h3":
            lines.append(f"\n### {b['text']}\n")
        elif btype == "p":
            lines.append(b["text"] + "\n")
        elif btype == "bullets":
            for it in b["items"]:
                lines.append(f"- {it}")
            lines.append("")
        elif btype == "figure":
            fig_i += 1
            cap = f"Hình {fig_i}: {strip_caption_prefix(b['caption'])}"
            lines.append(f"\n![{cap}](diagrams/{b['path']})\n")
            lines.append(f"*{cap}*\n")
        elif btype == "table":
            if b.get("caption"):
                tbl_i += 1
                cap = f"Bảng {tbl_i}: {strip_caption_prefix(b['caption'])}"
                lines.append(f"\n**{cap}**\n")
            hdrs = b["headers"]
            lines.append("| " + " | ".join(hdrs) + " |")
            lines.append("| " + " | ".join(["---"] * len(hdrs)) + " |")
            for row in b["rows"]:
                cleaned = [str(c).replace("\n", "<br>").replace("|", "\\|") for c in row]
                lines.append("| " + " | ".join(cleaned) + " |")
            lines.append("")
        elif btype == "code":
            if b.get("caption"):
                lines.append(f"\n**{b['caption']}**\n")
            lang = b.get("lang", "")
            lines.append(f"```{lang}\n{b['code'].strip()}\n```\n")

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"Markdown written: {MD_PATH}")


def main():
    os.makedirs(REPORT_DIR, exist_ok=True)
    all_blocks = get_front_and_ch1_ch2() + get_chapter_3() + get_ch4_ch5_ch6_appendix()

    print("=== PASS 1: Generating DOCX & PDF to compute exact page numbers ===")
    build_docx(all_blocks, {}, {}, {})
    convert_to_pdf()
    toc_pages, fig_pages, tbl_pages = extract_exact_page_numbers(all_blocks)
    print(f"Extracted exact page numbers: {len(toc_pages)} headings, {len(fig_pages)} figures, {len(tbl_pages)} tables")

    print("=== PASS 2: Rebuilding DOCX with exact TOC/TOF/LOT page numbers & final PDF ===")
    build_docx(all_blocks, toc_pages, fig_pages, tbl_pages)
    convert_to_pdf()
    render_blocks_to_markdown(all_blocks)

    info = subprocess.run(["pdfinfo", PDF_PATH], capture_output=True, text=True)
    print("=== FINAL PDF INFO ===")
    print(info.stdout)


if __name__ == "__main__":
    main()
