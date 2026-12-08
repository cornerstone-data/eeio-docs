---
title: "v1-2026 (Final version)"
subtitle: "Release note · Release date: December 8th, 2026"
---

:::{tip} Summary
Cornerstone EEIO v1-2026 is the first full release of the successor to USEEIO and CEDA. It publishes the model's primary data product: spend-based GHG emission factors, in kg CO₂e per USD, for 405 sectors across 148 countries, plus 21 regional averages and one global average. The factors are cradle-to-gate and form a time series from 2017 to 2026.

This release supersedes the v1-2026-rc (Release Candidate) published on October 27, 2026. Read more about how the model is updated going forward in [](../factors/update-cadence.md).
:::

## Data products

### Spend-based GHG Emission Factors

- **Main**: cradle-to-gate emission factors in producer and purchaser price, 2017–2026. [Download from Zenodo](https://zenodo.org/records/24951731)
- **US Margins**: gate-to-shelf margin emission factors in purchaser price, 2017–2026. [Download from Zenodo](https://zenodo.org/records/24951731)

### US Matrices

Coming soon.

::::{note} About the time series
:class: dropdown
The time series (2017-2026) uses the same methodology for all years and only changes the underlying data that represents each country’s economic structure and emissions data. For example, in the US each year of the dataset uses the US electricity grid emissivity for each year, capturing any decarbonization in this sector year over year.

This is the first time that either USEEIO or CEDA releases a time series built this way. In the past CEDA released a time series built with inflation adjustments for years prior and after the base year. Cornerstone EEIO uses the economic and emission data for every year from 2017 up to 2024 and only applies inflation adjustments to the the last two years of the time series (2025 and 2026) for which there is no sufficient reported data.

:::{figure} ../images/time-series-vs-global-intensity.png
:label: time-series-vs-global-intensity
:alt: Line chart of the world's change since 2017, from 2017 to 2024. The weighted average emission factor of Cornerstone EEIO falls 14 percent; territorial greenhouse gas emissions per unit of real GDP from EDGAR fall 16 percent.
:width: 100%

**The weighted average emission factor tracks the decline in global emissions intensity.** Change since 2017 in the global weighted average emission factor of Cornerstone EEIO, weighted by total emissions, compared with territorial greenhouse gas emissions per unit of real GDP from EDGAR.
:::

To learn more about the methodology behind Cornerstone EEIO refer to [the IO model](../io/index.md), [the GHG extension](../ee/index.md) and [](../factors/calculation.md).
::::

:::::{note} How does this release differ from the Release Candidate?
:class: dropdown
Compared with the v1-2026-rc, the final version raises the weighted average emission factor of the published countries by 8%. Five groups of changes explain the difference: model reconciliation, data updates, bug fixes, price indexes and exchange rates, and sector-specific and benchmark informed improvements.

::::{figure} ../images/rc-to-final-global-v1-2026.png
:label: rc-to-final-global-v1-2026
:alt: Waterfall chart of the weighted average emission factor for the 65 published countries. From 0.5285 for the v1-2026-rc, model reconciliation adds 0.0216, global data updates subtract 0.0134, bug fixes add 0.0041, price indexes and exchange rates add 0.0112, and sector-specific and benchmark informed improvements add 0.0187, ending at 0.5706 for Cornerstone EEIO v1-2026, 8.0 percent higher.
:width: 100%

**Global weighted average emission factor, v1-2026-rc to v1-2026.** kg CO₂e per 2024 USD. The global average covers the 65 Tiers 0, 1 and 2 countries.
::::

For more information about the specific changes, please review [Summary of changes vs. Release Candidate](summary-rc-v1-2026.md).
:::::


## What changed

Cornerstone EEIO v1-2026 combines USEEIO’s detailed picture of the US economy with CEDA’s global coverage and trade modeling, representing a step change improvement to both models.

Three groups of improvements sit behind the changes.

1. **A more current picture of the US economy that accounts for imports**. US input-output tables are rebuilt for every year from 2017 to 2024, manufacturing uses facility-reported emissions, and imports are modeled where they are made.
2. **Newer data for Europe, the UK and China, and better gap-filling for the rest.** Europe moves from the OECD’s ICIO tables to Eurostat’s FIGARO (through 2023). China moves to the latest National Bureau of Statistics tables (2023 data year), with more sectors. Countries without data are filled with the auto-balanced structural reflection method.
3. **A validation process that feeds back into the model.** Third-party benchmarks review the sectors behind about 50% of global emissions. Gaps are traced and fixed in the data or the method and documented when unresolved.

Together these make the 2017–2026 time series possible.

## Why do these improvements matter?

They translate real world changes to corporate footprints and improve the robustness of the model. Three examples show how:

### New data for Europe

Cornerstone adopts the most recent release of FIGARO, Eurostat’s official input-output and emissions dataset. FIGARO is more granular than the OECD dataset for Europe, is available as a time series through 2023, and is updated every year, matching Cornerstone’s release cadence.

This data update lowers European factors across the board, with the most significant change in electricity which falls in every EU country. This change is driven by an increase in renewable energy and by an increase in energy prices due to the gas-supply shocks the Ukraine war has caused in Europe. For example, Germany’s power factor fell by 55%, as renewables grew from 35% to over 50% of generation and wholesale power prices more than doubled.

:::{figure} ../images/germany-power-v1-2026.png
:label: 2026-germany-power
:alt: Bar showing that about 25% of the fall in Germany's power emission factor comes from a cleaner grid and about 75% from higher prices.
:width: 100%

**The FIGARO update lowers Germany's power emission factor by 56%.** About 25% of the change comes from a cleaner grid, as renewables grew from 35% to over 50% of generation, and about 75% from higher prices, as wholesale power prices more than doubled, from about €44 to €95 per MWh. Sources: Ember, Öko-Institut, SMARD, Vattenfall.
:::

### Incorporation of imports in the US

The USEEIO-based Supply Chain Factors treated the US as a closed economy: every product used in the US was assumed to be made in the US. Cornerstone uses trade data to model each import in the country that produced it. Many imports come from more emissions-intensive economies such as China and India, so many US factors rise. Across all US sectors, the trade impact raises the production-weighted average factor by 7.6%. This is the main upward pressure and the main reason for the change for USEEIO users. One example is light trucks and utility vehicles. The US factor rises by ~40%, mostly because many of their components are now modeled as imports from the countries that make them. Public data suggests that about 60% of the components of a US-assembled light truck are imported, with Mexico the largest source, followed by Europe and Canada (see {numref}`2026-us-parts-imports`).

:::{figure} ../images/rc-us-parts-imports.png
:label: 2026-us-parts-imports
:alt: One horizontal stacked bar showing the estimated origin of light-truck components. Made in the US 41%. Imported: Mexico 24%, Europe 7%, Canada 6%, China 5%, Japan 5%, ASEAN 4%, South Korea 4%, other 4%.
:width: 100%

**Estimated origin of the components of a US-assembled light truck.** Sources: [NHTSA AALA parts content data](https://www.nhtsa.gov/part-583-american-automobile-labeling-act-reports); [International Trade Administration data as reported by MNI (March 2025)](https://www.mnimarkets.com/articles/us-auto-tariffs-impact-broad-based-across-regions-1743036084321).
:::

## Extensive validation process with third-party benchmark data

We benchmarked the direct emission factor (`D`) of 88 sectors, chosen because they drive a large share of emissions. Together they account for about 52% of global direct emissions in the model.

Because these sectors are so significant and appear in supply chains around the world, the validation extends to the model as a whole. The sectors and countries we did not benchmark are either individually small in terms of emissions or poorly covered by the literature, which makes them impossible to benchmark against. Electricity in China is one example. It drives about 10% of global greenhouse gas emissions, and it feeds into the production of goods consumed worldwide. Getting this sector right improves the emission factors of products in every country that buys from China.

| Measure | Sectors | Share of the 88 sectors | Share of global direct emissions |
|---|---|---|---|
| **Emission factors are either within 25% of the benchmark or manually reviewed.** These emission factors tend to be in well-studied and reported sectors such as electricity, iron and steel and aviation. | **78** | **89%** | **50%** |
| &nbsp;&nbsp;&nbsp;↳ Within 25% of the benchmark | 65 | 74% | 46% |
| &nbsp;&nbsp;&nbsp;↳ Higher than 25% of the benchmark but manually reviewed to document a known discrepancy in the industry | 13 | 15% | 4% |
| **Insufficient data available to benchmark using the same scope.** These emission factors tend to be in poorly-studied sectors with no commonly used third-party data references such as waste water and grain farming. | **10** | **11%** | **2%** |

A sector counts as manually reviewed when someone investigated its gap and reached one of the three outcomes in [](../benchmarking/index.md): a sharper benchmark, a model improvement, or a documented difference. Sectors within 25% of the benchmark were not all reviewed in this depth, because the gap gave no reason to.

This level of validation is unprecedented for an EEIO model. Thanks to the model improvements, Cornerstone EEIO has about twice as many sectors within 25% of the benchmark as CEDA did (65 vs. 32 of the 88 sectors). The emission factors are therefore closer to reality and more reliable for the sectors that matter most.

## How do the emission factors change?

The charts compare the new factors with each model they replace.

:::{figure} ../images/factor-comparison-v1-2026.png
:label: 2026-factor-comparison
:alt: Two waterfall charts. Against CEDA 2025 (global), the factor goes from 0.6824 to 0.5706 (16.4 percent lower), with data updates adding 5.5 percent and methodology changes removing 21.9 percent. Against USEEIO v1.4 for the US, it goes from 0.2450 to 0.2522 (2.9 percent higher), with data updates adding 0.6 percent and methodology changes adding 2.3 percent.
:width: 100%

**Emission factors fall 16.4% against CEDA 2025 and rise 2.9% against USEEIO v1.4 (US).** Production-weighted totals in kg CO₂e per 2024 USD, split into data updates and methodology changes. The global average covers the 65 Tiers 0, 1 and 2 countries. Both comparisons use the published gross output of the final version as weights. See [](summary-ceda-v1-2026.md) and [](summary-useeio-v1-2026.md).
:::

:::{important} Your footprint may not follow the median
A company’s change depends on which sectors and countries its spend falls in. A small median can hide large moves in individual sectors, in both directions.
:::

For a more detailed summary of the changes against USEEIO or CEDA, please refer to [](summary-useeio-v1-2026.md) and [](summary-ceda-v1-2026.md). The full list of data and methodology changes is in the [](change-log-v1-2026.md). For even additional details or custom support on how to navigate the changes in your footprint, sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).

