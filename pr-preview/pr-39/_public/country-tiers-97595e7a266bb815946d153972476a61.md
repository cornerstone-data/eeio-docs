---
title: "IO sources by country tier"
---

:::{tip} Summary
Countries are grouped into tiers by the IO data available for them, from the most detailed and annually updated (Tier 0) to countries with no usable published table (Tier 3).
:::

:::{figure} ../figures/diagrams/country-tiers-map.svg
:label: fig-tiers-map
:alt: World map with countries shaded by tier. The United States is darkest (Tier 0). China, Japan, South Korea, and the United Kingdom are Tier 1. Most of Europe, the Americas, Russia, India, Southeast Asia, and Australia are Tier 2. Much of Africa, the Middle East, Central and South Asia, and the Caribbean and Pacific islands are Tier 3. Some countries, including Greenland, Libya, Serbia, the Democratic Republic of the Congo, Venezuela, and several Central Asian countries, are not modeled separately and are part of the rest of the world.
Countries by tier. Darker means more detailed IO data. Small countries are shown as dots. Countries in gray are not modeled separately; they are part of the rest-of-world region.
:::

## What each tier starts from

The model covers 148 countries plus a rest-of-world region. A country's tier sets which type of table it starts from, how much sector detail that table has, and how it is valued.

| {term}`Country tier` | Countries | Share of world GDP | Starting tables |
|---|---|---|---|
| Tier 0 | United States | 26.2% | {term}`Make and Use tables <Make/Use framework>` for 2024 produced by Cornerstone (nowcast), after {term}`redefinitions <Redefinitions>`, following BEA's 2017 detailed schema |
| Tier 1 | China, Japan, South Korea, United Kingdom | 25.5% | IO tables published by each country's statistical agency |
| Tier 2 | 60 countries | 40.7% | The country's table from {term}`FIGARO` (40 countries) or the {term}`ICIO` (20 countries) |
| Tier 3 | 83 countries | 5.2% | Proxy table recreated from other countries with available data |

Share of world GDP is each tier's 2024 GDP in current US dollars divided by world GDP. Source: World Bank, World Development Indicators (`NY.GDP.MKTP.CD`), retrieved October 2026. The shares sum to less than 100% because countries in the rest-of-world region are not counted, and because the World Bank does not report Taiwan (Tier 2).

## Tier 0: Detailed, annual IO tables

The U.S. starts from Make and Use tables for 2024 that Cornerstone produces each year (nowcasted tables). They follow the schema of the Bureau of Economic Analysis (BEA) 2017 detailed tables, after redefinitions. BEA's own detailed tables come out only every five years, and the latest are for 2017; our tables estimate the 2024 economy in the same form. In additional to Make and Use tables, we also estimate the Import Matrix, which defines the import proportion of each cell in the Use table. 

**Why after redefinitions?** Many establishments make secondary products. A hotel runs a restaurant, for example, or a manufacturer does its own repair work. Redefinitions move these secondary products, and the inputs used to make them, to the industry where they are the primary product. Each industry's input recipe then describes the product it is named for more closely, which makes for cleaner emission factors.

The U.S. tables have 405 sectors. The U.S. tables matter beyond the U.S.: their detailed structure sets the model's common sector list, and it is used to split other countries' coarser sectors (see {term}`ABSR`).

## Tier 1: Detailed, periodic national IO tables

Four countries have detailed national IO tables that we use directly.

| Country | Source table | Data year | Sectors | Imports | Units |
|---|---|---|---|---|---|
| China | National Bureau of Statistics national IO table | 2023 | 211 | Not separated in the source; split using China's domestic and import shares from FIGARO 2023 data | 10,000 yuan |
| Japan | Input-Output Tables for Japan | 2020 | 390 | Separate domestic and import tables | Million yen |
| South Korea | Bank of Korea input-output tables, detailed | 2018 | 381 | Separate domestic and import tables | Million won |
| United Kingdom | ONS Input-Output Analytical Tables, product by product | 2023 | 104 | Separate imports use table | £ million |

