"""Write the chart for the final-release "Summary of changes vs. CEDA" page to images/.

- summary-vs-ceda-v1-2026.png: global emission factor, CEDA 2025 to Cornerstone EEIO v1-2026, split into
  data updates and methodology changes. Sums come from the driver steps in
  figures/interactive/drivers-waterfall.html (dataset ceda2026): data updates are US data, China data,
  Europe & other global data and UK & global trade data (+8.4%); methodology changes are the rest (-25.7%),
  so that the total is -17.3% (0.6506 to 0.5378). The methodology bar is drawn to the end value.

Run from the repo root (needs matplotlib):
    uv run --with matplotlib python figures/scripts/final_summary_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "images"
INK, MUTED = "#2C2C2A", "#5F5E5A"
BASE, END = "#B4B2A9", "#5F5E5A"
DATA, METHOD = "#D85A30", "#1D9E75"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11})

# CEDA v8.1 0.6511 (rc2 slide), v1-2026 0.5527; net -0.0984 (-15.1%). Bars are drawn from absolute steps
# (kg CO2e per 2024 USD); labels show each step as a percentage of the CEDA value.
START, END_VALUE, NET = 0.6511, 0.5527, "−15.1%"
STEPS = [("Data\nupdates", 0.0668, DATA), ("Methodology\nchanges", -0.1652, METHOD)]


def main():
    fig, ax = plt.subplots(figsize=(7.2, 3.9), dpi=300)
    level = START
    ax.bar(0, START, color=BASE, width=0.6)
    ax.text(0, START * 1.015, f"{START:.4f}", ha="center", va="bottom", color=INK, fontweight="medium")
    xs, labels = [0], ["CEDA\n2025"]
    for i, (label, pct, colour) in enumerate(STEPS, start=1):
        new = END_VALUE if i == len(STEPS) else level + pct
        lo, hi = min(level, new), max(level, new)
        ax.bar(i, hi - lo, bottom=lo, color=colour, width=0.6)
        ax.text(i, hi * 1.015, f"{pct / START * 100:+.1f}%".replace("-", "−"), ha="center", va="bottom", color=colour,
                fontweight="medium")
        ax.plot([i - 0.7, i - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)))
        level = new
        xs.append(i)
        labels.append(label)
    n = len(STEPS) + 1
    ax.plot([n - 0.7, n - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)))
    ax.bar(n, END_VALUE, color=END, width=0.6)
    ax.text(n, END_VALUE * 1.015, f"{END_VALUE:.4f}\n{NET} net", ha="center", va="bottom", color=INK,
            fontweight="medium", linespacing=1.3)
    xs.append(n)
    labels.append("Cornerstone EEIO\nv1-2026")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylim(0, START * 1.3)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    ax.set_yticks([])
    ax.tick_params(axis="x", length=0, colors=INK)
    handles = [plt.Rectangle((0, 0), 1, 1, color=DATA), plt.Rectangle((0, 0), 1, 1, color=METHOD)]
    ax.legend(handles, ["Data update", "Methodology"], loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2,
              frameon=False, fontsize=10, labelcolor=INK, borderaxespad=0.2)
    fig.tight_layout()
    fig.savefig(OUT / "summary-vs-ceda-v1-2026.png", facecolor="white", bbox_inches="tight")
    plt.close(fig)


def drivers():
    """Drivers waterfall; same steps as dataset ceda2026 in figures/interactive/drivers-waterfall.html."""
    # Global production-weighted average N, CEDA v8.1 (0.6511) to v1-2026 (0.5527), from the CEDA->rc1 slide
    # (0.6539 -> 0.5114; its steps are rescaled onto the rc2 slide's 0.6511 -> 0.5117 by the benchmark bucket)
    # and the rc1->rc2 slide. Absolute steps, kg CO2e per 2024 USD:
    # US nowcasting & facility level data = time-series update -0.0095;
    # bug fixes = rc1 -0.0020 + model fixes 0.0037 + farm 0.0001 + Census HS 0.0000 + RoW rebuild 0.0039 = +0.0057;
    # global data update = UK/trade 0.0004 + China 0.0518 + Tier 2 gap-fill 0.0004 + CO2 sources 0.0054
    #   + Tier 1 CO2 -0.0053 + waste -0.0042 + import valuation 0.0183 = +0.0668;
    # price index (prices and FX) +0.0112; ABSR -0.0825;
    # sector-specific & benchmark informed improvements = v0.7 g0 footing + benchmark adj. + code drift
    # + electricity split 0.0152 + international transport 0.0023, sized so the total lands on -0.0984: -0.0901.
    # Order: global data update first, then the methodology changes by size.
    steps = [("Global data\nupdate", 0.0668, DATA),
             ("Sector-specific & benchmark\ninformed improvements", -0.0901, METHOD),
             ("ABSR", -0.0825, METHOD),
             ("Country specific\nprice index\nadjustments", 0.0112, METHOD),
             ("US nowcasting &\nfacility level data", -0.0095, METHOD),
             ("Bug\nfixes", 0.0057, METHOD)]
    bands = ()
    ylim = (0.50, 0.73)
    fig, ax = plt.subplots(figsize=(13, 5.4), dpi=300)
    span = ylim[1] - ylim[0]
    for x0, x1, label, colour in bands:
        ax.add_patch(Rectangle((x0 + 0.04, ylim[0]), x1 - x0 - 0.08, span, fc=colour, ec="none", zorder=0))
        ax.text((x0 + x1) / 2, ylim[1] - span * 0.045, label, ha="center", va="center", color=MUTED, fontsize=9.5)
    ax.bar(0, START - ylim[0], bottom=ylim[0], color=BASE, width=0.6, zorder=2)
    ax.text(0, START + span * 0.012, f"{START:.4f}", ha="center", va="bottom", color=INK, fontweight="medium")
    level = START
    xs, labels = [0], ["CEDA\n2025"]
    for i, (label, pct, colour) in enumerate(steps, start=1):
        new = END_VALUE if i == len(steps) else level + pct
        lo, hi = min(level, new), max(level, new)
        ax.bar(i, max(hi - lo, span * 0.002), bottom=lo, color=colour, width=0.6, zorder=2)
        text = f"{pct / START * 100:+.1f}%".replace("-", "−")
        ax.text(i, hi + span * 0.012, text, ha="center", va="bottom", color=colour, fontweight="medium")
        ax.plot([i - 0.7, i - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
        level = new
        xs.append(i)
        labels.append(label)
    n = len(steps) + 1
    ax.plot([n - 0.7, n - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
    ax.bar(n, END_VALUE - ylim[0], bottom=ylim[0], color=END, width=0.6, zorder=2)
    ax.text(n, END_VALUE + span * 0.012, f"{END_VALUE:.4f}\n{NET} net", ha="center", va="bottom", color=INK,
            fontweight="medium", linespacing=1.3)
    xs.append(n)
    labels.append("Cornerstone\nEEIO v1-2026")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_xlim(-0.6, n + 0.6)
    ax.set_ylim(*ylim)
    ax.set_ylabel("kg CO$_2$e per 2024 USD", color=MUTED)
    ax.tick_params(axis="y", colors=MUTED, length=0)
    ax.tick_params(axis="x", length=0, colors=INK)
    ax.grid(axis="y", color="#E8E6DF", lw=0.8, zorder=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    handles = [plt.Rectangle((0, 0), 1, 1, color=DATA), plt.Rectangle((0, 0), 1, 1, color=METHOD)]
    ax.legend(handles, ["Data update", "Methodology"], loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2,
              frameon=False, fontsize=10, labelcolor=INK, borderaxespad=0.2)
    fig.tight_layout()
    fig.savefig(OUT / "drivers-vs-ceda-v1-2026.png", facecolor="white", bbox_inches="tight")
    plt.close(fig)


def rc_to_final():
    """Median customer footprint, v1-2026-rc to v1-2026, in percentage points of the published CEDA v8.1 footprint
    (from the rc2 rungs slide: rc1 = 72.1, rc2 = 76.5, net +4.4 pp). The slide's rounded steps sum to +4.6, so the
    "Global data source improvements for the time series" bucket (time-series update 0.1, model fixes 0.1,
    farm 0.0, CO2 sources 0.5, Tier 1 CO2 -0.3, Census HS mapping -0.4, RoW rebuild 0.3, international
    transport 2.6; rounded sum 2.9) is sized to land on the net."""
    start, end = 72.1, 76.5
    others = [("Country & sector\nspecific price index\nadjustments", 0.8, METHOD),
              ("Global electricity\ncorrection", 0.9, METHOD)]
    bucket = round(end - start - sum(v for _, v, _ in others), 1)
    steps = [("Global data source\nimprovements for\nthe time series", bucket, DATA)] + others
    ylim = (70, 78)
    span = ylim[1] - ylim[0]
    fig, ax = plt.subplots(figsize=(8.4, 4.8), dpi=300)
    ax.bar(0, start - ylim[0], bottom=ylim[0], color=BASE, width=0.6, zorder=2)
    ax.text(0, start + span * 0.012, f"{start:.1f}", ha="center", va="bottom", color=INK, fontweight="medium")
    level = start
    xs, labels = [0], ["v1-2026-rc"]
    for i, (label, pp, colour) in enumerate(steps, start=1):
        new = level + pp
        lo, hi = min(level, new), max(level, new)
        ax.bar(i, hi - lo, bottom=lo, color=colour, width=0.6, zorder=2)
        ax.text(i, hi + span * 0.012, f"{pp:+.1f} pp".replace("-", "−"), ha="center", va="bottom", color=colour,
                fontweight="medium")
        ax.plot([i - 0.7, i - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
        level = new
        xs.append(i)
        labels.append(label)
    n = len(steps) + 1
    ax.plot([n - 0.7, n - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
    ax.bar(n, end - ylim[0], bottom=ylim[0], color=END, width=0.6, zorder=2)
    ax.text(n, end + span * 0.012, f"{end:.1f}", ha="center", va="bottom", color=INK, fontweight="medium")
    xs.append(n)
    labels.append("Cornerstone EEIO\nv1-2026")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_xlim(-0.6, n + 0.6)
    ax.set_ylim(*ylim)
    ax.set_ylabel("Median customer footprint,\n% of published CEDA v8.1", color=MUTED)
    ax.tick_params(axis="y", colors=MUTED, length=0)
    ax.tick_params(axis="x", length=0, colors=INK)
    ax.grid(axis="y", color="#E8E6DF", lw=0.8, zorder=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    handles = [plt.Rectangle((0, 0), 1, 1, color=DATA), plt.Rectangle((0, 0), 1, 1, color=METHOD)]
    ax.legend(handles, ["Data update", "Methodology"], loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2,
              frameon=False, fontsize=10, labelcolor=INK, borderaxespad=0.2)
    fig.tight_layout()
    fig.savefig(OUT / "rc-to-final-v1-2026.png", facecolor="white", bbox_inches="tight")
    plt.close(fig)
    print("data source improvements bucket:", bucket)


def rc_to_final_global():
    """Global weighted average emission factor (N), v1-2026-rc to v1-2026, in kg CO2e per 2024 USD (rc2 waterfall slide:
    CEDA v8.1 0.6511, v1.0-rc1 step -0.1394 so rc1 = 0.5117, rc2 = 0.5527). Buckets: price index adjustments
    (prices and FX +0.0112), global electricity correction (electricity split +0.0152), international transport
    (+0.0023), and "Global data source improvements for the time series" (time-series update -0.0095, model fixes
    0.0037, farm 0.0001, CO2 sources 0.0054, Tier 1 CO2 -0.0053, Census HS mapping 0.0000, RoW rebuild 0.0039,
    waste -0.0042, import valuation 0.0183; rounded sum +0.0124). The slide's rounded steps sum to +0.0411 against
    a +0.0410 net, so the data bucket is sized to land on the net.  Labels are absolute values, no percentages."""
    ceda, start, end = 0.6511, 0.5117, 0.5527
    others = [("Country & sector\nspecific price index\nadjustments", 0.0112, METHOD),
              ("Global electricity\ncorrection", 0.0152, METHOD),
              ("International\ntransport", 0.0023, METHOD)]
    bucket = round(end - start - sum(v for _, v, _ in others), 4)
    steps = [("Global data source\nimprovements for\nthe time series", bucket, DATA)] + others
    ylim = (0.50, 0.575)
    span = ylim[1] - ylim[0]
    fig, ax = plt.subplots(figsize=(8.4, 4.8), dpi=300)
    ax.bar(0, start - ylim[0], bottom=ylim[0], color=BASE, width=0.6, zorder=2)
    ax.text(0, start + span * 0.012, f"{start:.4f}", ha="center", va="bottom", color=INK, fontweight="medium")
    level = start
    xs, labels = [0], ["v1-2026-rc"]
    for i, (label, d, colour) in enumerate(steps, start=1):
        new = level + d
        lo, hi = min(level, new), max(level, new)
        ax.bar(i, hi - lo, bottom=lo, color=colour, width=0.6, zorder=2)
        ax.text(i, hi + span * 0.012, f"{d:+.4f}".replace("-", "−"), ha="center",
                va="bottom", color=colour, fontweight="medium", linespacing=1.3)
        ax.plot([i - 0.7, i - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
        level = new
        xs.append(i)
        labels.append(label)
    n = len(steps) + 1
    ax.plot([n - 0.7, n - 0.3], [level, level], color=BASE, lw=0.9, ls=(0, (3, 3)), zorder=1)
    ax.bar(n, end - ylim[0], bottom=ylim[0], color=END, width=0.6, zorder=2)
    ax.text(n, end + span * 0.012, f"{end:.4f}\n{end - start:+.4f} net".replace("-", "−"),
            ha="center", va="bottom", color=INK, fontweight="medium", linespacing=1.3)
    xs.append(n)
    labels.append("Cornerstone EEIO\nv1-2026")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels, fontsize=9)
    ax.set_xlim(-0.6, n + 0.6)
    ax.set_ylim(*ylim)
    ax.set_ylabel("Global weighted average emission factor,\nkg CO$_2$e per 2024 USD", color=MUTED)
    ax.tick_params(axis="y", colors=MUTED, length=0)
    ax.tick_params(axis="x", length=0, colors=INK)
    ax.grid(axis="y", color="#E8E6DF", lw=0.8, zorder=0)
    for sp in ("top", "right", "left"):
        ax.spines[sp].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    handles = [plt.Rectangle((0, 0), 1, 1, color=DATA), plt.Rectangle((0, 0), 1, 1, color=METHOD)]
    ax.legend(handles, ["Data update", "Methodology"], loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2,
              frameon=False, fontsize=10, labelcolor=INK, borderaxespad=0.2)
    fig.tight_layout()
    fig.savefig(OUT / "rc-to-final-global-v1-2026.png", transparent=True, bbox_inches="tight")
    plt.close(fig)
    print("global bucket:", bucket)


main()
drivers()
rc_to_final()
rc_to_final_global()
print("wrote summary-vs-ceda-v1-2026.png, drivers-vs-ceda-v1-2026.png, rc-to-final-v1-2026.png, "
      "rc-to-final-global-v1-2026.png")
