---
title: Frequently asked questions
---

:::{tip} Summary
Short answers to the questions we hear most about Cornerstone EEIO and spend-based emission factors. Each answer links to the page with the full explanation. Cornerstone EEIO is the successor of USEEIO and CEDA, so many answers compare it with those models.
:::

## About Cornerstone EEIO

:::{dropdown} What is the Cornerstone Sustainability Data Initiative, and how does it relate to USEEIO and CEDA?
Cornerstone launched in August 2025 to bring USEEIO and CEDA together into one open, comprehensive dataset of Scope 3 spend-based emission factors. Cornerstone EEIO v1-2026 is the first release of that combined model, which builds on both USEEIO and CEDA. Today Cornerstone is the home of 3 additional datasets: eGRID, the GHG EF Hub and Orbae. Learn more at [cornerstonedata.org](https://cornerstonedata.org/), and see the [release note](releases/2026.md) for what is in this release.
:::

:::{dropdown} What is changing compared with USEEIO and CEDA?
Three groups of changes:

1. **A more current US economy that accounts for imports.** US tables are rebuilt for every year from 2017 to 2024, manufacturing uses facility-reported emissions, and imports are modeled where they are made.
2. **Newer data for Europe, the UK and China, and better gap-filling for other countries.**
3. **A validation process that feeds back into the model.** Third-party benchmarks review the sectors behind about 50% of global emissions.

Examples with numbers are in [What changed](releases/2026.md#what-changed) in the release note. The full list is in the [](releases/change-log-v1-2026.md). Side-by-side summaries are in [](releases/summary-useeio-v1-2026.md) and [](releases/summary-ceda-v1-2026.md).
:::

:::{dropdown} Are the changes driven by methodology or by real-world change?
Both. Data updates reflect real-world change, such as new economic, trade and emissions data. Methodology changes reflect modeling improvements, such as modeling US imports by origin and the auto-balanced structural reflection (ABSR) method. See the [](releases/change-log-v1-2026.md) and, for the size of each driver, [](releases/summary-ceda-v1-2026.md#what-drives-the-change-for-ceda-users) and [](releases/summary-useeio-v1-2026.md#what-drives-the-change-for-useeio-users).
:::

:::{dropdown} What is ABSR, and is it standard practice?
ABSR (auto-balanced structural reflection) gives every country the same 405 sectors. The 60 Tier 2 countries start from tables with only 50 to 64 sectors. ABSR takes two steps:

1. **Structural reflection.** Each coarse sector is split into finer sectors, using the detailed US structure as weights. The country keeps its own total production and emissions for that sector.
2. **Balance.** The global table is balanced, so each country's sales add up to its output.

As a result, factors compare like for like across countries, and emissions stay consistent along supply chains.

Both steps are standard IO techniques. Splitting is known as disaggregation [@lindnerDisaggregatingInputOutput2012], and RAS is the standard balancing method [@millerInputoutputAnalysisFoundations2022]. Global databases such as Eora [@lenzenBuildingEora2013] and EXIOBASE [@stadlerEXIOBASEDevelopingTime2018] use similar steps to reach one detailed table. Cornerstone makes two choices of its own. The US tables supply the detail, because they are the most detailed tables in the model. Each country's domestic recipe stays fixed during the balance. See [](io/index.md#absr) and [](io/country-tiers.md).
:::

:::{dropdown} I used the release candidate (v1-2026-rc). What changed in the final version?
The final version (v1-2026), released on December 8, 2026, supersedes the release candidate published on October 27, 2026. It adds the 2017–2026 time series and raises the global weighted average emission factor by 8%. Five groups of changes explain the difference: model reconciliation, global data updates, bug fixes, price indexes and exchange rates, and sector-specific and benchmark informed improvements, which include the global electricity correction and the international transport harmonization. If you reported with the release candidate, use the final version to calculate and compare your years. See [](releases/summary-rc-v1-2026.md) for the size of each change and [](releases/2026.md).
:::

:::{dropdown} When is the next update?
The 2027 update of Cornerstone EEIO v1 will be released in the fall of 2027. Each version of the model is updated with new data every year, and annual updates are published in the fall so companies can plan for them. Cornerstone EEIO v1 is supported for 5 years, with no large methodology changes, which provides a consistent time series from 2017 to at least 2030 to set targets and track progress. The years after the latest model year (2025 and 2026 in this release) show price changes only (see [](factors/calculation.md#reporting-years)). A new version of the model is released every 2 to 3 years, and previous versions continue to receive annual data updates for their full 5 years. See [](factors/update-cadence.md) and [](releases/index.md).
:::

:::{dropdown} Did the sectors change?
Yes, slightly. Cornerstone EEIO uses 405 sectors, based on the BEA input-output commodity codes. When the USEEIO and CEDA teams reconciled their US models, they resolved the differences in sector definitions as follows.

| Sector | USEEIO | CEDA | Cornerstone EEIO |
|---|---|---|---|
| Waste | 7 sectors: 562111, 562HAZ, 562212, 562213, 562910, 562920, 562OTH | 1 sector: 562000 | 8 sectors: the 7 USEEIO sectors, plus the aggregated sector 562000 |
| Aluminum | 2 sectors: 331313 (primary), 33131B (processed) | 1 merged sector: 331313 | 2 sectors: 331313, 33131B |
| Home appliances | 1 sector: 335220 | 4 sectors: 335221, 335222, 335224, 335228 | 1 sector: 335220 |
| Customs duties | 4200ID | 4200ID | Not included |

Compared with the release candidate, customs duties (4200ID) is no longer a sector, and aggregated waste (562000) is a sector again.

See the [model reconciliation](#change-log-v1-2026-model-reconciliation) section of the change log for all 17 differences.
:::

:::{dropdown} Did the file format change?
Yes. The new release is different from Open CEDA and from the USEEIO Supply Chain GHG Emission Factors v1.4. See [](factors/whats-in-a-release.md) for more details.
:::

## Moving from USEEIO or CEDA

:::{dropdown} How much will my footprint change?
It depends on which sectors and countries your spend falls in.

- **Coming from CEDA 2025:** output-weighted factors for the 65 published countries fall by 16.4%. In a sample of 355 corporate footprints, the median company sees a 12% decrease.
- **Coming from the USEEIO Supply Chain GHG Emission Factors v1.4:** US output-weighted factors rise by 2.9%. In the same sample, the median company sees almost no change (a 0.1% decrease).

A small median can hide large moves in individual sectors, in both directions. See [](releases/2026.md#how-do-the-emission-factors-change), [](releases/summary-ceda-v1-2026.md) and [](releases/summary-useeio-v1-2026.md).
:::

:::{dropdown} I was using CEDA or USEEIO. Do I need to rebaseline or restate previous years?
We do expect the majority of companies to be above the SBTi rebaselining threshold, but every company will have a different experience and ultimately whether to restate is a decision under your own company's policy and your target framework. This year, the release of the time series is designed for exactly this purpose. Because every year from 2017 to 2026 is built with one methodology, you can recalculate prior years on a consistent basis and compare them. See [](releases/2026.md) for what to expect from the time series, and [](releases/summary-ceda-v1-2026.md) and [](releases/summary-useeio-v1-2026.md) for how much your factors may move.
:::

:::{dropdown} Can I keep using CEDA or USEEIO for 2026?
We recommend using Cornerstone EEIO v1-2026 for 2026 measurements, since it supersedes both. If you have a reason to stay on a previous version, apply a price index to it, and explain the choice to your verifier. See [](releases/summary-ceda-v1-2026.md) and [](releases/summary-useeio-v1-2026.md) for what changed.
:::

:::{dropdown} I'd like to explain the switch to Cornerstone in my report. What do you recommend?
State the source (Cornerstone EEIO v1-2026) and the years you are applying the model to.

Suggested wording: "The changes this year are due to adopting Cornerstone EEIO v1-2026. The Cornerstone model combines CEDA's global coverage with USEEIO's detailed US data into a single model that supersedes them both. This model was adopted as an improvement in data quality, as it provides a more current picture of the global economy."

For numbers you can cite, see [What changed](releases/2026.md#what-changed) in the release note, [](releases/summary-ceda-v1-2026.md) and [](releases/summary-useeio-v1-2026.md).
:::

## Using the factors

:::{dropdown} How do I choose between producer and purchaser price?
The producer price is what the producer receives. The purchaser price adds trade and transport margins, and is what you pay for a ready-to-buy product. If you're unsure, use producer prices, which are more conservative. If you're confident your spend includes typical margins, for example buying off-the-shelf goods at retail, use purchaser prices. See [](factors/user-guidance.md#choose-between-purchaser-and-producer-price).
:::

:::{dropdown} Should I include VAT in my total spend to calculate emissions?
No. Exclude VAT from your total spend. VAT is treated as non-emissive spend and is not part of the EEIO model.
:::

:::{dropdown} How do I use the factors for goods bought from, or made in, another country?
Choose the country where the product was produced. If you don't know it, use this order, from most to least relevant:

1. Country of manufacture
2. Country of the supplier
3. Country of purchase
4. Country of your company's headquarters

If a country has no factors of its own, use its regional average. The **Locations** tab shows which of the 249 locations have their own country factors (148 do) and which region each belongs to. See [](factors/user-guidance.md#step-2-choose-the-country).
:::

:::{dropdown} What if my supplier is in a country with no data?
Use the factor for the region it belongs to, or the global average if the region isn't clear. See the **Locations** tab, [](reference/methods-by-country.md) and [](factors/user-guidance.md#step-2-choose-the-country).
:::

:::{dropdown} What do the Scope 3 categories cover?
The factors cover upstream emissions up to the point of purchase, so they apply to the upstream categories: purchased goods and services (1), capital goods (2), upstream transportation and distribution (4), waste generated in operations (5), business travel (6), and upstream leased assets (8), as well as the upstream part of category 3. They don't cover downstream emissions (categories 9–14). They are also widely used for category 15, investments, to estimate financed emissions. See [](factors/user-guidance.md).
:::

:::{dropdown} Why does the same sector have very different factors in different countries?
Three reasons: the emissions intensity of each country (for example its electricity grid), the economic structure of the sector in that country, and the trade structure, meaning where its inputs are imported from. Factors for a sector in countries with detailed data differ for real reasons, but see the tier question below for countries with less data. For worked examples, see [](releases/2026.md#new-data-for-europe) and [](releases/2026.md#incorporation-of-imports-in-the-us).
:::

## Boundaries and reporting

:::{dropdown} Are the factors suitable for GHG Protocol Scope 3 reporting and for target setting?
Yes. Cornerstone factors are designed for spend-based Scope 3 calculations under the GHG Protocol Corporate Value Chain (Scope 3) Standard, and they follow its minimum boundary conditions: a cradle-to-gate boundary that covers all upstream emissions up to the point of purchase, all seven GHGs reported in CO₂e with IPCC AR6 100-year global warming potentials, and no downstream emissions. See [](factors/user-guidance.md) and [](ee/index.md).
:::

:::{dropdown} Does Cornerstone EEIO follow a cradle-to-gate boundary?
Yes. The factors cover all upstream emissions, from raw material extraction up to the point of purchase. Downstream use and end-of-life emissions are not included. See [](factors/user-guidance.md).
:::

:::{dropdown} Does Cornerstone EEIO account for direct land use change and land management emissions?
The factors do not account for direct land use change, but they do include land management emissions. Farming emissions are counted in the farm sectors, including methane from livestock and rice, N₂O from agricultural soils, and CO₂ from liming and urea. Land use, land-use change and forestry (LULUCF), including carbon removals, is not counted. See [](ee/index.md#what-is-and-isnt-counted).
:::

:::{dropdown} Does Cornerstone EEIO exclude any of the seven GHGs (CO₂, CH₄, N₂O, HFCs, PFCs, SF₆, NF₃)?
No. All seven GHGs are included. The release reports each gas separately, alongside the total, in kg CO₂e per USD. See [](ee/index.md#gases-and-global-warming-potentials) and [](factors/whats-in-a-release.md#producer-and-purchaser-price-tabs).
:::

:::{dropdown} Are biogenic emissions included in the factors?
Partly. Biogenic methane (CH₄) is included, but biogenic carbon dioxide (CO₂) is not.

Biogenic CH₄, such as enteric fermentation, manure management, rice cultivation and landfill gas, is counted because it is a net addition to the atmosphere: the carbon was removed as CO₂ and is returned as a gas with a much higher warming potential, so the cycle does not net to zero.

Biogenic CO₂, such as from burning wood, biofuels or other biomass, and from the decay or respiration of organic material, is excluded. This follows established inventory and accounting practice:

- The IPCC 2006 Guidelines (Volume 2, Energy) do not count CO₂ from biomass combustion in the energy sector totals. They report it as a memo item, on the basis that any net carbon change is captured in the land-use sector, and the U.S. national greenhouse gas inventory follows the same approach.
- The GHG Protocol Corporate Standard and Scope 3 Standard (section 6.5) require biogenic CO₂, defined as CO₂ from the combustion or biodegradation of biomass, to be left out of the scopes and reported separately in the public report. The separate-reporting requirement applies to that CO₂ only. It does not apply to CH₄, N₂O or other GHG emissions in the life cycle of biomass, which are counted in the scopes. Removals, such as biological sequestration, are likewise not counted in the scopes.

Because the factors are a spend-based, cradle-to-gate footprint that does not count LULUCF or carbon removals, excluding biogenic CO₂ avoids counting the emission without its matching uptake. Users who need to report biogenic CO₂ separately, for example from purchased biomass, will need to estimate it with another source. See [](ee/index.md#what-is-and-isnt-counted).
:::

:::{dropdown} Which GWP version is used?
IPCC AR6, 100-year time horizon. Sources that report in AR5 CO₂-equivalents are converted to AR6 gas by gas. Prior versions of USEEIO used earlier GWPs, so a share of the change versus those models comes from the GWP update. Cornerstone EEIO v1-2026 also fixes a double application of the AR5-to-AR6 conversion. See [](ee/index.md#gases-and-global-warming-potentials), the GWP tab described in [](factors/whats-in-a-release.md#auxiliary-tabs) and the bug fixes in the [](releases/change-log-v1-2026.md).
:::

## Verification, licensing and support

:::{dropdown} How do I trace a factor back to its data sources and methods?
Start with [](reference/methods-by-country.md), which lists the data and methods behind every country. The [IO model](io/index.md) and [GHG extension](ee/index.md) pages describe the method step by step, and the [](releases/change-log-v1-2026.md) lists what changed against USEEIO and CEDA. Methodology decisions are discussed openly on [GitHub](https://github.com/cornerstone-data/methods/discussions). Benchmark results are in [](benchmarking/index.md).
:::

:::{dropdown} How do I cite Cornerstone EEIO?
For the latest version, cite:

Li, M., Young, B., Tobin, B., Vendries Algarin, J., Birney, C., Maldonado, Y., Steffen, M., Cashman, S., Davis, S., Ingwersen, W., & Suh, S. (2026). Cornerstone EEIO Spend-based GHG Emission Factors (Version v1-2026) [Dataset]. Cornerstone Sustainability Data Initiative. <https://doi.org/10.5281/zenodo.24951731>

To cite a specific release, give its version and release date, for example Cornerstone EEIO v1-2026, released on December 8, 2026. See [](factors/whats-in-a-release.md#cover) and [](releases/index.md).
:::

:::{dropdown} What license are the factors under, and what attribution is required?
The factors are published by the Cornerstone Sustainability Data Initiative under a Creative Commons Attribution 4.0 International (CC BY 4.0) license. You can use and redistribute them, including commercially, as long as you give credit and indicate any changes. Please attribute the factors to Cornerstone EEIO. See [](factors/whats-in-a-release.md#cover).
:::

:::{dropdown} What does a country's tier mean for how much I can rely on its factors?
Countries are grouped in four tiers by the input-output data available for them. Tier 0 (US) has detailed annual tables, Tier 1 (China, Japan, South Korea, UK) uses detailed national tables, Tier 2 (60 countries) uses coarser multi-regional tables from FIGARO or ICIO, and Tier 3 (83 countries) has no table of its own in the model and uses a proxy table built from other countries. Factors for Tier 3 countries carry more uncertainty. See [](io/country-tiers.md) for the IO data, [](ee/country-tiers.md) for the emissions data and [](reference/methods-by-country.md).
:::

:::{dropdown} Can I get help applying the changes to my footprint?
For more detail, or custom support on how the changes affect your footprint, you can sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).
:::

:::{dropdown} How do I report a possible error or ask a question?
Email [team@cornerstonedata.org](mailto:team@cornerstonedata.org?subject=%5Bv1-2026%20feedback%5D) with the subject "[v1-2026 feedback]". Please include the sector code, the country, the year and the tab (`PRO` or `PUR`), so we can reproduce it. For additional support, enquire about the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
