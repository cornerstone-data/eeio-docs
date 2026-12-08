"""Write the v1-2026 waterfall charts to images/.

- summary-vs-ceda-v1-2026.png: CEDA 2025 to v1-2026, split into data updates and methodology changes.
- drivers-vs-ceda-v1-2026.png: CEDA 2025 to v1-2026, by driver.
- rc-to-final-global-v1-2026.png: v1-2026-rc to v1-2026, by driver.
- summary-vs-useeio-v1-2026.png, drivers-vs-useeio-v1-2026.png: USEEIO v1.4 to v1-2026, US scope.
- factor-comparison-v1-2026.png: the two summary charts side by side, for the release page.
- company-footprint-change-{ceda,useeio}-v1-2026.png: customer footprint histograms, from
  data/v1_2026_customer_histograms.csv (bin counts of the cliq customer diagnostics, perc_total columns;
  the row with bin_low_pct = median holds the median in the customers column).
- cement-ef-v1-2026.png, germany-power-v1-2026.png: sector examples, from data/v1_2026_sector_examples.csv
  (written by v1_2026_sector_examples.py).
- rc-to-final-v1-2026.png: median customer footprint, RC to final (older slide values; not used on any page).

The first three read data/v1_2026_ladder_levels.csv, written by v1_2026_ladder_levels.py (run in the ceda
repo). Every level is an average of N over the 65 Tier 1 and Tier 2 countries (the published factors),
weighted by the final model's published gross output (q), so each step is a pure change in emission factors. Each step is the difference between two cumulative diagnostics runs;
a bar adds its steps. The bars close exactly on the net change, with no plug.

Run from the repo root (needs matplotlib):
    uv run --with matplotlib python figures/scripts/final_summary_figures.py
"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch, Rectangle  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "images"
INK, MUTED = "#2C2C2A", "#5F5E5A"
BASE, END = "#B4B2A9", "#5F5E5A"
DATA, METHOD = "#D85A30", "#1D9E75"
COLOUR = {"d": DATA, "m": METHOD}
BAND_COLOURS = ["#F1EEE8", "#E7EDEC"]
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11})

with open(ROOT / "data" / "v1_2026_ladder_levels.csv") as f:
    ROWS = {r["run"]: r for r in csv.DictReader(f)}
ORDER = ["u2", "u3", "u4", "u5", "v07_g0", "v07_g1", "v07_g2", "v07_g3", "v07_g4", "v07_g5", "v07_g6",
         "rc1"] + [f"g{i}" for i in range(1, 13)]
N = {k: float(ROWS[k]["N"]) for k in ORDER}
STEP = {k: N[k] - N[ORDER[i - 1]] for i, k in enumerate(ORDER) if i}
# CEDA 2025 (2024 USD) as the v0.6/v0.7 runs report it. The chain from it closes exactly, because the v0.7 run
# of the RC equals today's RC run (step "rc1" is ~0). The v1.0 runs report CEDA 2025 slightly lower
# (CEDA_V10); the CEDA chart captions note the difference.
CEDA = float(ROWS["u2"]["ceda2025_with_manual_adj"])
CEDA_NO_MA = float(ROWS["u2"]["ceda2025_no_manual_adj"])
CEDA_V10 = float(ROWS["g12"]["ceda2025_with_manual_adj"])
STEP["manual_adj"] = CEDA_NO_MA - CEDA                          # removal of CEDA 2025's manual adjustments
STEP["u2"] = N["u2"] - CEDA_NO_MA                               # US model reconciliation
START_RC, FINAL = N["rc1"], N["g12"]

# USEEIO view, US scope. Bedrock standalone rungs g1..g4 against USEEIO v1.4 (data/v1_2026_useeio_levels.csv),
# then the ceda rungs' USA rows (N_usa). g4 is the US snapshot inside the final ceda run, so the global bars start
# there. Benchmark informed = the USA-row change of the same ceda steps as the CEDA chart's sector-specific bar
# (less the manual-adjustment removal, which only CEDA 2025 had). Trade impact = everything else global.
with open(ROOT / "data" / "v1_2026_useeio_levels.csv") as f:
    US = {r["run"]: float(r["N_usa"]) for r in csv.DictReader(f)}
N_USA = {k: float(ROWS[k]["N_usa"]) for k in ORDER}
USEEIO = US["useeio_v1_4"]
US_BENCHMARK = sum(N_USA[b] - N_USA[a] for a, b in [("v07_g5", "v07_g6")])  # benchmark adjustments only; the electricity split and international transport sit in Trade impact
USEEIO_BARS = [
    ("Model\nreconciliation", US["g1"] - USEEIO, "m"),
    ("US data", US["g2"] - US["g1"], "d"),
    ("Nowcasting and\nfacility reported\ndata", US["g4"] - US["g2"], "m"),
    ("Trade impact", N_USA["g12"] - US["g4"] - US_BENCHMARK, "m"),
    ("Sector-specific and\nbenchmark informed\nimprovements", US_BENCHMARK, "m"),
]

# Buckets. The RC chart uses the CEDA chart's buckets; ABSR has no bar there because it came before the RC.
RC_BARS = [
    ("Model\nreconciliation", ["g10", "g12"], "m"),
    ("Global data\nupdates", ["g2", "g3", "g5", "g6", "g11"], "d"),
    ("Bug fixes", ["g1", "g9"], "m"),
    ("Price indexes\nand FX", ["g4"], "m"),
    ("Sector-specific and\nbenchmark informed\nimprovements", ["g7", "g8"], "m"),
]
assert sorted(s for _, steps, _ in RC_BARS for s in steps) == sorted(f"g{i}" for i in range(1, 13)), "RC_BARS"
CEDA_BARS = [
    ("Model\nreconciliation", ["u2", "u4", "u5", "v07_g0", "g10", "g12"], "m"),
    ("Global data\nupdates", ["u3", "v07_g2", "v07_g3", "v07_g4", "rc1", "g2", "g3", "g5", "g6", "g11"], "d"),
    ("Bug fixes", ["v07_g1", "g1", "g9"], "m"),
    ("ABSR", ["v07_g5"], "m"),
    ("Price indexes\nand FX", ["g4"], "m"),
    ("Sector-specific and\nbenchmark informed\nimprovements", ["manual_adj", "v07_g6", "g7", "g8"], "m"),
]
# Every step sits in exactly one CEDA bar, so the bars close on the net change.
assert sorted(s for _, steps, _ in CEDA_BARS for s in steps) == sorted(["manual_adj"] + ORDER), "CEDA_BARS"


def bars_of(spec):
    return [(label, sum(STEP[s] for s in steps), kind) for label, steps, kind in spec]


def waterfall(path, start_label, start, bars, ylim, size, show_pct, bands=(), ylabel=None, transparent=True):
    """Anchor bar, one floating bar per bucket, closing bar, dashed connectors.

    bands: (label, first bar, last bar) shaded behind the floating bars, numbered from 1.
    """
    end = start + sum(v for _, v, _ in bars)
    lo, hi = ylim
    span = hi - lo
    fig, ax = plt.subplots(figsize=size, dpi=300)
    for (label, first, last), colour in zip(bands, BAND_COLOURS):
        ax.axvspan(first - 0.48, last + 0.48, color=colour, zorder=0, lw=0)
        ax.text((first + last) / 2, hi - span * 0.04, label.upper(), ha="center", va="top", color=MUTED,
                fontsize=9, zorder=1)
    ax.bar(0, start - lo, bottom=lo, color=BASE, width=0.6, zorder=2)
    ax.text(0, start + span * 0.012, f"{start:.4f}", ha="center", va="bottom", color=INK, fontweight="medium")
    level, labels = start, [start_label]
    for i, (label, v, kind) in enumerate(bars, start=1):
        ax.bar(i, max(abs(v), span * 0.002), bottom=min(level, level + v), color=COLOUR[kind], width=0.6, zorder=2)
        ax.plot([i - 0.7, i - 0.3], [level, level], color=MUTED, lw=0.8, ls=(0, (3, 3)), zorder=1)
        text = f"{v:+.4f}" + (f"\n({v / start * 100:+.1f}%)" if show_pct else "")
        ax.text(i, max(level, level + v) + span * 0.012, text.replace("-", "−"), ha="center", va="bottom",
                color=COLOUR[kind], fontweight="medium", fontsize=9.5, linespacing=1.2)
        level += v
        labels.append(label)
    n = len(bars) + 1
    ax.plot([n - 0.7, n - 0.3], [level, level], color=MUTED, lw=0.8, ls=(0, (3, 3)), zorder=1)
    ax.bar(n, end - lo, bottom=lo, color=END, width=0.6, zorder=2)
    ax.text(n, end + span * 0.012, f"{end:.4f}\n{(end / start - 1) * 100:+.1f}% net".replace("-", "−"),
            ha="center", va="bottom", color=INK, fontweight="medium", linespacing=1.3)
    labels.append("Cornerstone EEIO\nv1-2026")
    ax.set_xticks(range(n + 1))
    ax.set_xticklabels(labels, fontsize=8.5)
    ax.set_ylim(lo, hi)
    ax.set_ylabel(ylabel or "Weighted average emission factor,\nkg CO$_2$e per 2024 USD", color=MUTED)
    ax.grid(axis="y", color="#E8E6DF", lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    ax.tick_params(axis="y", length=0, colors=MUTED)
    ax.tick_params(axis="x", length=0, colors=INK)
    handles = [Patch(color=DATA, label="Data update"), Patch(color=METHOD, label="Methodology")]
    where = {"loc": "lower right", "bbox_to_anchor": (1, 1.0)} if bands else {"loc": "upper left"}
    ax.legend(handles=handles, ncol=len(handles), frameon=False, fontsize=10, labelcolor=INK, **where)
    fig.tight_layout()
    fig.savefig(OUT / path, transparent=True, bbox_inches="tight") if transparent else fig.savefig(OUT / path, transparent=True, bbox_inches="tight")
    plt.close(fig)
    print(path, f"{start:.4f} -> {end:.4f}", [(lab.replace("\n", " "), round(v, 4)) for lab, v, _ in bars])


def summary():
    """CEDA 2025 to v1-2026 in two bars: data updates, and methodology changes with bug fixes."""
    by_kind = {}
    for _, v, kind in bars_of(CEDA_BARS):
        by_kind[kind] = by_kind.get(kind, 0.0) + v
    bars = [("Data\nupdates", by_kind["d"], "d"), ("Methodology\nchanges", by_kind["m"], "m")]
    waterfall("summary-vs-ceda-v1-2026.png", "CEDA\n2025", CEDA, bars, (0.50, 0.77), (7, 4.8), True)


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
    handles = [Rectangle((0, 0), 1, 1, color=DATA), Rectangle((0, 0), 1, 1, color=METHOD)]
    ax.legend(handles, ["Data update", "Methodology"], loc="lower right", bbox_to_anchor=(1.0, 1.0), ncol=2,
              frameon=False, fontsize=10, labelcolor=INK, borderaxespad=0.2)
    fig.tight_layout()
    fig.savefig(OUT / "rc-to-final-v1-2026.png", transparent=True, bbox_inches="tight")
    plt.close(fig)
    print("data source improvements bucket:", bucket)


summary()
US_LABEL = "US weighted average emission factor,\nkg CO$_2$e per 2024 USD"
waterfall("drivers-vs-useeio-v1-2026.png", "Baseline\nUSEEIO v1.4", USEEIO, USEEIO_BARS, (0.215, 0.262), (11, 5.4), True,
          bands=[("US model", 1, 3), ("Global model (US portion)", 4, 5)], ylabel=US_LABEL)
US_KIND = {k: sum(v for _, v, kind in USEEIO_BARS if kind == k) for k in ("d", "m")}
waterfall("summary-vs-useeio-v1-2026.png", "Baseline\nUSEEIO v1.4", USEEIO,
          [("Data\nupdates", US_KIND["d"], "d"), ("Methodology\nchanges", US_KIND["m"], "m")],
          (0.215, 0.262), (7, 4.8), True, ylabel=US_LABEL)
waterfall("drivers-vs-ceda-v1-2026.png", "CEDA\n2025", CEDA, bars_of(CEDA_BARS), (0.50, 0.77), (11, 5.4), True)
waterfall("rc-to-final-global-v1-2026.png", "v1-2026-rc", START_RC, bars_of(RC_BARS), (0.50, 0.59), (10, 5.2), False, transparent=True)
rc_to_final()


def factor_comparison():
    """The two summary charts side by side, for the release page."""
    panels = [("Against CEDA (Global)", "summary-vs-ceda-v1-2026.png"),
              ("Against USEEIO v1.4 (US)", "summary-vs-useeio-v1-2026.png")]
    fig, axes = plt.subplots(1, 2, figsize=(14, 5.4), dpi=300)
    for ax, (title, name) in zip(axes, panels):
        ax.imshow(plt.imread(OUT / name))
        ax.set_title(title, color=INK, fontsize=12, loc="left")
        ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "factor-comparison-v1-2026.png", transparent=True, bbox_inches="tight")
    plt.close(fig)
    print("factor-comparison-v1-2026.png")


factor_comparison()


with open(ROOT / "data" / "v1_2026_sector_examples.csv") as f:
    EX = {r["example"]: float(r["value"]) for r in csv.DictReader(f)}


def cement():
    fig, ax = plt.subplots(figsize=(6.2, 2.0), dpi=200)
    for y, (label, v, colour) in enumerate((("USEEIO v1.4", EX["cement_useeio"], BASE),
                                            ("Cornerstone EEIO v1-2026", EX["cement_final"], "#0F6E56"))):
        ax.barh(y, v, color=colour, height=0.5)
        ax.text(v + 0.08, y, f"{v:.2f}", va="center", color=INK)
    ax.set_yticks([0, 1]); ax.set_yticklabels(["USEEIO v1.4", "Cornerstone EEIO v1-2026"], color=INK)
    ax.invert_yaxis(); ax.set_xlim(0, 6.4)
    for side in ("top", "right", "bottom"):
        ax.spines[side].set_visible(False)
    ax.spines["left"].set_color(BASE); ax.set_xticks([]); ax.tick_params(axis="y", length=0)
    ax.set_xlabel("kg CO$_2$e per 2024 USD", color=MUTED, fontsize=9.5, loc="left")
    fig.tight_layout()
    fig.savefig(OUT / "cement-ef-v1-2026.png", transparent=True)
    plt.close(fig)


def germany():
    """The ~25/75 split is from external sources (Ember, SMARD, Vattenfall), not from the model."""
    fig, ax = plt.subplots(figsize=(8, 1.7), dpi=200)
    ax.barh(0, 25, color="#0F6E56", height=0.5)
    ax.barh(0, 75, left=25, color="#9FE1CB", height=0.5)
    ax.text(12.5, 0, "~25%", ha="center", va="center", color="white", fontweight="medium")
    ax.text(62.5, 0, "~75%", ha="center", va="center", color="#0F6E56", fontweight="medium")
    ax.text(0, -0.5, "Cleaner grid", ha="left", va="top", color="#0F6E56", fontweight="medium")
    ax.text(100, -0.5, "Higher prices", ha="right", va="top", color="#3C8F77", fontweight="medium")
    fall = 55  # the latest release (Wes); the data-derived value is round(-EX["germany_power_data_update"] * 100)
    ax.text(0, 0.42, f"Share of the {fall}% fall in Germany's power factor", ha="left", va="bottom", color=MUTED,
            fontsize=10)
    ax.set_xlim(0, 100); ax.set_ylim(-0.95, 0.85); ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT / "germany-power-v1-2026.png", transparent=True)
    plt.close(fig)


def histograms():
    with open(ROOT / "data" / "v1_2026_customer_histograms.csv") as f:
        rows = list(csv.DictReader(f))
    for comparison in sorted({r["comparison"] for r in rows}):
        bins = [(float(r["bin_low_pct"]), float(r["bin_high_pct"]), int(r["customers"]))
                for r in rows if r["comparison"] == comparison and r["bin_low_pct"] != "median"]
        median = next(float(r["customers"]) for r in rows if r["comparison"] == comparison and r["bin_low_pct"] == "median")
        fig, ax = plt.subplots(figsize=(7.2, 3.3), dpi=200)
        ax.axvspan(-20, 20, color="#EFEDE6", zorder=0)
        for lo, hi, n in bins:
            inside = lo >= -20 and hi <= 20
            ax.bar((lo + hi) / 2, n, width=2.3, color="#C9CAD1" if inside else METHOD, zorder=2)
        ymax = max(n for *_, n in bins) * 1.15
        ax.axvline(median, color="#A33F2E", ls=(0, (4, 3)), lw=1.4, zorder=3)
        ax.axvline(0, color=INK, lw=0.8, zorder=3)
        ax.text(median - 1.5, ymax * 0.92, f"Median {median:.1f}%".replace("-", "\u2212"), ha="right", va="center",
                color="#A33F2E", fontweight="medium")
        ax.text(0, -ymax * 0.16, "Within \u00b120%", ha="center", va="top", color=MUTED, fontsize=9.5)
        ax.set_xlim(-60, 60); ax.set_ylim(0, ymax)
        ax.set_xticks([-60, -40, -20, 0, 20, 40, 60])
        ax.set_xticklabels([f"{t:+d}%".replace("-", "\u2212").replace("+0", "0") for t in (-60, -40, -20, 0, 20, 40, 60)],
                           color=INK)
        ax.set_ylabel("Companies", color=MUTED, fontsize=9.5)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
        fig.tight_layout()
        name = {"ceda2025": "ceda", "useeio": "useeio"}[comparison]
        fig.savefig(OUT / f"company-footprint-change-{name}-v1-2026.png", transparent=True)
        plt.close(fig)


cement()
germany()
histograms()