All four are symmetric IO tables, with the same sectors on rows and columns. Each one is prepared the same way:

1. **Map to the common sectors.** A correspondence links each national sector to one or more of the 405 common sectors. Where one national sector covers several common sectors, it is split using the U.S. structure as weights ({term}`structural reflection <Structural reflection>`).
2. **Split domestic and imported inputs** using the country's own domestic and import shares (for China, FIGARO's shares for China).
3. **Convert to U.S. dollars.** Values are converted at the data year's average exchange rate, then moved to the model year's prices with the country's own price indexes, expressed in U.S. dollars. For China these are the National Bureau of Statistics producer price indexes for farm and industrial products, and its value-added deflators by industry for services [@nbsNationalDataAnnual2026].
4. **Keep the country's total output.** Total output by sector is anchored to the source table's gross output in the data year.

### China

China's table needs more work than the other three, because some of its sectors are broader than the common sectors in ways the U.S. structure splits poorly.

- **Splits by China's own output.** Inside four national sectors, China's own output shares replace the U.S. weights: farm sectors by FAOSTAT value of production [@faoFAOSTATValueAgricultural2025]; cement, lime, and plaster by China's economic census output; non-ferrous metals by census output, keeping aluminum rolling out of aluminum smelting; and ovens, fans, and packaging machinery, which also takes air-conditioning and refrigeration equipment, by census output.
- **Aluminum smelting's electricity.** Aluminum smelting takes its share of the non-ferrous block's electricity purchases by kWh, with other inputs moved to its sibling sectors so that every row and column total stays the same.
- **Electricity generation and delivery.** China's table separates power generation from the grid companies that sell to users. The model splits electricity into generation (221100) and delivery (42ELEC) for each year. Each buyer's kWh come from the National Energy Administration's consumption by residential and business users [@neaNationalElectricityConsumption2026], priced at the average on-grid price, net of VAT, for generation; the rest of each bill is delivery. Buyers the table shows buying from generators directly, mainly steel and non-ferrous metals, pay generation for that share in full. Line losses use the National Energy Administration's line-loss rate.

