"""Compute the global production-weighted average emission factor (N) for every rung behind the v1-2026 waterfalls.

Writes data/v1_2026_ladder_levels.csv and data/v1_2026_useeio_levels.csv, which
final_summary_figures.py reads.

Method (the ceda repo's own, ceda/projects/assessment):
- For each diagnostics run, read N_new from the N_and_diffs tab of its ef_diagnostics.xlsx in GCS.
- Weight every run with ONE gross-output vector: the final model's published q
  (cornerstone_2026_v1_0_2024 at the SHA below, electricity delivery folded into the bills,
  `published_q_of`). One basket keeps each step a pure change in emission factors.
- CEDA 2025 levels come from the same tab's N_*_old_inflated columns (CEDA 2025 in 2024 USD).
- Scope: the 65 Tier 1 and Tier 2 countries, the factors Cornerstone publishes. ROW (Tier 3)
  is left out; its change still reaches these countries through imported inputs.

Runs:
- u2..u5: the US rungs (bedrock v0.6 lineage), ceda a327720a, CEDA side frozen at the g0 footing.
- v07_g0..v07_g6: the v0.7 ladder, CEDA 2025 to the v1-2026-rc, ceda 03facf41.
- rc1, g1..g12: the RC-to-final ladder, ceda d7ffca31 (g12 = cornerstone_2026_v1_0_2024).

USEEIO view (US scope, data/v1_2026_useeio_levels.csv):
- The bedrock standalone rungs g1..g4 against USEEIO v1.4 come from data/v1_2026_useeio_rungs.csv,
  the N_and_diffs tabs of the bedrock generate_diagnostics runs (PR cornerstone-data/bedrock#1361,
  commit c68ea0ea). g4 is the US snapshot the final ceda run uses (bedrock 91535ff2).
- Rungs with the electricity delivery sector (42ELEC) fold it into 221100 with ceda's own
  `us_purchaser_factor` on that snapshot's A_margin, as the published ceda USA rows do.
- The ceda rungs' USA rows go in the ladder CSV as N_usa. Every US level uses one weight:
  the final model's published q, USA rows.

Run from a checkout of cornerstone-data/ceda (needs its environment and GCS access):
    uv run python <path-to-eeio-docs>/figures/scripts/v1_2026_ladder_levels.py <path-to-eeio-docs>/data/v1_2026_ladder_levels.csv
"""
import io
import sys

import pandas as pd
from google.cloud import storage

from ceda.projects.assessment.figures.data import published_q_of
from ceda.projects.assessment.manifest import Step
from ceda.vanilla.tier1.constants import CEDA_TIER_ONE_COUNTRIES
from ceda.vanilla.tier2.constants import TIER_2_COUNTRIES

BUCKET = "cornerstone-ceda"
V10 = "d7ffca31b1c218fd7ce25cac9f08ed179219b0db"
V07 = "03facf4187f8c25671e2cdd9de061952a34053e7"
V06 = "a327720acdf5784d7deed74353b85fad9a64492e"
RUNS = [
    ("u2", V06, "v8_cornerstone_2026_v0_6_cumul_u2_us_methods_no_manual_adj"),
    ("u3", V06, "v8_cornerstone_2026_v0_6_cumul_u3_us_data_no_manual_adj"),
    ("u4", V06, "v8_cornerstone_2026_v0_6_cumul_u4_us_nowcast_no_manual_adj"),
    ("u5", V06, "v8_cornerstone_2026_v0_6_cumul_u5_us_facilities_no_manual_adj"),
    ("v07_g0", V07, "cornerstone_2026_v0_7_cumul_g0_footing"),
    ("v07_g1", V07, "cornerstone_2026_v0_7_cumul_g1_bugfixes"),
    ("v07_g2", V07, "cornerstone_2026_v0_7_cumul_g2_uk_trade_data_update"),
    ("v07_g3", V07, "cornerstone_2026_v0_7_cumul_g3_chn_2023_data_update"),
    ("v07_g4", V07, "cornerstone_2026_v0_7_cumul_g4_tier2_figaro_oecd_gap_fill"),
    ("v07_g5", V07, "cornerstone_2026_v0_7_cumul_g5_absr"),
    ("v07_g6", V07, "cornerstone_2026_v0_7_cumul_g6_benchmark_informed_adjustments"),
    ("rc1", V10, "cornerstone_2026_v1_0_rc1"),
] + [
    (f"g{i}", V10, f"cornerstone_2026_v1_0_2024_cumul_g{i}_{name}")
    for i, name in [(1, "model_fixes"), (2, "farm"), (3, "time_series_update"), (4, "prices_fx"),
                    (5, "co2_sources"), (6, "tier1_sector_co2_volumes"), (7, "electricity_split"),
                    (8, "international_transport"), (9, "census_hs_mapping"),
                    (10, "row_rebuild_q_y_scaling"), (11, "waste")]
] + [("g12", V10, "cornerstone_2026_v1_0_2024")]
PUBLISHED = frozenset(CEDA_TIER_ONE_COUNTRIES) | frozenset(TIER_2_COUNTRIES)
COLS = ["N_new", "N_with_manual_adj_old_inflated", "N_no_manual_adj_old_inflated"]


