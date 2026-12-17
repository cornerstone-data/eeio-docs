---
title: "The IO model: overview"
---

:::{tip} Summary
Cornerstone uses standardized national input-output tables to represent production recipes and link them with global trade data, thus representing domestic and international supply chains. The model is built once for each year from 2017 to 2024.
:::

## Preparing the IO tables

Every country enters the model as a national IO table, but countries don't all start from the same kind of table. The first step is to collect the best available table for each country and record where it came from: the source, version, year, valuation, and sector detail. Which table we start from depends on the country's {term}`tier <Country tier>`: the U.S. starts from {term}`Make and Use tables <Make/Use framework>` that Cornerstone produces for each year using BEA's methodology, after {term}`redefinitions <Redefinitions>` and following BEA's 2017 detailed schema, while other countries start from national statistical agency tables, {term}`FIGARO` or {term}`ICIO`, or a proxy table. See [](country-tiers.md) for what each tier starts from.

The detailed U.S. structure sets the model's common sector list, and it is used to split other countries' coarser sectors (see {term}`ABSR`). Sector lists and currencies are reconciled in the later steps: mapping to the common sector list, linking with trade data, and balancing.

## One model for each year

The Cornerstone EEIO is a series of models, one for each year from 2017 to 2024. Each model year is built from that year's data wherever it is published: the U.S. tables, the U.K. tables, the FIGARO and ICIO tables, and the bilateral trade data ({term}`BACI`).

Some tables stop before 2024, or exist for one year only. China's table is for 2023, Japan's for 2020 and South Korea's for 2018. FIGARO's tables used here end in 2023, and the ICIO's in 2022. Where a table's year differs from the model year, the table is scaled to the model year in two ways:

- **Price.** Each sector's values are moved to the model year's prices with the country's own price index, in U.S. dollars (see [](country-tiers.md#prices-and-exchange-rates)).
- **Volume.** Each sector's output and final demand are moved by how much the economy grew in real terms: by the sector's own physical output where an official series exists, such as electricity generation or crude steel, and otherwise by real GDP.

The input recipe (`A`) stays the table's own. So a scaled table has the model year's prices and amounts, but the data year's recipes. The data year used for each source and model year is listed in [](country-tiers.md#data-years).

## What's in the tables

:::{figure} ../figures/diagrams/io-supply-use.svg
:label: fig-supply-use
:alt: Two block diagrams. The Supply table has industries as rows and commodities as columns, with row sums giving industry output x, column sums giving commodity output q, and a row of imports below. The Use table has commodities as rows, with industry columns and final demand columns, value added below the industry columns, and industry column sums giving industry output x.
The Supply and Use tables. Supply shows who makes each commodity; Use shows who buys it and what each industry adds in value. The Make table (\*) is a variant of Supply that leaves imports to the Use table.
:::

An economy's IO accounts come as a pair of tables.

**Supply** (`V`) records the production of each commodity by each domestic industry, plus imports of each commodity. The **Make** table, used for the U.S., is a variant: it has the same production block but no imports row. Imports appear instead in the Use table's final demand, as a negative column. Either way, the production block gives two output totals:

- **Industry output** `x`: the sum across an industry's row, which is everything the industry makes, including secondary products.
- **Commodity output** `q`: the sum down a commodity's column, which is everything domestic industries make of that commodity. Adding imports gives the total supply of the commodity.

**Use** (`U` and `y`) records who buys each commodity:

- **Intermediate use** (`U`): the commodities each industry buys as inputs.
- **Final demand** (`y`): the commodities bought by final users, namely households, government, investment, and exports.
- **Value added**: below each industry's inputs, its wages, taxes on production, and profits.

The two tables balance. For each commodity, total supply equals total use. For each industry, inputs plus value added equal the industry's output `x`.

## Domestic and imported use

:::{figure} ../figures/diagrams/io-domestic-imported.svg
:label: fig-domestic-imported
:alt: The Use table equals a domestic use table plus an imported use table. Domestic use has Udom for industries and ydom plus exports for final demand, which together form ynab (y for national accounting balance). Imported use has Uimp for industries and yimp for final demand.
The Use table is split into domestic and imported use, for industries and final users alike.
:::

