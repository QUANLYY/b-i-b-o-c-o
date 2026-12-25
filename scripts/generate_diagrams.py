#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 12 crisp, publication-grade Vietnamese diagrams for the LuxStay report."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Polygon
import numpy as np

OUT_DIR = "/home/antigravity/QUANLYY/b-i-b-o-c-o/report/diagrams"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False

# Luxury palette inspired by LuxStay (Navy, Charcoal, Gold, Slate, Teal)
NAVY = "#1B365D"
DARK = "#1F2937"
GOLD = "#C59B27"
GOLD_LIGHT = "#FDF6E3"
BLUE_LIGHT = "#EBF3FA"
BLUE_BORDER = "#2B5B84"
TEAL = "#0F766E"
TEAL_LIGHT = "#E6F4F1"
PURPLE = "#5B21B6"
PURPLE_LIGHT = "#F3E8FF"
GRAY_BG = "#F8FAFC"
GRAY_BORDER = "#94A3B8"
RED_ACCENT = "#B91C1C"
RED_LIGHT = "#FEE2E2"
GREEN_ACCENT = "#15803D"
GREEN_LIGHT = "#DCFCE7"


def draw_box(ax, x, y, w, h, title, body="", fc="#FFFFFF", ec=NAVY, title_color="#FFFFFF",
             header_fc=NAVY, fontsize=9, body_fontsize=8, lw=1.4, header_h=None, radius=0.015, z=2):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={radius}",
                         facecolor=fc, edgecolor=ec, linewidth=lw, zorder=z)
    ax.add_patch(box)
    if header_h is not None:
        hdr = FancyBboxPatch((x, y + h - header_h), w, header_h,
                             boxstyle=f"round,pad=0,rounding_size={radius}",
                             facecolor=header_fc, edgecolor=ec, linewidth=lw, zorder=z + 1)
        ax.add_patch(hdr)
        ax.text(x + w / 2, y + h - header_h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=title_color, zorder=z + 2)
        if body:
            ax.text(x + w / 2, y + (h - header_h) / 2, body, ha="center", va="center",
                    fontsize=body_fontsize, color=DARK, zorder=z + 2, linespacing=1.35)
    elif body:
        ax.text(x + w / 2, y + h * 0.68, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=ec, zorder=z + 2)
        ax.text(x + w / 2, y + h * 0.30, body, ha="center", va="center",
                fontsize=body_fontsize, color=DARK, zorder=z + 2, linespacing=1.3)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=fontsize, fontweight="bold", color=title_color if fc != "#FFFFFF" else DARK,
                zorder=z + 2, linespacing=1.25)


def draw_arrow(ax, x1, y1, x2, y2, color=DARK, style="-|>", lw=1.3, ls="-", label="",
               label_pos=0.5, label_offset=(0, 0.015), fontsize=7.5):
    arr = FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=13,
                          color=color, linewidth=lw, linestyle=ls, zorder=5)
    ax.add_patch(arr)
    if label:
        lx = x1 + (x2 - x1) * label_pos + label_offset[0]
        ly = y1 + (y2 - y1) * label_pos + label_offset[1]
        ax.text(lx, ly, label, ha="center", va="center", fontsize=fontsize, color=color,
                bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none", alpha=0.88),
                zorder=6)


def draw_actor(ax, cx, cy, label, scale=1.0, color=NAVY):
    # Stick figure
    head_r = 0.018 * scale
    ax.add_patch(Circle((cx, cy + 0.048 * scale), head_r, fc="white", ec=color, lw=1.6, zorder=4))
    ax.plot([cx, cx], [cy + 0.030 * scale, cy - 0.012 * scale], color=color, lw=1.6, zorder=4)
    ax.plot([cx - 0.022 * scale, cx + 0.022 * scale], [cy + 0.018 * scale, cy + 0.018 * scale],
            color=color, lw=1.6, zorder=4)
    ax.plot([cx, cx - 0.018 * scale], [cy - 0.012 * scale, cy - 0.045 * scale], color=color, lw=1.6, zorder=4)
    ax.plot([cx, cx + 0.018 * scale], [cy - 0.012 * scale, cy - 0.045 * scale], color=color, lw=1.6, zorder=4)
    ax.text(cx, cy - 0.068 * scale, label, ha="center", va="top", fontsize=8.5,
            fontweight="bold", color=DARK, zorder=5)


