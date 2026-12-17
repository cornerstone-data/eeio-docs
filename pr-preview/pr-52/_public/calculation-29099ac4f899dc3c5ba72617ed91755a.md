---
title: "Calculating the emission factors"
---

:::{tip} Summary
The emission factors are the model's total emission factors (`n`): the CO₂e emitted across the whole supply chain per dollar of each commodity, by the country that produces it. This page follows the calculation from the matrices of [the IO model](../io/index.md) and [the GHG extension](../ee/index.md) to the published producer-price (PRO) and purchaser-price (PUR) factors for each year.
:::

:::{figure} ../figures/diagrams/ef-pipeline.svg
:label: fig-ef-pipeline
:alt: d and B, in CO2e, and L feed step 1. Step 1 calculates the total emission factors, M equals B times L by gas and n equals d times L in total. Step 2 forms regional averages and fills gaps. Step 3 re-prices the 2024 factors to 2025 and 2026, giving the producer-price factors. Step 4 multiplies by phi, the producer share of the purchaser price, giving the purchaser-price factors. Notes say steps 1 and 2 are in U.S. dollars of the model year at producer price, step 3 uses each country's own price index, step 4 uses U.S. trade and transport margins, and margin emissions are published separately.
From the model matrices to the published factors. Each model year from 2017 to 2024 is calculated in its own year's dollars; the 2025 and 2026 factors are re-priced from 2024. `φ` is the producer share of the purchaser price.
:::

## From the model to total emission factors

