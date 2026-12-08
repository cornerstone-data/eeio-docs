---
title: "Summary of changes vs. USEEIO"
subtitle: "Cornerstone EEIO v1-2026 (final version)"
---

:::{tip} Summary
Cornerstone EEIO v1-2026 is the continuation of the USEEIO Supply Chain GHG Emission Factors v1.4. For US factors, the production-weighted average emission factor rises by 2.9%, from 0.2450 to 0.2522 kg CO₂e per 2024 USD. Methodology changes raise it by 2.3%. Data updates raise it by 0.6%.
:::

:::{figure} ../images/summary-vs-useeio-v1-2026.png
:label: v1-2026-summary-vs-useeio
:alt: Waterfall chart of the US production-weighted emission factor. From USEEIO v1.4 at 0.2450, data updates add 0.6 percent and methodology changes add 2.3 percent, ending at 0.2522 for Cornerstone EEIO v1-2026, 2.9 percent higher.
:width: 80%

**Cornerstone EEIO v1-2026 against USEEIO v1.4 (US).** US production-weighted total emission factor, in kg CO₂e per 2024 USD, split into data updates and methodology changes. All values use the same weights: the published gross output of the final version, US sectors.
:::

::::{important} Your footprint may not follow the median
:class: dropdown
A company's change depends on which sectors and countries its spend falls in. A small median can hide large moves in individual sectors, in both directions. From a sample of 355 corporate footprints, the median company sees almost no change (a 0.1% decrease). 27 of the 355 companies (8%) change by more than 20% in either direction.

:::{figure} ../images/company-footprint-change-useeio-v1-2026.png
:label: v1-2026-company-footprint-change
:alt: Histogram of the change in the footprint of 355 companies against USEEIO v1.4. Most companies change by less than 20% in either direction, clustered around zero, with a median of a 0.1% decrease. 27 companies change by more than 20%.
:width: 90%

**Change in the footprint of 355 companies, Cornerstone EEIO v1-2026 against USEEIO v1.4.** Each bar groups companies by the percentage change in their total footprint, in 2.5-point bins. Bars outside the shaded ±20% band are in green.
:::
::::

## What drives the change for USEEIO users

The modeling of imports (trade impact) raises the US factors most. Benchmark informed improvements also raise them. Model reconciliation and nowcasting with facility-reported data lower them. The US data update changes them little.

:::{figure} ../images/drivers-vs-useeio-v1-2026.png
:label: v1-2026-drivers-vs-useeio
:alt: Waterfall chart of the change in the US production-weighted emission factor from USEEIO v1.4 at 0.2450 to Cornerstone EEIO v1-2026 at 0.2522, 2.9 percent higher. Steps, in percent of USEEIO v1.4: in the US model, model reconciliation minus 3.2, US data plus 0.6, nowcasting and facility reported data minus 2.2; in the global model, trade impact plus 5.6, benchmark informed improvements plus 2.1.
:width: 100%

**Change in the US production-weighted emission factor from USEEIO v1.4 to Cornerstone EEIO v1-2026, by driver.** Percentages are changes relative to the USEEIO baseline. All values use the same weights: the published gross output of the final version, US sectors. The US model steps compare runs of the US model on its own with USEEIO v1.4. Each step is the difference between two cumulative runs, so its size depends on its position in the sequence. In the nowcasting and facility reported data step, nowcasting lowers the factor by 3.6% and facility reported data raise it by 1.4%. The global model steps start from the same US model inside the global model. Benchmark informed improvements are the country fixes from third-party benchmarks, the global electricity correction and the international transport harmonization. Trade impact is every other change from the global model: imports modeled in the countries that produce them, and the data and method changes of those countries.
:::

### Model reconciliation

The USEEIO and CEDA teams reviewed 17 differences between the two models for the US. For each, they adopted one model's approach or proposed an improvement. The differences can be categorized into 3 types: sectors schema, treatment of economic data and GHG attribution. For details on the differences, see the [model reconciliation section](#change-log-model-reconciliation) of the change log.

One example of these differences is using the BEA after redefinition input output tables instead of the before redefinition tables. A detailed explanation of why this is the approach can be found on GitHub [here](https://github.com/cornerstone-data/methods/discussions/3).

### Nowcasting and facility-reported data

BEA publishes detailed (about 400-sector) US input-output tables only every 5 years, often with a six- or seven-year lag. The latest is for 2017. Nowcasting rebuilds these tables for every year from 2017 to 2024, in BEA's own structure, using the same official statistics BEA uses. This methodology improvement enables building the time series and providing a more current picture of the US economy. More than 50% of the economic data behind the factors is now backed by reported annual data, beyond inflation adjustments.

Cornerstone EEIO also uses facility-level reported emissions data from the US EPA's Greenhouse Gas Reporting Program (GHGRP) where most of the facilities in a sector report them, in place of using estimates based on 4-yr frequency fuel use data. The 2024 data includes 6,127 facility reports across 84 industries. This improvement provides a more accurate picture of the US economy. For example, the US sector emissions now match the totals reported across 87 cement plants (61 MT) in 2024. USEEIO undercounted them by ~20%, driving an increase in emission factors in kg CO₂e/USD.

:::{figure} ../images/cement-ef-v1-2026.png
:label: v1-2026-cement-ef
:alt: Bar chart of the cement sector emission factor in kg CO₂e per 2024 USD. USEEIO v1.4 4.35, Cornerstone EEIO v1-2026 5.27.
:width: 60%

**Cement sector emission factor, USEEIO v1.4 and Cornerstone EEIO v1-2026.** In kg CO₂e per 2024 USD.
:::

### Trade impact: modeling imports

USEEIO treated the US as a closed economy: every product used in the US was assumed to be made in the US. Cornerstone uses trade data to model each import in the country that produced it. Many imports come from more emissions-intensive economies such as China and India, so many US factors rise. Across all US sectors, the trade impact raises the production-weighted average factor by 5.6%. This is the main upward pressure and the main reason for the change for USEEIO users.

One example is light trucks and utility vehicles. The US factor rises by ~22%, mostly because many of their components are now modeled as imports from the countries that make them. Public data suggests that about 60% of the components of a US-assembled light truck are imported, with Mexico the largest source, followed by Europe and Canada (see {numref}`v1-2026-us-parts-imports`).

:::{figure} ../images/rc-us-parts-imports.png
:label: v1-2026-us-parts-imports
:alt: One horizontal stacked bar showing the estimated origin of light-truck components. Made in the US 41%. Imported: Mexico 24%, Europe 7%, Canada 6%, China 5%, Japan 5%, ASEAN 4%, South Korea 4%, other 4%.
:width: 100%

**Estimated origin of the components of a US-assembled light truck.** Sources: [NHTSA AALA parts content data](https://www.nhtsa.gov/part-583-american-automobile-labeling-act-reports); [International Trade Administration data as reported by MNI (March 2025)](https://www.mnimarkets.com/articles/us-auto-tariffs-impact-broad-based-across-regions-1743036084321).
:::

For the full list of data and methodology changes, see the [](change-log-v1-2026.md). For the equivalent summary against CEDA, see [](summary-ceda-v1-2026.md).

For even additional details or custom support on how to navigate the changes in your footprint, sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).
