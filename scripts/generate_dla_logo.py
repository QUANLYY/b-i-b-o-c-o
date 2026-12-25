#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate a crisp, official-style circular emblem for Long An University of Economics and Industry (DLA)."""

import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, Polygon, FancyBboxPatch

OUT_PATH = "/home/antigravity/QUANLYY/b-i-b-o-c-o/report/diagrams/logo_dla.png"
os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"


def generate_dla_logo():
    fig, ax = plt.subplots(figsize=(3.2, 3.2), dpi=300)
    ax.set_xlim(-1.15, 1.15)
    ax.set_ylim(-1.15, 1.15)
    ax.set_aspect("equal")
    ax.axis("off")
    fig.patch.set_alpha(0.0)
    ax.patch.set_alpha(0.0)

    NAVY = "#123C73"
    BLUE = "#1D5CA8"
    GOLD = "#D4AF37"
    RED = "#C81E1E"

    # Outer double circular seal
    ax.add_patch(Circle((0, 0), 1.05, fc=NAVY, ec=GOLD, lw=3.0, zorder=1))
    ax.add_patch(Circle((0, 0), 0.98, fc="none", ec=GOLD, lw=1.2, zorder=2))
    ax.add_patch(Circle((0, 0), 0.72, fc="#FFFFFF", ec=GOLD, lw=2.0, zorder=3))
    ax.add_patch(Circle((0, 0), 0.67, fc="#F0F6FC", ec=BLUE, lw=1.0, zorder=4))

    # Open book + gear silhouette in center (Economics & Industry + Education)
    # Stylized golden gear arc behind book
    angles = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    for ang in angles:
        x1, y1 = 0.42 * np.cos(ang), 0.42 * np.sin(ang) + 0.04
        x2, y2 = 0.50 * np.cos(ang), 0.50 * np.sin(ang) + 0.04
        ax.plot([x1, x2], [y1, y2], color=GOLD, lw=4.0, solid_capstyle="butt", zorder=5)
    ax.add_patch(Circle((0, 0.04), 0.43, fc="#FFFFFF", ec=GOLD, lw=2.2, zorder=6))

    # Open book pages
    left_page = Polygon([[-0.34, -0.10], [-0.02, -0.18], [-0.02, 0.08], [-0.30, 0.14]],
                        fc=BLUE, ec=NAVY, lw=1.2, zorder=7)
    right_page = Polygon([[0.34, -0.10], [0.02, -0.18], [0.02, 0.08], [0.30, 0.14]],
                         fc=BLUE, ec=NAVY, lw=1.2, zorder=7)
    ax.add_patch(left_page)
    ax.add_patch(right_page)

    # Inner DLA monogram
    ax.text(0, 0.24, "DLA", ha="center", va="center", fontsize=17, fontweight="bold",
            color=RED, zorder=9)
    ax.text(0, -0.27, "2007", ha="center", va="center", fontsize=9.5, fontweight="bold",
            color=NAVY, zorder=9)

    # Curved text along top and bottom ring
    top_text = "ĐẠI HỌC KINH TẾ CÔNG NGHIỆP LONG AN"
    n_top = len(top_text)
    top_angles = np.linspace(np.deg2rad(168), np.deg2rad(12), n_top)
    for ch, ang in zip(top_text, top_angles):
        r = 0.855
        ax.text(r * np.cos(ang), r * np.sin(ang), ch,
                ha="center", va="center", fontsize=6.8, fontweight="bold", color="#FFFFFF",
                rotation=np.rad2deg(ang) - 90, zorder=10)

    bot_text = "★  LONG AN UNIVERSITY OF ECONOMICS & INDUSTRY  ★"
    n_bot = len(bot_text)
    bot_angles = np.linspace(np.deg2rad(200), np.deg2rad(340), n_bot)
    for ch, ang in zip(bot_text, bot_angles):
        r = 0.855
        ax.text(r * np.cos(ang), r * np.sin(ang), ch,
                ha="center", va="center", fontsize=5.3, fontweight="bold", color="#FDE68A",
                rotation=np.rad2deg(ang) + 90, zorder=10)

    plt.tight_layout(pad=0.05)
    plt.savefig(OUT_PATH, dpi=300, transparent=True)
    plt.close()
    print(f"Generated DLA emblem: {OUT_PATH}")


if __name__ == "__main__":
    generate_dla_logo()