A purchase can come from a domestic producer or from abroad, and the two lead to different supply chains. So the Use table is split in two:

- **Domestic use** (`Udom`, `ydom`): commodities bought from domestic producers.
- **Imported use** (`Uimp`, `yimp`): commodities bought from producers in other countries.

`U = Udom + Uimp`. Final demand splits the same way, with exports on the domestic side: `y = ydom + exports + yimp`. Imported use is later traced back to the countries that made the imports, using trade data. How each country's tables arrive at this split is described in [](country-tiers.md).

## From tables to direct requirements (`A`)

:::{figure} ../figures/diagrams/io-tables-to-a.svg
:label: fig-tables-to-a
:alt: Domestic use divided by industry output, times the Supply table divided by commodity output, equals Adom. The same steps with imported use give Aimp.
Domestic and imported direct requirements are built from the same two steps.
:::

The direct requirements tables turn the Supply and Use tables into recipes: the inputs needed to make \$1 of each commodity. They take three steps.

1. **Inputs per dollar of industry output.** Divide each industry's column of domestic use by its output `x`.
2. **Market shares.** Divide each commodity's column of the Supply table by its output `q`. This gives the share of each commodity made by each industry.
3. **Combine.** Multiply the two to get inputs per dollar of each *commodity*. Doing this with domestic use gives `Adom`; doing it with imported use gives `Aimp`.

For more details on the math behind it, contact [team@cornerstonedata.org](mailto:team@cornerstonedata.org). 

`Adom` and `Aimp` add up to the total direct requirements `A`. A column of `A` is the input recipe for \$1 of that commodity, split by where the inputs come from.

Tables that are already symmetric, with the same sectors on rows and columns, skip step 2: their domestic and imported use are divided by output directly. This applies to the Tier 1 and Tier 2 tables.

A few published tables record a negative purchase between two industries, such as one cell of the U.K. table. Negative inputs have no meaning as a recipe, so they are set to zero.

## Final demand for the national accounting balance

Final demand in the Use table includes purchases of imports. To match domestic production, we need final demand for *domestic* products only. We call this `ynab`, the final demand for the national accounting balance: domestic final demand for domestic products (`ydom`) plus exports.

Here `ydom` is what households, government, and investment buy from domestic producers, and `yimp` is what they buy from abroad. Imports not bought by industries go to final users, so `yimp` is total imports less the row sums of `Uimp`. Exports are the country's own production, so they count toward `ynab` in full.

With `ynab`, the model reproduces the country's commodity output: running `ynab` through the domestic supply chain (the Leontief inverse of `Adom`) gives back `q`. This is a check that the tables, `Adom`, and `ynab` are consistent.

(the-common-sectors)=
## The common sectors

