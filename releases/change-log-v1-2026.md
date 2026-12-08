---
title: "Change log"
subtitle: "Cornerstone EEIO v1-2026 (final version)"
---

:::{tip} Summary
This table summarizes all the data and methodology changes behind Cornerstone EEIO v1-2026, compared to both USEEIO v1.4 and CEDA 2025.
:::

```{list-table}
:header-rows: 1
:widths: 12 17 51 20

* - Type of change
  - Category
  - What changed?
  - Chart label in summary of changes
* - Data update
  - US data
  -
    - Updated the U.S. GHG emissions data (totals and by sector) to **2024**, mainly from the **University of Maryland Greenhouse Gas Inventory and Analysis (UMD GHGIA)** [(link)](https://ghgi.cgs.umd.edu/data.html). Power-sector emissions come from **EPA eGRID**, and agricultural soil N2O uses the EPA GHGI 2023 tables.
  -
    - **vs. CEDA and RC:** Global data updates
    - **vs. USEEIO:** US data
* - Data update
  - UK data
  -
    - Updated the UK IO tables released by the **U.K. Office for National Statistics** [(link)](https://www.ons.gov.uk/economy/nationalaccounts/supplyandusetables/datasets/ukinputoutputanalyticaltablesdetailed) from **2022 to 2024**, incorporating the most recent benchmark IO tables and time series.
    - Updated the U.K. GHG emissions data released by the **U.K. Office for National Statistics** [(link)](https://www.ons.gov.uk/economy/environmentalaccounts/datasets/ukenvironmentalaccountsatmosphericemissionsgreenhousegasemissionsbyeconomicsectorandgasunitedkingdom) from **2022 to 2024**.
  -
    - **vs. CEDA and RC:** Global data updates
    - **vs. USEEIO:** Trade impact
* - Data update
  - China data
  -
    - Updated the China IO tables released by the **National Bureau of Statistics of China (NBS)** [(link)](https://data.stats.gov.cn/ifnormal.htm?u=/files/html/quickSearch/trcc/trcc01.html&h=740) from **2020 to 2023**, incorporating the most recent benchmark IO tables.
    - Updated the China GHG emissions data from **2020 to 2023**, based on China's first **Biennial Transparency Report (BTR1)** inventory and **NBS** energy statistics. CO2 by fuel comes from **Our World in Data (OWID)** [(link)](https://github.com/owid/co2-data), CH4 and N2O from the **Community Emissions Data System (CEDS)** [(link)](https://zenodo.org/records/15059443), and F-gases are projected from 2021 to 2023 with the **Emissions Database for Global Atmospheric Research (EDGAR)** [(link)](https://edgar.jrc.ec.europa.eu/dataset_ghg2024).
  -
    - **vs. CEDA and RC:** Global data updates
    - **vs. USEEIO:** Trade impact
* - Data update
  - Europe & other global data
  -
    - Updated the tier 2 country IO tables using Eurostat's Full International and Global Accounts for Research in Input-Output Analysis (FIGARO) [(link)](https://ec.europa.eu/eurostat/en/web/esa-supply-use-input-tables/database) for **2023** data where available, and otherwise the **OECD Inter-Country Input-Output (ICIO) tables, 2025 edition (2022 data)** [(link)](https://www.oecd.org/en/data/datasets/inter-country-input-output-tables.html).
    - Updated the tier 2 country emissions data using **FIGARO's 2023 data** [(link)](https://ec.europa.eu/eurostat/en/web/esa-supply-use-input-tables/database) where available, and otherwise **OECD GHG emissions by industry, 2025 edition (2022 data)**. For the 10 non-EU FIGARO countries, CO2 emissions come from **CEDS** [(link)](https://zenodo.org/records/15059443).
    - Improved disaggregation of waste, oil and gas, farming and waste water industries by supplementing the model with more recent country and industry specific data.
    - Replaced EDGAR CO₂ with IEA and CEDS data, and used sector-level CO₂ data for China, Japan and Korea.
  -
    - **vs. CEDA and RC:** Global data updates
    - **vs. USEEIO:** Trade impact
* - Data update
  - Global trade data
  -
    - Updated global trade data from **BACI**, built by **CEPII** from **UN Comtrade** data [(link)](https://www.cepii.fr/DATA_DOWNLOAD/baci/doc/baci_webpage.html), from **2023 to 2024**.
    - Global trade data is supplemented with **FIGARO trade data** [(link)](https://ec.europa.eu/eurostat/en/web/esa-supply-use-input-tables/database), and **OECD ICIO trade data** where FIGARO has no data, for the sectors that BACI does not cover.
  -
    - **vs. CEDA and RC:** Global data updates
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - Model reconciliation
  -
    - USEEIO and CEDA teams reviewed 17 differences between the models for the US and either adopted one of the model's approaches or proposed an improvement. The differences can be categorized into 3 types: sectors schema, treatment of economic data and GHG attribution. For details on the differences, see the [model reconciliation section](#change-log-v1-2026-model-reconciliation) below.
    - Rebuilt the rest of the world from its own input-output tables, and scaled gross output and final demand from each country's IO data year to 2024.
  -
    - **vs. CEDA and RC:** Model reconciliation
    - **vs. USEEIO:** Model reconciliation
* - Methodology improvements
  - Auto-balancing structural reflection (ABSR)
  -
    - Improved disaggregation of non-US economic data into detailed sectors using a new block scaling method.
    - Kept the use of reflected rows inside each source-table sector when the model balances the disaggregated tables.
  -
    - **vs. CEDA and RC:** ABSR
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - US nowcasting and facility reported data
  -
    - Estimated detailed US IO tables for 2017 to 2024 in the BEA format. The estimates start from the BEA 2017 benchmark tables, are anchored to BEA's annual summary tables, and use other primary sources.
    - Combined facility reported data (EPA GHGRP) with survey data (EIA MECS) to allocate the combustion emissions of manufacturing sectors. Facility data leads where its coverage is high.
  -
    - **vs. CEDA and RC:** Model reconciliation
    - **vs. USEEIO:** Nowcasting and facility reported data
* - Methodology improvements
  - Bug fixes
  -
    - Replaced the HS-to-sector mapping with a Census-based concordance, which corrects mapping errors.
    - Corrected the AR5-to-AR6 conversion. It was applied twice for the OECD-route countries and was missing for SF6 and NF3 in China and Korea.
    - Fixed the price of heat in FIGARO countries.
  -
    - **vs. CEDA and RC:** Bug fixes
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - Benchmark informed improvements
  -
    - Leveraged third-party benchmark data created with ~1,000 data sources to review key sectors that drive ~50% of global emissions, producing one of three outcomes: benchmark improvements, model improvements or documentation of known discrepancies. More on why we benchmark in [](../benchmarking/index.md).
  -
    - **vs. CEDA and RC:** Sector-specific & benchmark informed improvements
    - **vs. USEEIO:** Sector-specific & benchmark informed improvements
* - Methodology improvements
  - Price indexes and FX
  -
    - Incorporated country and sector-specific price index adjustments from various sources such as Eurostat, OECD, DEFRA and FAOSTAT to the global model instead of relying on US data.
  -
    - **vs. CEDA and RC:** Price indexes and FX
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - Global electricity correction
  -
    - Electricity emissions were split into generation and delivery (transmission and distribution). Emissions are allocated to consumers based on physical consumption (kWh) rather than average price paid. This applies to Tier 0 and Tier 1 countries and to the Tier 2 countries with electricity price data. In the US, consumers are industrial, commercial and residential; in other countries, households and business.
  -
    - **vs. CEDA and RC:** Sector-specific & benchmark informed improvements
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - International transport method harmonization
  -
    - Harmonized international transportation emissions to consistently be accounted for using the residence principle. This added the international air and water transport CO2 emissions of resident operators to every country whose GHG emissions source is territorial, such as the US. China received the water transport addition only; its aviation emissions use a separate residence-based correction. The 10 FIGARO countries built from CEDS data (Argentina, Australia, Brazil, Canada, Indonesia, India, Mexico, Russia, Saudi Arabia and South Africa) also received this change. Countries whose source is residence-based (U.K., Japan, Korea, European FIGARO countries and the OECD-route countries) were not subject to this change.
  -
    - **vs. CEDA and RC:** Sector-specific & benchmark informed improvements
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - US import valuation
  -
    - Removed import duties and freight and insurance charges from US imports, to match the duty-free value of foreign imports. The freight and insurance charges are not yet reassigned to transport sectors.
    - Removed the customs duties sector (4200ID) from the schema, because it is a valuation row, not a product.
  -
    - **vs. CEDA and RC:** Model reconciliation
    - **vs. USEEIO:** Trade impact
* - Methodology improvements
  - US import valuation
  -
    - Removed import duties and freight and insurance charges from US imports, to match the duty-free value of foreign imports. The freight and insurance charges are not yet reassigned to transport sectors.
    - Removed the customs duties sector (4200ID) from the schema, because it is a valuation row, not a product.

(change-log-v1-2026-model-reconciliation)=
## Model reconciliation

The USEEIO and the US portion of CEDA had 17 methodological differences. Cornerstone EEIO adopted either one of the approaches for each difference or improved the approach. For more details on each topic, see our open discussions on [GitHub](https://github.com/cornerstone-data/methods/discussions).

### Sectors schema

| Item | USEEIO | CEDA | Cornerstone |
|---|---|---|---|
| **Waste sector** ([#8](https://github.com/cornerstone-data/methods/discussions/8)) | Split into 7 sectors | Single sector | **USEEIO: split into 7** |
| **Aluminum** ([#9](https://github.com/cornerstone-data/methods/discussions/9)) | Primary and secondary separate | Merged | **USEEIO: separate** |
| **Home appliances** ([#24](https://github.com/cornerstone-data/methods/discussions/24)) | One sector, as BEA | Four sectors | **USEEIO: one sector** |
| **Accounting-only commodities** ([#1](https://github.com/cornerstone-data/methods/discussions/1)) | Kept in tables (inferred) | Removed, output recalculated | **CEDA: remove** (customs duties, 4200ID, also removed) |
| **Used and secondhand goods** ([#6](https://github.com/cornerstone-data/methods/discussions/6)) | Kept (S00402) | [TO CONFIRM] | **USEEIO: keep** |

### Economic data

| Item | USEEIO | CEDA | Cornerstone |
|---|---|---|---|
| **Redefinitions** ([#3](https://github.com/cornerstone-data/methods/discussions/3)) | Before | After | **CEDA: after** |
| **Electric utilities** ([#7](https://github.com/cornerstone-data/methods/discussions/7)) | 3 separate industries | One aggregated industry | **CEDA: aggregate** |
| **Transit** ([#44](https://github.com/cornerstone-data/methods/discussions/44)) | Government and private separate | Aggregated | **CEDA: aggregate** |
| **B matrix steps** ([#16](https://github.com/cornerstone-data/methods/discussions/16)) | Adjust price, divide, convert | Divide, convert, adjust price | **Divide, convert; no price step (emissions and IO both 2024)** |
| **Scrap** ([#5](https://github.com/cornerstone-data/methods/discussions/5)) | Adjusted out in v1, kept in v2 | Adjusted out of Make table | **Adjust scrap out** |

### GHG attribution

| Item | USEEIO | CEDA | Cornerstone |
|---|---|---|---|
| **Electricity across sectors** ([#33](https://github.com/cornerstone-data/methods/discussions/33)) | Split across 3 electric sectors | All in one sector (221100) | **CEDA: no split across the 3 utility sectors; delivery (T&D) and SF6 move to a new sector, 42ELEC** |
| **Core GHG schema** ([#47](https://github.com/cornerstone-data/methods/discussions/47)) | NAICS codes, mapped to BEA later | BEA sectors directly | **Hybrid: NAICS plus BEA** |
| **Mobile Combustion Emissions** ([#39](https://github.com/cornerstone-data/methods/discussions/39)) | GHGI Table 3-13 by vehicle type | Two-layer fuel allocation, wide government spread | **Hybrid: UMD GHGIA tables by vehicle and fuel, plus highway fuel shares** |
| **Households** ([#41](https://github.com/cornerstone-data/methods/discussions/41)) | Tracked as sector F01000 | Not always tracked | **USEEIO: track F01000 in GHG attribution (not in the published factors)** |
| **Use table for attribution** ([#45](https://github.com/cornerstone-data/methods/discussions/45)) | Supply-Use, before redefinitions | Make/Use, after redefinitions | **CEDA: after redefinitions** |
| **Natural gas and petroleum systems** ([#34](https://github.com/cornerstone-data/methods/discussions/34)) | GHGI detail tables for CH4, CO2 and N2O | Detail tables for CH4 and CO2; N2O not handled | **USEEIO: detail tables for all flows** |
| **Soda ash** ([#35](https://github.com/cornerstone-data/methods/discussions/35)) | GHGI Table 2-1 | GHGI Table 4-51 | **USEEIO: Table 2-1** |
| **Natural gas and petroleum systems** ([#34](https://github.com/cornerstone-data/methods/discussions/34)) | GHGI detail tables for CH4, CO2 and N2O | Detail tables for CH4 and CO2; N2O not handled | **USEEIO: detail tables for all flows** |
| **Soda ash** ([#35](https://github.com/cornerstone-data/methods/discussions/35)) | GHGI Table 2-1 | GHGI Table 4-51 | **USEEIO: Table 2-1** |

For the summaries of these changes, see [](summary-useeio-v1-2026.md) and [](summary-ceda-v1-2026.md).

For even additional details or custom support on how to navigate the changes in your footprint, sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).