def n_tab(client, sha, config):
    blob = client.bucket(BUCKET).blob(f"ceda-validation/{sha}/{config}.yaml/ef_diagnostics.xlsx")
    df = pd.read_excel(io.BytesIO(blob.download_as_bytes()), sheet_name="N_and_diffs",
                       usecols=["country", "sector", *COLS], dtype={"sector": str})
    df["sector"] = df["sector"].str.removesuffix(".0")
    return df.set_index(["country", "sector"])[COLS].apply(pd.to_numeric, errors="coerce")


def main(out_path):
    client = storage.Client()
    final = f"gs://{BUCKET}/ceda-validation/{V10}/cornerstone_2026_v1_0_2024.yaml"
    q = published_q_of(Step(key="final", label="final", sheet_id="-", prefix=final))
    q_usa = q[q.index.get_level_values(0) == "USA"].droplevel(0)
    q = q[q.index.get_level_values(0).isin(PUBLISHED)]
    rows = []
    for key, sha, config in RUNS:
        df = n_tab(client, sha, config)
        common = df.index.intersection(q.index)
        w = q[common]
        level = {c: float((df.loc[common, c].fillna(0) * w).sum() / w.sum()) for c in COLS}
        usa = df.loc[df.index.get_level_values(0) == "USA", "N_new"].droplevel(0)
        rows.append({"run": key, "ceda_sha": sha[:8], "config": config, "N": level["N_new"],
                     "N_usa": us_level(usa, q_usa),
                     "ceda2025_with_manual_adj": level["N_with_manual_adj_old_inflated"],
                     "ceda2025_no_manual_adj": level["N_no_manual_adj_old_inflated"],
                     "q_share_matched": float(w.sum() / q.sum())})
        print(key, f"{level['N_new']:.6f}", flush=True)
    pd.DataFrame(rows).to_csv(out_path, index=False, float_format="%.6f")
    useeio_levels(q_usa, out_path.replace("ladder_levels", "useeio_levels"))


def us_level(n, q_usa):
    """US level of a sector vector: weighted by the published q, USA rows."""
    i = n.index.intersection(q_usa.index)
    return float((n[i].fillna(0) * q_usa[i]).sum() / q_usa[i].sum())


def useeio_levels(q_usa, out_path):
    """USEEIO v1.4 and the bedrock standalone rungs g1..g4, electricity folded as published."""
    from ceda.publish.emission_factors.electricity import us_purchaser_factor  # noqa: PLC0415
    from ceda.vanilla.cornerstone.io import CORNERSTONE_USA_SNAPSHOT_KEYS  # noqa: PLC0415

    key = CORNERSTONE_USA_SNAPSHOT_KEYS["v1_0_rc_2_import_valuation_2024"]
    blob = storage.Client().bucket("cornerstone-default").blob(f"snapshots/{key}/A_margin.parquet")
    a_margin = pd.read_parquet(io.BytesIO(blob.download_as_bytes()))
    rungs = pd.read_csv(out_path.replace("useeio_levels", "useeio_rungs"), dtype={"sector": str})
    rungs = rungs.set_index("sector").drop(columns="sector_name")
    rows = []
    for col in rungs.columns:
        n = rungs[col].astype(float)
        if "42ELEC" in n.dropna().index:
            # us_purchaser_factor works on a gas-by-sector M; one row of CO2e is the same fold.
            m = pd.DataFrame([n.values], index=["CO2e"],
                             columns=pd.MultiIndex.from_product([["USA"], n.index]))
            n = n.copy()
            n["221100"] = float(us_purchaser_factor(m, a_margin).iloc[0])
        rows.append({"run": col, "N_usa": us_level(n, q_usa)})
        print(col, f"{rows[-1]['N_usa']:.6f}", flush=True)
    pd.DataFrame(rows).to_csv(out_path, index=False, float_format="%.6f")


if __name__ == "__main__":
    main(sys.argv[1])
