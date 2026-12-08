---
title: "IO sources by country tier"
---

:::{tip} Summary
Countries are grouped into tiers by the IO data available for them, from the most detailed and annually updated (Tier 0) to countries without a table of their own in the model (Tier 3). Each model year from 2017 to 2024 uses that year's tables where they are published, and scales the latest table to the model year where they are not.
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
| Tier 0 | United States | 26.2% | {term}`Make and Use tables <Make/Use framework>` for each year from 2017 to 2024, produced by Cornerstone (nowcast) after {term}`redefinitions <Redefinitions>`, following BEA's 2017 detailed schema |
| Tier 1 | China, Japan, South Korea, United Kingdom | 25.5% | IO tables published by each country's statistical agency |
| Tier 2 | 60 countries | 40.7% | The country's table from {term}`FIGARO` (40 countries) or the {term}`ICIO` (20 countries) |
| Tier 3 | 83 countries | 5.2% | Proxy table recreated from other countries with available data |

Share of world GDP is each tier's 2024 GDP in current US dollars divided by world GDP. Source: World Bank, World Development Indicators (`NY.GDP.MKTP.CD`), retrieved October 2026. The shares sum to less than 100% because countries in the rest-of-world region are not counted, and because the World Bank does not report Taiwan (Tier 2).

(data-years)=
## Data years

The model is built once for each year from 2017 to 2024. Each model year reads the tables for that year where they are published. Where they are not, it takes the latest table and scales it to the model year by price and volume (see [](index.md)).

| Source | Countries | 2017–2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Cornerstone U.S. Make and Use tables | United States | Model year | Model year | Model year | Model year |
| ONS IO tables | United Kingdom | Model year | Model year | Model year | Model year |
| National Bureau of Statistics IO table | China | 2023 | 2023 | 2023 | 2023 |
| Input-Output Tables for Japan | Japan | 2020 | 2020 | 2020 | 2020 |
| Bank of Korea IO tables | South Korea | 2018 | 2018 | 2018 | 2018 |
| FIGARO, 2026 edition | 40 Tier 2 countries | Model year | Model year | Model year | 2023 |
| ICIO, 2025 edition | 20 Tier 2 countries and the rest of the world | Model year | Model year | 2022 | 2022 |
| Proxy table | 83 Tier 3 countries | Model year's Tier 2 tables | Same | Same | Same |
| {term}`BACI` trade data, release V202601 | All | Model year | Model year | Model year | Model year |

FIGARO publishes a table for 2024, but its emissions end in 2023. Its 2024 model year uses the 2023 table, so that each country's output and emissions come from the same year. The ICIO's 2025 edition ends in 2022.

## Tier 0: Detailed, annual IO tables

The U.S. starts from Make and Use tables that Cornerstone produces for every year from 2017 to 2024 (nowcasted tables). They follow the schema of the Bureau of Economic Analysis (BEA) 2017 detailed tables, after redefinitions. BEA publishes its detailed tables only every five years, and with a long delay: the latest are for 2017, published in 2023 [@mataloniImprovedEstimatesNational2023]. Our tables estimate each later year in the same form. Along with the Make and Use tables, we estimate the Import Matrix, which gives the imported part of each cell of the Use table, and the Margins table.

Each model year uses its own year's tables, in that year's prices. The 2019 factors, for example, are built on the 2019 economy, not on the 2024 tables scaled back.

**How the tables are estimated.** The tables follow the methods BEA uses for its own tables [@beaConceptsMethodsUS2009]. Each part of the tables is built from its own sources, and the parts are then balanced together:

