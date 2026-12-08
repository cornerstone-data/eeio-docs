---
title: "Summary of changes vs. CEDA"
subtitle: "Cornerstone EEIO v1-2026 (final version)"
---

:::{tip} Summary
Cornerstone EEIO v1-2026 is the continuation of CEDA 2025. For the published countries, the production-weighted average emission factor falls by 16.4%, driven by methodology changes and data updates.
:::

:::{figure} ../images/summary-vs-ceda-v1-2026.png
:label: summary-vs-ceda-v1-2026
:alt: Waterfall chart of the production-weighted emission factor for the 65 published countries. From CEDA 2025 at 0.6824, data updates add 5.5 percent and methodology changes and bug fixes remove 21.9 percent, ending at 0.5706 for Cornerstone EEIO v1-2026, 16.4 percent lower.
:width: 80%

**Cornerstone EEIO v1-2026 against CEDA 2025.** Production-weighted total emission factor, in kg CO₂e per 2024 USD, split into data updates and methodology changes. The global average covers the 65 Tiers 0, 1 and 2 countries.
:::

::::{important} Your footprint may not follow the median
:class: dropdown
A company's change depends on which sectors and countries its spend falls in. A small median can hide large moves in individual sectors, in both directions. From a sample of 400 corporate footprints, the median company will experience a decrease of 12%.

:::{figure} ../images/company-footprint-change-ceda-v1-2026.png
:label: v1-2026-company-footprint-change-ceda
:alt: Histogram of the change in the footprint of 400 companies against CEDA 2025. Nearly all companies decrease, mostly between 0% and 30%, with a median of a 12% decrease. Three companies increase slightly.
:width: 90%

**Change in the footprint of 400 companies, Cornerstone EEIO v1-2026 against CEDA 2025.** Each bar groups companies by the percentage change in their total footprint, in 2.5-point bins. Bars outside the shaded ±20% band are in green.
:::
::::

## What drives the change for CEDA users

Three changes drive about 90% of the impact: global data updates, ABSR and sector-specific & benchmark informed improvements.

:::{figure} ../images/drivers-vs-ceda-v1-2026.png
:label: drivers-vs-ceda-v1-2026
:alt: Waterfall chart of the change in the production-weighted emission factor for the 65 published countries, from CEDA 2025 at 0.6824 to Cornerstone EEIO v1-2026 at 0.5706, 16.4 percent lower. Steps, in percent of CEDA 2025: model reconciliation plus 2.4, global data updates plus 5.5, bug fixes plus 0.3, ABSR minus 12.2, price indexes and exchange rates plus 1.6, sector-specific and benchmark informed improvements minus 14.1.
:width: 100%

**Change in the production-weighted emission factor from CEDA 2025 to Cornerstone EEIO v1-2026, by driver.** Percentages are changes relative to the CEDA 2025 baseline. The global average covers the 65 Tiers 0, 1 and 2 countries.
:::

### Global data update

#### New data for Europe and main trading countries

Cornerstone adopts the most recent release of FIGARO, Eurostat's official input-output and emissions dataset. FIGARO is more granular than the OECD dataset for Europe, is available as a time series through 2023, and is updated every year, matching Cornerstone's release cadence.

This data update lowers European factors across the board, with the most significant change in electricity which falls in every EU country. This change is driven by an increase in renewable energy and by an increase in energy prices due to the gas-supply shocks the Ukraine war has caused in Europe. For example, Germany's power factor fell by 55%, as renewables grew from 35% to over 50% of generation and wholesale power prices more than doubled.

:::{figure} ../images/germany-power-v1-2026.png
:label: v1-2026-germany-power
:alt: Bar showing that about 25% of the fall in Germany's power emission factor comes from a cleaner grid and about 75% from higher prices.
:width: 100%

**Germany's power emission factor falls by 55%.** About 25% of the change comes from a cleaner grid, as renewables grew from 35% to over 50% of generation, and about 75% from higher prices, as wholesale power prices more than doubled, from about €44 to €95 per MWh. Sources: Ember, Öko-Institut, SMARD, Vattenfall.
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

For the full list of data and methodology changes, see the [](change-log-v1-2026.md). For the equivalent summary against USEEIO, see [](summary-useeio-v1-2026.md).

For even additional details or custom support on how to navigate the changes in your footprint, sign up for a demo of the enterprise product [here](https://watershed.com/en-GB/solutions/ceda).

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