The common sector list follows BEA's 2017 detailed commodities after redefinitions, with Cornerstone's changes (see [](../releases/change-log-v1-2026.md#change-log-v1-2026-model-reconciliation)). Every country has the same 405 sectors in the model. Two changes for v1-2026 give this count:

- **Electricity delivery is its own sector.** Electricity is split into generation and delivery (transmission, distribution, and retail supply), as in the U.S. tables. The split is made for the U.S., China, Japan, South Korea, the United Kingdom, and most Tier 2 countries (see [](country-tiers.md#electricity-generation-and-delivery)).
- **Customs duties are not a sector.** BEA's tables carry customs duties as a row so that imports add up at the right value. Nobody buys or makes them, so they are left out of the model.

The published factors have 405 sectors too, but not quite the same ones. Electricity is published as one factor per dollar of electricity bill, which combines generation and delivery in the shares each country's buyers pay for them. And waste management and remediation services (`562000`) are published as the output-weighted average of the seven detailed waste sectors, for spending that doesn't say which kind of waste service it bought.

(absr)=
## From coarse tables to the common sectors (ABSR)

:::{figure} ../images/absr-diagram.png
:label: fig-absr-io
:alt: Diagram of the ABSR method. Countries A, B and C start with different numbers of sectors, so the sector granularity varies by country. ABSR disaggregates and balances each economy, giving every country the same 405 sectors, with row and column totals that check out.
{term}`ABSR` gives every country the same 405 sectors and keeps each economy balanced.
:::

Tier 2 tables have 50 to 64 sectors, and the model has 405. For example, FIGARO has one sector for computer, electronic, and optical products. The common sector list has separate sectors for computers, semiconductors, communications equipment, and more. {term}`ABSR` brings each Tier 2 table to the common sectors in two steps.

1. **Structural reflection.** Each coarse sector is split into its common sectors, using the U.S. structure as weights ({term}`structural reflection <Structural reflection>`). The country's own table sets the total for each coarse sector; the U.S. tables set only how that total is shared. Where the U.S. weights would give a detailed sector more inputs per dollar than it can carry, its inputs are scaled down to a cap. In Tier 1 tables, the inputs cut move to the other detailed sectors split from the same national sector, so the national sector keeps its table totals. Emissions are split the same way, weighted by U.S. emission intensities (see [](../ee/index.md)). For reflection, the U.S. electricity generation and delivery sectors are added back together, because most countries' coarse electricity sector includes both.
2. **Balance.** Once all countries are linked through trade, the table is balanced with {term}`RAS` (step 4 [below](#from-single-country-tables-to-the-multi-region-model)). Each country's sales then add up to its output. Each country's domestic recipe (`Adom`) is held fixed. The adjustments go to imported inputs and final demand, where the source data are least certain.

As a result, every country has the same 405 sectors, so factors compare like for like. Emissions traced through supply chains also add up to each country's production emissions (see [](../validation/index.md)).

**Is this standard practice?** Yes. Both steps are established IO techniques. Splitting a coarse table into finer sectors is known as disaggregation [@lindnerDisaggregatingInputOutput2012]. RAS is the standard way to balance a table to known totals [@millerInputoutputAnalysisFoundations2022]. Global multi-regional databases also combine the two to reach one detailed table. Eora combines national tables of very different detail into one balanced table [@lenzenBuildingEora2013]. EXIOBASE uses auxiliary data to estimate product detail that its sources do not publish [@stadlerEXIOBASEDevelopingTime2018].

Cornerstone makes two choices of its own. The U.S. tables supply the detail, because they are the most detailed tables in the model. And the balance leaves each country's domestic recipe unchanged.

(from-single-country-tables-to-the-multi-region-model)=
## From single-country tables to the multi-region model

:::{figure} ../figures/diagrams/io-mrio-blocks.svg
:label: fig-mrio-blocks
:alt: A block matrix with countries as both rows and columns. Diagonal blocks are each country's domestic direct requirements Adom. Off-diagonal blocks are imports from the row country to the column country. A side panel shows Country 2's imported direct requirements Aimp being multiplied by trade shares by origin and product, giving separate blocks of imports from Country 1, Country 3, and the rest of the world.
The {term}`MRIO` direct requirements table. Each country's domestic inputs sit on the diagonal; its imported inputs are spread down its column by country of origin.
:::

Each country's tables say how much of its inputs are imported, but not where they come from. The multi-region model links the countries so that a supply chain can be followed across borders.

1. **Put every country in one table.** The 65 countries in Tiers 0 to 2 each get their own block, so `A` is a 65 × 65 grid of country blocks, each 405 × 405 sectors. Each country's `Adom` sits on the diagonal. A country's column holds everything its industries buy; the rows say which country sold it.
2. **Split imports by origin.** Each country's `Aimp` is spread down its column using bilateral trade data ({term}`BACI`) for the model year: for each product, the share the country imports from each origin. Trade data are classified by Harmonized System (HS) product codes, which are mapped to the common sectors with a correspondence built from U.S. Census import data. Products the trade data don't cover, mostly services, use origin shares from {term}`FIGARO` or {term}`ICIO`. Imported final demand (`yimp`) is split the same way. U.S. imports are valued without customs duties, freight, and insurance, so that they sit on the same basis as the producer-price recipes they are linked to (see [](country-tiers.md)).
3. **Add the rest of the world.** Imports from countries outside the table come from a rest-of-world region, added as one more block, so `A` is a 66 × 66 grid of country blocks. The region is built from the ICIO's own tables for the economies that have no block of their own, such as Bangladesh, Egypt, Nigeria, Pakistan, Ukraine, and the United Arab Emirates, plus the ICIO's own rest of the world. They are pooled into one table, with trade among them counted as domestic. The region buys imports from the other 65 countries, as they buy from it, and is mapped to the common sectors with {term}`ABSR` like an ICIO country. It is separate from the proxy table used for Tier 3 countries' own factors (see [](country-tiers.md)).
4. **Balance.** {term}`RAS` balances the table, so each country's sales to all users, at home and abroad, add up to its output. It adjusts imported intermediate inputs and final demand together. RAS does not change any country's domestic recipe (`Adom`); it makes small adjustments to the import coefficients. Together with structural reflection, this step makes up the {ref}`ABSR <absr>` method.
5. **Solve.** The total requirements (`L`) are calculated for the whole table at once, so supply chains that cross several borders are captured in full (see [below](#total-requirements)).

The other 83 of the model's 148 countries (Tier 3) are linked to this table more simply; see [](country-tiers.md).

(total-requirements)=
## Total requirements (`L`)

`A` shows only a sector's direct suppliers. Take \$1 of furniture. Its column of `A` lists what the furniture maker buys to make it: lumber, hardware, electricity, transport. These are the **first tier** of the supply chain.

Each of those suppliers has its own column in `A`. The sawmill buys logs, fuel, and machinery; the power plant buys fuel and equipment. These purchases are the **second tier**. Each supplier's column is scaled by how much of it the first tier needs: if the furniture maker buys 20 cents of lumber for each \$1 of furniture, the sawmill's whole recipe is multiplied by 0.20. The second-tier suppliers have their own suppliers, the third tier, scaled again by what the second tier needs, and so on, without end. In the multi-region model the trace crosses borders: a second-tier supplier may be a steel mill in another country.

Each tier is smaller than the one before, because every dollar of output pays for value added (wages, taxes, profits) as well as purchases. So the tiers add up to a finite total: everything produced, anywhere in the supply chain, to deliver \$1 of each commodity to a final user. Written out, that total is `I + A + A² + A³ + …`, where `I` is the \$1 of the commodity itself, `A` the first tier, `A²` the second, and so on.

There is a simple way to calculate this infinite sum all at once: a special inverse of `A`, `(I − A)⁻¹`, called the Leontief inverse after the economist Wassily Leontief. That is why the result is called `L`. A column of `L` shows the total output needed from every sector, in every country, for \$1 of final demand for that commodity.

:::{note}
The tiers here are rounds of suppliers in a supply chain. They are not the same as the {term}`country tiers <Country tier>`, which describe the data available for each country.
:::

<!--
### What the model can and can't trace

`L` follows supply chains through the 66 regions in the multi-region table. The 83 Tier 3 countries are not separate parts of that table, so supply chains can't be traced to them one by one.

| Question | Can the model answer it? |
|---|---|
| How much of a U.S. product's supply chain is in China, Germany, or Korea? | Yes. Each of the 65 countries has its own part of the table. |
| How much is in Kenya or Egypt specifically? | No. Imports from all countries outside the table are grouped into the rest-of-world region. |
| Do the emissions traced to the rest of the world reflect those countries? | In part. The region's input recipe comes from the ICIO's tables for the economies outside the table, pooled; its emissions are their pooled national totals, split by U.S. intensities within each ICIO sector. |
| Where do a Tier 3 country's own supply chains lead? | To its own economy, and to its imports, traced through the multi-region table by where it buys each product. |
-->

:::{important} Key assumptions
:class: dropdown
**Industry technology**

- **Assumption:** An industry uses the same input recipe for everything it makes, its primary product and any secondary products alike. This is what lets the market shares (`V` ÷ `q`) turn industry recipes into commodity recipes.
- **Why we make it:** It is the standard assumption for building commodity-by-commodity tables from Supply and Use tables, and unlike the alternative (commodity technology) it never produces negative requirements.
- **How it affects results:** A secondary product takes on its producer's recipe. Using U.S. tables after {term}`redefinitions <Redefinitions>` keeps secondary products, and so this effect, small.

**U.S. structure for finer detail**

- **Assumption:** In a Tier 2 country, each coarse sector shares its output, inputs, and emissions among its common sectors the same way the U.S. does.
- **Why we make it:** The U.S. tables are the most detailed tables in the model. The country keeps its own total for each coarse sector, so the assumption affects only the split within that sector.
- **How it affects results:** Where a country's mix within a coarse sector differs from the U.S. mix, the factors for its common sectors follow the U.S. mix. For example, a country that makes more consumer electronics and fewer semiconductors than the U.S. gets the U.S. split between the two.
- **Alternatives or sensitivity tested:** Where better data exist, they replace the U.S. weights. Several of the Tier 2 tables' broad sectors, such as electricity, gas, and heat; water and waste; basic metals; mining; and agriculture, are split with the country's own data before ABSR (see [](country-tiers.md)). Third-party benchmarks review the sectors behind about 50% of global emissions (see [](../benchmarking/index.md)).

**Import proportionality**

- **Assumption:** Within a country, every buyer of a product gets the same mix of origins. If a country imports 30% of its steel from Korea, every industry that buys imported steel gets 30% of it from Korea.
- **Why we make it:** Trade data record which countries trade each product, but not which industry buys the imports.
- **How it affects results:** An industry that in reality buys mostly from one origin gets the national average mix instead. Where origins differ a lot in emission intensity, this can move that industry's factors.

**One HS correspondence for every year**

- **Assumption:** Trade data are mapped from HS products to the common sectors with one correspondence, weighted by U.S. imports in 2024, for every country and year.
- **Why we make it:** Where an HS product maps to more than one sector, a weight is needed to share it. U.S. import data are the most detailed source that links HS products to the BEA sectors.
- **How it affects results:** Where a country's mix within an HS product differs from the U.S. import mix, its import origins by sector follow the U.S. mix. The trade values themselves are each year's own.

**The rest of the world is one pooled economy**

- **Assumption:** The rest-of-world region stands in for every country outside the multi-region table, including all Tier 3 countries, as a source of imports. It is one pooled economy, built from the ICIO tables of the economies without a block of their own.
- **Why we make it:** These countries don't have tables at the sector detail and quality of Tiers 0 to 2, and imports from each are too small to trace one by one.
- **How it affects results:** Imports from Tier 3 countries carry the pooled region's emission intensities rather than their own. Supply chains can't be traced to individual Tier 3 countries.

**Data-year recipes and shares still apply in the model year**

- **Assumption:** Where a source has no table for the model year, its latest table is scaled to the model year by price and volume, and its input recipes, origin shares, and gap-fill shares are taken as they are. For example, the 2024 model uses China's 2023 table, Japan's 2020 table, Korea's 2018 table, FIGARO's 2023 tables and the ICIO's 2022 tables.
- **Why we make it:** National tables, multi-regional databases, and trade data are published on different schedules, and we use the most recent of each.
- **How it affects results:** Where an economy's structure, or what it buys from whom, changed between the data year and the model year, the model reflects the earlier pattern. Output and prices are the model year's, so each sector's size is right even where its recipe is older. How emissions are moved to the model year is described in [](../ee/index.md). The years used for each country are listed in [](country-tiers.md#data-years) and [](../reference/methods-by-country.md).

**Each country's own prices**

- **Assumption:** Each country's output is moved between years with its own price index for each sector, in U.S. dollars at published exchange rates. So the factors for each model year are per U.S. dollar of that year at each country's own prices, and a country's factors for different years can be compared in real 2024 dollars with that country's index.
- **Why we make it:** Prices change at different rates in different countries and sectors, and exchange rates move too. A sector whose prices rise faster than the dollar buys less output per dollar, so its factor per dollar should fall by the same amount.
- **How it affects results:** Where a country publishes few producer prices, most of its sectors move with its consumer prices and exchange rate, so their factors carry those countries' general inflation rather than each sector's own (see [](country-tiers.md#prices-and-exchange-rates)).
:::


## Learn more

-  Supply, Use, and IO tables in national accounts - the United Nations Handbook [@unitednationsHandbookSupplyUse2018]
- The standard textbook on IO analysis [@millerInputoutputAnalysisFoundations2022];
-  How BEA builds the U.S. IO accounts [@beaConceptsMethodsUS2009]
- Disaggregating IO tables with incomplete information [@lindnerDisaggregatingInputOutput2012]
- How two global MRIO databases reach a common, detailed sector list: Eora [@lenzenBuildingEora2013] and EXIOBASE [@stadlerEXIOBASEDevelopingTime2018]

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