The IO model gives the total requirements `L`, the output needed from every sector in every country per dollar of final demand (see [](../io/index.md#total-requirements)). The GHG extension gives the direct emission intensities `B`, the emissions of each gas a sector emits per dollar of its own output (see [](../ee/index.md)). Each gas is weighted by its 100-year GWP from the IPCC AR6 as its emissions enter the model, so `B` is already in kg CO₂e per dollar, one row per gas (see [](../ee/index.md#gases-and-global-warming-potentials)). Adding up its rows gives the direct emission factors `d`, what a sector emits itself per dollar.

The total emission factors take one step: multiplying by `L` traces each sector's direct emissions through every round of suppliers.

- `M = B × L` gives the total emission factors by gas. A column of `M` gives, for \$1 of one commodity from one country, the CO₂e of each gas emitted anywhere in its supply chain. These are the gas columns of the release.
- `n = d × L`, which equals the sum of the rows of `M`, gives the total emission factors. This is the Total GHGs column of the release.

For the 65 countries in Tiers 0 to 2 and the rest-of-world region, `L` is solved once for the whole multi-region table, so `M` follows supply chains across every border in the table. Each column of `n` is one commodity produced in one country, so a factor describes where a product is made, not where it is bought.

The factors are per dollar of commodity output at producer price, in U.S. dollars of the model year (2017 to 2024). They include every upstream supplier, but not the trade and transport services between the producer and the buyer, which are handled in [](#purchaser-price) and [](margins.md).

The direct emission factors `d` are part of the model but are not published as a separate table.

## Tier 3 countries

The 83 Tier 3 countries are not part of the multi-region table, so their factors are calculated one country at a time, from the proxy table and proxy emissions described in [](../io/country-tiers.md#tier-3-proxy-tables) and [](../ee/country-tiers.md#tier-3-proxy-emissions). Each country's domestic inputs carry its own direct emission intensities through its domestic total requirements, `(I − Adom)⁻¹`. Its imported inputs carry the total emission factors of the countries it imports them from: each imported product takes the country's import origins in BACI trade data [@gaulierBACIInternationalTrade2010] over the multi-region table's countries and rest of world, and products BACI does not cover take the country's import origins for all goods. The two parts are added to give the country's `M`.

## Regional and global averages

The release has a factor for each of 21 regions and one global average (`GLOB`). For each sector and each gas, a regional factor is the average of its member countries' factors, weighted by each country's output of that sector in the same year's dollars (`q`):

`n_region = Σ (n_country × q_country) ÷ Σ q_country`

Only countries in Tiers 0 to 2 have output data in the model, so Tier 3 countries are not included in the weighted average, even where they belong to the region. A region with no Tier 0 to 2 member uses the simple average of its members' factors instead. The global average is weighted the same way over every Tier 0 to 2 country. The rest-of-world region is used only inside the model and is not published.

## Filling missing country factors

A few country–sector combinations have a total factor of exactly zero, because the source tables have no output or no emissions for that sector in that country. A zero factor would understate emissions for anyone buying from that sector, so it is treated as missing: the country's factor is replaced by its region's factor, or by the global average where the regional factor is also zero. The replacement applies to every gas.

(reporting-years)=
## From the base year to each reporting year

The model is built for each year from 2017 to 2024, and each model year's factors are per dollar of that year. Every source is converted to U.S. dollars at the data year's exchange rate and moved to the model year with each country's own price index (see [](../io/country-tiers.md#prices-and-exchange-rates)).

There is no model for 2025 or 2026. Their factors are re-priced from the 2024 factors, country by country and sector by sector:

`n_t = n_2024 × PI(2024) ÷ PI(t)`

where `PI` is the sector's price index and `t` is the year. When a sector's prices rise, each dollar buys less of its output, so the factor per dollar falls. The emissions behind the factors are the same; only the dollar they are expressed in changes. Each year's factors are therefore in current dollars of that year.

Each country uses its own price index, the one that moves its tables between model years, in U.S. dollars. For 2025 it is that index's 2025 value. For 2026, which the index does not reach, each country's 2025 level moves by its consumer price inflation forecast in the IMF World Economic Outlook [@imfWorldEconomicOutlook2026] and by its exchange rate against the dollar, the year-to-date mean from Open Exchange Rates [@oxrExchangeRates2026]. The United States uses the Cornerstone price index, the BEA price index for gross output by industry with EIA retail electricity prices, whose 2026 value is the mean of the quarters published at the time of the release; Iran and Lebanon also use it. Regional and global averages are formed from the re-priced country factors, weighted by output in the same year's dollars.

(purchaser-price)=
## From producer to purchaser price

A purchaser pays more than the producer receives: wholesale, retail and transport businesses add their margins on the way to the buyer. Each dollar at purchaser price therefore contains less of the product itself. The purchaser-price factor converts the producer-price factor to this larger dollar:

`n_PUR = n_PRO × φ`, where `φ = 1 ÷ (1 + Σ A_margin)`

Here `A_margin` holds the margins paid on each commodity, in dollars of margin per dollar of the commodity at producer price, one row per margin sector, and `φ` is the producer share of the purchaser price.

- **Margins come from the U.S.** `A_margin` is built from U.S. margin data, on the industry-average margins paid by industries and business investment. The same `φ` is applied to every country, region and the global average (see the [key assumptions](../io/country-tiers.md#prices-and-exchange-rates) for the IO tables).
- **Services and electricity have `φ = 1`.** They carry no trade margins, so their producer- and purchaser-price factors are the same.
- **Each year has its own `φ`.** The margin coefficients are re-priced to each year with the price indexes of the margin sector and of the commodity, so `φ` changes slightly from year to year.

The purchaser-price factor covers the emissions of making the product only. The emissions of the margin services themselves, such as running warehouses, stores and trucks, are not added to it; they are prepared as separate [margin emission factors](margins.md).

## Rounding

Published factors are rounded to three significant figures. Total GHGs is rounded from the unrounded total, so it may not equal the sum of the rounded gas values.

:::{important} Key assumptions
:class: dropdown
**2025 and 2026 factors reflect price changes only**

- **Assumption:** The supply chains and emission intensities of the 2024 model also describe 2025 and 2026. The factors for those years differ from 2024 only by the change in each sector's price.
- **Why we make it:** Input-output tables and emissions data for 2025 and 2026 are not yet available for any country.
- **How it affects results:** Real changes after 2024, such as a cleaner electricity grid or a shift in where inputs are bought, are not captured in the 2025 and 2026 factors.

**2026 prices are projected**

- **Assumption:** In 2026, every sector in a country follows the country's forecast consumer price inflation and its exchange rate to date.
- **Why we make it:** Sector price indexes for 2026 are not yet published outside the United States.
- **How it affects results:** Where a sector's prices move differently from the country's consumer prices in 2026, such as fuels or metals, its 2026 factor is too high or too low. The 2026 factors will be revised when the next release adds that year's prices.

**U.S. margins in purchaser prices**

- **Assumption:** The U.S. share of trade and transport margins in each commodity's purchaser price applies in every country.
- **Why we make it:** Margin data comparable to the U.S. tables are not available for every country.
- **How it affects results:** Where a country's margins differ from the U.S., its purchaser-price factors could be too high or too low. Producer-price factors are not affected.

**Gross-output weights for regional averages**

- **Assumption:** A region's factor for a sector is the average of its member countries' factors weighted by their output of that sector, using only countries in Tiers 0 to 2.
- **Why we make it:** Output is the best available measure of how much of a sector's supply each country provides, and it is available only for countries with IO tables.
- **How it affects results:** The regional factor reflects the region's largest producers. Where a region's Tier 3 members produce differently from its Tier 0 to 2 members, their purchases are better represented by their own country factors.
:::

:::{seealso} Learn more
- Calculating total requirements and multipliers: the standard textbook on IO analysis [@millerInputoutputAnalysisFoundations2022]
- How BEA builds the U.S. IO accounts, including margins and price bases [@beaConceptsMethodsUS2009]
- How to choose between producer and purchaser price: [](user-guidance.md#choose-between-purchaser-and-producer-price)
- What each published table contains: [](whats-in-a-release.md)
- The U.S. part of the model as single-region matrices: [](single-region.md)
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
