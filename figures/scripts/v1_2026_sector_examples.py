"""Compute the sector examples quoted on the v1-2026 pages. Writes data/v1_2026_sector_examples.csv.

Every value is N (total emission factor, kg CO2e per 2024 USD) from the N_and_diffs tab of a ceda
diagnostics run (same runs as v1_2026_ladder_levels.py), or from the bedrock USEEIO v1.4 column in
data/v1_2026_useeio_rungs.csv.

- china_battery_data_update: CHN 335911, the China 2023 data step (v0.7 ladder g2 -> g3).
- germany_power_data_update: DEU 221100, the FIGARO step (v0.7 ladder g3 -> g4).
- eu_median_data_update: median over the EU-27 country-sectors of the same FIGARO step.
- cement_useeio, cement_final: USA 327310, USEEIO v1.4 and the final model (published USA rows).
- light_truck_change: USA 336112, final model against USEEIO v1.4.

Run from a checkout of cornerstone-data/ceda (needs its environment and GCS access):
    uv run python <path-to-eeio-docs>/figures/scripts/v1_2026_sector_examples.py <path-to-eeio-docs>/data
"""
import io
import sys
from pathlib import Path

import pandas as pd
from google.cloud import storage

BUCKET = "cornerstone-ceda"
V10 = "d7ffca31b1c218fd7ce25cac9f08ed179219b0db"
V07 = "03facf4187f8c25671e2cdd9de061952a34053e7"
RUNS = {
    "v07_g2": (V07, "cornerstone_2026_v0_7_cumul_g2_uk_trade_data_update"),
    "v07_g3": (V07, "cornerstone_2026_v0_7_cumul_g3_chn_2023_data_update"),
    "v07_g4": (V07, "cornerstone_2026_v0_7_cumul_g4_tier2_figaro_oecd_gap_fill"),
    "final": (V10, "cornerstone_2026_v1_0_2024"),
}
EU27 = ["AUT", "BEL", "BGR", "HRV", "CYP", "CZE", "DNK", "EST", "FIN", "FRA", "DEU", "GRC", "HUN", "IRL",
        "ITA", "LVA", "LTU", "LUX", "MLT", "NLD", "POL", "PRT", "ROU", "SVK", "SVN", "ESP", "SWE"]


def n_new(client, sha, config):
    blob = client.bucket(BUCKET).blob(f"ceda-validation/{sha}/{config}.yaml/ef_diagnostics.xlsx")
    df = pd.read_excel(io.BytesIO(blob.download_as_bytes()), sheet_name="N_and_diffs",
                       usecols=["country", "sector", "N_new"], dtype={"sector": str})
    df["sector"] = df["sector"].str.removesuffix(".0")
    return df.set_index(["country", "sector"])["N_new"].astype(float)


def main(data_dir):
    client = storage.Client()
    n = {k: n_new(client, *v) for k, v in RUNS.items()}
    useeio = pd.read_csv(Path(data_dir) / "v1_2026_useeio_rungs.csv", dtype={"sector": str})
    useeio = useeio.set_index("sector")["useeio_v1_4"].astype(float)
    figaro = n["v07_g4"] / n["v07_g3"] - 1
    rows = [
        ("china_battery_data_update", n["v07_g3"][("CHN", "335911")] / n["v07_g2"][("CHN", "335911")] - 1),
        ("germany_power_data_update", figaro[("DEU", "221100")]),
        ("eu_median_data_update", figaro[figaro.index.get_level_values(0).isin(EU27)].median()),
        ("cement_useeio", useeio["327310"]),
        ("cement_final", n["final"][("USA", "327310")]),
        ("light_truck_change", n["final"][("USA", "336112")] / useeio["336112"] - 1),
    ]
    out = pd.DataFrame(rows, columns=["example", "value"])
    out.to_csv(Path(data_dir) / "v1_2026_sector_examples.csv", index=False, float_format="%.6f")
    print(out.to_string(index=False))


if __name__ == "__main__":
    main(sys.argv[1])
