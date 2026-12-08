"""Write the charts for the final-release "Summary of changes vs. USEEIO" page to images/.

- summary-vs-useeio-v1-2026.png: US weighted average emission factor (N), USEEIO v1.4 to Cornerstone EEIO v1-2026,
  split into data updates and methodology changes.
- drivers-vs-useeio-v1-2026.png: the same change by driver.

Numbers are from the "USEEIO -> v1.0-rc1" slide (ladder) and the "USEEIO -> rc1 -> rc2 (2024)" slide, kg CO2e per
2024 USD, US production-weighted: USEEIO 0.2312 -> rc1 0.2294 -> v1-2026 (rc2) 0.2359, net +0.0047 (+2.0%).
Bars are drawn from absolute steps; labels show each step as a percentage of the USEEIO value.

Buckets (absolute steps):
  Global data update              UK and trade +0.0004, CHN 2023 +0.0019, Tier 2 + gap-fill -0.0164,
                                  CO2 sources +0.0015, Tier 1 CO2 -0.0011, waste -0.0000, import valuation -0.0056
                                  = -0.0193
  Trade impact (modeling imports) MRIO impact +0.0314
  Model reconciliation            bedrock v0.6 -0.0218
  Sector-specific & benchmark     benchmark adj. +0.0004, code drift 0.0000, electricity split +0.0018,
  informed improvements           international transport +0.0030 = +0.0052; drawn as +0.0053 so the steps land on
                                  the net (the slides' rounded steps sum to +0.0046 against +0.0047)
  US nowcasting & facility data   time-series update +0.0053
  ABSR                            +0.0036
  Country specific price index    prices and FX +0.0012
  Bug fixes                       rc1 -0.0013, model fixes +0.0002, farm 0.0000, Census HS -0.0005,
                                  RoW rebuild +0.0006 = -0.0010
Order: global data update first, then the methodology changes by size.

Run from the repo root (needs matplotlib):
    uv run --with matplotlib python figures/scripts/useeio_final_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "images"
INK, MUTED = "#2C2C2A", "#5F5E5A"
BASE, END = "#B4B2A9", "#5F5E5A"
DATA, METHOD = "#D85A30", "#1D9E75"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11})

START, END_VALUE = 0.2312, 0.2359
NET = "+2.0%"


def pct(d):
    return f"{d / START * 100:+.1f}%".replace("-", "−")


def legend(ax):
    handles = [plt.Rectangle((0, 0), 1, 1, color=DATA), plt.Rectangle((0, 0), 1, 1, color=METHOD)]
    ax.legend(handles, ["Data update", "Methodology"], loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2,
              frameon=False, fontsize=10, labelcolor=INK, borderaxespad=0.2)


def waterfall(name, steps, ylim, size, end_label_x, fontsize, summary=False):
    span = ylim[1] - ylim[0]
    fig, ax = plt.subplots(figsize=size, dpi=300)
    ax.bar(0, START - ylim[0], bottom=ylim[0], color=BASE, width=0.6, zorder=2)
    ax.text(0, START + span * 0.012, f"{START:.4f}", ha="center", va="bottom", color=INK, fontweight="medium")
    level = START
    xs, labels = [0], ["USEEIO\nv1.4"]
    for i, (label, d, colour) in enumerate(steps, start=1):
        new = END_VALUE if i == len(steps) else level + d
        lo, hi = min(level, new), max(level, new)
        ax.bar(i, max(hi - lo, span * 0.002), bottom=lo, color=colour, width=0.6, zorder=2)
        ax.text(i, hi + span * 0.012, pct(d), ha="center", va="bottom", color=colour, fontweight="medium")
        ax.plot([i - 0.7, i - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
        level = new
        xs.append(i)
        labels.append(label)
    n = len(steps) + 1
    ax.plot([n - 0.7, n - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
    ax.bar(n, END_VALUE - ylim[0], bottom=ylim[0], color=END, width=0.6, zorder=2)
    ax.text(n, END_VALUE + span * 0.012, f"{END_VALUE:.4f}\n{NET} net".replace("-", "−"), ha="center",
            va="bottom", color=INK, fontweight="medium", linespacing=1.3)
    xs.append(n)
    labels.append("Cornerstone\nEEIO v1-2026")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=fontsize)
    ax.set_xlim(-0.6, n + 0.6)
    ax.set_ylim(*ylim)
    ax.set_ylabel("kg CO$_2$e per 2024 USD", color=MUTED)
    ax.tick_params(axis="y", colors=MUTED, length=0)
    ax.tick_params(axis="x", length=0, colors=INK)
    ax.grid(axis="y", color="#E8E6DF", lw=0.8, zorder=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    legend(ax)
    fig.tight_layout()
    fig.savefig(OUT / name, facecolor="white", bbox_inches="tight")
    plt.close(fig)


def main():
    drivers = [("Global data\nupdate", -0.0193, DATA),
               ("Trade impact:\nmodeling imports", 0.0314, METHOD),
               ("Model\nreconciliation", -0.0218, METHOD),
               ("Sector-specific &\nbenchmark informed\nimprovements", 0.0053, METHOD),
               ("US nowcasting &\nfacility level data", 0.0053, METHOD),
               ("ABSR", 0.0036, METHOD),
               ("Country specific\nprice index\nadjustments", 0.0012, METHOD),
               ("Bug\nfixes", -0.0010, METHOD)]
    waterfall("drivers-vs-useeio-v1-2026.png", drivers, (0.20, 0.25), (13, 5.4), None, 8.5)
    # Summary: data updates are the global data update; methodology is the rest, drawn to the end value.
    waterfall("summary-vs-useeio-v1-2026.png", [("Data\nupdates", -0.0193, DATA),
                                                ("Methodology\nchanges", 0.0240, METHOD)],
              (0.20, 0.25), (7.2, 3.9), None, 10)
    print("wrote drivers-vs-useeio-v1-2026.png, summary-vs-useeio-v1-2026.png")


main()
