#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build the complete ~70-page Vietnamese academic report for LuxStay
in DOCX, PDF (via LibreOffice), and Markdown formats simultaneously.
"""

import os
import subprocess
import docx
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

from report_chapters_1_2 import get_front_and_ch1_ch2
from report_chapter_3 import get_chapter_3
from report_chapters_4_5_6 import get_ch4_ch5_ch6_appendix

REPO_DIR = "/home/antigravity/QUANLYY/b-i-b-o-c-o"
REPORT_DIR = os.path.join(REPO_DIR, "report")
DIAGRAM_DIR = os.path.join(REPORT_DIR, "diagrams")
DOCX_PATH = os.path.join(REPORT_DIR, "BaoCao_QuanLy_KhachSan_Homestay.docx")
MD_PATH = os.path.join(REPORT_DIR, "BaoCao_QuanLy_KhachSan_Homestay.md")
PDF_PATH = os.path.join(REPORT_DIR, "BaoCao_QuanLy_KhachSan_Homestay.pdf")

FONT_SERIF = "Liberation Serif"   # Metric-compatible with Times New Roman, full Vietnamese support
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


def set_cell_shading(cell, fill_hex):
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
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


def add_page_number_field(run):
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def set_page_number_format(section, fmt="decimal", start=1):
    sectPr = section._sectPr
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), fmt)
    pgNumType.set(qn("w:start"), str(start))
    sectPr.append(pgNumType)


def configure_section_a4(section, top=2.2, bottom=2.2, left=3.5, right=2.0):
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bottom)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)


def add_styled_run(p, text, size=13, bold=False, italic=False, color=DARK_RGB, font_name=FONT_SERIF):
    r = p.add_run(text)
    r.font.name = font_name
    r._element.rPr.rFonts.set(qn("w:eastAsia"), font_name)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.color.rgb = color
    return r


def add_cover_page(doc, is_subcover=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    add_styled_run(p, "BỘ GIÁO DỤC VÀ ĐÀO TẠO\n", 13, bold=True, color=NAVY_RGB)
    add_styled_run(p, "TRƯỜNG ĐẠI HỌC [TÊN TRƯỜNG ĐẠI HỌC CỦA BẠN]\n", 14, bold=True, color=NAVY_RGB)
    add_styled_run(p, "KHOA CÔNG NGHỆ THÔNG TIN", 13, bold=True, color=DARK_RGB)

    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_line.paragraph_format.space_after = Pt(28)
    add_styled_run(p_line, "━━━━━━━━━━━━━━━━━━━━", 12, color=GOLD_RGB)

    p_type = doc.add_paragraph()
    p_type.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_type.paragraph_format.space_before = Pt(18)
    p_type.paragraph_format.space_after = Pt(14)
    add_styled_run(p_type, "BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH" if not is_subcover else "BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH\n(TRANG BÌA PHỤ)",
                   16, bold=True, color=NAVY_RGB)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(8)
    add_styled_run(p_sub, "ĐỀ TÀI:", 13, bold=True, color=MUTED_RGB)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.line_spacing = 1.35
    p_title.paragraph_format.space_after = Pt(10)
    add_styled_run(
        p_title,
        "PHÂN TÍCH, THIẾT KẾ VÀ XÂY DỰNG HỆ THỐNG\nQUẢN LÝ KHÁCH SẠN & HOMESTAY LUXSTAY\nTRÊN NỀN TẢNG ASP.NET CORE MVC VÀ SQL SERVER",
        17.5, bold=True, color=NAVY_RGB
    )

    p_en = doc.add_paragraph()
    p_en.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_en.paragraph_format.space_after = Pt(36)
    add_styled_run(
        p_en,
        "(Analysis, Design, and Implementation of LuxStay Hotel & Homestay Management System\nUsing ASP.NET Core MVC 8.0, Entity Framework Core, and SQL Server)",
        11.5, italic=True, color=MUTED_RGB
    )

    # Info table
    tbl = doc.add_table(rows=6, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_rows = [
        ("Ngành đào tạo:", "Công nghệ thông tin / Kỹ thuật phần mềm"),
        ("Môn học / Học phần:", "[Điền tên học phần — VD: Đồ án Chuyên ngành / Công nghệ Web]"),
        ("Giảng viên hướng dẫn:", "[Học vị. Họ và tên Giảng viên hướng dẫn]"),
        ("Sinh viên thực hiện:", "[Họ và tên sinh viên — VD: Nguyễn Hoàng Phúc]"),
        ("Mã số sinh viên / Lớp:", "[MSSV]  —  Lớp: [Tên lớp]"),
        ("Kho mã nguồn tham chiếu:", "LuxStay (HOMETSAY-LUXURY) — ASP.NET Core 8.0 MVC"),
    ]
    for idx, (k, v) in enumerate(info_rows):
        c0, c1 = tbl.rows[idx].cells
        c0.width = Cm(5.5)
        c1.width = Cm(9.5)
        set_cell_margins(c0, 60, 60, 80, 80)
        set_cell_margins(c1, 60, 60, 80, 80)
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        add_styled_run(p0, k, 12.5, bold=True, color=NAVY_RGB)
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        add_styled_run(p1, v, 12.5, bold=(idx == 3), color=DARK_RGB)

    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(72)
    add_styled_run(p_foot, "Việt Nam — Năm 2026", 13, bold=True, color=NAVY_RGB)


def add_front_matter(doc, all_blocks):
    # Section 2: Front matter with Roman numerals (i, ii, iii...)
    sec = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    configure_section_a4(sec)
    remove_page_border(sec)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False
    set_page_number_format(sec, fmt="lowerRoman", start=1)

    # Header & Footer
    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_styled_run(hp, "Báo cáo Đồ án: Hệ thống Quản lý Khách sạn & Homestay LuxStay", 9.5, italic=True, color=MUTED_RGB)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_pg = add_styled_run(fp, "", 10.5, color=MUTED_RGB)
    add_page_number_field(r_pg)

    # 1. Lời cảm ơn
    p_h = doc.add_paragraph()
    p_h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h.paragraph_format.space_before = Pt(6)
    p_h.paragraph_format.space_after = Pt(16)
    add_styled_run(p_h, "LỜI CẢM ƠN", 16, bold=True, color=NAVY_RGB)

    thanks = [
        "Lời đầu tiên, em xin bày tỏ lòng biết ơn sâu sắc tới Quý Thầy/Cô Khoa Công nghệ Thông tin, Trường Đại học [Tên Trường] đã tận tình giảng dạy, truyền đạt những kiến thức nền tảng vững chắc về phân tích thiết kế hệ thống, cơ sở dữ liệu quan hệ, công nghệ phần mềm và lập trình ứng dụng Web trong suốt quá trình học tập tại trường.",
        "Em xin gửi lời cảm ơn chân thành nhất tới Giảng viên hướng dẫn [Tên Giảng viên] đã luôn định hướng khoa học, góp ý chi tiết về mặt kiến trúc hệ thống, chuẩn hóa cơ sở dữ liệu cũng như phương pháp trình bày báo cáo để đề tài “Phân tích, thiết kế và xây dựng Hệ thống Quản lý Khách sạn và Homestay LuxStay trên nền tảng ASP.NET Core MVC và SQL Server” được hoàn thiện đúng tiến độ.",
        "Em cũng xin chân thành cảm ơn gia đình, bạn bè và các anh/chị đang làm việc trong lĩnh vực vận hành lưu trú – khách sạn đã nhiệt tình chia sẻ thông tin khảo sát nghiệp vụ thực tế, giúp hệ thống bám sát bài toán thực tiễn của thị trường khách sạn và homestay tại Việt Nam.",
        "Mặc dù đã nỗ lực nghiên cứu và thực hiện nghiêm túc, báo cáo khó tránh khỏi những thiếu sót nhất định. Em rất mong nhận được những ý kiến đóng góp quý báu từ Quý Thầy/Cô Hội đồng để tiếp tục hoàn thiện đề tài tốt hơn nữa.\n\nEm xin trân trọng cảm ơn!"
    ]
    for t in thanks:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.first_line_indent = Cm(1.0)
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(8)
        add_styled_run(p, t, 13)

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(24)
    add_styled_run(p_sig, "Sinh viên thực hiện\n\n\n[Họ và tên sinh viên]", 12.5, italic=True, color=DARK_RGB)

    # 2. Lời cam đoan & Nhận xét GVHD
    doc.add_page_break()
    p_h2 = doc.add_paragraph()
    p_h2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h2.paragraph_format.space_after = Pt(14)
    add_styled_run(p_h2, "LỜI CAM ĐOAN", 16, bold=True, color=NAVY_RGB)
    p_cd = doc.add_paragraph()
    p_cd.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_cd.paragraph_format.first_line_indent = Cm(1.0)
    p_cd.paragraph_format.line_spacing = 1.5
    p_cd.paragraph_format.space_after = Pt(16)
    add_styled_run(p_cd, (
        "Em xin cam đoan rằng báo cáo đồ án với đề tài “Phân tích, thiết kế và xây dựng Hệ thống Quản lý "
        "Khách sạn và Homestay LuxStay trên nền tảng ASP.NET Core MVC và SQL Server” là kết quả nghiên cứu "
        "và xây dựng của cá nhân em dưới sự hướng dẫn của Giảng viên hướng dẫn. Mọi tài liệu tham khảo, thư viện "
        "mã nguồn mở và dữ liệu mẫu sử dụng trong đề tài đều được trích dẫn rõ ràng, minh bạch. Em xin hoàn toàn "
        "chịu trách nhiệm về tính trung thực của nội dung báo cáo này."
    ), 13)

    p_h3 = doc.add_paragraph()
    p_h3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_h3.paragraph_format.space_before = Pt(28)
    p_h3.paragraph_format.space_after = Pt(14)
    add_styled_run(p_h3, "NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN", 15, bold=True, color=NAVY_RGB)
    for _ in range(9):
        pl = doc.add_paragraph()
        pl.paragraph_format.space_after = Pt(10)
        add_styled_run(pl, "........................................................................................................................................", 12, color=MUTED_RGB)
    p_gv = doc.add_paragraph()
    p_gv.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_gv.paragraph_format.space_before = Pt(14)
    add_styled_run(p_gv, "Ngày ..... tháng ..... năm 2026\nGiảng viên hướng dẫn\n(Ký và ghi rõ họ tên)", 12.5, italic=True)

    # 3. MỤC LỤC (Structured TOC outline + dynamic Word TOC field)
    doc.add_page_break()
    p_toc = doc.add_paragraph()
    p_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc.paragraph_format.space_after = Pt(12)
    add_styled_run(p_toc, "MỤC LỤC", 16, bold=True, color=NAVY_RGB)

    p_note = doc.add_paragraph()
    p_note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_note.paragraph_format.space_after = Pt(10)
    add_styled_run(p_note, "(Trong Microsoft Word: nhấn chuột phải vào mục lục hoặc Ctrl+A → F9 để tự động cập nhật số trang)", 10, italic=True, color=MUTED_RGB)

    for b in all_blocks:
        if b["type"] == "chapter":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.2
            add_styled_run(p, b["title"], 12, bold=True, color=NAVY_RGB)
        elif b["type"] == "h2":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.7)
            p.paragraph_format.space_after = Pt(1.5)
            p.paragraph_format.line_spacing = 1.15
            add_styled_run(p, b["text"], 11.5, color=DARK_RGB)
        elif b["type"] == "h3":
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(1.4)
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.12
            add_styled_run(p, b["text"], 10.8, italic=True, color=MUTED_RGB)

    # 4. DANH MỤC HÌNH VẼ VÀ BẢNG BIỂU
    doc.add_page_break()
    p_lf = doc.add_paragraph()
    p_lf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lf.paragraph_format.space_after = Pt(10)
    add_styled_run(p_lf, "DANH MỤC HÌNH VẼ VÀ SƠ ĐỒ", 15, bold=True, color=NAVY_RGB)
    for b in all_blocks:
        if b["type"] == "figure":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.line_spacing = 1.25
            add_styled_run(p, "•  " + b["caption"], 11.5, color=DARK_RGB)

    p_lt = doc.add_paragraph()
    p_lt.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lt.paragraph_format.space_before = Pt(18)
    p_lt.paragraph_format.space_after = Pt(10)
    add_styled_run(p_lt, "DANH MỤC BẢNG BIỂU", 15, bold=True, color=NAVY_RGB)
    for b in all_blocks:
        if b["type"] == "table":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(2.5)
            p.paragraph_format.line_spacing = 1.2
            add_styled_run(p, "•  " + b["caption"], 11.2, color=DARK_RGB)

    # 5. DANH MỤC TỪ VIẾT TẮT
    doc.add_page_break()
    p_ab = doc.add_paragraph()
    p_ab.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ab.paragraph_format.space_after = Pt(12)
    add_styled_run(p_ab, "DANH MỤC TỪ VIẾT TẮT VÀ THUẬT NGỮ", 15, bold=True, color=NAVY_RGB)

    abbrs = [
        ["ACID", "Atomicity, Consistency, Isolation, Durability", "4 thuộc tính đảm bảo tính toàn vẹn giao dịch cơ sở dữ liệu"],
        ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
        ["CCU", "Concurrent Users", "Số lượng người dùng truy cập hệ thống đồng thời"],
        ["CRUD", "Create, Read, Update, Delete", "4 thao tác dữ liệu cơ bản: Thêm, Đọc, Sửa, Xóa"],
        ["CSDL", "Cơ sở dữ liệu", "Tập hợp dữ liệu có cấu trúc lưu trữ trên SQL Server"],
        ["CSRF", "Cross-Site Request Forgery", "Tấn công giả mạo yêu cầu liên trang"],
        ["DI", "Dependency Injection", "Kỹ thuật tiêm phụ thuộc quản lý vòng đời đối tượng trong .NET"],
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
        ["VAT", "Value Added Tax", "Thuế giá trị gia tăng"],
        ["XSS", "Cross-Site Scripting", "Lỗ hổng chèn mã kịch bản độc hại vào trang Web"],
    ]
    add_table_block(doc, "", ["Từ viết tắt", "Tên đầy đủ (Tiếng Anh / Việt)", "Giải thích ý nghĩa"], abbrs, font_size=11)


def compute_col_widths_cm(headers, rows, total_cm=15.5):
    ncols = len(headers)
    if ncols == 2:
        # 2-column specification tables (Attribute -> Detailed Description)
        return [3.6, total_cm - 3.6]
    scores = []
    for c in range(ncols):
        lengths = [len(str(headers[c]))]
        for r in rows:
            txt = str(r[c]) if c < len(r) else ""
            # Cap single cell influence so one huge cell doesn't crush other columns
            lengths.append(min(len(txt), 140))
        avg_len = sum(lengths) / len(lengths)
        max_len = max(lengths)
        score = max(4.0, 0.65 * avg_len + 0.35 * max_len)
        scores.append(score)
    total_s = sum(scores)
    widths = [total_cm * (s / total_s) for s in scores]
    # Enforce minimum readable width per column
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


def add_table_block(doc, caption, headers, rows, font_size=10.0):
    if caption:
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_before = Pt(8)
        pc.paragraph_format.space_after = Pt(3)
        pc.paragraph_format.keep_with_next = True
        add_styled_run(pc, caption, 11.2, bold=True, italic=True, color=NAVY_RGB)

    col_widths = compute_col_widths_cm(headers, rows, total_cm=15.5)

    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tblPr = tbl._tbl.tblPr
    tblPr.append(parse_xml(f'<w:tblLayout {nsdecls("w")} w:type="fixed"/>'))
    tblPr.append(parse_xml(f'<w:tblW {nsdecls("w")} w:w="{int(round(15.5 * 567))}" w:type="dxa"/>'))
    set_table_borders(tbl)

    # Set tblGrid columns explicitly for LibreOffice & Word
    tblGrid = tbl._tbl.tblGrid
    if tblGrid is not None:
        for child in list(tblGrid):
            tblGrid.remove(child)
        for w_cm in col_widths:
            gc = OxmlElement("w:gridCol")
            gc.set(qn("w:w"), str(int(round(w_cm * 567))))
            tblGrid.append(gc)

    # Header row (repeating on page break)
    hdr_row = tbl.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))
    trPr.append(OxmlElement("w:cantSplit"))

    for c_idx, h_text in enumerate(headers):
        cell = hdr_row.cells[c_idx]
        set_cell_width_dxa(cell, col_widths[c_idx])
        set_cell_shading(cell, NAVY_HEX)
        set_cell_margins(cell, 55, 55, 80, 80)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.12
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
            set_cell_margins(cell, 45, 45, 80, 80)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            is_bold = (c_idx == 0 and len(str(val)) <= 24)
            add_styled_run(p, str(val), font_size, bold=is_bold, color=DARK_RGB)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(3)


def add_code_block(doc, code, caption="", lang=""):
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.space_before = Pt(8)
        pc.paragraph_format.space_after = Pt(3)
        pc.paragraph_format.keep_with_next = True
        add_styled_run(pc, caption, 11, bold=True, italic=True, color=NAVY_RGB)

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, color="94A3B8", sz="6")
    cell = tbl.rows[0].cells[0]
    cell.width = Cm(15.5)
    set_cell_shading(cell, CODE_BG_HEX)
    set_cell_margins(cell, 100, 100, 140, 140)

    lines = code.strip("\n").split("\n")
    for idx, line in enumerate(lines):
        p = cell.paragraphs[0] if idx == 0 else cell.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.12
        add_styled_run(p, line if line else " ", size=8.6, color=DARK_RGB, font_name=FONT_MONO)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_figure_block(doc, img_filename, caption):
    img_path = os.path.join(DIAGRAM_DIR, img_filename)
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(10)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.paragraph_format.keep_with_next = True
    run = p_img.add_run()
    run.add_picture(img_path, width=Cm(15.2))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(10)
    add_styled_run(p_cap, caption, 11.5, bold=True, italic=True, color=NAVY_RGB)


def render_blocks_to_docx(doc, blocks):
    # New section for main body starting at Arabic page 1
    sec = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    configure_section_a4(sec)
    remove_page_border(sec)
    sec.header.is_linked_to_previous = False
    sec.footer.is_linked_to_previous = False
    set_page_number_format(sec, fmt="decimal", start=1)

    hp = sec.header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_styled_run(hp, "Hệ thống Quản lý Khách sạn & Homestay LuxStay (ASP.NET Core MVC & SQL Server)", 9.5, italic=True, color=MUTED_RGB)
    fp = sec.footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    add_styled_run(fp, "Trang ", 10.5, color=MUTED_RGB)
    r_pg = add_styled_run(fp, "", 10.5, bold=True, color=NAVY_RGB)
    add_page_number_field(r_pg)

    first_chapter = True
    for b in blocks:
        btype = b["type"]
        if btype == "chapter":
            if not first_chapter:
                doc.add_page_break()
            first_chapter = False
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(12)
            p.paragraph_format.keep_with_next = True
            add_styled_run(p, b["title"], 16, bold=True, color=NAVY_RGB)
            # Subtle gold divider
            pd = doc.add_paragraph()
            pd.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pd.paragraph_format.space_after = Pt(10)
            pd.paragraph_format.keep_with_next = True
            add_styled_run(pd, "━━━━━━━━━━━━━━━", 11, color=GOLD_RGB)

        elif btype == "h2":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.keep_with_next = True
            add_styled_run(p, b["text"], 14, bold=True, color=NAVY_RGB)

        elif btype == "h3":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(9)
            p.paragraph_format.space_after = Pt(3)
            p.paragraph_format.keep_with_next = True
            add_styled_run(p, b["text"], 13, bold=True, italic=True, color=DARK_RGB)

        elif btype == "p":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.first_line_indent = Cm(1.0)
            p.paragraph_format.line_spacing = 1.4
            p.paragraph_format.space_after = Pt(5)
            add_styled_run(p, b["text"], 13, color=DARK_RGB)

        elif btype == "bullets":
            for item in b["items"]:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Cm(1.1)
                p.paragraph_format.first_line_indent = Cm(-0.42)
                p.paragraph_format.line_spacing = 1.38
                p.paragraph_format.space_after = Pt(3)
                # Bold prefix before colon if short
                if ":" in item and item.index(":") < 75:
                    prefix, rest = item.split(":", 1)
                    add_styled_run(p, "•  ", 13, bold=True, color=GOLD_RGB)
                    add_styled_run(p, prefix + ":", 13, bold=True, color=DARK_RGB)
                    add_styled_run(p, rest, 13, color=DARK_RGB)
                else:
                    add_styled_run(p, "•  ", 13, bold=True, color=GOLD_RGB)
                    add_styled_run(p, item, 13, color=DARK_RGB)

        elif btype == "table":
            add_table_block(doc, b["caption"], b["headers"], b["rows"])

        elif btype == "figure":
            add_figure_block(doc, b["path"], b["caption"])

        elif btype == "code":
            add_code_block(doc, b["code"], b.get("caption", ""), b.get("lang", ""))


def render_blocks_to_markdown(blocks):
    lines = [
        "# BÁO CÁO ĐỒ ÁN: HỆ THỐNG QUẢN LÝ KHÁCH SẠN & HOMESTAY LUXSTAY",
        "",
        "> **Đề tài:** Phân tích, thiết kế và xây dựng Hệ thống Quản lý Khách sạn & Homestay LuxStay trên nền tảng ASP.NET Core MVC 8.0 và Microsoft SQL Server  ",
        "> **Cơ sở mã nguồn tham chiếu:** `phucnh24th-crypto/HOMETSAY-LUXURY` (`homestayweb.sln`, `Core.Database`, `homestayweb`)  ",
        "> **Tài liệu đính kèm:** [Bản Word (.docx)](BaoCao_QuanLy_KhachSan_Homestay.docx) | [Bản PDF (.pdf)](BaoCao_QuanLy_KhachSan_Homestay.pdf)",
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
            lines.append(f"\n![{b['caption']}](diagrams/{b['path']})\n")
            lines.append(f"*{b['caption']}*\n")
        elif btype == "table":
            if b.get("caption"):
                lines.append(f"\n**{b['caption']}**\n")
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

    doc = Document()
    # Set Normal style defaults
    normal = doc.styles["Normal"]
    normal.font.name = FONT_SERIF
    normal.font.size = Pt(13)

    # Section 0: Main cover (with border)
    sec0 = doc.sections[0]
    configure_section_a4(sec0, top=2.5, bottom=2.5, left=3.0, right=2.5)
    set_page_border(sec0)
    add_cover_page(doc, is_subcover=False)

    # Section 1: Subcover (with border)
    sec1 = doc.add_section(docx.enum.section.WD_SECTION.NEW_PAGE)
    configure_section_a4(sec1, top=2.5, bottom=2.5, left=3.0, right=2.5)
    set_page_border(sec1)
    add_cover_page(doc, is_subcover=True)

    # Section 2: Front matter
    add_front_matter(doc, all_blocks)

    # Section 3: Main body
    render_blocks_to_docx(doc, all_blocks)

    doc.save(DOCX_PATH)
    print(f"DOCX written: {DOCX_PATH}")

    # Markdown output
    render_blocks_to_markdown(all_blocks)

    # Convert DOCX -> PDF via LibreOffice
    print("Converting DOCX to PDF via LibreOffice...")
    res = subprocess.run(
        ["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", REPORT_DIR, DOCX_PATH],
        capture_output=True, text=True
    )
    print(res.stdout, res.stderr)
    if res.returncode != 0:
        raise RuntimeError(f"LibreOffice conversion failed: {res.stderr}")

    # Check page count via pdfinfo
    info = subprocess.run(["pdfinfo", PDF_PATH], capture_output=True, text=True)
    print("=== PDF INFO ===")
    print(info.stdout)


if __name__ == "__main__":
    main()
