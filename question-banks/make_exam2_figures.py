#!/usr/bin/env python3
"""
Generate the two non-molecular figures used by exam_2_bank:

  hemoglobin_schematic.png  -- original schematic of the alpha2-beta2 tetramer,
                               each subunit carrying one heme group
  glycine_titration.png     -- titration curve for glycine with three unlabelled
                               horizontal reference lines (I, II, III)

Both are drawn from scratch with matplotlib -- no third-party artwork -- at 3x
the intended display size to match chemdraw.SCALE, on a transparent background.

    python3 make_exam2_figures.py
"""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Ellipse, FancyBboxPatch

HERE = os.path.dirname(os.path.abspath(__file__))
FIG_DIR = os.path.join(HERE, "exam2_figures")
os.makedirs(FIG_DIR, exist_ok=True)

SCALE = 3
INK = "#1a1a1a"


def hemoglobin():
    """A deliberately schematic alpha2-beta2 tetramer, drawn from primitives."""
    fig, ax = plt.subplots(figsize=(5.2, 3.9), dpi=100 * SCALE)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7.6)
    ax.axis("off")
    fig.patch.set_alpha(0)

    subunits = [
        (2.7, 5.0, r"$\alpha_1$", "#cfe0f2", "#5b8cc4"),
        (7.3, 5.0, r"$\alpha_2$", "#cfe0f2", "#5b8cc4"),
        (2.7, 2.2, r"$\beta_1$", "#f7dcd0", "#c98060"),
        (7.3, 2.2, r"$\beta_2$", "#f7dcd0", "#c98060"),
    ]

    for x, y, label, fill, edge in subunits:
        ax.add_patch(Ellipse((x, y), 4.0, 2.9, facecolor=fill,
                             edgecolor=edge, linewidth=2.2, zorder=1))
        # a few short arcs to suggest alpha-helical secondary structure
        for i, dx in enumerate((-1.25, -0.55, 0.75)):
            t = np.linspace(0, 3.6 * np.pi, 220)
            hx = x + dx + 0.16 * np.sin(t)
            hy = y + 0.62 - 0.115 * t
            ax.plot(hx, hy, color=edge, linewidth=1.5, alpha=0.75, zorder=2)
        # heme group
        ax.add_patch(Circle((x + 1.15, y + 0.05), 0.34, facecolor="#c0392b",
                            edgecolor="#7d2018", linewidth=1.6, zorder=3))
        ax.text(x + 1.15, y - 0.62, "heme", ha="center", va="top",
                fontsize=8.5, color="#7d2018", zorder=3)
        ax.text(x - 1.05, y - 0.95, label, ha="center", va="center",
                fontsize=15, color=INK, zorder=3)

    # contacts between subunits
    ax.plot([4.72, 5.28], [5.0, 5.0], color=INK, lw=1.4, ls=(0, (4, 3)), zorder=0)
    ax.plot([4.72, 5.28], [2.2, 2.2], color=INK, lw=1.4, ls=(0, (4, 3)), zorder=0)
    ax.plot([2.7, 2.7], [3.68, 3.52], color=INK, lw=1.4, ls=(0, (4, 3)), zorder=0)
    ax.plot([7.3, 7.3], [3.68, 3.52], color=INK, lw=1.4, ls=(0, (4, 3)), zorder=0)

    ax.text(5.0, 7.15, "Hemoglobin: four subunits, one heme each",
            ha="center", va="center", fontsize=11, color=INK)
    ax.text(5.0, 0.42, "(schematic — not to scale)",
            ha="center", va="center", fontsize=8.5, color="#666666")

    path = os.path.join(FIG_DIR, "hemoglobin_schematic.png")
    fig.savefig(path, transparent=True, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    return path


def glycine_titration():
    """
    Titration of glycine with strong base.

    pH is the independent variable internally: for a diprotic acid the fraction
    of base equivalents added is a closed-form function of [H+], whereas the
    inverse is not. Plotting n on x against pH on y gives the familiar curve.
    """
    pKa1, pKa2 = 2.34, 9.60
    pI = (pKa1 + pKa2) / 2          # 5.97

    pH = np.linspace(0.35, 13.2, 3000)
    H = 10.0 ** (-pH)
    Ka1, Ka2 = 10.0 ** (-pKa1), 10.0 ** (-pKa2)
    D = H ** 2 + Ka1 * H + Ka1 * Ka2
    n = (Ka1 * H + 2 * Ka1 * Ka2) / D          # equivalents of OH- added

    fig, ax = plt.subplots(figsize=(5.6, 4.2), dpi=100 * SCALE)
    fig.patch.set_alpha(0)
    ax.set_facecolor("none")

    ax.plot(n, pH, color="#1f5fa8", linewidth=2.6, zorder=3)

    marks = [(pKa1, "I"), (pI, "II"), (pKa2, "III")]
    for value, label in marks:
        ax.axhline(value, color=INK, linewidth=1.5, linestyle=(0, (5, 4)),
                   zorder=2)
        ax.text(2.06, value, label, ha="left", va="center",
                fontsize=13, color=INK, fontweight="bold")

    ax.set_xlim(0, 2.0)
    ax.set_ylim(0, 13.4)
    ax.set_xticks([0, 0.5, 1.0, 1.5, 2.0])
    ax.set_yticks(range(0, 14, 2))
    ax.set_xlabel("equivalents of OH$^-$ added", fontsize=11, color=INK)
    ax.set_ylabel("pH", fontsize=11, color=INK)
    ax.tick_params(colors=INK, labelsize=9.5)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK)
    ax.grid(alpha=0.18, linewidth=0.8)

    ax.set_title("Titration of glycine", fontsize=12, color=INK, pad=10)

    path = os.path.join(FIG_DIR, "glycine_titration.png")
    fig.savefig(path, transparent=True, bbox_inches="tight", pad_inches=0.1)
    plt.close(fig)
    return path


if __name__ == "__main__":
    for p in (hemoglobin(), glycine_titration()):
        print("wrote", p)
