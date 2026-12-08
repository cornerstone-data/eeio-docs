"""Write the time series chart for the final release note to images/.

- time-series-vs-global-intensity.png: change since 2017 in the global weighted average emission factor of
  Cornerstone EEIO (weighted by total emissions) against territorial GHG emissions per unit of real GDP (EDGAR).

The yearly values below were read off the exported chart (end points: -14% and -16% in 2024), not from a
data file. Replace them with the model output when it is available.

Run from the repo root (needs matplotlib):
    uv run --with matplotlib python figures/scripts/time_series_figure.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

OUT = Path(__file__).resolve().parents[2] / "images"
INK, MUTED, GRID = "#2C2C2A", "#5F5E5A", "#E4E2DB"
BASE = "#B4B2A9"
CS = "#1D9E75"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 11})

YEARS = list(range(2017, 2025))
CORNERSTONE = [0.0, -1.4, -3.6, -6.1, -8.0, -10.7, -12.3, -14.4]
EDGAR = [0.0, -1.9, -4.9, -6.3, -8.3, -10.8, -13.3, -15.6]


def main():
    fig, ax = plt.subplots(figsize=(7.2, 3.9), dpi=300)
    ax.plot(YEARS, EDGAR, color=BASE, lw=1.8, ls=(0, (4, 3)), zorder=2)
    ax.plot(YEARS, CORNERSTONE, color=CS, lw=2.4, marker="o", ms=5, zorder=3)
    ax.axhline(0, color=BASE, lw=0.9, zorder=1)

    ax.text(2024.12, CORNERSTONE[-1] + 0.9, "Cornerstone EEIO\n−14%", color=CS, fontweight="bold",
            va="center", ha="left", linespacing=1.25)
    ax.text(2024.12, EDGAR[-1] - 1.8, "Territorial GHG\nper real GDP (EDGAR)\n−16%", color=MUTED,
            fontweight="medium", va="center", ha="left", linespacing=1.25, fontsize=10)

    ax.set_xlim(2016.8, 2027.3)
    ax.set_ylim(-19.5, 2)
    ax.set_xticks(YEARS)
    ax.set_yticks([0, -5, -10, -15])
    ax.set_yticklabels(["0%", "−5%", "−10%", "−15%"])
    ax.yaxis.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(BASE)
    ax.tick_params(axis="both", length=0, colors=INK)
    ax.set_ylabel("Change since 2017", color=MUTED)
    fig.savefig(OUT / "time-series-vs-global-intensity.png", transparent=True, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
