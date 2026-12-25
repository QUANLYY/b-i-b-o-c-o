#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate 4 additional high-resolution functional UI screen mockups (fig13 - fig16)."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle

OUT_DIR = "/home/antigravity/QUANLYY/b-i-b-o-c-o/report/diagrams"
os.makedirs(OUT_DIR, exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"

NAVY = "#1B365D"
DARK = "#1F2937"
GOLD = "#D4AF37"
GOLD_DARK = "#9A7412"
GOLD_LIGHT = "#FDF6E3"
BLUE_LIGHT = "#EBF3FA"
TEAL = "#0F766E"
TEAL_LIGHT = "#E6F4F1"
RED = "#B91C1C"
RED_LIGHT = "#FEE2E2"
GREEN = "#15803D"
GREEN_LIGHT = "#DCFCE7"
GRAY_BG = "#F8FAFC"
BORDER = "#CBD5E1"


def browser_frame(ax, title, url):
    ax.text(0.5, 0.97, title, ha="center", va="center", fontsize=11.3, fontweight="bold", color=NAVY)
    ax.add_patch(FancyBboxPatch((0.03, 0.03), 0.94, 0.905, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#FFFFFF", ec=DARK, lw=1.5, zorder=1))
    ax.add_patch(FancyBboxPatch((0.03, 0.895), 0.94, 0.040, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#E2E8F0", ec=DARK, lw=1.1, zorder=2))
    for i, c in enumerate(["#EF4444", "#F59E0B", "#22C55E"]):
        ax.add_patch(Circle((0.06 + i * 0.020, 0.915), 0.0065, fc=c, ec="none", zorder=3))
    ax.add_patch(FancyBboxPatch((0.14, 0.903), 0.72, 0.024, boxstyle="round,pad=0,rounding_size=0.006",
                                fc="white", ec=BORDER, lw=0.8, zorder=3))
    ax.text(0.50, 0.915, url, ha="center", va="center", fontsize=7.3, color="#475569", zorder=4)
    # Navbar
    ax.add_patch(FancyBboxPatch((0.033, 0.842), 0.934, 0.048, boxstyle="square,pad=0", fc="#111827", ec="none", zorder=2))
    ax.text(0.06, 0.866, "♛ LuxStay HMS", ha="left", va="center", fontsize=10.5, fontweight="bold", color=GOLD, zorder=3)


def btn(ax, x, y, w, h, text, fc=GOLD, ec=GOLD_DARK, tc="#111827", fs=7.8, z=5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.008",
                                fc=fc, ec=ec, lw=1.1, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, fontweight="bold", color=tc, zorder=z + 1)


def fig13_ui_room_detail_booking():
    fig, ax = plt.subplots(figsize=(11, 6.8), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    browser_frame(ax, "KHUNG GIAO DIỆN CHI TIẾT PHÒNG / HOMESTAY & BIỂU MẪU ĐẶT PHÒNG",
                  "https://luxstay.vn/Homestay/Details/3  —  Sunset Homestay & Villa – Phú Quốc")
    ax.text(0.94, 0.866, "Xin chào, Nguyễn Hoàng Phúc  |  Đơn của tôi", ha="right", va="center", fontsize=7.5, color="#E5E7EB", zorder=3)

    # Left column: Gallery + Info + Amenities + Room Types
    ax.add_patch(FancyBboxPatch((0.055, 0.56), 0.52, 0.25, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="#1E3A8A", ec=NAVY, lw=1.0, zorder=2))
    ax.text(0.315, 0.695, "[Thư viện ảnh độ phân giải cao — Sunset Villa Phú Quốc]\nHồ bơi vô cực hướng biển • Bãi biển riêng • 3 Phòng ngủ",
            ha="center", va="center", fontsize=8.3, color="#E2E8F0", zorder=3)
    # 3 thumbnails
    for i, lbl in enumerate(["Phòng khách", "Hồ bơi riêng", "Phòng ngủ Master"]):
        ax.add_patch(FancyBboxPatch((0.065 + i * 0.168, 0.57), 0.155, 0.048, boxstyle="round,pad=0,rounding_size=0.006",
                                    fc="#334155", ec=GOLD, lw=0.8, zorder=3))
        ax.text(0.065 + i * 0.168 + 0.077, 0.594, lbl, ha="center", va="center", fontsize=6.8, color="white", zorder=4)

    ax.text(0.055, 0.525, "Sunset Homestay & Villa – Phú Quốc", ha="left", va="center", fontsize=11, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.055, 0.492, "★ 9.8/10 (210 đánh giá xác thực)   •   Khu vực: Miền Nam   •   Loại hình: Villa & Boutique Hotel",
            ha="left", va="center", fontsize=7.5, color="#475569", zorder=3)

    # Amenities chips
    ax.text(0.055, 0.448, "Tiện nghi nổi bật:", ha="left", va="center", fontsize=8.3, fontweight="bold", color=DARK, zorder=3)
    chips = ["Hồ bơi vô cực", "Bãi biển riêng", "Spa & Massage", "Đưa đón sân bay", "Wi-Fi tốc độ cao", "Ăn sáng Buffet"]
    for i, ch in enumerate(chips):
        r, c = divmod(i, 3)
        cx = 0.055 + c * 0.175
        cy = 0.392 - r * 0.046
        ax.add_patch(FancyBboxPatch((cx, cy), 0.162, 0.034, boxstyle="round,pad=0,rounding_size=0.006",
                                    fc=BLUE_LIGHT, ec="#93C5FD", lw=0.8, zorder=2))
        ax.text(cx + 0.081, cy + 0.017, "✓ " + ch, ha="center", va="center", fontsize=7.0, color=NAVY, zorder=3)

    # Room type selection table
    ax.text(0.055, 0.305, "Chọn Hạng phòng & Số phòng trống:", ha="left", va="center", fontsize=8.5, fontweight="bold", color=NAVY, zorder=3)
    room_rows = [
        ("Deluxe Ocean View (P201)", "2 khách • 42m²", "2.800.000đ/đêm", "Còn trống", False),
        ("Private Pool Villa 2PN (V01)", "4 khách • 95m²", "4.500.000đ/đêm", "Đang chọn ✓", True),
        ("Presidential Suite (S301)", "6 khách • 140m²", "6.200.000đ/đêm", "Còn trống", False),
    ]
    for i, (rn, spec, pr, st, sel) in enumerate(room_rows):
        ry = 0.228 - i * 0.075
        ax.add_patch(FancyBboxPatch((0.055, ry), 0.52, 0.062, boxstyle="round,pad=0,rounding_size=0.008",
                                    fc=GOLD_LIGHT if sel else "white", ec=GOLD if sel else BORDER, lw=1.4 if sel else 0.9, zorder=2))
        ax.text(0.07, ry + 0.040, rn, ha="left", va="center", fontsize=8.0, fontweight="bold", color=DARK, zorder=3)
        ax.text(0.07, ry + 0.017, spec, ha="left", va="center", fontsize=7.0, color="#64748B", zorder=3)
        ax.text(0.41, ry + 0.031, pr, ha="right", va="center", fontsize=8.0, fontweight="bold", color=GOLD_DARK, zorder=3)
        btn(ax, 0.43, ry + 0.014, 0.13, 0.034, st, fc=GOLD if sel else BLUE_LIGHT, ec=GOLD_DARK if sel else NAVY,
            tc="#111827" if sel else NAVY, fs=7.0)

    # Right column: Booking summary card
    ax.add_patch(FancyBboxPatch((0.60, 0.065), 0.345, 0.745, boxstyle="round,pad=0,rounding_size=0.012",
                                fc=GRAY_BG, ec=NAVY, lw=1.4, zorder=2))
    ax.add_patch(FancyBboxPatch((0.60, 0.755), 0.345, 0.055, boxstyle="round,pad=0,rounding_size=0.012",
                                fc=NAVY, ec=NAVY, lw=1.0, zorder=3))
    ax.text(0.772, 0.782, "BIỂU MẪU ĐẶT PHÒNG TRỰC TUYẾN", ha="center", va="center", fontsize=8.5, fontweight="bold", color="white", zorder=4)

    fields = [
        ("Ngày nhận phòng (Check-in):", "26/12/2026 (Thứ Bảy)"),
        ("Ngày trả phòng (Check-out):", "28/12/2026 (2 đêm)"),
        ("Phòng đã chọn:", "V01 — Private Pool Villa 2PN"),
        ("Số lượng khách:", "4 người lớn (Tối đa 4)"),
    ]
    for i, (fl, fv) in enumerate(fields):
        fy = 0.715 - i * 0.068
        ax.text(0.62, fy + 0.018, fl, ha="left", va="center", fontsize=7.0, color="#475569", zorder=3)
        ax.add_patch(FancyBboxPatch((0.62, fy - 0.024), 0.305, 0.032, boxstyle="round,pad=0,rounding_size=0.005",
                                    fc="white", ec=BORDER, lw=0.9, zorder=3))
        ax.text(0.632, fy - 0.008, fv, ha="left", va="center", fontsize=7.5, fontweight="bold", color=DARK, zorder=4)

    # Add-on services
    ax.text(0.62, 0.455, "Dịch vụ bổ sung:", ha="left", va="center", fontsize=7.5, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.62, 0.422, "☑ Đưa đón sân bay khứ hồi (+400.000đ)", ha="left", va="center", fontsize=7.2, color=TEAL, zorder=3)
    ax.text(0.62, 0.392, "☑ Gói Spa thư giãn cặp đôi (+800.000đ)", ha="left", va="center", fontsize=7.2, color=TEAL, zorder=3)
    ax.text(0.62, 0.362, "☐ Tiệc BBQ hải sản sân vườn (+1.200.000đ)", ha="left", va="center", fontsize=7.2, color="#64748B", zorder=3)

    # Voucher
    ax.text(0.62, 0.320, "Mã khuyến mãi (Voucher):", ha="left", va="center", fontsize=7.2, fontweight="bold", color=DARK, zorder=3)
    ax.add_patch(FancyBboxPatch((0.62, 0.274), 0.20, 0.034, boxstyle="round,pad=0,rounding_size=0.005",
                                fc="white", ec=GREEN, lw=1.0, zorder=3))
    ax.text(0.632, 0.291, "LUXSTAY15 (-15%)", ha="left", va="center", fontsize=7.5, fontweight="bold", color=GREEN, zorder=4)
    btn(ax, 0.83, 0.274, 0.095, 0.034, "Áp dụng", fc=TEAL, ec=TEAL, tc="white", fs=7.2)

    # Price summary
    ax.plot([0.62, 0.925], [0.255, 0.255], color=BORDER, lw=1.0, zorder=3)
    summary = [
        ("Tiền phòng (2 đêm × 4.500.000đ):", "9.000.000đ", DARK),
        ("Dịch vụ bổ sung (2 mục):", "1.200.000đ", DARK),
        ("Giảm giá Voucher (LUXSTAY15):", "-1.350.000đ", GREEN),
        ("Thuế GTGT (VAT 8%):", "708.000đ", DARK),
    ]
    for i, (sl, sv, sc) in enumerate(summary):
        sy = 0.232 - i * 0.028
        ax.text(0.62, sy, sl, ha="left", va="center", fontsize=7.0, color="#475569", zorder=3)
        ax.text(0.925, sy, sv, ha="right", va="center", fontsize=7.2, fontweight="bold", color=sc, zorder=3)

    ax.plot([0.62, 0.925], [0.132, 0.132], color=NAVY, lw=1.2, zorder=3)
    ax.text(0.62, 0.108, "TỔNG THANH TOÁN:", ha="left", va="center", fontsize=8.3, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.925, 0.108, "9.558.000đ", ha="right", va="center", fontsize=9.8, fontweight="bold", color=RED, zorder=3)

    btn(ax, 0.62, 0.072, 0.305, 0.025, "", fc="none", ec="none", z=1)
    btn(ax, 0.62, 0.072, 0.305, 0.025, "", fc="none", ec="none", z=1)
    # Place confirm button neatly below total
    ax.add_patch(FancyBboxPatch((0.62, 0.070), 0.305, 0.025, boxstyle="round,pad=0,rounding_size=0.006",
                                fc=GOLD, ec=GOLD_DARK, lw=1.1, zorder=4))
    ax.text(0.772, 0.0825, "XÁC NHẬN ĐẶT PHÒNG (GIỮ CHỖ TỨC THÌ)", ha="center", va="center",
            fontsize=7.3, fontweight="bold", color="#111827", zorder=5)

    plt.tight_layout(pad=0.25)
    plt.savefig(os.path.join(OUT_DIR, "fig13_ui_room_detail_booking.png"), dpi=240)
    plt.close()


def fig14_ui_checkin_checkout_invoice():
    fig, ax = plt.subplots(figsize=(11, 6.5), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    browser_frame(ax, "KHUNG GIAO DIỆN LỄ TÂN — CHECK-IN / CHECK-OUT & XUẤT HÓA ĐƠN ĐIỆN TỬ",
                  "https://luxstay.vn/Admin/BookingDetail/LSX-261201  —  Nghiệp vụ Lễ tân & Tất toán")
    ax.text(0.94, 0.866, "Lễ tân: Trần Thị Minh  |  Ca trực sáng", ha="right", va="center", fontsize=7.5, color="#E5E7EB", zorder=3)

    # Top booking status stepper
    steps = ["1. Pending\n(Đã đặt)", "2. Confirmed\n(Đã cọc 30%)", "3. CheckedIn\n(Đang lưu trú)", "4. CheckedOut\n(Chờ tất toán)", "5. Completed\n(Hoàn tất)"]
    for i, st in enumerate(steps):
        sx = 0.055 + i * 0.182
        done = i <= 2
        curr = i == 3
        fc = GREEN_LIGHT if done else (GOLD_LIGHT if curr else GRAY_BG)
        ec = GREEN if done else (GOLD_DARK if curr else BORDER)
        ax.add_patch(FancyBboxPatch((sx, 0.745), 0.165, 0.072, boxstyle="round,pad=0,rounding_size=0.008",
                                    fc=fc, ec=ec, lw=1.3 if curr else 1.0, zorder=2))
        ax.text(sx + 0.082, 0.781, st, ha="center", va="center", fontsize=7.2, fontweight="bold",
                color=GREEN if done else (GOLD_DARK if curr else "#64748B"), zorder=3)

    # Left panel: Guest & Check-in/Check-out controls
    ax.add_patch(FancyBboxPatch((0.055, 0.07), 0.43, 0.645, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="white", ec=NAVY, lw=1.2, zorder=2))
    ax.add_patch(FancyBboxPatch((0.055, 0.665), 0.43, 0.050, boxstyle="round,pad=0,rounding_size=0.01",
                                fc=NAVY, ec=NAVY, lw=1.0, zorder=3))
    ax.text(0.27, 0.690, "HỒ SƠ LƯU TRÚ & GHI NHẬN DỊCH VỤ", ha="center", va="center", fontsize=8.3, fontweight="bold", color="white", zorder=4)

    info = [
        ("Mã đặt phòng:", "LSX-261201  (Phòng V01 — Sunset Phú Quốc)"),
        ("Khách hàng:", "Nguyễn Thùy Dương  |  SĐT: 0912.345.678"),
        ("CCCD / Hộ chiếu:", "080199004521 (Đã đối chiếu Check-in)"),
        ("Check-in thực tế:", "25/12/2026 lúc 14:10  (Dự kiến: 14:00)"),
        ("Check-out dự kiến:", "28/12/2026 lúc 12:00  (3 đêm lưu trú)"),
        ("Trạng thái phòng:", "Occupied → Sẽ chuyển sang Cleaning"),
    ]
    for i, (k, v) in enumerate(info):
        yy = 0.632 - i * 0.044
        ax.text(0.072, yy, k, ha="left", va="center", fontsize=7.4, fontweight="bold", color=NAVY, zorder=3)
        ax.text(0.215, yy, v, ha="left", va="center", fontsize=7.3, color=DARK, zorder=3)

    ax.plot([0.07, 0.47], [0.368, 0.368], color=BORDER, lw=1.0, zorder=3)
    ax.text(0.072, 0.342, "Thêm dịch vụ phát sinh tại quầy:", ha="left", va="center", fontsize=8.0, fontweight="bold", color=TEAL, zorder=3)
    ax.add_patch(FancyBboxPatch((0.072, 0.285), 0.24, 0.038, boxstyle="round,pad=0,rounding_size=0.005",
                                fc=GRAY_BG, ec=BORDER, lw=0.9, zorder=3))
    ax.text(0.082, 0.304, "Minibar / Giặt ủi / Thuê xe máy ▾", ha="left", va="center", fontsize=7.2, color=DARK, zorder=4)
    ax.add_patch(FancyBboxPatch((0.322, 0.285), 0.055, 0.038, boxstyle="round,pad=0,rounding_size=0.005",
                                fc="white", ec=BORDER, lw=0.9, zorder=3))
    ax.text(0.349, 0.304, "SL: 2", ha="center", va="center", fontsize=7.2, color=DARK, zorder=4)
    btn(ax, 0.386, 0.285, 0.082, 0.038, "+ Thêm", fc=TEAL, ec=TEAL, tc="white", fs=7.3)

    # Action buttons
    ax.text(0.072, 0.232, "Thao tác nghiệp vụ Lễ tân:", ha="left", va="center", fontsize=8.0, fontweight="bold", color=NAVY, zorder=3)
    btn(ax, 0.072, 0.165, 0.19, 0.045, "✓ Đã Check-in", fc=GREEN_LIGHT, ec=GREEN, tc=GREEN, fs=7.8)
    btn(ax, 0.278, 0.165, 0.19, 0.045, "Chuyển phòng (Đổi)", fc=BLUE_LIGHT, ec=NAVY, tc=NAVY, fs=7.8)
    btn(ax, 0.072, 0.095, 0.396, 0.050, "XÁC NHẬN CHECK-OUT & TẤT TOÁN HÓA ĐƠN", fc=GOLD, ec=GOLD_DARK, tc="#111827", fs=8.2)

    # Right panel: Electronic Invoice Preview
    ax.add_patch(FancyBboxPatch((0.515, 0.07), 0.43, 0.645, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="#FFFDF7", ec=GOLD_DARK, lw=1.3, zorder=2))
    ax.text(0.73, 0.680, "HÓA ĐƠN GIÁ TRỊ GIA TĂNG ĐIỆN TỬ", ha="center", va="center", fontsize=9.0, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.73, 0.648, "Số HĐ: INV-2026-000125   |   Ngày xuất: 28/12/2026", ha="center", va="center", fontsize=7.2, color="#475569", zorder=3)

    # Invoice table
    ax.add_patch(FancyBboxPatch((0.535, 0.585), 0.39, 0.038, boxstyle="square,pad=0", fc=NAVY, ec="none", zorder=3))
    for cx, h in [(0.545, "Khoản mục"), (0.735, "SL"), (0.815, "Đơn giá"), (0.915, "Thành tiền")]:
        ax.text(cx, 0.604, h, ha="left" if cx < 0.7 else "right", va="center", fontsize=7.0, fontweight="bold", color="white", zorder=4)

    inv_rows = [
        ("Tiền phòng Villa V01 (3 đêm)", "3", "4.500.000", "13.500.000"),
        ("Đưa đón sân bay khứ hồi", "1", "400.000", "400.000"),
        ("Gói Spa thư giãn cặp đôi", "1", "800.000", "800.000"),
        ("Minibar & Nước suối", "2", "150.000", "300.000"),
    ]
    for i, (nm, q, up, st) in enumerate(inv_rows):
        ry = 0.555 - i * 0.044
        ax.text(0.545, ry, nm, ha="left", va="center", fontsize=7.1, color=DARK, zorder=3)
        ax.text(0.735, ry, q, ha="right", va="center", fontsize=7.1, color=DARK, zorder=3)
        ax.text(0.815, ry, up, ha="right", va="center", fontsize=7.1, color=DARK, zorder=3)
        ax.text(0.915, ry, st, ha="right", va="center", fontsize=7.1, fontweight="bold", color=DARK, zorder=3)
        ax.plot([0.535, 0.925], [ry - 0.020, ry - 0.020], color="#E2E8F0", lw=0.7, zorder=2)

    totals = [
        ("Cộng tiền hàng (Phòng + Dịch vụ):", "15.000.000 đ", DARK),
        ("Khấu trừ khuyến mãi (LUXSTAY10):", "-1.350.000 đ", GREEN),
        ("Thuế GTGT (VAT 8%):", "1.092.000 đ", DARK),
        ("Đã đặt cọc trước (30%):", "-4.422.600 đ", TEAL),
    ]
    for i, (tl, tv, tc) in enumerate(totals):
        ty = 0.365 - i * 0.036
        ax.text(0.545, ty, tl, ha="left", va="center", fontsize=7.3, color="#475569", zorder=3)
        ax.text(0.915, ty, tv, ha="right", va="center", fontsize=7.5, fontweight="bold", color=tc, zorder=3)

    ax.plot([0.535, 0.925], [0.222, 0.222], color=NAVY, lw=1.3, zorder=3)
    ax.text(0.545, 0.192, "CÒN PHẢI THU KHI CHECK-OUT:", ha="left", va="center", fontsize=8.2, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.915, 0.192, "10.319.400 đ", ha="right", va="center", fontsize=10.2, fontweight="bold", color=RED, zorder=3)

    btn(ax, 0.545, 0.095, 0.18, 0.048, "Xuất hóa đơn PDF", fc=NAVY, ec=NAVY, tc="white", fs=7.6)
    btn(ax, 0.740, 0.095, 0.18, 0.048, "Gửi Email khách", fc=TEAL, ec=TEAL, tc="white", fs=7.6)

    plt.tight_layout(pad=0.25)
    plt.savefig(os.path.join(OUT_DIR, "fig14_ui_checkin_checkout_invoice.png"), dpi=240)
    plt.close()


def fig15_ui_customer_bookings_review():
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    browser_frame(ax, "KHUNG GIAO DIỆN KHÁCH HÀNG — LỊCH SỬ ĐẶT PHÒNG, HỦY PHÒNG & ĐÁNH GIÁ SAO",
                  "https://luxstay.vn/Booking/MyBookings  —  Quản lý đơn đặt phòng cá nhân")
    ax.text(0.94, 0.866, "Tài khoản: Nguyễn Hoàng Phúc (Customer)", ha="right", va="center", fontsize=7.5, color="#E5E7EB", zorder=3)

    # Filter tabs
    tabs = [("Tất cả (4)", True), ("Sắp tới (1)", False), ("Đã hoàn tất (2)", False), ("Đã hủy (1)", False)]
    for i, (t, act) in enumerate(tabs):
        btn(ax, 0.055 + i * 0.145, 0.775, 0.132, 0.040, t, fc=NAVY if act else GRAY_BG,
            ec=NAVY if act else BORDER, tc="white" if act else DARK, fs=7.5)

    # Booking card 1: Upcoming (can cancel)
    ax.add_patch(FancyBboxPatch((0.055, 0.545), 0.89, 0.20, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="white", ec=NAVY, lw=1.2, zorder=2))
    ax.add_patch(FancyBboxPatch((0.072, 0.568), 0.17, 0.154, boxstyle="round,pad=0,rounding_size=0.008",
                                fc="#0F766E", ec="none", zorder=3))
    ax.text(0.157, 0.645, "Lãng Homestay\nHội An", ha="center", va="center", fontsize=8.0, fontweight="bold", color="white", zorder=4)
    ax.text(0.265, 0.708, "Mã đơn: LSX-261202  •  Lãng Homestay – Hội An (Phòng P201)", ha="left", va="center", fontsize=8.8, fontweight="bold", color=NAVY, zorder=3)
    ax.text(0.265, 0.665, "Nhận phòng: 26/12/2026  →  Trả phòng: 28/12/2026 (2 đêm, 2 khách)", ha="left", va="center", fontsize=7.6, color="#475569", zorder=3)
    ax.text(0.265, 0.622, "Tổng thanh toán: 6.400.000đ  •  Trạng thái: ĐÃ XÁC NHẬN (Confirmed)", ha="left", va="center", fontsize=7.8, fontweight="bold", color=TEAL, zorder=3)
    ax.text(0.265, 0.580, "Chính sách hủy: Miễn phí hủy trước 48 giờ so với giờ nhận phòng.", ha="left", va="center", fontsize=7.0, color="#64748B", zorder=3)
    btn(ax, 0.775, 0.662, 0.15, 0.044, "Xem hóa đơn", fc=BLUE_LIGHT, ec=NAVY, tc=NAVY, fs=7.5)
    btn(ax, 0.775, 0.592, 0.15, 0.044, "Hủy đặt phòng", fc=RED_LIGHT, ec=RED, tc=RED, fs=7.5)

    # Booking card 2: Completed + Inline Review Form
    ax.add_patch(FancyBboxPatch((0.055, 0.08), 0.89, 0.435, boxstyle="round,pad=0,rounding_size=0.01",
                                fc="#FFFDF7", ec=GOLD_DARK, lw=1.3, zorder=2))
    ax.text(0.075, 0.482, "Mã đơn: LSX-261118  •  Mây Homestay – Sa Pa (Suite Núi P102)   —   TRẠNG THÁI: ĐÃ HOÀN TẤT (CheckedOut)",
            ha="left", va="center", fontsize=8.5, fontweight="bold", color=GREEN, zorder=3)
    ax.text(0.075, 0.445, "Thời gian lưu trú: 18/11/2026 – 20/11/2026 (2 đêm)   •   Đã thanh toán đủ: 5.400.000đ",
            ha="left", va="center", fontsize=7.5, color="#475569", zorder=3)

    ax.add_patch(FancyBboxPatch((0.075, 0.105), 0.85, 0.315, boxstyle="round,pad=0,rounding_size=0.008",
                                fc="white", ec=BORDER, lw=1.0, zorder=3))
    ax.text(0.095, 0.388, "VIẾT ĐÁNH GIÁ XÁC THỰC (Chỉ dành cho khách hàng đã hoàn tất lưu trú)", ha="left", va="center",
            fontsize=8.2, fontweight="bold", color=NAVY, zorder=4)
    ax.text(0.095, 0.345, "Điểm xếp hạng của bạn (1 – 10):   ★ ★ ★ ★ ★ ★ ★ ★ ★ ☆   9 / 10 (Tuyệt vời)",
            ha="left", va="center", fontsize=8.2, fontweight="bold", color=GOLD_DARK, zorder=4)
    ax.text(0.095, 0.302, "Nhận xét chi tiết:", ha="left", va="center", fontsize=7.5, fontweight="bold", color=DARK, zorder=4)
    ax.add_patch(FancyBboxPatch((0.095, 0.178), 0.81, 0.105, boxstyle="round,pad=0,rounding_size=0.006",
                                fc=GRAY_BG, ec=BORDER, lw=0.9, zorder=4))
    ax.text(0.11, 0.250, "Phòng sạch sẽ, view thung lũng Sa Pa cực đẹp vào buổi sáng. Lễ tân hỗ trợ nhận phòng nhanh,\n"
                         "bữa sáng đặc sản vùng cao rất ngon. Chắc chắn sẽ quay lại cùng gia đình!",
            ha="left", va="top", fontsize=7.5, color=DARK, zorder=5, linespacing=1.4)
    btn(ax, 0.725, 0.120, 0.18, 0.044, "Gửi đánh giá ngay", fc=GOLD, ec=GOLD_DARK, tc="#111827", fs=7.8)

    plt.tight_layout(pad=0.25)
    plt.savefig(os.path.join(OUT_DIR, "fig15_ui_customer_bookings_review.png"), dpi=240)
    plt.close()


def fig16_ui_login_register_rbac():
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=240)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.patch.set_facecolor("white")

    browser_frame(ax, "KHUNG GIAO DIỆN XÁC THỰC TÀI KHOẢN & QUẢN LÝ PHÂN QUYỀN (RBAC)",
                  "https://luxstay.vn/Auth/Login  &  /Admin/Users  —  Bảo mật & Phân quyền hệ thống")
    ax.text(0.94, 0.866, "Chuẩn bảo mật Cookie HttpOnly + PBKDF2 Hashing", ha="right", va="center", fontsize=7.3, color="#E5E7EB", zorder=3)

    # Left: Login & Register Box
    ax.add_patch(FancyBboxPatch((0.055, 0.08), 0.37, 0.73, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="#111827", ec=GOLD, lw=1.4, zorder=2))
    ax.text(0.24, 0.755, "♛ ĐĂNG NHẬP HỆ THỐNG", ha="center", va="center", fontsize=9.8, fontweight="bold", color=GOLD, zorder=3)
    ax.text(0.24, 0.715, "Trải nghiệm đặt phòng & quản trị LuxStay", ha="center", va="center", fontsize=7.2, color="#CBD5E1", zorder=3)

    for i, (lbl, val) in enumerate([("Địa chỉ Email:", "sinhvien@dla.edu.vn"), ("Mật khẩu:", "••••••••••••")]):
        yy = 0.640 - i * 0.115
        ax.text(0.085, yy + 0.025, lbl, ha="left", va="center", fontsize=7.5, color="#E5E7EB", zorder=3)
        ax.add_patch(FancyBboxPatch((0.085, yy - 0.032), 0.31, 0.044, boxstyle="round,pad=0,rounding_size=0.006",
                                    fc="#1F2937", ec="#4B5563", lw=1.0, zorder=3))
        ax.text(0.10, yy - 0.010, val, ha="left", va="center", fontsize=8.0, color="white", zorder=4)

    ax.text(0.085, 0.455, "☑ Ghi nhớ đăng nhập (12 giờ)", ha="left", va="center", fontsize=7.2, color="#CBD5E1", zorder=3)
    ax.text(0.395, 0.455, "Quên mật khẩu?", ha="right", va="center", fontsize=7.2, color=GOLD, zorder=3)
    btn(ax, 0.085, 0.375, 0.31, 0.052, "ĐĂNG NHẬP", fc=GOLD, ec=GOLD_DARK, tc="#111827", fs=8.5)
    ax.text(0.24, 0.325, "Chưa có tài khoản? Đăng ký khách hàng mới →", ha="center", va="center", fontsize=7.2, color=GOLD, zorder=3)

    ax.add_patch(FancyBboxPatch((0.085, 0.115), 0.31, 0.165, boxstyle="round,pad=0,rounding_size=0.008",
                                fc="#1F2937", ec="#374151", lw=0.9, zorder=3))
    ax.text(0.24, 0.252, "Cơ chế bảo vệ phiên đăng nhập:", ha="center", va="center", fontsize=7.4, fontweight="bold", color=GOLD, zorder=4)
    ax.text(0.10, 0.215, "• Mật khẩu băm PBKDF2-HMAC-SHA256\n• Anti-Forgery Token chống CSRF\n• Tự động chuyển hướng theo Role\n• Khóa tài khoản khi vi phạm",
            ha="left", va="top", fontsize=6.9, color="#D1D5DB", linespacing=1.45, zorder=4)

    # Right: Admin User & Role Management (RBAC)
    ax.add_patch(FancyBboxPatch((0.455, 0.08), 0.49, 0.73, boxstyle="round,pad=0,rounding_size=0.012",
                                fc="white", ec=NAVY, lw=1.3, zorder=2))
    ax.add_patch(FancyBboxPatch((0.455, 0.755), 0.49, 0.055, boxstyle="round,pad=0,rounding_size=0.012",
                                fc=NAVY, ec=NAVY, lw=1.0, zorder=3))
    ax.text(0.70, 0.782, "QUẢN LÝ NGƯỜI DÙNG & PHÂN QUYỀN (RBAC)", ha="center", va="center", fontsize=8.6, fontweight="bold", color="white", zorder=4)

    # RBAC matrix summary
    ax.add_patch(FancyBboxPatch((0.475, 0.675), 0.45, 0.042, boxstyle="square,pad=0", fc=NAVY, ec="none", zorder=3))
    cols = [(0.485, "Họ tên / Email"), (0.675, "Vai trò"), (0.775, "Trạng thái"), (0.865, "Thao tác")]
    for cx, h in cols:
        ax.text(cx, 0.696, h, ha="left", va="center", fontsize=7.2, fontweight="bold", color="white", zorder=4)

    users = [
        ("Nguyễn Hoàng Phúc\nadmin@luxstay.vn", "Admin", "Hoạt động", GREEN, "Phân quyền"),
        ("Thành viên 2 (Đồng tác giả)\nhost@luxstay.vn", "Host / QL", "Hoạt động", GREEN, "Phân quyền"),
        ("Trần Thị Minh\nletan01@luxstay.vn", "Staff", "Hoạt động", GREEN, "Chỉnh sửa"),
        ("Lê Hoàng Nam\nnam.le@gmail.com", "Customer", "Hoạt động", GREEN, "Khóa TK"),
        ("Tài khoản vi phạm\nspam01@test.vn", "Customer", "Đã khóa", RED, "Mở khóa"),
    ]
    for i, (u, role, st, st_col, act) in enumerate(users):
        ry = 0.625 - i * 0.095
        if i % 2 == 1:
            ax.add_patch(FancyBboxPatch((0.475, ry - 0.038), 0.45, 0.084, boxstyle="square,pad=0", fc=GRAY_BG, ec="none", zorder=2))
        ax.text(0.485, ry, u, ha="left", va="center", fontsize=7.0, color=DARK, zorder=3)
        ax.add_patch(FancyBboxPatch((0.670, ry - 0.018), 0.088, 0.036, boxstyle="round,pad=0,rounding_size=0.005",
                                    fc=BLUE_LIGHT, ec=NAVY, lw=0.7, zorder=3))
        ax.text(0.714, ry, role, ha="center", va="center", fontsize=6.9, fontweight="bold", color=NAVY, zorder=4)
        ax.text(0.775, ry, "● " + st, ha="left", va="center", fontsize=7.0, fontweight="bold", color=st_col, zorder=3)
        btn(ax, 0.858, ry - 0.018, 0.062, 0.036, act, fc=GRAY_BG, ec=BORDER, tc=DARK, fs=6.4)

    ax.add_patch(FancyBboxPatch((0.475, 0.105), 0.45, 0.075, boxstyle="round,pad=0,rounding_size=0.008",
                                fc=TEAL_LIGHT, ec=TEAL, lw=0.9, zorder=3))
    ax.text(0.70, 0.142, "Quy tắc phân quyền 4 cấp: Guest (Tìm kiếm) < Customer (Đặt phòng, Đánh giá)\n< Staff/Host (Check-in/Out, Room Rack) < Admin (Toàn quyền hệ thống & Báo cáo)",
            ha="center", va="center", fontsize=7.0, color=TEAL, fontweight="bold", zorder=4)

    plt.tight_layout(pad=0.25)
    plt.savefig(os.path.join(OUT_DIR, "fig16_ui_login_register_rbac.png"), dpi=240)
    plt.close()


if __name__ == "__main__":
    for fn in [
        fig13_ui_room_detail_booking,
        fig14_ui_checkin_checkout_invoice,
        fig15_ui_customer_bookings_review,
        fig16_ui_login_register_rbac,
    ]:
        fn()
        print(f"Generated {fn.__name__}.png")
    print("All 4 additional UI screen mockups generated!")