**Other years.** China's table is for 2023, so for the other years from 2017 to 2024 it is moved by both price and volume. Prices move as in step 3. Total output, final demand, and exports move by each sector group's volume, the same volumes that its emissions are measured against (see [](../ee/country-tiers.md#china-in-other-years)). The input recipe (`A`) stays the 2023 table's.

| Sector group | Volume | 2017 ÷ 2023 |
|---|---|---|
| Electricity | Total generation from Ember [@emberYearlyElectricityData2026] | 0.70 |
| Steel | Crude steel output, National Bureau of Statistics | 0.85 |
| Paper | Paper and paperboard output, National Bureau of Statistics | 0.83 |
| Non-metallic minerals | Cement output, National Bureau of Statistics | 1.15 |
| Coal mining | Coal output, National Bureau of Statistics | |
| Waste | Municipal solid waste collected, National Bureau of Statistics | |
| Water and sewerage | City water supply, National Bureau of Statistics | |
| Farms | FAOSTAT gross production value at constant 2014–2016 prices | 0.90 |
| All other sectors | Real GDP, World Bank [@worldbankWorldDevelopmentIndicators2026] | 0.73 |

## Tier 2: Coarse multi-regional tables

Most of the remaining large economies come from one of two multi-regional tables, FIGARO or ICIO. Both are already harmonized across countries, but they are much coarser than the U.S. tables. Where a country is in both, we use FIGARO.

|  | FIGARO | ICIO |
|---|---|---|
| Publisher | Eurostat and JRC | OECD |
| Countries in source table | 49 | 80 |
| Countries used in Cornerstone EEIO | 40 | 20 |
| Version | 2026 | 2025 |
| Data year | 2023 | 2020 |
| Table type | Symmetric IO table, product by product | Symmetric IO table, industry by industry |
| Sectors | 64 products (CPA 2.1) | 50 industries (ISIC Rev. 4) |
| Units | € million, current prices | US\$ million, current prices |

**FIGARO countries:** the 27 EU member states, plus Argentina, Australia, Brazil, Canada, India, Indonesia, Mexico, Norway, Russia, Saudi Arabia, South Africa, Switzerland, and Türkiye.

**ICIO countries:** Cambodia, Chile, Colombia, Costa Rica, Hong Kong, Iceland, Israel, Kazakhstan, Laos, Malaysia, Morocco, Myanmar, New Zealand, Peru, the Philippines, Singapore, Taiwan, Thailand, Tunisia, and Viet Nam.

Both are inter-country tables, so each country's own block of the table gives its domestic inputs, and the blocks for all other countries give its imports.

Before mapping, five of FIGARO's broad sectors are split into finer ones while keeping their totals: electricity, gas, and heat; water, sewerage, and waste; basic metals (steel, other ferrous, non-ferrous); non-metallic minerals (cement, other); mining (five sectors); and agriculture (11 farm sectors). The tables are then mapped to the common sectors with {term}`ABSR`, and converted to 2024 U.S. dollars the same way as Tier 1.

## Tier 3: Proxy tables

The 83 countries that are in neither Tier 1 nor Tier 2 have no usable published table. They are not part of the multi-region table; their factors are calculated one country at a time.

- **Input recipe.** All 83 share one proxy table recipe, a weighted blend of three Tier 2 economies: Mexico (30%), Malaysia (30%), and Tunisia (40%).
- **Imports.** Each country's own import share splits the proxy table into domestic and imported inputs, with the same share for every sector. The supply chains behind those imports follow where the country buys each product from, using its BACI trade shares by origin across the 65 modeled countries and the rest of the world; products BACI does not cover take the country's mix across all goods.
- **Emissions.** Direct emission intensities are scaled to the country's own emissions per unit of GDP, and electricity uses the country's own emission intensity.

This proxy table is separate from the rest-of-world region in the multi-region table, which is built from different countries (see [](index.md)).

## Currency

All tables are converted to 2024 U.S. dollars. Sector lists are reconciled in the later steps: mapping to the common sector list, linking with trade data, and balancing.

:::{important} Key assumptions
:class: dropdown
**Price basis does not change input recipes**

- **Assumption:** Countries publish their tables on different price bases (basic, producer, or purchaser prices, and sometimes a mix within one table). We use each table as published and assume these differences do not materially change the direct requirements (`A`).
- **Why we make it:** Converting every table to one price basis needs product-level tax, subsidy, and margin data for each country, which is not consistently available.
- **How it affects results:** Where product taxes or trade and transport margins are large, as for fuels, input coefficients could differ from those on a common price basis. See [](../factors/user-guidance.md).

**U.S. margins for purchaser prices**

- **Assumption:** Factors are converted from producer to purchaser prices using U.S. trade and transport margins for every country.
- **Why we make it:** Margin data comparable to the U.S. tables are not available for every country.
- **How it affects results:** Where a country's wholesale, retail, or transport margins differ from U.S. margins, its purchaser-price factors could be too high or too low. Producer-price factors are not affected. See [](../factors/user-guidance.md).

**Tier 3 countries share one recipe**

- **Assumption:** Tier 3 countries share one proxy table input recipe. Each country differs only in its overall import share, applied equally to every sector, and in its direct emission intensities, which are scaled to the country's emissions per unit of GDP, with its own electricity intensity.
- **Why we make it:** These countries have no usable published IO table.
- **How it affects results:** Differences in industry structure between Tier 3 countries are not captured. Factors for these countries carry more uncertainty than those for Tiers 0 to 2.
:::