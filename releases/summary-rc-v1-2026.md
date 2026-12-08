---
title: "Summary of changes vs. Release Candidate"
subtitle: "Cornerstone EEIO v1-2026 (final version) against v1-2026-rc"
---

:::{tip} Summary
Cornerstone EEIO v1-2026 builds on the v1-2026-rc (Release Candidate) published on October 27, 2026. For the published countries, the final version raises the weighted average emission factor by 8.0%, from 0.5285 to 0.5706 kg CO₂e per 2024 USD. Five groups of changes explain the difference: model reconciliation, data updates, bug fixes, price indexes and exchange rates, and sector-specific and benchmark informed improvements.
:::

:::{figure} ../images/rc-to-final-global-v1-2026.png
:label: summary-rc-to-final-global-v1-2026
:alt: Waterfall chart of the weighted average emission factor for the 65 published countries. From 0.5285 for the v1-2026-rc, model reconciliation adds 0.0216, global data updates subtract 0.0134, bug fixes add 0.0041, price indexes and exchange rates add 0.0112, and sector-specific and benchmark informed improvements add 0.0187, ending at 0.5706 for Cornerstone EEIO v1-2026, 8.0 percent higher.
:width: 100%

**Global weighted average emission factor, v1-2026-rc to v1-2026.** kg CO₂e per 2024 USD. The global average covers the 65 Tiers 0, 1 and 2 countries.
:::

## What drives the change from the Release Candidate

As part of the validation process for the time-series and as a consequence of inspecting country and sector-specific trends, the development team found additional data sources that improve the quality of the model.

For example, the UK released the most updated version of their input-output series after the release date of the Cornerstone EEIO v1-rc, so the final version now incorporates that data. Additionally, two sectors are worth highlighting with major improvements that impact all emission factors: electricity and air transportation. See below more details in the [](change-log-v1-2026.md).

```{list-table}
:header-rows: 1
:widths: 15 20 65

* - Type of change
  - Category
  - What changed?
* - Methodology improvements
  - Model reconciliation
  -
    - Rebuilt the rest of the world from its own input-output tables, and scaled gross output and final demand from each country's IO data year to 2024.
    - Removed import duties and freight and insurance charges from US imports, to match the duty-free value of foreign imports.
    - Kept the use of reflected rows inside each source-table sector when the model balances the disaggregated tables (ABSR).
* - Data update
  - Global data updates
  -
    - Updated the UK IO tables released by the **U.K. Office for National Statistics** from **2023 to 2024**, incorporating the most recent benchmark IO tables and time series.
    - Improved disaggregation of waste, oil and gas, farming and waste water industries by supplementing the model with more recent country and industry specific data.
    - Replaced EDGAR CO₂ with IEA and CEDS data, and used sector-level CO₂ data for China, Japan and Korea.
* - Bug fix
  - Bug fixes
  -
    - Fixed errors found in the v1-2026-rc, including the price of heat in FIGARO countries and the mapping of US Census trade codes to Cornerstone sectors.
* - Methodology improvements
  - Price indexes and FX
  -
    - Incorporated country and sector-specific price index adjustments from various sources such as Eurostat, OECD, DEFRA and FAOSTAT to the global model instead of relying on US data.
* - Methodology improvements
  - Sector-specific and benchmark informed improvements
  -
    - **Global electricity correction.** Electricity emissions were split into generation and delivery (transmission and distribution). Emissions are allocated to consumers based on physical consumption (kWh) rather than average price paid. This applies to Tier 0 and Tier 1 countries and to the Tier 2 countries with electricity price data. In the US, consumers are industrial, commercial and residential; in other countries, households and business.
    - **International transport method harmonization.** Harmonized international transportation emissions to consistently be accounted for using the residence principle. This added the international air and water transport CO2 emissions of resident operators to every country whose GHG emissions source is territorial, such as the US. China received the water transport addition only; its aviation emissions use a separate residence-based correction. The 10 FIGARO countries built from CEDS data (Argentina, Australia, Brazil, Canada, Indonesia, India, Mexico, Russia, Saudi Arabia and South Africa) also received this change. Countries whose source is residence-based (U.K., Japan, Korea, European FIGARO countries and the OECD-route countries) were not subject to this change.
```

Besides the data and methodology changes, between the release candidate and the final version, the Cornerstone EEIO had two changes in the sector schema:

- **Customs duties (4200ID)** was removed: This industry comprises government personnel serving to collect the duties levied by the national government on imported goods, which is not a description of a sector that should be directly used in Scope 3 accounting. For companies previously using this sector to map please review the more appropriate allocation of this spend and default to S00600 – Federal general government (nondefense) as the closest match.
- **Waste management and remediation services (562000)** was re-added from the previous version of CEDA: Waste is one of the most challenging sectors to model worldwide as data is sparse and not consistently reported. This sector is the aggregated version of the other 7 waste sectors in the Cornerstone EEIO and may represent a higher fidelity representation of waste for countries with poor data.

For the full list of data and methodology changes, see the [](change-log-v1-2026.md). For the summaries against the other models, see [](summary-ceda-v1-2026.md) and [](summary-useeio-v1-2026.md).

For even additional details or custom support on how to navigate the changes in your footprint, sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
