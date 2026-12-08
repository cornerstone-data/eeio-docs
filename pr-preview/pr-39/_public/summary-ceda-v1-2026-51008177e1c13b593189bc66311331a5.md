---
title: "Summary of changes vs. CEDA"
subtitle: "Cornerstone EEIO v1-2026 (final version)"
---

:::{tip} Summary
Cornerstone EEIO v1-2026 is the continuation of CEDA 2025. For the published countries, the production-weighted average emission factor falls by 16.4%, from 0.6824 to 0.5706 kg CO₂e per 2024 USD. Methodology changes and bug fixes lower it by 21.9%. Data updates raise it by 5.5%.
:::

:::{figure} ../images/summary-vs-ceda-v1-2026.png
:label: summary-vs-ceda-v1-2026
:alt: Waterfall chart of the production-weighted emission factor for the 65 published countries. From CEDA 2025 at 0.6824, data updates add 5.5 percent and methodology changes and bug fixes remove 21.9 percent, ending at 0.5706 for Cornerstone EEIO v1-2026, 16.4 percent lower.
:width: 80%

**Cornerstone EEIO v1-2026 against CEDA 2025.** Production-weighted total emission factor, in kg CO₂e per 2024 USD, split into data updates and methodology changes (with bug fixes). The average covers the 65 Tier 1 and Tier 2 countries, whose factors Cornerstone publishes. Both versions use the same weights, the published gross output of the final version. CEDA 2025 is 0.6824, the value in the diagnostics runs from CEDA 2025 to the v1-2026-rc. The v1-2026 runs report CEDA 2025 at 0.6781, 0.6% lower, likely because of updated price indexes.
:::

::::{important} Your footprint may not follow the median
:class: dropdown
A company's change depends on which sectors and countries its spend falls in. A small median can hide large moves in individual sectors, in both directions. From a sample of 355 corporate footprints, the median company will experience a decrease of 12%.

:::{figure} ../images/company-footprint-change-ceda-v1-2026.png
:label: v1-2026-company-footprint-change-ceda
:alt: Histogram of the change in the footprint of 355 companies against CEDA 2025. Nearly all companies decrease, mostly between 0% and 30%, with a median of a 12% decrease. Three companies increase slightly.
:width: 90%

**Change in the footprint of 355 companies, Cornerstone EEIO v1-2026 against CEDA 2025.** Each bar groups companies by the percentage change in their total footprint, in 2.5-point bins. Bars outside the shaded ±20% band are in green.
:::
::::

## What drives the change for CEDA users

Two changes lower the factors most: the sector-specific and benchmark informed improvements, and the new structural reflection method (ABSR). The data updates, mostly China's 2023 data, raise them.

The chart groups some changes. **Model reconciliation** combines the US model changes (model reconciliation, nowcasting, facility-level data and transport GHG allocation), the rebuild of the rest of the world from its own tables, and the new valuation of US imports with the balance fixes. **Data updates** combines all data updates to the US, UK, China, Europe and other countries. **Bug fixes** combines the code fixes in the v1-2026-rc and the final version. **Sector-specific and benchmark informed improvements** combines the removal of the CEDA 2025 manual adjustments, the country fixes found by benchmarking with third-party data, the global electricity correction and the international transport harmonization.

:::{figure} ../images/drivers-vs-ceda-v1-2026.png
:label: drivers-vs-ceda-v1-2026
:alt: Waterfall chart of the change in the production-weighted emission factor for the 65 published countries, from CEDA 2025 at 0.6824 to Cornerstone EEIO v1-2026 at 0.5706, 16.4 percent lower. Steps, in percent of CEDA 2025: model reconciliation plus 2.4, data updates plus 5.5, bug fixes plus 0.3, ABSR minus 12.2, price indexes and exchange rates plus 1.6, sector-specific and benchmark informed improvements minus 14.1.
:width: 100%