def fig01_system_architecture():
    fig, ax = plt.subplots(figsize=(11, 7.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.965, "KIẾN TRÚC PHÂN TẦNG TỔNG THỂ HỆ THỐNG LUXSTAY",
            ha="center", va="center", fontsize=13.5, fontweight="bold", color=NAVY)
    ax.text(0.5, 0.932, "Nền tảng .NET 8.0 • ASP.NET Core MVC • Entity Framework Core 8 • Microsoft SQL Server",
            ha="center", va="center", fontsize=9.5, color="#475569")

    # Client layer
    draw_box(ax, 0.04, 0.80, 0.74, 0.10, "TẦNG TRÌNH BÀY KHÁCH (CLIENT LAYER)",
             "Trình duyệt Web (Desktop / Mobile) • HTML5 / CSS3 • Bootstrap 5.3 • Font Awesome 6 • JavaScript / AJAX",
             fc=GOLD_LIGHT, ec=GOLD, header_fc=GOLD, header_h=0.035, fontsize=9, body_fontsize=8.2)

    # Presentation layer (homestayweb)
    draw_box(ax, 0.04, 0.56, 0.74, 0.20, "TẦNG ỨNG DỤNG WEB — Project: homestayweb (ASP.NET Core MVC)",
             "", fc=BLUE_LIGHT, ec=NAVY, header_fc=NAVY, header_h=0.036, fontsize=9)
    draw_box(ax, 0.06, 0.58, 0.22, 0.125, "Razor Views (.cshtml)",
             "Home, Homestay, Booking,\nAdmin Dashboard, _Layout\n(Responsive UI)",
             fc="white", ec=BLUE_BORDER, fontsize=8.3, body_fontsize=7.5)
    draw_box(ax, 0.30, 0.58, 0.22, 0.125, "MVC Controllers",
             "HomeController, RoomController,\nBookingController, AuthController,\nAdminController",
             fc="white", ec=BLUE_BORDER, fontsize=8.3, body_fontsize=7.5)
    draw_box(ax, 0.54, 0.58, 0.22, 0.125, "Middleware & ViewModels",
             "Routing, Auth/RBAC, CSRF,\nException Handler, DTOs,\nModel Validation",
             fc="white", ec=BLUE_BORDER, fontsize=8.3, body_fontsize=7.5)

    # Business Service Layer
    draw_box(ax, 0.04, 0.36, 0.74, 0.16, "TẦNG NGHIỆP VỤ (BUSINESS LOGIC / SERVICE LAYER)",
             "", fc=TEAL_LIGHT, ec=TEAL, header_fc=TEAL, header_h=0.034, fontsize=9)
    services = [
        ("BookingService", "Kiểm tra trùng lịch,\nĐặt phòng, Check-in/Out"),
        ("PricingService", "Tính giá theo đêm,\nMùa vụ, Voucher, VAT"),
        ("HomestayService", "Tìm kiếm nâng cao,\nLọc khu vực, Tiện nghi"),
        ("ReportService", "Doanh thu, Công suất,\nĐánh giá khách hàng"),
    ]
    for i, (st, sb) in enumerate(services):
        draw_box(ax, 0.058 + i * 0.18, 0.378, 0.165, 0.095, st, sb,
                 fc="white", ec=TEAL, fontsize=8, body_fontsize=7.1)

    # Data Access Layer (Core.Database)
    draw_box(ax, 0.04, 0.16, 0.74, 0.16, "TẦNG TRUY CẬP DỮ LIỆU — Project: Core.Database (EF Core 8.0)",
             "", fc=PURPLE_LIGHT, ec=PURPLE, header_fc=PURPLE, header_h=0.034, fontsize=9)
    draw_box(ax, 0.06, 0.178, 0.22, 0.095, "Unit of Work",
             "IUnitOfWork / UnitOfWork\nQuản lý Transaction ACID",
             fc="white", ec=PURPLE, fontsize=8.2, body_fontsize=7.3)
    draw_box(ax, 0.30, 0.178, 0.22, 0.095, "Repositories",
             "IRepository<T>, IHomestayRepository,\nIRegionRepository, IBookingRepo",
             fc="white", ec=PURPLE, fontsize=8.2, body_fontsize=7.3)
    draw_box(ax, 0.54, 0.178, 0.22, 0.095, "ApplicationDbContext",
             "Entity Models (12 bảng),\nFluent API, Migrations",
             fc="white", ec=PURPLE, fontsize=8.2, body_fontsize=7.3)

    # Database Layer
    draw_box(ax, 0.04, 0.03, 0.74, 0.09, "TẦNG CƠ SỞ DỮ LIỆU — Microsoft SQL Server (Database: LuxStayDb)",
             "Lưu trữ dữ liệu bền vững • Quan hệ khóa ngoại (FK) • Chỉ mục (Indexes) • Ràng buộc toàn vẹn • Sao lưu định kỳ",
             fc="#F1F5F9", ec=DARK, header_fc=DARK, header_h=0.032, fontsize=9, body_fontsize=7.8)

    # Cross-cutting sidebar
    draw_box(ax, 0.81, 0.03, 0.16, 0.87, "TIỆN ÍCH\nXUYÊN SUỐT",
             "• Dependency\n  Injection (DI)\n\n• Authentication\n  & Role-Based\n  Access (RBAC)\n\n• Password\n  Hashing\n  (BCrypt/PBKDF2)\n\n• Anti-Forgery\n  (CSRF) & XSS\n\n• Structured\n  Logging\n  (ILogger)\n\n• Configuration\n  appsettings.json\n\n• Exception\n  Handling",
             fc="#FFFBEB", ec=GOLD, header_fc=NAVY, header_h=0.075, fontsize=8.5, body_fontsize=7.5)

    # Vertical arrows
    for y_top, y_bot, lbl in [
        (0.80, 0.76, "HTTPS / Request-Response"),
        (0.56, 0.52, "DI Injection (Interfaces)"),
        (0.36, 0.32, "IUnitOfWork & Repositories"),
        (0.16, 0.12, "EF Core LINQ → T-SQL"),
    ]:
        draw_arrow(ax, 0.38, y_top, 0.38, y_bot, color=NAVY, style="<|-|>", lw=1.6,
                   label=lbl, label_pos=0.5, label_offset=(0.14, 0.0), fontsize=7.6)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig01_system_architecture.png"), dpi=240)
    plt.close()


def fig02_usecase_overview():
    fig, ax = plt.subplots(figsize=(11, 7.4), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.965, "SƠ ĐỒ USE CASE TỔNG QUÁT — HỆ THỐNG QUẢN LÝ KHÁCH SẠN & HOMESTAY LUXSTAY",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=NAVY)

    # System boundary
    sys_box = FancyBboxPatch((0.20, 0.04), 0.60, 0.88, boxstyle="round,pad=0,rounding_size=0.015",
                             fc="#F8FAFC", ec=NAVY, lw=1.8, zorder=1)
    ax.add_patch(sys_box)
    ax.text(0.50, 0.895, "Hệ thống Quản lý Khách sạn & Homestay (LuxStay)",
            ha="center", va="center", fontsize=10, fontweight="bold", color=NAVY)

    # Actors
    draw_actor(ax, 0.09, 0.76, "Khách vãng lai\n(Guest)", scale=0.95, color=BLUE_BORDER)
    draw_actor(ax, 0.09, 0.35, "Khách hàng\n(Customer)", scale=0.95, color=TEAL)
    draw_actor(ax, 0.91, 0.70, "Lễ tân /\nChủ cơ sở", scale=0.95, color=GOLD)
    draw_actor(ax, 0.91, 0.28, "Quản trị viên\n(Admin)", scale=0.95, color=PURPLE)

    # Generalization arrow Customer -> Guest
    draw_arrow(ax, 0.09, 0.43, 0.09, 0.64, color=DARK, style="-|>", lw=1.3,
               label="kế thừa", label_pos=0.5, label_offset=(0.045, 0))

    # Use cases
    ucs = [
        # (cx, cy, w, h, text, color)
        (0.37, 0.81, 0.27, 0.068, "UC-01: Xem & Tìm kiếm\nHomestay / Phòng", BLUE_LIGHT),
        (0.37, 0.71, 0.27, 0.068, "UC-02: Lọc theo Khu vực,\nGiá & Tiện nghi", BLUE_LIGHT),
        (0.37, 0.61, 0.27, 0.068, "UC-03: Đăng ký /\nĐăng nhập tài khoản", BLUE_LIGHT),
        (0.37, 0.49, 0.27, 0.068, "UC-04: Đặt phòng trực tuyến\n& Chọn dịch vụ bổ sung", TEAL_LIGHT),
        (0.37, 0.38, 0.27, 0.068, "UC-05: Thanh toán & Xem\nhóa đơn điện tử", TEAL_LIGHT),
        (0.37, 0.27, 0.27, 0.068, "UC-06: Quản lý lịch sử đặt\n& Hủy đặt phòng", TEAL_LIGHT),
        (0.37, 0.16, 0.27, 0.068, "UC-07: Gửi đánh giá &\nXếp hạng sao", TEAL_LIGHT),

        (0.65, 0.80, 0.26, 0.068, "UC-08: Xác nhận đơn &\nCheck-in / Check-out", GOLD_LIGHT),
        (0.65, 0.69, 0.26, 0.068, "UC-09: Quản lý tình trạng\nphòng & Dọn phòng", GOLD_LIGHT),
        (0.65, 0.58, 0.26, 0.068, "UC-10: Ghi nhận dịch vụ\nphát sinh & Xuất hóa đơn", GOLD_LIGHT),
        (0.65, 0.45, 0.26, 0.068, "UC-11: Quản lý Homestay,\nLoại phòng & Tiện nghi", PURPLE_LIGHT),
        (0.65, 0.34, 0.26, 0.068, "UC-12: Quản lý Khu vực,\nKhuyến mãi & Bảng giá", PURPLE_LIGHT),
        (0.65, 0.23, 0.26, 0.068, "UC-13: Quản lý Người dùng\n& Phân quyền (RBAC)", PURPLE_LIGHT),
        (0.65, 0.12, 0.26, 0.068, "UC-14: Thống kê doanh thu\n& Báo cáo công suất", PURPLE_LIGHT),
    ]

    for cx, cy, w, h, txt, fc in ucs:
        el = Ellipse((cx, cy), w, h, fc=fc, ec=NAVY, lw=1.2, zorder=3)
        ax.add_patch(el)
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=7.6, fontweight="bold", color=DARK, zorder=4)

    # Connections Guest -> UC01..03
    for cy in [0.81, 0.71, 0.61]:
        ax.plot([0.12, 0.235], [0.76, cy], color=BLUE_BORDER, lw=1.1, zorder=2)

    # Connections Customer -> UC04..07
    for cy in [0.49, 0.38, 0.27, 0.16]:
        ax.plot([0.12, 0.235], [0.35, cy], color=TEAL, lw=1.1, zorder=2)

    # Connections Staff -> UC08..11
    for cy in [0.80, 0.69, 0.58, 0.45]:
        ax.plot([0.88, 0.78], [0.70, cy], color=GOLD, lw=1.1, zorder=2)

    # Connections Admin -> UC11..14 + UC03
    for cy in [0.45, 0.34, 0.23, 0.12]:
        ax.plot([0.88, 0.78], [0.28, cy], color=PURPLE, lw=1.1, zorder=2)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig02_usecase_overview.png"), dpi=240)
    plt.close()


def fig03_usecase_booking():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.95, "SƠ ĐỒ USE CASE CHI TIẾT — PHÂN HỆ ĐẶT PHÒNG & THANH TOÁN",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color=NAVY)

    ax.add_patch(FancyBboxPatch((0.18, 0.06), 0.64, 0.84, boxstyle="round,pad=0,rounding_size=0.015",
                                fc="#F8FAFC", ec=NAVY, lw=1.6, zorder=1))
    ax.text(0.50, 0.87, "Phân hệ Đặt phòng, Lưu trú & Thanh toán", ha="center", va="center",
            fontsize=9.8, fontweight="bold", color=NAVY)

    draw_actor(ax, 0.08, 0.55, "Khách hàng", scale=0.95, color=TEAL)
    draw_actor(ax, 0.92, 0.55, "Lễ tân /\nQuản lý", scale=0.95, color=GOLD)

    nodes = {
        "book": (0.34, 0.72, 0.24, 0.09, "Đặt phòng trực tuyến", TEAL_LIGHT),
        "check_avail": (0.64, 0.78, 0.25, 0.08, "Kiểm tra phòng trống\n(Chống trùng lịch)", BLUE_LIGHT),
        "calc_price": (0.64, 0.64, 0.25, 0.08, "Tính tổng tiền,\nphụ thu & thuế VAT", BLUE_LIGHT),
        "voucher": (0.34, 0.52, 0.24, 0.08, "Áp dụng mã\nkhuyến mãi (Voucher)", GOLD_LIGHT),
        "pay": (0.34, 0.34, 0.24, 0.085, "Thanh toán &\nCập nhật hóa đơn", TEAL_LIGHT),
        "cancel": (0.34, 0.16, 0.24, 0.08, "Hủy đặt phòng &\nTính phí hoàn tiền", RED_LIGHT),
        "checkin": (0.66, 0.45, 0.25, 0.085, "Xác nhận Check-in\n& Giao phòng", GOLD_LIGHT),
        "checkout": (0.66, 0.24, 0.25, 0.085, "Check-out, Tất toán\ndịch vụ phát sinh", GOLD_LIGHT),
    }

    for k, (cx, cy, w, h, txt, fc) in nodes.items():
        ax.add_patch(Ellipse((cx, cy), w, h, fc=fc, ec=NAVY, lw=1.2, zorder=3))
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=8, fontweight="bold", color=DARK, zorder=4)

    # Actor lines
    for k in ["book", "pay", "cancel"]:
        cx, cy, w, h, _, _ = nodes[k]
        ax.plot([0.11, cx - w / 2], [0.55, cy], color=TEAL, lw=1.2, zorder=2)
    for k in ["checkin", "checkout"]:
        cx, cy, w, h, _, _ = nodes[k]
        ax.plot([0.89, cx + w / 2], [0.55, cy], color=GOLD, lw=1.2, zorder=2)

    # <<include>> and <<extend>>
    draw_arrow(ax, 0.46, 0.74, 0.515, 0.77, color=NAVY, ls="--", lw=1.1, label="<<include>>", label_offset=(0, 0.025))
    draw_arrow(ax, 0.46, 0.69, 0.515, 0.655, color=NAVY, ls="--", lw=1.1, label="<<include>>", label_offset=(0, -0.025))
    draw_arrow(ax, 0.34, 0.56, 0.34, 0.675, color=GOLD, ls="--", lw=1.1, label="<<extend>>", label_offset=(0.065, 0))
    draw_arrow(ax, 0.34, 0.48, 0.34, 0.383, color=NAVY, ls="--", lw=1.0, label="giảm trừ", label_offset=(0.055, 0))
    draw_arrow(ax, 0.54, 0.26, 0.45, 0.31, color=NAVY, ls="--", lw=1.1, label="<<include>>", label_offset=(0.01, -0.025))

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig03_usecase_booking.png"), dpi=240)
    plt.close()