- **Final demand.** Household, investment, and government spending come from the National Income and Product Accounts [@beaNationalIncomeProduct], split across products the way BEA's 2017 tables split them. Exports come from Census Bureau goods trade [@censusbureauUSATrade2024], BEA services trade [@beaInternationalTradeGoods2026], and EIA electricity exports [@eiaElectricPowerAnnual2025].
- **Value added.** Each industry's value added is BEA's published figure [@beaGDPIndustryUnderlying2026]. Wages are split among detailed industries by the growth in their payroll [@blsQuarterlyCensusEmployment2026].
- **Input recipes.** Each industry's 2017 recipe moves with surveys of what it buys: the Economic Census for manufacturing and mining [@censusbureau2017EconomicCensus2025], with fuels divided using the Manufacturing Energy Consumption Survey [@eiaManufacturingEnergyConsumption2025]; the Census Bureau's annual surveys of business expenses for services and transport [@censusbureauServiceAnnualSurvey2024; @censusbureauAnnualIntegratedEconomic2016]; farm production expenses [@usdaersFarmIncomeWealth2026]; and power plants' fuel receipts [@eiaFormEIA923Detailed2018]. Inputs no survey covers keep their 2017 real quantities and move with their own prices. Data centers' electricity follows Lawrence Berkeley National Laboratory's estimates of data center electricity use [@smithUnitedStatesData2026].
- **Output.** Each product's output is BEA's annual total for its group, split among detailed products. From 2022 the split follows the 2022 Economic Census. Manufacturing output for 2023 and 2024 follows each industry's sales in the Annual Integrated Economic Survey. Electric power output follows EIA's retail electricity revenue [@eiaElectricPowerAnnual2025].
- **Imports, margins, and taxes.** Imports come from the same trade sources as exports. Trade and transport margins and product taxes are built from Census Bureau, rail, and freight data [@stbCommodityRevenueStratification2026; @btsFreightAnalysisFramework2026] and the national accounts.
- **Balance.** All parts are balanced together so that supply equals use for every product, and inputs plus value added equal output for every industry. The totals are held to BEA's annual summary tables, which cover about 70 sectors.
- **Make and Use form, and redefinitions.** The balanced tables are converted to Make and Use tables at producer prices. Each product's imports are spread over its buyers in proportion to what they buy. BEA's 2017 redefinitions are then applied to each year's own tables.

All BEA inputs are from its 2026 annual update, released in September 2026. In 2017, BEA's benchmark year, the estimated tables closely reproduce BEA's published detailed Supply and Use tables (402 commodities by 402 industries). After balancing, the median cell differs from BEA's by 1% to 2% in each part of the tables: final demand, value added, intermediate use, domestic output, and the import, margin, and tax columns of the Supply table. Weighted by value, the difference is under 3% in each part, and each part's grand total is within 0.1% of BEA's. Balancing trades a little cell-level agreement for exact accounting identities. The main exception is electricity, whose output starts from EIA's revenue in every year.

| Model year | What sets the detail beyond BEA's annual totals |
|---|---|
| 2017 | BEA's 2017 detailed tables |
| 2018–2021 | Annual surveys move the input recipes; the product mix within each sector group stays at 2017 |
| 2022 | The 2022 Economic Census sets the product mix and manufacturing inputs and output |
| 2023–2024 | Manufacturing output follows the Annual Integrated Economic Survey; services' input recipes stay at their 2022 survey movement |

**Why after redefinitions?** Many establishments make secondary products. A hotel runs a restaurant, for example, or a manufacturer does its own repair work. Redefinitions move these secondary products, and the inputs used to make them, to the industry where they are the primary product. Each industry's input recipe then describes the product it is named for more closely, which makes for cleaner emission factors.

**From BEA's sectors to the common sectors.** BEA's detailed tables have 402 industries and 402 commodities. The Cornerstone EEIO has 405 common sectors. The differences are:

- **Waste management** is split into seven sectors, and **aluminum** into primary aluminum and processed aluminum products.
- **Electricity** is split into generation and delivery. Each buyer's electricity bill is divided into the electricity it uses, priced at the wholesale price, and delivery through the grid. Delivery is its own sector. Federal and state and local government electric utilities are part of electricity generation, and state and local government passenger transit is part of transit and ground passenger transportation.
- **Accounting rows are removed.** Scrap, noncomparable imports, the rest-of-world adjustment, and customs duties are records of the accounts, not products anyone buys. An industry that produces scrap has all its purchases and emissions charged to its main products.

Published factors give one electricity factor per dollar of electricity bill. When other countries' coarser sectors are split using the U.S. structure, U.S. electricity delivery is added back into electricity, because most countries' electricity includes delivery.

**Imports valued like the foreign factors.** BEA values imports at the U.S. port: the cost of the good, the freight and insurance to bring it to the U.S., and customs duty. The foreign factors these imports take are per dollar at the exporter's price, without those charges. So customs duty and freight and insurance are taken out of each U.S. import. Duty uses each product's duty rate. Freight and insurance use each product's import charges in Census Bureau trade data, which are about 3% of goods imports (2.8–3.9% a year). Together they remove \$100 billion of \$2.4 trillion of imports in 2017 and \$168 billion of \$3.4 trillion in 2024. Services carry no freight charges. The freight and insurance are not yet counted as transport anywhere else in the model, so the emissions of shipping goods to the U.S. are left out.