**Change in the production-weighted emission factor from CEDA 2025 to Cornerstone EEIO v1-2026, by driver.** Percentages are changes relative to the CEDA 2025 baseline. The average covers the 65 Tier 1 and Tier 2 countries, whose factors Cornerstone publishes. Both versions use the same weights, the published gross output of the final version. Each step is the difference between two cumulative model runs, so its size depends on its position in the sequence. CEDA 2025 is 0.6824, the value in the diagnostics runs from CEDA 2025 to the v1-2026-rc. The v1-2026 runs report CEDA 2025 at 0.6781, 0.6% lower, likely because of updated price indexes. In the sector-specific and benchmark informed step, the removal of the CEDA 2025 manual adjustments lowers the factor by 15.0%, and the global electricity correction raises it by 2.4%.
:::

### Global data update

#### New data for Europe and main trading countries

Cornerstone adopts the most recent release of FIGARO, Eurostat's official input-output and emissions dataset. FIGARO is more granular than the OECD dataset for Europe, is available as a time series through 2023, and is updated every year, matching Cornerstone's release cadence.

This data update lowers European factors by about 25% in median. The most significant change is in electricity factors, which fall in every EU country. This change is driven by an increase in renewable energy and by an increase in energy prices due to the gas-supply shocks the Ukraine war has caused in Europe. For example, Germany's power factor fell by 56%, as renewables grew from 35% to over 50% of generation and wholesale power prices more than doubled.

:::{figure} ../images/germany-power-v1-2026.png
:label: v1-2026-germany-power
:alt: Bar showing that about 25% of the fall in Germany's power emission factor comes from a cleaner grid and about 75% from higher prices.
:width: 100%

**The FIGARO update lowers Germany's power emission factor by 56%.** About 25% of the change comes from a cleaner grid, as renewables grew from 35% to over 50% of generation, and about 75% from higher prices, as wholesale power prices more than doubled, from about €44 to €95 per MWh. Sources: Ember, Öko-Institut, SMARD, Vattenfall.
:::

### Auto-balanced structural reflection (ABSR)

Structural reflection is the method CEDA uses to maintain the same sectoral granularity across all countries.

The ABSR method is an improvement in this methodology. It achieves two goals that are hard to deliver together in a global model:

- All countries share the same 405 sectors, so emission factors compare like for like.
- Each economy balances production and consumption in terms of monetary transactions and emissions.

:::{figure} ../images/absr-diagram.png
:label: v1-2026-absr-diagram
:alt: Diagram of the ABSR method. Countries A, B and C start with different numbers of sectors, so the sector granularity varies by country. ABSR disaggregates and balances each economy, giving every country the same 405 sectors, with row and column totals that check out.
:width: 100%

**How ABSR works.** ABSR disaggregates each country's economy into the same 405 sectors and balances it, so that production and consumption match in both money and emissions.
:::

## Sector-specific & benchmark informed improvements

Cornerstone uses benchmark data built from about 1,000 sources to review the key sectors that drive about 50% of global emissions. Each review ends in one of three outcomes:

- **Sharper benchmark.** Scope and price assumptions are aligned, so the external reference is directly comparable to the model. One example is US electricity: the benchmark covered only private utilities, while the model also includes state and local utilities. Aligning scope reduces the gap.
- **Model improvement.** The gap is traced to a data source or an allocation method, and fixed with more data or a corrected implementation. One example is dairy in Brazil: the model was allocating methane from beef to dairy for lack of country-specific data. The model now uses Brazil's national accounts of emissions and output for this sector, reducing the gap.
- **Known discrepancy.** The difference is documented, because of a limitation in how the model is built or a gap in the data. One example is US oil and gas: the benchmark roughly doubles methane using aerial and satellite measurements. The model uses the EPA inventory, as for every other sector. This is documented as a known discrepancy.

In addition to the benchmark improvements, two sectors were significantly improved in this version of the model: electricity and international transportation.

[See example on electricity changes].

For the full list of data and methodology changes, see the [](change-log-v1-2026.md). For the equivalent summary against USEEIO, see [](summary-useeio-v1-2026.md).

For even additional details or custom support on how to navigate the changes in your footprint, sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).