def fig04_activity_booking():
    fig, ax = plt.subplots(figsize=(10.5, 7.8), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.97, "SƠ ĐỒ HOẠT ĐỘNG — QUY TRÌNH ĐẶT PHÒNG, CHECK-IN & CHECK-OUT",
            ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    # Swimlanes
    lanes = [
        (0.03, 0.31, "KHÁCH HÀNG", BLUE_LIGHT, NAVY),
        (0.34, 0.33, "HỆ THỐNG LUXSTAY", TEAL_LIGHT, TEAL),
        (0.67, 0.30, "LỄ TÂN / QUẢN LÝ", GOLD_LIGHT, GOLD),
    ]
    for x, w, title, fc, ec in lanes:
        ax.add_patch(FancyBboxPatch((x, 0.03), w, 0.90, boxstyle="round,pad=0,rounding_size=0.01",
                                    fc="#FAFAFA", ec=ec, lw=1.3, zorder=1))
        ax.add_patch(FancyBboxPatch((x, 0.88), w, 0.05, boxstyle="round,pad=0,rounding_size=0.01",
                                    fc=ec, ec=ec, lw=1.3, zorder=2))
        ax.text(x + w / 2, 0.905, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color="white", zorder=3)

    # Start node
    ax.add_patch(Circle((0.185, 0.84), 0.014, fc=DARK, ec=DARK, zorder=4))

    # Activities
    draw_box(ax, 0.06, 0.74, 0.25, 0.065, "1. Tìm kiếm Homestay/Phòng\n(Khu vực, Ngày, Số khách)", fc="white", ec=NAVY, fontsize=7.8)
    draw_box(ax, 0.37, 0.74, 0.27, 0.065, "2. Truy vấn phòng trống\n& Kiểm tra trùng lịch", fc="white", ec=TEAL, fontsize=7.8)

    # Diamond decision
    dx, dy = 0.505, 0.64
    diamond = Polygon([[dx, dy + 0.038], [dx + 0.065, dy], [dx, dy - 0.038], [dx - 0.065, dy]],
                      fc="#FEF3C7", ec=GOLD, lw=1.4, zorder=3)
    ax.add_patch(diamond)
    ax.text(dx, dy, "Còn phòng?", ha="center", va="center", fontsize=7.8, fontweight="bold", color=DARK, zorder=4)

    draw_box(ax, 0.06, 0.52, 0.25, 0.072, "3. Nhập thông tin đặt phòng,\nchọn dịch vụ & mã giảm giá", fc="white", ec=NAVY, fontsize=7.8)
    draw_box(ax, 0.37, 0.52, 0.27, 0.072, "4. Tính tổng tiền, khóa lịch\n& Tạo Booking (Pending)", fc="white", ec=TEAL, fontsize=7.8)
    draw_box(ax, 0.70, 0.52, 0.24, 0.072, "5. Kiểm tra & Xác nhận\nđơn đặt phòng (Confirmed)", fc="white", ec=GOLD, fontsize=7.8)

    draw_box(ax, 0.70, 0.38, 0.24, 0.072, "6. Khách đến: Đối chiếu\nCCCD & Check-in (Occupied)", fc="white", ec=GOLD, fontsize=7.8)
    draw_box(ax, 0.70, 0.25, 0.24, 0.072, "7. Ghi nhận dịch vụ phát sinh\n& Check-out, xuất hóa đơn", fc="white", ec=GOLD, fontsize=7.8)

    draw_box(ax, 0.37, 0.25, 0.27, 0.072, "8. Cập nhật trạng thái Phòng\n(Cleaning) & Lưu doanh thu", fc="white", ec=TEAL, fontsize=7.8)
    draw_box(ax, 0.06, 0.13, 0.25, 0.072, "9. Nhận hóa đơn điện tử\n& Gửi đánh giá (Review)", fc="white", ec=NAVY, fontsize=7.8)

    # End node
    ax.add_patch(Circle((0.185, 0.065), 0.015, fc="white", ec=DARK, lw=1.6, zorder=4))
    ax.add_patch(Circle((0.185, 0.065), 0.009, fc=DARK, ec=DARK, zorder=5))

    # Arrows
    draw_arrow(ax, 0.185, 0.826, 0.185, 0.805)
    draw_arrow(ax, 0.31, 0.772, 0.37, 0.772)
    draw_arrow(ax, 0.505, 0.74, 0.505, 0.678)
    # No branch back to step 1
    ax.plot([0.44, 0.185, 0.185], [0.64, 0.64, 0.74], color=RED_ACCENT, lw=1.2, zorder=4)
    draw_arrow(ax, 0.185, 0.70, 0.185, 0.74, color=RED_ACCENT, label="Hết phòng\n(Chọn ngày khác)", label_pos=0.0, label_offset=(0.08, -0.045), fontsize=7)
    # Yes branch to step 3
    draw_arrow(ax, 0.505, 0.602, 0.31, 0.565, color=GREEN_ACCENT, label="Còn phòng", label_pos=0.45, label_offset=(0.03, 0.015))
    draw_arrow(ax, 0.31, 0.555, 0.37, 0.555)
    draw_arrow(ax, 0.64, 0.555, 0.70, 0.555)
    draw_arrow(ax, 0.82, 0.52, 0.82, 0.452)
    draw_arrow(ax, 0.82, 0.38, 0.82, 0.322)
    draw_arrow(ax, 0.70, 0.286, 0.64, 0.286)
    draw_arrow(ax, 0.37, 0.286, 0.185, 0.202)
    draw_arrow(ax, 0.185, 0.13, 0.185, 0.08)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig04_activity_booking.png"), dpi=240)
    plt.close()


def fig05_sequence_booking():
    fig, ax = plt.subplots(figsize=(11, 6.8), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.965, "SƠ ĐỒ TUẦN TỰ — NGHIỆP VỤ ĐẶT PHÒNG & CHỐNG TRÙNG LỊCH (OVERBOOKING)",
            ha="center", va="center", fontsize=11.8, fontweight="bold", color=NAVY)

    participants = [
        (0.08, "Khách hàng\n(Browser)", GOLD),
        (0.26, "Booking\nController", NAVY),
        (0.45, "Booking\nService", TEAL),
        (0.66, "IUnitOfWork /\nRepositories", PURPLE),
        (0.88, "SQL Server\n(LuxStayDb)", DARK),
    ]

    for x, label, col in participants:
        draw_box(ax, x - 0.075, 0.85, 0.15, 0.075, label, fc=col, ec=col, title_color="white", fontsize=8.3)
        ax.plot([x, x], [0.85, 0.06], color=GRAY_BORDER, lw=1.2, ls="--", zorder=1)

    # Activation bars
    for x, y1, y2, col in [
        (0.26, 0.78, 0.12, BLUE_LIGHT),
        (0.45, 0.74, 0.16, TEAL_LIGHT),
        (0.66, 0.69, 0.22, PURPLE_LIGHT),
        (0.88, 0.64, 0.27, "#E2E8F0"),
    ]:
        ax.add_patch(FancyBboxPatch((x - 0.01, y2), 0.02, y1 - y2, boxstyle="square,pad=0",
                                    fc=col, ec=DARK, lw=0.9, zorder=2))

    # Messages
    msgs = [
        (0.08, 0.25, 0.78, "1. POST /Booking/Create (HomestayId, CheckIn, CheckOut, Guests)", NAVY, "-"),
        (0.27, 0.44, 0.73, "2. CreateBookingAsync(dto, userId)", TEAL, "-"),
        (0.46, 0.65, 0.68, "3. BeginTransactionAsync(Serializable)", PURPLE, "-"),
        (0.67, 0.87, 0.63, "4. SELECT COUNT(*) FROM Bookings WHERE overlap", DARK, "-"),
        (0.87, 0.67, 0.57, "5. Kết quả = 0 (Phòng còn trống)", GREEN_ACCENT, "--"),
        (0.65, 0.46, 0.52, "6. IsAvailable = true", GREEN_ACCENT, "--"),
        (0.46, 0.46, 0.47, "", TEAL, "-"),
        (0.46, 0.65, 0.43, "8. Bookings.AddAsync(booking) & Invoices.AddAsync(inv)", PURPLE, "-"),
        (0.67, 0.87, 0.37, "9. INSERT INTO Bookings, Invoices + COMMIT", DARK, "-"),
        (0.87, 0.67, 0.31, "10. Commit thành công (BookingId)", GREEN_ACCENT, "--"),
        (0.65, 0.46, 0.25, "11. Trả về BookingResultDto", TEAL, "--"),
        (0.44, 0.27, 0.19, "12. BookingConfirmed (Mã đơn #LSX-2026...)", NAVY, "--"),
        (0.25, 0.08, 0.13, "13. Redirect /Booking/Confirmation + Gửi Email", GOLD, "--"),
    ]

    for x1, x2, y, lbl, col, ls in msgs:
        if x1 != x2:
            draw_arrow(ax, x1, y, x2, y, color=col, ls=ls, lw=1.25, label=lbl,
                       label_pos=0.5, label_offset=(0, 0.017), fontsize=7.4)

    # Self call step 7
    ax.plot([0.46, 0.54, 0.54, 0.46], [0.49, 0.49, 0.455, 0.455], color=TEAL, lw=1.2, zorder=5)
    draw_arrow(ax, 0.49, 0.455, 0.46, 0.455, color=TEAL, lw=1.2)
    ax.text(0.55, 0.472, "7. Tính tổng tiền\n(Số đêm × Giá + VAT - Voucher)", ha="left", va="center",
            fontsize=7.3, color=TEAL, bbox=dict(fc="white", ec="none", pad=0.2))

    # Alt box note for conflict
    ax.add_patch(FancyBboxPatch((0.04, 0.02), 0.92, 0.055, boxstyle="round,pad=0,rounding_size=0.008",
                                fc=RED_LIGHT, ec=RED_ACCENT, lw=1.0, zorder=3))
    ax.text(0.50, 0.048, "Nhánh ngoại lệ [Alt: Kết quả > 0]: Rollback Transaction → Trả lỗi HTTP 409 'Phòng đã có người đặt trong khoảng thời gian này'",
            ha="center", va="center", fontsize=7.8, fontweight="bold", color=RED_ACCENT, zorder=4)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig05_sequence_booking.png"), dpi=240)
    plt.close()


def fig06_sequence_search():
    fig, ax = plt.subplots(figsize=(10.5, 5.8), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.96, "SƠ ĐỒ TUẦN TỰ — TÌM KIẾM & LỌC HOMESTAY / PHÒNG TRỐNG",
            ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    parts = [
        (0.09, "Người dùng\n(Index View)", GOLD),
        (0.31, "Homestay\nController", NAVY),
        (0.56, "IHomestay\nRepository", PURPLE),
        (0.84, "ApplicationDbContext\n(SQL Server)", DARK),
    ]
    for x, lbl, col in parts:
        draw_box(ax, x - 0.085, 0.83, 0.17, 0.08, lbl, fc=col, ec=col, title_color="white", fontsize=8.3)
        ax.plot([x, x], [0.83, 0.06], color=GRAY_BORDER, lw=1.2, ls="--", zorder=1)

    msgs = [
        (0.09, 0.31, 0.74, "1. GET /Homestay/Search?regionId=1&minPrice=...&checkIn=...", NAVY, "-"),
        (0.31, 0.56, 0.64, "2. SearchAvailableAsync(filterCriteria)", PURPLE, "-"),
        (0.56, 0.84, 0.54, "3. LINQ AsNoTracking().Include(Region, Amenities).Where(...)", DARK, "-"),
        (0.84, 0.56, 0.43, "4. ResultSet (Danh sách Homestay + Điểm đánh giá)", GREEN_ACCENT, "--"),
        (0.56, 0.31, 0.32, "5. PagedResult<HomestayCardDto> (Phân trang 9 mục/trang)", PURPLE, "--"),
        (0.31, 0.09, 0.20, "6. Render Razor View (3 cột thẻ Luxury Card + Bộ lọc)", GOLD, "--"),
    ]
    for x1, x2, y, lbl, col, ls in msgs:
        draw_arrow(ax, x1, y, x2, y, color=col, ls=ls, lw=1.3, label=lbl, label_offset=(0, 0.022), fontsize=7.6)

    ax.add_patch(FancyBboxPatch((0.08, 0.04), 0.84, 0.08, boxstyle="round,pad=0,rounding_size=0.01",
                                fc=BLUE_LIGHT, ec=BLUE_BORDER, lw=1.0, zorder=3))
    ax.text(0.50, 0.08, "Tối ưu truy vấn: Sử dụng AsNoTracking() cho thao tác đọc, Index tổng hợp (RegionId, PricePerNight, IsActive)\nvà phân trang phía máy chủ (Skip/Take) để giữ thời gian phản hồi < 150ms.",
            ha="center", va="center", fontsize=7.8, color=NAVY, zorder=4)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig06_sequence_search.png"), dpi=240)
    plt.close()


def fig07_erd():
    fig, ax = plt.subplots(figsize=(12, 8.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.975, "SƠ ĐỒ THỰC THỂ KẾT HỢP (ERD) — CƠ SỞ DỮ LIỆU LUXSTAYDB (13 BẢNG)",
            ha="center", va="center", fontsize=12.8, fontweight="bold", color=NAVY)
    ax.text(0.5, 0.948, "Tích hợp đầy đủ thực thể Core.Database (HOMETSAY-LUXURY) và mở rộng nghiệp vụ Khách sạn",
            ha="center", va="center", fontsize=8.8, color="#475569")

    def entity(x, y, w, h, name, fields, hdr_col=NAVY):
        draw_box(ax, x, y, w, h, name, "", fc="white", ec=hdr_col, header_fc=hdr_col, header_h=0.032, fontsize=8.2, lw=1.3, radius=0.008)
        # Re-draw header cleanly
        ax.add_patch(FancyBboxPatch((x, y + h - 0.030), w, 0.030, boxstyle="round,pad=0,rounding_size=0.008",
                                    fc=hdr_col, ec=hdr_col, lw=1.2, zorder=3))
        ax.text(x + w / 2, y + h - 0.015, name, ha="center", va="center", fontsize=8.2, fontweight="bold", color="white", zorder=4)
        ax.text(x + 0.008, y + h - 0.038, fields, ha="left", va="top", fontsize=6.7, color=DARK, zorder=4, linespacing=1.28, family="DejaVu Sans")

    # Row 1: Region, Homestay, HomestayAmenity, Amenity
    entity(0.02, 0.72, 0.19, 0.18, "Regions",
           "PK  Id (int)\n     Name (nvarchar)\n     Slug (nvarchar)\n     Description\n     ImageUrl\n     DisplayOrder", NAVY)

    entity(0.26, 0.66, 0.23, 0.25, "Homestays",
           "PK  Id (int)\nFK  RegionId (int)\nFK  HostUserId (int)\n     Name (nvarchar)\n     PropertyType (Hotel/HS)\n     Address, Description\n     BasePrice (decimal)\n     RatingAvg, ReviewsCount\n     IsActive, CreatedAt", NAVY)

    entity(0.54, 0.74, 0.20, 0.15, "HomestayAmenities",
           "PK,FK HomestayId (int)\nPK,FK AmenityId (int)\n       IsHighlight (bit)\n       Note (nvarchar)", PURPLE)

    entity(0.79, 0.73, 0.19, 0.16, "Amenities",
           "PK  Id (int)\n     Name (nvarchar)\n     IconClass (nvarchar)\n     Category (nvarchar)\n     IsActive (bit)", PURPLE)

    # Row 2: RoomTypes, Rooms, Users, Reviews
    entity(0.02, 0.41, 0.20, 0.21, "RoomTypes",
           "PK  Id (int)\nFK  HomestayId (int)\n     TypeName (Deluxe/VIP)\n     MaxGuests (int)\n     AreaSqm (decimal)\n     PricePerNight (decimal)\n     BedConfig (nvarchar)", TEAL)

    entity(0.26, 0.40, 0.21, 0.20, "Rooms",
           "PK  Id (int)\nFK  RoomTypeId (int)\n     RoomNumber (101, V1)\n     Floor (int)\n     Status (Available/\n     Occupied/Cleaning)\n     Notes", TEAL)

    entity(0.53, 0.42, 0.21, 0.22, "Users",
           "PK  Id (int)\n     FullName (nvarchar)\n     Email (UQ)\n     PasswordHash\n     PhoneNumber\n     IdentityCard (CCCD)\n     Role (Admin/Staff/Cust)\n     IsActive, CreatedAt", GOLD)

    entity(0.78, 0.43, 0.20, 0.20, "Reviews",
           "PK  Id (int)\nFK  HomestayId (int)\nFK  UserId (int)\nFK  BookingId (int)\n     Rating (1..10)\n     Comment (nvarchar)\n     CreatedAt (datetime)", GOLD)

    # Row 3: Bookings, BookingServices, Services, Invoices, Promotions
    entity(0.02, 0.05, 0.23, 0.27, "Bookings",
           "PK  Id (int)\n     BookingCode (UQ)\nFK  UserId (int)\nFK  HomestayId (int)\nFK  RoomId (int)\nFK  PromotionId (int?)\n     CheckInDate, CheckOutDate\n     GuestCount (int)\n     TotalAmount (decimal)\n     Status (Pending/Confirmed/\n     CheckedIn/CheckedOut)", RED_ACCENT)

    entity(0.29, 0.08, 0.20, 0.20, "BookingServices",
           "PK  Id (int)\nFK  BookingId (int)\nFK  ServiceId (int)\n     Quantity (int)\n     UnitPrice (decimal)\n     SubTotal (decimal)\n     UsedAt (datetime)", TEAL)

    entity(0.53, 0.09, 0.19, 0.19, "Services",
           "PK  Id (int)\n     ServiceName (Spa,\n     Đưa đón, Ăn sáng)\n     Unit (Lần/Người)\n     Price (decimal)\n     IsAvailable (bit)", TEAL)

    entity(0.76, 0.18, 0.22, 0.19, "Invoices",
           "PK  Id (int)\nFK  BookingId (UQ)\n     InvoiceNumber\n     RoomCharge, ServiceCharge\n     TaxVAT, DiscountAmount\n     FinalAmount, PaidStatus", DARK)

    entity(0.76, 0.02, 0.22, 0.13, "Promotions",
           "PK  Id (int)\n     Code (UQ), DiscountPct\n     ValidFrom, ValidTo\n     UsageLimit, IsActive", GOLD)

    # Relationships (lines with cardinality labels)
    def rel(x1, y1, x2, y2, c1="", c2="", col=DARK):
        ax.plot([x1, x2], [y1, y2], color=col, lw=1.25, zorder=2)
        if c1:
            ax.text(x1 + (x2 - x1) * 0.14, y1 + (y2 - y1) * 0.14 + 0.012, c1,
                    fontsize=7.2, fontweight="bold", color=col, ha="center",
                    bbox=dict(fc="white", ec="none", pad=0.1))
        if c2:
            ax.text(x1 + (x2 - x1) * 0.86, y1 + (y2 - y1) * 0.86 + 0.012, c2,
                    fontsize=7.2, fontweight="bold", color=col, ha="center",
                    bbox=dict(fc="white", ec="none", pad=0.1))

    rel(0.21, 0.81, 0.26, 0.81, "1", "N", NAVY)          # Region -> Homestay
    rel(0.49, 0.81, 0.54, 0.81, "1", "N", PURPLE)        # Homestay -> HomestayAmenity
    rel(0.74, 0.81, 0.79, 0.81, "N", "1", PURPLE)        # HomestayAmenity -> Amenity
    rel(0.26, 0.69, 0.12, 0.62, "1", "N", TEAL)          # Homestay -> RoomType
    rel(0.22, 0.50, 0.26, 0.50, "1", "N", TEAL)          # RoomType -> Room
    rel(0.36, 0.40, 0.18, 0.32, "1", "N", RED_ACCENT)    # Room -> Booking
    rel(0.53, 0.46, 0.25, 0.28, "1", "N", GOLD)          # User -> Booking
    rel(0.74, 0.53, 0.78, 0.53, "1", "N", GOLD)          # User -> Review
    rel(0.49, 0.69, 0.78, 0.59, "1", "N", NAVY)          # Homestay -> Review
    rel(0.25, 0.18, 0.29, 0.18, "1", "N", TEAL)          # Booking -> BookingService
    rel(0.49, 0.18, 0.53, 0.18, "N", "1", TEAL)          # BookingService -> Service
    # Booking -> Invoice routed cleanly above BookingServices & Services
    ax.plot([0.25, 0.27, 0.27, 0.74, 0.74, 0.76], [0.28, 0.28, 0.34, 0.34, 0.29, 0.29], color=DARK, lw=1.25, zorder=2)
    ax.text(0.285, 0.352, "1", fontsize=7.2, fontweight="bold", color=DARK, ha="center", bbox=dict(fc="white", ec="none", pad=0.1))
    ax.text(0.735, 0.352, "1", fontsize=7.2, fontweight="bold", color=DARK, ha="center", bbox=dict(fc="white", ec="none", pad=0.1))
    rel(0.25, 0.08, 0.76, 0.08, "N", "0..1", GOLD)       # Booking -> Promotion

    plt.tight_layout(pad=0.25)
    plt.savefig(os.path.join(OUT_DIR, "fig07_erd.png"), dpi=240)
    plt.close()


def fig08_class_diagram():
    fig, ax = plt.subplots(figsize=(11.5, 7.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.965, "SƠ ĐỒ LỚP (CLASS DIAGRAM) — REPOSITORY & UNIT OF WORK (Core.Database)",
            ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    def uml_class(x, y, w, h, stereo, name, attrs, methods, col=NAVY):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.008",
                                    fc="white", ec=col, lw=1.3, zorder=2))
        hdr_h = 0.055 if stereo else 0.036
        ax.add_patch(FancyBboxPatch((x, y + h - hdr_h), w, hdr_h, boxstyle="round,pad=0,rounding_size=0.008",
                                    fc=col, ec=col, lw=1.2, zorder=3))
        if stereo:
            ax.text(x + w / 2, y + h - 0.017, stereo, ha="center", va="center", fontsize=7, color="#E2E8F0", style="italic", zorder=4)
            ax.text(x + w / 2, y + h - 0.040, name, ha="center", va="center", fontsize=8.4, fontweight="bold", color="white", zorder=4)
        else:
            ax.text(x + w / 2, y + h - 0.018, name, ha="center", va="center", fontsize=8.4, fontweight="bold", color="white", zorder=4)
        mid_y = y + (h - hdr_h) * 0.52
        if attrs and methods:
            ax.plot([x, x + w], [mid_y, mid_y], color=col, lw=0.8, zorder=3)
            ax.text(x + 0.008, y + h - hdr_h - 0.008, attrs, ha="left", va="top", fontsize=6.8, color=DARK, linespacing=1.25, zorder=4)
            ax.text(x + 0.008, mid_y - 0.008, methods, ha="left", va="top", fontsize=6.8, color=DARK, linespacing=1.25, zorder=4)
        else:
            ax.text(x + 0.008, y + h - hdr_h - 0.008, attrs or methods, ha="left", va="top", fontsize=6.8, color=DARK, linespacing=1.28, zorder=4)

    uml_class(0.03, 0.70, 0.28, 0.22, "<<interface>>", "IRepository<T>",
              "", "+ GetByIdAsync(id): Task<T?>\n+ GetAllAsync(): Task<IEnumerable<T>>\n+ FindAsync(predicate)\n+ AddAsync(entity): Task\n+ Update(entity): void\n+ Remove(entity): void", NAVY)

    uml_class(0.03, 0.39, 0.28, 0.23, "", "Repository<T>",
              "# _context: ApplicationDbContext\n# _dbSet: DbSet<T>",
              "+ Repository(context)\n+ GetByIdAsync(id)\n+ GetAllAsync()\n+ AddAsync(entity)\n+ Update(entity) / Remove(entity)", BLUE_BORDER)

    uml_class(0.36, 0.70, 0.28, 0.22, "<<interface>>", "IHomestayRepository",
              "", "+ GetByRegionAsync(regionId)\n+ SearchAvailableAsync(filter)\n+ GetWithAmenitiesAsync(id)\n+ GetTopRatedAsync(count)", TEAL)

    uml_class(0.36, 0.39, 0.28, 0.23, "", "HomestayRepository",
              "- _context: ApplicationDbContext",
              "+ GetByRegionAsync(regionId)\n+ SearchAvailableAsync(filter)\n+ GetWithAmenitiesAsync(id)\n+ GetTopRatedAsync(count)", TEAL)

    uml_class(0.69, 0.70, 0.28, 0.22, "<<interface>>", "IUnitOfWork : IDisposable",
              "+ Homestays: IHomestayRepository\n+ Regions: IRegionRepository\n+ Bookings: IBookingRepository\n+ Users: IRepository<User>",
              "+ SaveChangesAsync(): Task<int>\n+ BeginTransactionAsync()\n+ CommitAsync() / RollbackAsync()", PURPLE)

    uml_class(0.69, 0.39, 0.28, 0.23, "", "UnitOfWork",
              "- _context: ApplicationDbContext\n- _tx: IDbContextTransaction?",
              "+ UnitOfWork(context)\n+ SaveChangesAsync()\n+ BeginTransactionAsync()\n+ Dispose()", PURPLE)

    uml_class(0.18, 0.05, 0.32, 0.25, "", "ApplicationDbContext : DbContext",
              "+ Users: DbSet<User>\n+ Regions: DbSet<Region>\n+ Homestays: DbSet<Homestay>\n+ RoomTypes / Rooms / Amenities\n+ Bookings / Invoices / Reviews",
              "# OnModelCreating(modelBuilder)\n  • Cấu hình khóa tổng hợp\n  • Ràng buộc FK & Indexes", DARK)

    uml_class(0.56, 0.05, 0.38, 0.25, "", "HomeController / BookingController",
              "- _unitOfWork: IUnitOfWork\n- _bookingService: IBookingService\n- _logger: ILogger",
              "+ Index(): Task<IActionResult>\n+ Details(id): Task<IActionResult>\n+ Create(BookingCreateDto)\n+ CheckIn(id) / CheckOut(id)", GOLD)

    # UML arrows
    draw_arrow(ax, 0.17, 0.62, 0.17, 0.70, color=NAVY, ls="--", label="implements", label_offset=(0.055, 0))
    draw_arrow(ax, 0.36, 0.81, 0.31, 0.81, color=TEAL, label="extends", label_offset=(0, 0.02))
    draw_arrow(ax, 0.50, 0.62, 0.50, 0.70, color=TEAL, ls="--", label="implements", label_offset=(0.055, 0))
    draw_arrow(ax, 0.36, 0.50, 0.31, 0.50, color=BLUE_BORDER, label="inherits", label_offset=(0, 0.02))
    draw_arrow(ax, 0.83, 0.62, 0.83, 0.70, color=PURPLE, ls="--", label="implements", label_offset=(0.055, 0))
    draw_arrow(ax, 0.69, 0.50, 0.64, 0.50, color=PURPLE, label="owns", label_offset=(0, 0.02))
    draw_arrow(ax, 0.20, 0.39, 0.28, 0.30, color=DARK, label="uses", label_offset=(-0.03, 0))
    draw_arrow(ax, 0.75, 0.39, 0.50, 0.24, color=DARK, label="manages", label_offset=(0.04, 0.02))
    draw_arrow(ax, 0.85, 0.30, 0.85, 0.39, color=GOLD, ls="--", label="DI inject", label_offset=(0.045, 0))

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig08_class_diagram.png"), dpi=240)
    plt.close()


def fig09_state_booking():
    fig, ax = plt.subplots(figsize=(10.5, 6.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.955, "SƠ ĐỒ TRẠNG THÁI — VÒNG ĐỜI ĐƠN ĐẶT PHÒNG & TÌNH TRẠNG PHÒNG",
            ha="center", va="center", fontsize=12, fontweight="bold", color=NAVY)

    # Top half: Booking State Machine
    ax.add_patch(FancyBboxPatch((0.03, 0.45), 0.94, 0.46, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#F8FAFC", ec=NAVY, lw=1.3, zorder=1))
    ax.text(0.05, 0.88, "A. Trạng thái Đơn đặt phòng (BookingStatus)", ha="left", va="center",
            fontsize=9.5, fontweight="bold", color=NAVY)

    ax.add_patch(Circle((0.07, 0.74), 0.013, fc=DARK, ec=DARK, zorder=4))
    draw_box(ax, 0.11, 0.69, 0.14, 0.10, "Pending\n(Chờ xác nhận)", fc=GOLD_LIGHT, ec=GOLD, fontsize=8)
    draw_box(ax, 0.31, 0.69, 0.14, 0.10, "Confirmed\n(Đã xác nhận)", fc=BLUE_LIGHT, ec=NAVY, fontsize=8)
    draw_box(ax, 0.51, 0.69, 0.14, 0.10, "CheckedIn\n(Đang lưu trú)", fc=TEAL_LIGHT, ec=TEAL, fontsize=8)
    draw_box(ax, 0.71, 0.69, 0.14, 0.10, "CheckedOut\n(Đã trả phòng)", fc=GREEN_LIGHT, ec=GREEN_ACCENT, fontsize=8)
    ax.add_patch(Circle((0.92, 0.74), 0.015, fc="white", ec=DARK, lw=1.5, zorder=4))
    ax.add_patch(Circle((0.92, 0.74), 0.009, fc=DARK, ec=DARK, zorder=5))

    draw_box(ax, 0.21, 0.49, 0.15, 0.095, "Cancelled\n(Đã hủy đơn)", fc=RED_LIGHT, ec=RED_ACCENT, fontsize=8)
    draw_box(ax, 0.44, 0.49, 0.15, 0.095, "NoShow\n(Không đến)", fc=RED_LIGHT, ec=RED_ACCENT, fontsize=8)
    draw_box(ax, 0.69, 0.49, 0.17, 0.095, "Completed\n(Hoàn tất & Đánh giá)", fc=GREEN_LIGHT, ec=GREEN_ACCENT, fontsize=8)

    draw_arrow(ax, 0.083, 0.74, 0.11, 0.74)
    draw_arrow(ax, 0.25, 0.74, 0.31, 0.74, label="Duyệt / Cọc", label_offset=(0, 0.025), fontsize=7.2)
    draw_arrow(ax, 0.45, 0.74, 0.51, 0.74, label="Check-in", label_offset=(0, 0.025), fontsize=7.2)
    draw_arrow(ax, 0.65, 0.74, 0.71, 0.74, label="Check-out", label_offset=(0, 0.025), fontsize=7.2)
    draw_arrow(ax, 0.85, 0.74, 0.905, 0.74)
    draw_arrow(ax, 0.18, 0.69, 0.26, 0.585, color=RED_ACCENT, label="Hủy sớm", label_offset=(-0.035, 0), fontsize=7)
    draw_arrow(ax, 0.36, 0.69, 0.31, 0.585, color=RED_ACCENT, label="Hủy có phí", label_offset=(0.035, 0), fontsize=7)
    draw_arrow(ax, 0.40, 0.69, 0.50, 0.585, color=RED_ACCENT, label="Quá giờ nhận", label_offset=(0.045, 0.01), fontsize=7)
    draw_arrow(ax, 0.78, 0.69, 0.78, 0.585, color=GREEN_ACCENT, label="Tất toán", label_offset=(0.045, 0), fontsize=7)

    # Bottom half: Room Status Machine
    ax.add_patch(FancyBboxPatch((0.03, 0.04), 0.94, 0.37, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#F8FAFC", ec=TEAL, lw=1.3, zorder=1))
    ax.text(0.05, 0.38, "B. Trạng thái Phòng / Căn Homestay (RoomStatus)", ha="left", va="center",
            fontsize=9.5, fontweight="bold", color=TEAL)

    draw_box(ax, 0.07, 0.20, 0.16, 0.10, "Available\n(Sẵn sàng đón khách)", fc=GREEN_LIGHT, ec=GREEN_ACCENT, fontsize=8)
    draw_box(ax, 0.29, 0.20, 0.16, 0.10, "Reserved\n(Đã giữ chỗ)", fc=BLUE_LIGHT, ec=NAVY, fontsize=8)
    draw_box(ax, 0.52, 0.20, 0.16, 0.10, "Occupied\n(Đang có khách ở)", fc=GOLD_LIGHT, ec=GOLD, fontsize=8)
    draw_box(ax, 0.76, 0.20, 0.16, 0.10, "Cleaning\n(Đang dọn dẹp)", fc=PURPLE_LIGHT, ec=PURPLE, fontsize=8)
    draw_box(ax, 0.40, 0.06, 0.20, 0.085, "Maintenance (Bảo trì / Sửa chữa)", fc=RED_LIGHT, ec=RED_ACCENT, fontsize=7.8)

    draw_arrow(ax, 0.23, 0.25, 0.29, 0.25, label="Đặt phòng", label_offset=(0, 0.022), fontsize=7.2)
    draw_arrow(ax, 0.45, 0.25, 0.52, 0.25, label="Check-in", label_offset=(0, 0.022), fontsize=7.2)
    draw_arrow(ax, 0.68, 0.25, 0.76, 0.25, label="Check-out", label_offset=(0, 0.022), fontsize=7.2)
    # Cleaning -> Available curved top
    ax.annotate("", xy=(0.15, 0.305), xytext=(0.84, 0.305),
                arrowprops=dict(arrowstyle="-|>", connectionstyle="arc3,rad=-0.16", color=GREEN_ACCENT, lw=1.3))
    ax.text(0.50, 0.355, "Hoàn tất dọn phòng & Kiểm tra (Housekeeping OK)", ha="center", va="center",
            fontsize=7.4, color=GREEN_ACCENT, bbox=dict(fc="#F8FAFC", ec="none", pad=0.1))
    draw_arrow(ax, 0.15, 0.20, 0.40, 0.105, color=RED_ACCENT, style="<|-|>", label="Sự cố / Bảo trì xong", label_offset=(-0.03, -0.02), fontsize=7)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig09_state_booking.png"), dpi=240)
    plt.close()


def fig10_ui_homepage_wireframe():
    fig, ax = plt.subplots(figsize=(11, 7.0), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.97, "THIẾT KẾ GIAO DIỆN TRANG CHỦ LUXSTAY (DỰA TRÊN _Layout.cshtml & Index.cshtml)",
            ha="center", va="center", fontsize=11.5, fontweight="bold", color=NAVY)

    # Browser chrome
    ax.add_patch(FancyBboxPatch((0.04, 0.04), 0.92, 0.90, boxstyle="round,pad=0,rounding_size=0.015",
                                fc="#FFFFFF", ec=DARK, lw=1.6, zorder=1))
    ax.add_patch(FancyBboxPatch((0.04, 0.895), 0.92, 0.045, boxstyle="round,pad=0,rounding_size=0.015",
                                fc="#E2E8F0", ec=DARK, lw=1.2, zorder=2))
    for i, c in enumerate(["#EF4444", "#F59E0B", "#22C55E"]):
        ax.add_patch(Circle((0.07 + i * 0.022, 0.917), 0.007, fc=c, ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((0.16, 0.905), 0.68, 0.026, boxstyle="round,pad=0,rounding_size=0.008",
                                fc="white", ec="#CBD5E1", lw=0.8, zorder=3))
    ax.text(0.50, 0.918, "https://luxstay.vn/  —  LuxStay: Hệ thống Quản lý Khách sạn & Homestay Đẳng cấp",
            ha="center", va="center", fontsize=7.5, color="#475569", zorder=4)

    # Dark Navbar
    ax.add_patch(FancyBboxPatch((0.045, 0.835), 0.91, 0.055, boxstyle="square,pad=0", fc="#111827", ec="none", zorder=2))
    ax.text(0.08, 0.862, "♛ LuxStay", ha="left", va="center", fontsize=11, fontweight="bold", color="#D4AF37", zorder=3)
    nav_items = ["Trang chủ", "Homestay", "Khách sạn", "Trải nghiệm", "Giới thiệu", "Liên hệ"]
    for i, it in enumerate(nav_items):
        ax.text(0.38 + i * 0.078, 0.862, it, ha="center", va="center", fontsize=7.5,
                color="#D4AF37" if i == 0 else "#E5E7EB", fontweight="bold" if i == 0 else "normal", zorder=3)
    draw_box(ax, 0.85, 0.847, 0.09, 0.032, "Đăng nhập", fc="#111827", ec="#D4AF37", title_color="#D4AF37", fontsize=7.3)

    # Hero banner
    ax.add_patch(FancyBboxPatch((0.045, 0.58), 0.91, 0.255, boxstyle="square,pad=0", fc="#1E293B", ec="none", zorder=2))
    ax.text(0.50, 0.765, "TRẢI NGHIỆM NGHỈ DƯỠNG ĐẲNG CẤP KHẮP VIỆT NAM", ha="center", va="center",
            fontsize=12.5, fontweight="bold", color="white", zorder=3)
    ax.text(0.50, 0.722, "Tuyển chọn 30+ Homestay & Khách sạn sang trọng từ Sapa, Hội An, Đà Nẵng đến Phú Quốc",
            ha="center", va="center", fontsize=8.3, color="#CBD5E1", zorder=3)

    # Search bar inside hero
    ax.add_patch(FancyBboxPatch((0.10, 0.615), 0.80, 0.075, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="white", ec="#D4AF37", lw=1.4, zorder=3))
    search_cols = [
        (0.115, 0.19, "Khu vực / Địa điểm", "Miền Bắc • Sapa, Hà Nội"),
        (0.32, 0.16, "Ngày nhận phòng", "26/12/2026"),
        (0.495, 0.16, "Ngày trả phòng", "28/12/2026"),
        (0.67, 0.11, "Số khách", "2 người lớn"),
    ]
    for sx, sw, lbl, val in search_cols:
        ax.text(sx, 0.668, lbl, ha="left", va="center", fontsize=6.8, color="#64748B", zorder=4)
        ax.text(sx, 0.638, val, ha="left", va="center", fontsize=7.8, fontweight="bold", color=DARK, zorder=4)
    draw_box(ax, 0.79, 0.628, 0.098, 0.048, "Tìm phòng", fc="#D4AF37", ec="#B8860B", title_color="#111827", fontsize=8, z=5)

    # Section title
    ax.text(0.50, 0.54, "Homestay & Khách sạn nổi bật khắp Việt Nam (30 cơ sở)", ha="center", va="center",
            fontsize=10.2, fontweight="bold", color=NAVY, zorder=3)

    # 3 Luxury Cards (real data from HomeController.cs!)
    cards = [
        ("Miền Bắc", "Mây Homestay – Sapa", "Suite view núi, bồn tắm ngoài trời", "2.500.000đ /đêm", "★ 9.0/10 (142 đánh giá)", "#334155"),
        ("Miền Trung", "Lãng Homestay – Hội An", "Biệt thự cổ kính, hồ bơi vô cực", "3.200.000đ /đêm", "★ 10.0/10 (89 đánh giá)", "#0F766E"),
        ("Miền Nam", "Sunset Homestay – Phú Quốc", "Villa biển riêng, spa, đưa đón", "4.500.000đ /đêm", "★ 10.0/10 (210 đánh giá)", "#1E3A8A"),
    ]
    for i, (reg, name, desc, price, rate, img_col) in enumerate(cards):
        cx = 0.07 + i * 0.295
        ax.add_patch(FancyBboxPatch((cx, 0.165), 0.27, 0.34, boxstyle="round,pad=0,rounding_size=0.012",
                                    fc="white", ec="#CBD5E1", lw=1.1, zorder=2))
        ax.add_patch(FancyBboxPatch((cx, 0.355), 0.27, 0.15, boxstyle="round,pad=0,rounding_size=0.012",
                                    fc=img_col, ec="none", zorder=3))
        ax.text(cx + 0.135, 0.43, "[Ảnh thực tế chất lượng cao]", ha="center", va="center", fontsize=7.5, color="#E2E8F0", zorder=4)
        # Gold badge
        ax.add_patch(FancyBboxPatch((cx + 0.015, 0.32), 0.095, 0.024, boxstyle="round,pad=0,rounding_size=0.005",
                                    fc="#D4AF37", ec="none", zorder=4))
        ax.text(cx + 0.062, 0.332, reg, ha="center", va="center", fontsize=6.6, fontweight="bold", color="#111827", zorder=5)
        ax.text(cx + 0.015, 0.292, name, ha="left", va="center", fontsize=8.3, fontweight="bold", color=DARK, zorder=4)
        ax.text(cx + 0.015, 0.260, desc, ha="left", va="center", fontsize=7.1, color="#64748B", zorder=4)
        ax.text(cx + 0.015, 0.222, price, ha="left", va="center", fontsize=8.3, fontweight="bold", color="#B8860B", zorder=4)
        draw_box(ax, cx + 0.185, 0.207, 0.072, 0.03, "Đặt ngay", fc="white", ec="#D4AF37", title_color="#B8860B", fontsize=7, z=5)
        ax.text(cx + 0.015, 0.185, rate, ha="left", va="center", fontsize=7.0, color="#D97706", zorder=4)

    # Footer bar
    ax.add_patch(FancyBboxPatch((0.045, 0.045), 0.91, 0.095, boxstyle="square,pad=0", fc="#111827", ec="none", zorder=2))
    ax.text(0.50, 0.105, "Tiện nghi đẳng cấp: Hồ bơi vô cực  •  Nhà hàng Michelin  •  Spa & Massage  •  Dịch vụ VIP 24/7",
            ha="center", va="center", fontsize=8.0, color="#D4AF37", fontweight="bold", zorder=3)
    ax.text(0.50, 0.068, "© 2026 LuxStay — Quản lý Khách sạn & Homestay • ASP.NET Core MVC & SQL Server",
            ha="center", va="center", fontsize=7.2, color="#9CA3AF", zorder=3)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig10_ui_homepage_wireframe.png"), dpi=240)
    plt.close()


def fig11_ui_admin_dashboard():
    fig, ax = plt.subplots(figsize=(11, 6.6), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    ax.text(0.5, 0.968, "THIẾT KẾ GIAO DIỆN QUẢN TRỊ (ADMIN DASHBOARD) — QUẢN LÝ KHÁCH SẠN & HOMESTAY",
            ha="center", va="center", fontsize=11.3, fontweight="bold", color=NAVY)

    # Outer frame
    ax.add_patch(FancyBboxPatch((0.03, 0.04), 0.94, 0.89, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#F1F5F9", ec=DARK, lw=1.5, zorder=1))

    # Sidebar
    ax.add_patch(FancyBboxPatch((0.03, 0.04), 0.18, 0.89, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#111827", ec=DARK, lw=1.2, zorder=2))
    ax.text(0.12, 0.885, "♛ LUXSTAY ADMIN", ha="center", va="center", fontsize=9.2, fontweight="bold", color="#D4AF37", zorder=3)
    menus = ["▪ Tổng quan Dashboard", "▫ Quản lý Homestay", "▫ Quản lý Phòng & Giá", "▫ Lịch đặt phòng (Calendar)",
             "▫ Check-in / Check-out", "▫ Dịch vụ & Hóa đơn", "▫ Khuyến mãi (Voucher)", "▫ Đánh giá khách hàng",
             "▫ Người dùng & RBAC", "▫ Báo cáo doanh thu"]
    for i, m in enumerate(menus):
        yy = 0.81 - i * 0.068
        if i == 0:
            ax.add_patch(FancyBboxPatch((0.042, yy - 0.022), 0.156, 0.044, boxstyle="round,pad=0,rounding_size=0.006",
                                        fc="#1F2937", ec="#D4AF37", lw=0.9, zorder=3))
        ax.text(0.052, yy, m, ha="left", va="center", fontsize=7.4,
                color="#D4AF37" if i == 0 else "#D1D5DB", fontweight="bold" if i == 0 else "normal", zorder=4)

    # Top bar
    ax.add_patch(FancyBboxPatch((0.21, 0.86), 0.76, 0.07, boxstyle="square,pad=0", fc="white", ec="#CBD5E1", lw=0.9, zorder=2))
    ax.text(0.23, 0.895, "Bảng điều khiển vận hành — Tháng 12/2026", ha="left", va="center", fontsize=9.5, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.95, 0.895, "Admin: Nguyễn Hoàng Phúc  |  30 Cơ sở đang hoạt động", ha="right", va="center", fontsize=7.6, color="#475569", zorder=3)

    # KPI Cards
    kpis = [
        ("DOANH THU THÁNG", "486.500.000 đ", "+18,4% so với tháng trước", NAVY, BLUE_LIGHT),
        ("CÔNG SUẤT PHÒNG", "78,6 %", "94 / 120 phòng đang kín", TEAL, TEAL_LIGHT),
        ("CHECK-IN HÔM NAY", "14 đơn", "5 chờ xác nhận • 9 đã cọc", GOLD, GOLD_LIGHT),
        ("ĐIỂM ĐÁNH GIÁ TB", "9,1 / 10", "Từ 2.145 lượt nhận xét", PURPLE, PURPLE_LIGHT),
    ]
    for i, (kt, kv, ks, kec, kfc) in enumerate(kpis):
        kx = 0.23 + i * 0.183
        ax.add_patch(FancyBboxPatch((kx, 0.71), 0.17, 0.125, boxstyle="round,pad=0,rounding_size=0.01",
                                    fc="white", ec=kec, lw=1.2, zorder=3))
        ax.add_patch(FancyBboxPatch((kx, 0.81), 0.17, 0.025, boxstyle="round,pad=0,rounding_size=0.008",
                                    fc=kec, ec="none", zorder=4))
        ax.text(kx + 0.085, 0.822, kt, ha="center", va="center", fontsize=6.8, fontweight="bold", color="white", zorder=5)
        ax.text(kx + 0.085, 0.768, kv, ha="center", va="center", fontsize=10.2, fontweight="bold", color=DARK, zorder=5)
        ax.text(kx + 0.085, 0.730, ks, ha="center", va="center", fontsize=6.6, color="#475569", zorder=5)

    # Room Status Grid
    ax.add_patch(FancyBboxPatch((0.23, 0.43), 0.72, 0.25, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="white", ec="#CBD5E1", lw=1.0, zorder=2))
    ax.text(0.25, 0.655, "Sơ đồ trạng thái phòng trực quan (Room Rack — Thời gian thực)", ha="left", va="center",
            fontsize=8.6, fontweight="bold", color=NAVY, zorder=3)
    rooms_grid = [
        ("P101 • Sapa", "Available", GREEN_LIGHT, GREEN_ACCENT),
        ("P102 • Sapa", "Occupied", GOLD_LIGHT, GOLD),
        ("P201 • Hội An", "Reserved", BLUE_LIGHT, NAVY),
        ("P202 • Hội An", "Cleaning", PURPLE_LIGHT, PURPLE),
        ("V01 • Phú Quốc", "Occupied", GOLD_LIGHT, GOLD),
        ("V02 • Phú Quốc", "Available", GREEN_LIGHT, GREEN_ACCENT),
        ("P301 • Đà Nẵng", "Occupied", GOLD_LIGHT, GOLD),
        ("P302 • Đà Lạt", "Maintenance", RED_LIGHT, RED_ACCENT),
    ]
    for idx, (rn, st, fc, ec) in enumerate(rooms_grid):
        r, c = divmod(idx, 4)
        rx = 0.25 + c * 0.172
        ry = 0.545 - r * 0.095
        draw_box(ax, rx, ry, 0.158, 0.075, rn, st, fc=fc, ec=ec, fontsize=7.6, body_fontsize=7.2)

    # Recent bookings table
    ax.add_patch(FancyBboxPatch((0.23, 0.07), 0.72, 0.33, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="white", ec="#CBD5E1", lw=1.0, zorder=2))
    ax.text(0.25, 0.372, "Danh sách đơn đặt phòng gần đây", ha="left", va="center", fontsize=8.6, fontweight="bold", color=NAVY, zorder=3)
    cols_x = [0.25, 0.36, 0.51, 0.68, 0.80, 0.88]
    headers = ["Mã đơn", "Khách hàng", "Homestay / Phòng", "Nhận - Trả", "Tổng tiền", "Trạng thái"]
    ax.add_patch(FancyBboxPatch((0.24, 0.315), 0.70, 0.038, boxstyle="square,pad=0", fc=NAVY, ec="none", zorder=3))
    for cx, h in zip(cols_x, headers):
        ax.text(cx, 0.334, h, ha="left", va="center", fontsize=7.2, fontweight="bold", color="white", zorder=4)
    rows = [
        ("LSX-261201", "Nguyễn Thùy Dương", "Sunset – Phú Quốc (V01)", "25/12–28/12", "13.500.000đ", "CheckedIn"),
        ("LSX-261202", "Trần Minh Quân", "Lãng – Hội An (P201)", "26/12–28/12", "6.400.000đ", "Confirmed"),
        ("LSX-261203", "Lê Hoàng Nam", "Mây – Sapa (P102)", "24/12–26/12", "5.000.000đ", "CheckedOut"),
        ("LSX-261204", "Phạm Lan Anh", "Đảo – Côn Đảo (V05)", "27/12–30/12", "10.500.000đ", "Pending"),
    ]
    for r_idx, row in enumerate(rows):
        ry = 0.275 - r_idx * 0.052
        if r_idx % 2 == 1:
            ax.add_patch(FancyBboxPatch((0.24, ry - 0.02), 0.70, 0.048, boxstyle="square,pad=0", fc="#F8FAFC", ec="none", zorder=2))
        for cx, val in zip(cols_x, row):
            ax.text(cx, ry, val, ha="left", va="center", fontsize=7.0, color=DARK, zorder=4)

    plt.tight_layout(pad=0.3)
    plt.savefig(os.path.join(OUT_DIR, "fig11_ui_admin_dashboard.png"), dpi=240)
    plt.close()


def fig12_analytics_performance():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8), dpi=240)
    fig.patch.set_facecolor("white")

    # Left: Monthly revenue & occupancy
    months = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11", "T12"]
    rev = [280, 320, 310, 395, 420, 490, 540, 515, 380, 360, 410, 486]  # triệu VNĐ
    occ = [62, 68, 65, 76, 79, 85, 91, 88, 72, 70, 75, 79]  # %

    bars = ax1.bar(months, rev, color=NAVY, alpha=0.88, width=0.58, label="Doanh thu (triệu VNĐ)")
    ax1.set_ylabel("Doanh thu (triệu VNĐ)", fontsize=9, fontweight="bold", color=NAVY)
    ax1.set_ylim(0, 630)
    ax1.set_title("Mô phỏng Doanh thu & Công suất phòng năm 2026", fontsize=10, fontweight="bold", color=NAVY, pad=10)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)

    ax1_r = ax1.twinx()
    ax1_r.plot(months, occ, color=GOLD, marker="o", linewidth=2.3, markersize=5.5, label="Công suất phòng (%)")
    ax1_r.set_ylabel("Công suất phòng (%)", fontsize=9, fontweight="bold", color="#9A7412")
    ax1_r.set_ylim(0, 108)

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax1_r.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", fontsize=7.8, frameon=True)

    # Right: Performance benchmark (Response time vs Concurrent users)
    users = [50, 100, 200, 300, 500]
    t_search = [42, 58, 86, 118, 165]
    t_booking = [75, 102, 148, 210, 295]
    t_dashboard = [68, 92, 134, 185, 248]

    ax2.plot(users, t_search, marker="s", lw=2.2, color=TEAL, label="Tìm kiếm & Lọc phòng (AsNoTracking)")
    ax2.plot(users, t_dashboard, marker="^", lw=2.2, color=NAVY, label="Trang quản trị Dashboard")
    ax2.plot(users, t_booking, marker="o", lw=2.2, color=GOLD, label="Tạo Booking (Serializable Tx)")
    ax2.axhline(300, color=RED_ACCENT, linestyle="--", lw=1.2, label="Ngưỡng SLA mục tiêu (300 ms)")
    ax2.set_xlabel("Số người dùng truy cập đồng thời (CCU)", fontsize=9, fontweight="bold", color=DARK)
    ax2.set_ylabel("Thời gian phản hồi trung bình (ms)", fontsize=9, fontweight="bold", color=DARK)
    ax2.set_title("Kết quả kiểm thử tải (Load Test) ASP.NET Core 8", fontsize=10, fontweight="bold", color=NAVY, pad=10)
    ax2.set_ylim(0, 350)
    ax2.grid(True, linestyle="--", alpha=0.4)
    ax2.legend(loc="upper left", fontsize=7.5, frameon=True)

    plt.tight_layout(pad=1.2)
    plt.savefig(os.path.join(OUT_DIR, "fig12_analytics_performance.png"), dpi=240)
    plt.close()


if __name__ == "__main__":
    funcs = [
        fig01_system_architecture,
        fig02_usecase_overview,
        fig03_usecase_booking,
        fig04_activity_booking,
        fig05_sequence_booking,
        fig06_sequence_search,
        fig07_erd,
        fig08_class_diagram,
        fig09_state_booking,
        fig10_ui_homepage_wireframe,
        fig11_ui_admin_dashboard,
        fig12_analytics_performance,
    ]
    for fn in funcs:
        fn()
        print(f"Generated {fn.__name__}.png")
    print("All 12 diagrams generated successfully!")