The U.S. tables matter beyond the U.S.: their detailed structure sets the model's common sector list, and it is used to split other countries' coarser sectors (see {term}`ABSR`).

To compare years, U.S. factors are put in real 2024 dollars with the Cornerstone price index: BEA's price indexes for each industry's output [@beaGDPIndustryUnderlying2026], with EIA's average retail electricity price for electricity [@eiaElectricPowerAnnual2025].

## Tier 1: Detailed, periodic national IO tables

Four countries have detailed national IO tables that we use directly.

| Country | Source table | Data year | Sectors | Imports | Units |
|---|---|---|---|---|---|
| China | National Bureau of Statistics national IO table | 2023 | 211 | Not separated in the source; split using China's domestic and import shares from FIGARO 2023 data | 10,000 yuan |
| Japan | Input-Output Tables for Japan [@micInputOutputTables2024] | 2020 | 390 | Separate domestic and import tables | Million yen |
| South Korea | Bank of Korea input-output tables, detailed [@bokUpdatedInputOutput2020] | 2018 | 381 | Separate domestic and import tables | Million won |
| United Kingdom | ONS Input-Output Analytical Tables, product by product [@onsInputoutputAnalyticalTables2026] | Each year, 2017–2024 | 104 | Separate imports use table | £ million |

All four are symmetric IO tables, with the same sectors on rows and columns. Each one is prepared the same way:

