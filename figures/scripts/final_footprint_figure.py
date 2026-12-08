"""Write the company footprint histogram for the final version (v1-2026) against CEDA 2025.

Same format as the release candidate histogram (rc_summary_figures.py), with a transparent background.
Bar heights are relative and were read off the diagnostics histogram (median -12.0%, 355 corporate
footprints), so they are approximate; the y-axis is not labelled.

Run from the repo root (needs matplotlib):
    uv run --with matplotlib python figures/scripts/final_footprint_figure.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "images"
INK, MUTED = "#2C2C2A", "#5F5E5A"
METHOD = "#1D9E75"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11})


def histogram(name, median, inside, outside, label_x, label_y, ymax):
    """inside/outside: [(centre of the 2.5-point bin in %, relative height read off the histogram)]."""
    fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200)
    ax.axvspan(-20, 20, color="#EFEDE6", zorder=0)
    ax.bar([x for x, _ in inside], [h for _, h in inside], width=2.3, color="#C9CAD1", zorder=2)
    ax.bar([x for x, _ in outside], [h if h > 2 else 3 for _, h in outside], width=2.3, color=METHOD, zorder=2)
    ax.axvline(median, color="#A33F2E", ls=(0, (4, 3)), lw=1.4, zorder=3)
    ax.axvline(0, color=INK, lw=0.8, zorder=3)
    ax.text(label_x, label_y, f"Median {median:.1f}%".replace("-", "−"), ha="right", va="center", color="#A33F2E", fontweight="medium")
    ax.text(0, -ymax * 0.16, "Within ±20%", ha="center", va="top", color=MUTED, fontsize=9.5)
    ax.set_xlim(-100, 100); ax.set_ylim(0, ymax)
    ax.set_xticks([-100, -50, -20, 0, 20, 50, 100])
    ax.set_xticklabels(["−100%", "−50%", "−20%", "0%", "+20%", "+50%", "+100%"], color=INK)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color("#B4B2A9")
    ax.set_yticks([])
    ax.tick_params(axis="x", length=0, colors=INK)
    fig.tight_layout()
    fig.savefig(OUT / name, transparent=True)
    plt.close(fig)


histogram("company-footprint-change-ceda-v1-2026.png", -12.0,
          [(-18.6, 106), (-16.0, 143), (-13.5, 139), (-11.0, 106), (-8.5, 143), (-6.1, 122), (-3.6, 114),
           (-1.1, 298), (1.2, 3), (8.5, 6)],
          [(-50.3, 2), (-45.4, 2), (-40.6, 6), (-38.1, 2), (-35.7, 2), (-33.2, 2), (-30.7, 10), (-28.3, 39),
           (-25.8, 69), (-23.4, 73), (-20.9, 85)],
          -15.0, 315, 330)
print("company-footprint-change-ceda-v1-2026.png")
