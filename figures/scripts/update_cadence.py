"""Write images/update-cadence.png: the Cornerstone EEIO update policy.

Hand-drawn schematic (no data source), rebuilt from the draft timeline in Cornerstone's palette. Each version has
one large methodology update (the release, drawn as a coral circle) and then about five years of support with an
annual data update every year (green circles, drawn late in each year). A new version is released every 2 to 3 years;
v2 and v3 are drawn two years apart as an example, so their dates are indicative.

Run from the repo root (needs matplotlib):
    uv run --with matplotlib python figures/scripts/update_cadence.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "images" / "update-cadence.png"
INK, MUTED, LINE = "#2C2C2A", "#5F5E5A", "#888780"
TEAL_FILL, TEAL_STROKE, TEAL_INK, TEAL_MARK = "#E1F5EE", "#0F6E56", "#085041", "#1D9E75"
CORAL_FILL, CORAL_STROKE = "#FAECE7", "#993C1D"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11})

VERSIONS = [("Cornerstone EEIO v1", 2026), ("Cornerstone EEIO v2", 2028), ("Cornerstone EEIO v3", 2030)]
ROW_Y = [5.2, 3.2, 1.2]          # row centres, top to bottom (1 unit = 1 year on x, equal aspect)
BOX_H = 0.85


def main():
    fig, ax = plt.subplots(figsize=(12, 7.4), dpi=300)
    ax.set_xlim(2022.4, 2035.7)
    ax.set_ylim(-2.4, 6.1)
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")

    def circle(cx, cy, r, fc, ec, lw=1.4, z=4):
        ax.add_patch(Circle((cx, cy), r, fc=fc, ec=ec, lw=lw, zorder=z))

    for (label, start), cy in zip(VERSIONS, ROW_Y):
        ax.text(2022.5, cy, label, ha="left", va="center", fontsize=14, fontweight="bold", color=INK)
        ax.add_patch(FancyBboxPatch((start, cy - BOX_H / 2), 5, BOX_H, boxstyle="square,pad=0", fc=TEAL_FILL,
                                    ec=TEAL_STROKE, lw=1.2, zorder=2))
        ax.text(start + 2.5, cy + 0.2, "Annual updates", ha="center", va="center", fontsize=13, color=TEAL_STROKE)
        for k in range(5):
            year = start + k
            cx = year + 0.75
            circle(cx, cy - 0.12, 0.13, "white", TEAL_MARK, lw=1.6)
            lab = f"2017–{year}" if k == 0 else str(year)
            ax.text(cx, cy - 0.72, lab, ha="center", va="center", fontsize=11, color=TEAL_STROKE)
        circle(start, cy, 0.2, CORAL_FILL, CORAL_STROKE, lw=1.4, z=5)

    # support label and gap bracket (v1 row)
    ax.text(2031.25, ROW_Y[0], "5 years of support per version", ha="left", va="center", fontsize=14, color=MUTED)
    by = 4.0
    ax.plot([2026, 2028], [by, by], color=LINE, lw=1)
    for yr in (2026, 2028):
        ax.plot([yr, yr], [by - 0.08, by + 0.08], color=LINE, lw=1)
    ax.text(2028.15, by, "2–3 years between versions", ha="left", va="center", fontsize=12.5, color=MUTED)

    # time axis
    ay = -0.2
    ax.plot([2026, 2035], [ay, ay], color=LINE, lw=1)
    for yr in range(2026, 2036):
        ax.plot([yr, yr], [ay, ay - 0.1], color=LINE, lw=1)
        ax.text(yr, ay - 0.45, str(yr), ha="center", va="center", fontsize=13, color=MUTED)

    # legend
    ly1, ly2 = -1.3, -1.95
    ax.add_patch(FancyBboxPatch((2022.55, ly1 - 0.15), 0.42, 0.3, boxstyle="square,pad=0", fc=TEAL_FILL,
                                ec=TEAL_STROKE, lw=1.2))
    ax.text(2023.15, ly1, "Maintenance and data updates, 5 years", ha="left", va="center", fontsize=12.5, color=INK)
    circle(2022.76, ly2, 0.17, CORAL_FILL, CORAL_STROKE)
    ax.text(2023.15, ly2, "Large methodology update: a new version", ha="left", va="center", fontsize=12.5, color=INK)
    circle(2029.2, ly2, 0.13, "white", TEAL_MARK, lw=1.6)
    ax.text(2029.5, ly2, "Annual update", ha="left", va="center", fontsize=12.5, color=INK)

    fig.savefig(OUT, transparent=True, bbox_inches="tight", pad_inches=0.15)
    plt.close(fig)
    print("wrote", OUT)


main()