1. **Map to the common sectors.** A correspondence links each national sector to one or more of the 405 common sectors. Where one national sector covers several common sectors, it is split using the U.S. structure as weights ({term}`structural reflection <Structural reflection>`). If the U.S. weights would give a common sector more inputs per dollar than it can carry, or more domestic sales than its output, the excess moves to the other common sectors split from the same national sector, so the national sector keeps its totals.
2. **Split domestic and imported inputs** using the country's own domestic and import shares (for China, FIGARO's shares for China).
3. **Convert to U.S. dollars.** Values are converted at the data year's average exchange rate, then moved to the model year's prices with the country's own price indexes, expressed in U.S. dollars (see [below](#prices-and-exchange-rates)).
4. **Keep the country's total output.** Total output by sector is anchored to the source table's gross output in the data year. Where the data year is not the model year, output, final demand, and exports are then moved to the model year by each sector group's volume.
5. **Split electricity into generation and delivery** (see [below](#electricity-generation-and-delivery)).

A negative purchase in a source table, such as the U.K. table's real estate purchases from financial services, is set to zero.

### United Kingdom

The U.K. is the one Tier 1 country with a table for every model year. The tables for 2022 to 2024 come from the Office for National Statistics' Blue Book 2026 edition, the same vintage as the U.K. emissions accounts. The tables for 2017 to 2021 were published on earlier vintages. So that products don't jump between 2021 and 2022 for reasons that are not economic, each is put on Blue Book 2026: each column is scaled to Blue Book 2026 output, keeping its input coefficients, and each product's sales are closed through final use. Only where final use would turn negative does a product's row of coefficients change.

The U.K. table has one farm product. It is split into the common farm sectors by the output values in Defra's farm accounts, not the U.S. structure.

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
| Coal mining | Coal output, National Bureau of Statistics | 0.75 |
| Waste | Municipal solid waste collected, National Bureau of Statistics | 0.85 |
| Water, wastewater treatment, and heat | Heat supplied in cities (hot water and steam), National Bureau of Statistics, as most of China's output in this sector is heat | 0.86 |
| Farms | FAOSTAT gross production value at constant 2014–2016 prices | 0.90 |
| All other sectors | Real GDP, World Bank [@worldbankWorldDevelopmentIndicators2026] | 0.73 |

### Japan and South Korea

Japan's table is for 2020 and South Korea's for 2018, so both are moved to the other model years the same way as China's: by price, and by each sector group's volume. The groups follow the official production series each country publishes:

- **Electricity:** total generation from Ember [@emberYearlyElectricityData2026].
- **Steel, chemicals, refining, paper, food, and non-metallic minerals,** and in Japan non-ferrous metals: the production indexes of Japan's Ministry of Economy, Trade and Industry and of Statistics Korea, and cement output.
- **Farms:** FAOSTAT gross production value at constant prices.
- **All other sectors,** including coal mining, waste, and water: real GDP [@worldbankWorldDevelopmentIndicators2026].

The input recipe (`A`) stays each table's own.

## Tier 2: Coarse multi-regional tables

Most of the remaining large economies come from one of two multi-regional tables, FIGARO or ICIO. Both are already harmonized across countries, but they are much coarser than the U.S. tables. Where a country is in both, we use FIGARO.

|  | FIGARO [@eurostatFIGAROEUInterCountry2026] | ICIO [@oecdInterCountryInputOutput2025] |
|---|---|---|
| Publisher | Eurostat and JRC | OECD |
| Countries in source table | 49 | 80 |
| Countries used in Cornerstone EEIO | 40 | 20 |
| Version | 2026 | 2025 |
| Data year | The model year, 2017–2023; 2023 for 2024 | The model year, 2017–2022; 2022 for 2023 and 2024 |
| Table type | Symmetric IO table, product by product | Symmetric IO table, industry by industry |
| Sectors | 64 products (CPA 2.1) | 50 industries (ISIC Rev. 4) |
| Units | € million, current prices | US\$ million, current prices |

**FIGARO countries:** the 27 EU member states, plus Argentina, Australia, Brazil, Canada, India, Indonesia, Mexico, Norway, Russia, Saudi Arabia, South Africa, Switzerland, and Türkiye.

**ICIO countries:** Cambodia, Chile, Colombia, Costa Rica, Hong Kong, Iceland, Israel, Kazakhstan, Laos, Malaysia, Morocco, Myanmar, New Zealand, Peru, the Philippines, Singapore, Taiwan, Thailand, Tunisia, and Viet Nam.

Both are inter-country tables, so each country's own block of the table gives its domestic inputs, and the blocks for all other countries give its imports.

**Splits before mapping.** Before mapping, several of the tables' broad sectors are split into finer ones with the country's own data, keeping each sector's totals. The shares are read for the model year where the source publishes them, and from the nearest published year where it does not.

- **Electricity, gas, and heat** (FIGARO): split into electricity, gas distribution, and heat by energy balances and published prices. Gas distribution's share comes from Eurostat's gas data, or from the country's national accounts outside Europe. It also counts the gas that the sector's sales to households show it sells on. Heat in a country with no published district heat price takes the median of the published prices.
- **Water, sewerage, and waste** (FIGARO): split into water and sewerage, and waste.
- **Waste** (FIGARO and ICIO): waste output is shared among the seven waste sectors by each country's own data, not the U.S. mix: by Eurostat's business statistics by waste activity in Europe [@eurostatStructuralBusinessStatistics2026], and by tonnes landfilled, incinerated, and composted from the OECD's municipal waste data elsewhere [@oecdMunicipalWaste2026]. Japan, South Korea, and the U.K. set landfill against incineration by national tonnes of all waste in the same way.
- **Basic metals** (FIGARO): steel, other ferrous, and non-ferrous metals, by national output shares.
- **Non-metallic minerals** (FIGARO): cement and other minerals, by national output shares.
- **Mining** (FIGARO): coal, oil and gas, metal ores, quarrying, and mining support, by national output shares. Coal-mining countries without complete business statistics take the shares of coal, oil and gas, and ores from the ICIO's 2025 edition, which publishes them separately.
- **Agriculture** (FIGARO and ICIO): 11 farm sectors, with output shared within crops and within livestock by the value of production in Eurostat's Economic Accounts for Agriculture [@eurostatEconomicAccountsAgriculture2026] or FAOSTAT [@faoFAOSTATValueAgricultural2025].

The tables are then mapped to the common sectors with {term}`ABSR`, and converted to U.S. dollars and moved to the model year the same way as Tier 1. Output and final demand of a table from an earlier year, such as FIGARO 2023 in the 2024 model, are moved to the model year by the country's real GDP.

(electricity-generation-and-delivery)=
## Electricity generation and delivery

In the U.S. tables, electricity is split into generation (221100) and delivery (42ELEC). Delivery is transmission, distribution, and retail supply: the part of a power bill that pays for getting the electricity to the buyer. Most countries' tables have one electricity sector that holds both. So that every country's electricity is measured the same way, the model splits it for China, Japan, South Korea, the United Kingdom, and most Tier 2 countries. Countries without the data, and Romania, whose bills can't be split consistently with its subsidies, keep electricity as one sector.

The split follows the U.S. method, by physical kWh rather than by price paid:

1. **kWh by buyer.** Each buyer's kWh are its electricity bill divided by the price its class of buyer pays, scaled so that each class adds up to the country's published consumption. Households and businesses are separate classes. Only electricity bought from the grid counts; power a business makes for itself has no kWh here, and its emissions stay with that business.
2. **Generation.** Every kWh pays generation the same price, net of taxes. A buyer's generation purchase is its kWh times that price.
3. **Delivery.** The rest of each bill is delivery, so a buyer that pays more per kWh carries a larger delivery margin but the same generation per kWh.

Electricity bought and sold on within the electricity sector is counted once, in the bills of the buyers who use it. Where a table shows buyers paying generators directly, as with China's smelters, that part of the bill is generation in full.

The data come from each country's own statistics:

- **Europe:** Eurostat's energy balances for kWh [@eurostatCompleteEnergyBalances2026], and its household and non-household electricity prices and network costs [@eurostatElectricityPrices2026]. Network cost and retail supply are delivery; the rest of the bill is generation.
- **Australia, Canada, India, Mexico, Taiwan, and Viet Nam:** national statistics on sales by customer class, a wholesale or power purchase price, and grid losses.
- **China, Japan, South Korea, and the U.K.:** national sales by customer class or voltage, and the country's wholesale or power purchase price (see China above).

Before reflection, the U.S. generation and delivery sectors are added back together, so that other countries' coarse electricity sectors are split on a U.S. template that holds both. The published electricity factor is one factor per dollar of electricity bill, for every country (see [](index.md#the-common-sectors)).

## Tier 3: Proxy tables

The 83 countries that are in neither Tier 1 nor Tier 2 do not have a table of their own in the model. They are not part of the multi-region table; their factors are calculated one country at a time. Some of them, such as Bangladesh, Egypt and Nigeria, are in the ICIO. Their ICIO tables are used only inside the rest-of-world region (see [](index.md)), not for their own factors.

- **Input recipe.** All 83 share one proxy table recipe, a weighted blend of three Tier 2 economies: Mexico (30%), Malaysia (30%), and Tunisia (40%). The blend takes the three countries' input recipes from the multi-region table for the same model year, after ABSR and balancing, so it matches the recipes behind their own factors.
- **Prices.** The proxy table is moved from the three countries' prices to each Tier 3 country's own prices, sector by sector, with the price indexes described [below](#prices-and-exchange-rates).
- **Imports.** Each country's own import share splits the proxy table into domestic and imported inputs, with the same share for every sector. The share is moved to the model year by the country's imports relative to GDP, from the World Bank [@worldbankWorldDevelopmentIndicators2026]. The supply chains behind those imports follow where the country buys each product from, using its BACI trade shares by origin for the model year across the 65 modeled countries and the rest of the world; products BACI does not cover take the country's mix across all goods.
- **Emissions.** Direct emission intensities are scaled to the country's own emissions per unit of GDP, and electricity uses the country's own emission intensity, both for the model year (see [](../ee/country-tiers.md)).

This proxy table is separate from the rest-of-world region in the multi-region table, which is built from the ICIO's tables for the economies without a block of their own (see [](index.md)).

(prices-and-exchange-rates)=
## Prices and exchange rates

Every table is converted to U.S. dollars, and every table from another year is moved to the model year's prices. Sector lists are reconciled in the later steps: mapping to the common sector list, linking with trade data, and balancing.

**Exchange rates.** Tables in local currency are converted to U.S. dollars at the data year's average exchange rate: the mean of the monthly rates from Open Exchange Rates [@oxrExchangeRates2026]. These are the same rates the release publishes.

**Price indexes.** A table from another year is moved to the model year with the country's own price index for each sector, in U.S. dollars: the sector's price in local currency, divided by the exchange rate. Output rises by the price change and the input recipe is restated in the new prices, so the table's volumes don't change. A sector whose prices rose faster than the dollar gets more dollars of output, and its factor per dollar falls.

The U.S. tables are produced in each year's dollars, on the Cornerstone price index: the BEA price index for gross output by industry, with EIA retail electricity prices for the electricity sectors.

Each other country's sectors take the first of these that exists for every year from 2017:

1. **The sector's own producer price**, from:
   - **Eurostat,** for European countries: output deflators by industry from the national accounts [@eurostatNationalAccountsA642026], or producer price indexes for industry and services [@eurostatProducerPricesIndustryServices2026]. Farm sectors take each product's price index from the Economic Accounts for Agriculture [@eurostatEconomicAccountsAgriculture2026].
   - **National statistics offices** in 20 countries: Argentina, Australia, Brazil, Canada, China, India, Israel, Japan, Malaysia, New Zealand, the Philippines, Russia, Saudi Arabia, Singapore, South Africa, South Korea, Taiwan, Thailand, the United Kingdom, and Viet Nam. China's are the National Bureau of Statistics producer price indexes [@nbsNationalDataAnnual2026].
   - **FAOSTAT** producer prices [@faoFAOSTATProducerPrices2025], for farm sectors in Tier 2 countries outside the EU, weighted by production.
   - **The OECD's STAN database** of output deflators by industry [@oecdSTANStructuralAnalysis2025], for other OECD members.
2. **A world commodity price,** for commodities without a national price: oil and gas, metal ores, refined petroleum, and basic metals. It blends the World Bank's commodity price [@worldbankCommodityMarketsPink2026] with the country's consumer prices, with the weight on the world price chosen by testing against countries that publish their own prices. Coal stays on consumer prices, because most coal is sold at home on contract.
3. **A manufacturing-wide producer price,** for processed materials such as wood, paper, chemicals, and metals, where the country publishes one.
4. **Consumer prices times the exchange rate,** for every other sector.

A few sectors are priced by output per physical unit, so the price moves with the output the factors divide by:

- **Electricity** in the U.K. and the FIGARO countries: the table's electricity output, net of the sector's purchases from itself, divided by the TWh supplied, from Ember [@emberYearlyElectricityData2026].
- **U.K. air transport:** the table's air output divided by U.K. airlines' revenue tonne-km, from the Civil Aviation Authority [@caaUKAirlineData2026].
- **U.K. refining:** U.K. refinery output by product, from the Department for Energy Security and Net Zero, each product at its spot price.

Other U.K. prices come from the Office for National Statistics' producer price indexes for manufacturing [@onsProducerPriceInflation2026], the Department for Energy Security and Net Zero's industrial gas prices [@desnzQuarterlyEnergyPrices2026], and Defra's agricultural price indexes for farm sectors [@defraAgriculturalPriceIndices2026].

Coverage differs a lot between countries. Producer prices cover nearly every sector in Europe, China, and a few others, but few services outside Europe, where services move with consumer prices. In Indonesia, Türkiye, South Africa, and Russia most sectors move with consumer prices. The rest-of-world region takes the Tier 3 countries' price indexes, weighted by GDP.

**Dollar years after 2024.** The release also publishes the 2024 factors in 2025 and 2026 dollars. Each country's factors are moved with its own price index for 2025, and for 2026 with that index carried forward by the IMF's projected consumer price inflation [@imfWorldEconomicOutlook2026] and the change in the exchange rate. The U.S. uses the Cornerstone price index.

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

**Consumer prices where producer prices are missing**

- **Assumption:** A sector with no producer price of its own moves between years with the country's consumer prices and exchange rate, or, for commodities, with a blend of world and consumer prices.
- **Why we make it:** Many countries publish few producer prices, especially for services.
- **How it affects results:** Where a sector's own prices moved differently from consumer prices, its output in the model year, and so its factor per dollar, is off by the difference. This matters only where a table is moved from another year.

**Split shares from the nearest year**

- **Assumption:** Where a source for a Tier 2 split, such as business statistics or national gas shares, is not published for the model year, the nearest published year's shares are used.
- **Why we make it:** These sources are published on different schedules, and some stop before 2024.
- **How it affects results:** The country's total for each coarse sector is the model year's, so only the split within the sector can be off, by how much the shares changed between the two years.

**Tier 3 countries share one recipe**

- **Assumption:** Tier 3 countries share one proxy table input recipe. Each country differs only in its prices, its overall import share, applied equally to every sector, and its direct emission intensities, which are scaled to the country's emissions per unit of GDP, with its own electricity intensity.
- **Why we make it:** These countries do not have a table of their own in the model.
- **How it affects results:** Differences in industry structure between Tier 3 countries are not captured. Factors for these countries carry more uncertainty than those for Tiers 0 to 2.
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
