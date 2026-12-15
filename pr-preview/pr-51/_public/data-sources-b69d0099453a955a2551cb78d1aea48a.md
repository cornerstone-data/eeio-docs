---
title: "Data sources"
---

:::{tip} Summary
Every external dataset the Cornerstone EEIO v1.0 reads, grouped by what it is used for, with its edition, the data years used, and its license as the publisher states it.
:::

The data behind the model differ by {term}`tier <Country tier>`.
The U.S. (Tier 0) starts from IO tables and a GHG model that Cornerstone builds each year, mainly from U.S. federal statistics.
The four Tier 1 countries start from their own national tables, the 60 Tier 2 countries from {term}`FIGARO` or the {term}`ICIO`, and the 83 Tier 3 countries from a shared proxy.
See [](../io/country-tiers.md) and [](../ee/country-tiers.md) for how each tier is built, and [](methods-by-country.md) for each country's IO and GHG data year.

The model is built for each year from 2017 to 2024.
Each model year reads a source's own data for that year where the source has it.
Where a source ends earlier, or has only one year, its latest year stands in and is moved to the model year by prices, volumes, and emissions per unit of output (see [](../ee/country-tiers.md#china-in-other-years)).
The "Data years" column gives the years the model reads, not every year the source publishes.

## IO tables

(io-united-states)=
### United States (Tier 0)

The U.S. Make and Use tables for 2017–2024 are estimated by Cornerstone in BEA's 2017 detailed form, then converted to after-redefinition Make and Use tables with an import matrix.
These are the sources they are built from.

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| U.S. Bureau of Economic Analysis (BEA), Input-Output Accounts: 2017 benchmark detailed tables and bridges, annual summary Supply and Use tables | Starting structure; summary-level controls on final uses, imports, margins, and output | Tier 0 | 2017 benchmark; annual summary tables | 2017–2024 | Public domain (U.S. government work) | [@beaInputOutputAccountsData2026; @beaConceptsMethodsUS2009] |
| BEA, National Income and Product Accounts (NIPAs) | Levels of final uses, change in inventories, value added, taxes on products, and customs duties | Tier 0 | Annual tables | 2017–2024 | Public domain (U.S. government work) | [@beaNationalIncomeProduct; @beaNIPAHandbookConcepts2019] |
| BEA, GDP by Industry, underlying detail | Industry gross output and value added controls; gross output price indexes for moving the input mix | Tier 0 | Price indexes from the 2026Q2 release | 2017–2024 | Public domain (U.S. government work) | [@beaGDPIndustryUnderlying2026] |
| BEA, International Trade in Goods and Services | Services exports and imports | Tier 0 | Annual | 2017–2024 | Public domain (U.S. government work) | [@beaInternationalTradeGoods2026] |
| U.S. Census Bureau, USA Trade Online | Goods exports and imports; duty rates and import charges | Tier 0 | Annual | 2017–2024 | CC0 1.0 | [@censusbureauUSATrade2024] |
| U.S. Census Bureau, Economic Census | Product mix of each industry's output; manufacturing and mining materials and fuels consumed; inventory change by product | Tier 0 | 2017 and 2022 censuses | 2017, 2022 (held between) | CC0 1.0 | [@censusbureau2017EconomicCensus2025] |
| U.S. Census Bureau, annual business surveys (Annual Survey of Manufactures, Annual Retail Trade Survey, Annual Wholesale Trade Survey, Service Annual Survey) and the Annual Integrated Economic Survey (AIES), which replaced them from 2023 | Movement of output and of input mixes for services and transport; truck freight margins | Tier 0 | Annual; AIES from data year 2023 | 2017–2024 | CC0 1.0 | [@censusbureauServiceAnnualSurvey2024; @censusbureauAnnualIntegratedEconomic2016] |
| U.S. Bureau of Labor Statistics (BLS), Quarterly Census of Employment and Wages | Payroll growth to split compensation across industries | Tier 0 | Annual | 2017–2024 | Public domain (U.S. government work) | [@blsQuarterlyCensusEmployment2026] |
| BLS, Producer Price Indexes | Prices of iron and steel, aluminum and paper scrap; cement | Tier 0 | Annual | 2017–2024 | Public domain (U.S. government work) | [@blsProducerPriceIndices2026] |
| U.S. Energy Information Administration (EIA), Electric Power Annual | Electricity output, retail price, and trade | Tier 0 | Annual | 2017–2024 | Public domain (U.S. government work) | [@eiaElectricPowerAnnual2025] |
| EIA, Form EIA-923 | Fuel bought by power plants (input mix of utilities) | Tier 0 | Annual | 2017–2024 | Public domain (U.S. government work) | [@eiaFormEIA923Detailed2018] |
| EIA, Manufacturing Energy Consumption Survey (MECS) | Split of manufacturing fuel purchases; also GHG (below) | Tier 0 | 2018 survey for 2017–2020; 2022 survey for 2021–2024 | 2018, 2022 | Public domain (U.S. government work) | [@eiaManufacturingEnergyConsumption2021; @eiaManufacturingEnergyConsumption2025] |
| Lawrence Berkeley National Laboratory, United States Data Center Energy Usage Report | Electricity bought by data processing and hosting | Tier 0 | 2025 update | 2017–2024 | © Berkeley Lab; no license stated | [@smithUnitedStatesData2026] |
| USDA Economic Research Service, Farm Income and Wealth Statistics | Farm input mix; farm inventory change by product | Tier 0 | Annual | 2017–2024 | CC BY 4.0 | [@usdaersFarmIncomeWealth2026] |
| Surface Transportation Board, Commodity Revenue Stratification Report | Rail freight margins by product | Tier 0 | Annual | 2017–2024 | U.S. government work; no license stated | [@stbCommodityRevenueStratification2026] |
| Bureau of Transportation Statistics and Federal Highway Administration, Freight Analysis Framework (FAF5) | Water and air freight margins by product | Tier 0 | Version 5 | 2017–2024 | Public domain (U.S. government work) | [@btsFreightAnalysisFramework2026] |
| FAO, FAOSTAT Forestry Production and Trade | U.S. recovered paper consumption, for paper mills' scrap purchases | Tier 0 | 2026 download | 2017–2024 | CC BY 4.0, with FAO database terms of use | [@faoFAOSTATForestryProduction2026] |
| U.S. Geological Survey, Mineral Commodity Summaries | Cement production value | Tier 0 | 2025 | 2022–2024 | Public domain (U.S. government work) | [@usgsMineralCommoditySummaries2025] |

### Other countries

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| Eurostat and JRC, FIGARO inter-country supply, use and IO tables | IO tables; domestic/import split of China's national table; Mexico's part of the Tier 3 proxy; import origins for products BACI does not cover | 40 Tier 2 countries; China; Tier 3 | 2026 edition | 2017–2023 (2023 for 2024) | Eurostat: free reuse with acknowledgment of the source (Decision 2011/833/EU); commercial reuse excludes data for countries outside the EU, EFTA, and candidate countries | [@eurostatFIGAROEUInterCountry2026; @remondtiedrezEUInterCountrySupply2019] |
| OECD, Inter-Country Input-Output (ICIO) tables | IO tables; rest-of-world region; Malaysia's and Tunisia's part of the Tier 3 proxy | 20 Tier 2 countries; rest of world; Tier 3 | 2025 edition | 2017–2022 (2022 for 2023 and 2024) | OECD terms: any use, commercial included, with credit to the OECD | [@oecdInterCountryInputOutput2025] |
| National Bureau of Statistics of China, national IO table | China's IO table | China (Tier 1) | 2023 table | 2023 (moved to other years) | © NBS; statistical data free to download and use; reproduction only for news or free public-information purposes, with attribution and without distortion | [@nbsInputOutputTablesChina2023] |
| Ministry of Internal Affairs and Communications, Input-Output Tables for Japan | Japan's IO table | Japan (Tier 1) | 2020 table | 2020 (moved to other years) | Public Data License 1.0 (compatible with CC BY 4.0) | [@micInputOutputTables2024] |
| Bank of Korea, input-output tables | South Korea's IO table, and the GHG data published with it | South Korea (Tier 1) | 2018 updated tables | 2018 (moved to other years) | © Bank of Korea; public data free to use with attribution | [@bokUpdatedInputOutput2020] |
| Office for National Statistics (ONS), UK Input-Output Analytical Tables | The UK's IO tables | United Kingdom (Tier 1) | Blue Book 2026 tables for 2022–2024; earlier years rebalanced to Blue Book 2026 | 2017–2024 | Open Government Licence v3.0 | [@onsUKInputOutputAnalytical2026] |

## Trade

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| CEPII, BACI bilateral trade database | Where each country's imports of each good come from; Tier 3 import origins across the modeled countries | All countries | Release V202601; HS 2017 for 2017–2022, HS 2022 for 2023–2024 | 2017–2024 | Etalab Open Licence 2.0 | [@cepiiBACI2026; @gaulierBACIInternationalTrade2010] |
| OECD, Inter-Country Input-Output (ICIO) tables | Import origins for products BACI does not cover, mainly services | All countries | 2023 edition | 2020 | OECD terms: any use, commercial included, with credit to the OECD | [@oecdInterCountryInputOutput2023] |
| World Bank, World Development Indicators: imports of goods and services (% of GDP) | Each Tier 3 country's import share, moved to each year | Tier 3 | Retrieved November 2026 | 2017–2024 | CC BY 4.0 | [@worldbankWorldDevelopmentIndicators2026] |

U.S. imports and exports come from the Census Bureau and BEA sources under [IO tables](#io-united-states).

## Prices and exchange rates

Non-U.S. tables move between years on each country's own prices in U.S. dollars (a national price index built by Cornerstone), so each model year's factors are per U.S. dollar of that year, and can be compared in real 2024 dollars with the country's own index.
The index takes, for each product, the first of these that covers 2017–2024: the product's own producer price from a national statistics office, Eurostat, or the OECD; a world commodity price for commodity products; a manufacturing-wide producer price for processed materials; and otherwise consumer prices.

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| Open Exchange Rates, annual averages of monthly rates | Local currency to U.S. dollars | All non-U.S. countries | Retrieved October 2026 | 2017–2024 | Open Exchange Rates terms: limited, non-transferable license to use; no resale of the data | [@openExchangeRates2026] |
| European Central Bank, euro reference exchange rates, annual averages | Euros to U.S. dollars in the FIGARO tables and in European and UK electricity prices | FIGARO countries; United Kingdom | Retrieved August 2026 | 2017–2024 | ECB terms: free use with the ECB cited as the source | [@ecbEuroReferenceRates2026] |
| BEA, GDP by Industry price indexes, with EIA average retail electricity prices on the electric sectors | U.S. prices between years; also Iran and Lebanon, whose official exchange rates are far from market rates | United States; Iran and Lebanon | 2026Q2 | 2017–2024 | Public domain (U.S. government work) | [@beaGDPIndustryUnderlying2026; @eiaElectricPowerAnnual2025] |
| National statistics offices' producer and output price indexes: China NBS, Bank of Japan, Bank of Korea, ONS, Stats NZ, ABS, StatCan, DOSM, DGBAS, CBS Israel, and others | Product prices in the national price index | 20 countries | Retrieved November 2026 | 2017–2024 | Varies by office: OGL v3.0 (ONS); CC BY 4.0 (Stats NZ, ABS); Statistics Canada Open Licence; Malaysian Government Open Data Terms 1.0 (DOSM); Open Government Data License 1.0 (DGBAS); CBS Open License (Israel); attribution required (Bank of Korea); reproduction only for news or free public-information purposes, with attribution (NBS); commercial copying by permission (Bank of Japan) | [@nbsNationalDataAnnual2026] |
| Eurostat, output deflators by industry (`nama_10_a64`), industrial and services producer price indices (`sts_inpp_a`, `sts_sepp_a`), and Economic Accounts for Agriculture price indices and values (`aact_eaa05`, `aact_eaa01`) | Product prices in the national price index | 30 European countries | Retrieved November 2026 | 2017–2024 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatNationalAccountsA642026; @eurostatShortTermBusinessPrices2026; @eurostatEconomicAccountsAgriculture2026] |
| OECD, Structural Analysis (STAN) database, output deflators | Product prices in the national price index | Chile, Colombia, Costa Rica, Iceland, Mexico | 2025 edition | 2017–2024 | OECD terms: any use, commercial included, with credit to the OECD | [@oecdSTAN2025] |
| FAO, FAOSTAT producer prices, crop and livestock production, and value of agricultural production | Farm product prices in the national price index | 21 Tier 2 countries outside the EU | Retrieved November 2026 | 2017–2024 | CC BY 4.0, with FAO database terms of use | [@faoFAOSTATProducerPrices2026; @faoFAOSTATValueAgricultural2025] |
| World Bank, Commodity Price Data (Pink Sheet) | World prices for oil and gas, metal ores, refining, and basic metals | All non-U.S. countries | Retrieved November 2026 | 2017–2024 | CC BY 4.0 | [@worldbankCommodityPriceData2026] |
| World Bank, consumer price index (`FP.CPI.TOTL`), and IMF World Economic Outlook consumer prices, for Taiwan and for all countries in 2026 | Prices for products with no producer price | All non-U.S. countries | Retrieved November 2026 | 2017–2024 (2026 for the IMF projection) | World Bank: CC BY 4.0; IMF: use with attribution, commercial reuse by permission | [@worldbankWorldDevelopmentIndicators2026; @imfWorldEconomicOutlook2026] |
| ONS producer price indices; Department for Energy Security and Net Zero (DESNZ), Quarterly Energy Prices table 3.3.1; Defra, Agricultural Price Index | UK manufacturing, gas, and farm prices | United Kingdom | Retrieved November 2026 | 2017–2024 | Open Government Licence v3.0 | [@onsProducerPriceInflation2026; @desnzQuarterlyEnergyPrices2026; @defraAgriculturalPriceIndex2026] |
| Civil Aviation Authority (CAA), UK airline data, Table 0.1.6 All Services | Revenue tonne-km of UK airlines, the denominator of the UK air transport price. Only the derived price is used; no CAA figures are republished | United Kingdom | Annual tables | 2017–2024 | © CAA; no resale; CAA to be referenced in any publication | [@caaUKAirlineData2026] |
| Ember, yearly electricity data (generation in TWh) | Electricity priced as output per TWh in the UK and FIGARO countries | United Kingdom; FIGARO countries | Retrieved November 2026 | 2017–2024 | CC BY 4.0 | [@emberYearlyElectricityData2026] |

## GHG emissions

All gases are converted to CO₂e with IPCC AR6 100-year global warming potentials [@forsterEarthsEnergyBudget2021].

(ghg-united-states)=
### United States (Tier 0)

The U.S. greenhouse gas inventory sets national totals by activity and gas; facility, energy, and economic data place those totals on industries (see [](../ee/country-tiers.md)).

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| EPA, Inventory of U.S. Greenhouse Gas Emissions and Sinks, as compiled by the University of Maryland's Greenhouse Gas Inventory and Analysis | National emission totals by activity and gas | Tier 0 | UMD 2026 report (1990–2024); EPA's 1990–2023 inventory for detail where needed | 2017–2024 | CC BY 3.0 US (UMD compilation); EPA data public domain | [@desaiGreenhouseGasInventory2026; @epaInventoryUSGreenhouse2025] |
| EPA, U.S. GHG inventory Annex A5.1, energy use and CO₂ from fossil fuel combustion by fuel type | Split of industrial petroleum combustion by fuel | Tier 0 | 1990–2023 inventory | 2017–2023 (2023 for 2024) | Public domain (U.S. government work) | [@epaInventoryUSGreenhouse2025] |
| EPA, Greenhouse Gas Reporting Program (GHGRP) | Placing industrial fuel combustion on the industries whose plants report it; per-industry floor and ceiling on attributed emissions | Tier 0 | Through StEWI to 2023; 2024 from the FOIA release | 2017–2024 | Public domain (U.S. government work) | [@epaGreenhouseGasReporting2026; @cornerstoneStandardizedInventories2026] |
| EPA, GHGRP subpart W detailed combustion views (Envirofacts) | Gas burned from oil and gas operations' own stream (lease and plant fuel) | Tier 0 | Envirofacts data service | 2017–2024 | Public domain (U.S. government work) | [@epaEnvirofactsDataService2026] |
| EPA, National Emissions Inventory (NEI), point sources | CO₂ and fuel mix at facilities below the GHGRP threshold | Tier 0 | 2017–2022 inventories | 2017–2022 (2022 for 2023 and 2024) | Public domain (U.S. government work) | [@epaNationalEmissionsInventory2025] |
| EPA, Facility Registry Service, national combined files | Matching GHGRP and NEI reports to one record per site | Tier 0 | 8 September 2026 download | All years | Public domain (U.S. government work) | [@epaFacilityRegistryService2026] |
| EPA, Emissions & Generation Resource Integrated Database (eGRID) | Power plant emissions, placed plant by plant | Tier 0 | EPA editions for 2016 and 2018–2023; 2024 built by Cornerstone with EPA's eGRID code. 2017 is estimated from 2016 and 2018 | 2017–2024 | Public domain (U.S. government work) | [@epaEGRID2025; @cornerstoneEGRID20242026] |
| EIA, Manufacturing Energy Consumption Survey (MECS) | Manufacturing fuel shares where facility reports cover less than 80% of an industry's combustion | Tier 0 | 2018 survey for 2017–2020; 2022 survey for 2021–2024 | 2018, 2022 | Public domain (U.S. government work) | [@eiaManufacturingEnergyConsumption2021; @eiaManufacturingEnergyConsumption2025] |
| Federal Highway Administration, Highway Statistics | Highway fuel by vehicle owner | Tier 0 | Highway Statistics 2024 | 2024 | Public information; may be distributed or copied | [@fhwaHighwayStatistics2025] |
| General Services Administration, Federal Fleet Report | Federal vehicle fuel | Tier 0 | Fiscal year 2024 | 2024 | Public domain (U.S. government work) | [@gsaFederalFleetReport2025] |
| Census Bureau and BTS, Vehicle Inventory and Use Survey (VIUS) | Private truck fuel by business type | Tier 0 | 2021 survey | 2021 | U.S. government work | [@censusVehicleInventoryUse2023] |
| EIA, Fuel Oil and Kerosene Sales | Industrial diesel across agriculture, construction, mining, and manufacturing | Tier 0 | 2020 data (final release) | 2020 | Public domain (U.S. government work) | [@eiaFuelOilKerosene2022] |
| USDA National Agricultural Statistics Service, Census of Agriculture | Placing fertilizer and soil emissions on farm industries (cropland and farm counts) | Tier 0 | 2017 and 2022 censuses, blended between census years | 2017, 2022 | Public domain (U.S. government work) | [@nassCensusAgriculture2017] |
| Use tables of the U.S. IO tables above | Placing emissions the inventory does not tie to an industry, by purchases of the fuel or product | Tier 0 | Cornerstone nowcast | 2017–2024 | See IO tables | |

### Other countries

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| Eurostat, greenhouse gas emissions by industry for FIGARO (from the air emissions accounts, and from EDGAR-based estimates for ten non-EU countries) | Emissions by industry. For the ten non-EU countries only the non-CO₂ gases are used | 40 Tier 2 countries | 2026 edition | 2017–2023 (moved to 2024) | Eurostat: free reuse with acknowledgment of the source (Decision 2011/833/EU); commercial reuse excludes data for countries outside the EU, EFTA, and candidate countries | [@eurostatGreenhouseGasEmission2026; @eurostatAirEmissionsAccounts2026] |
| OECD, Greenhouse Gas Footprints, emissions by industry for the ICIO | Emissions by industry (total CO₂e) | 20 Tier 2 countries; rest of world; Tier 3 proxy (Malaysia, Tunisia) | 2025 edition | 2017–2022 (moved to 2023 and 2024) | OECD terms: any use, commercial included, with credit to the OECD | [@oecdGreenhouseGasFootprints2025; @yamanoCO2EmissionsEmbodied2020] |
| Community Emissions Data System (CEDS) | CO₂ by industry for the ten EDGAR-based FIGARO countries; China's CH₄ and N₂O; solid waste and wastewater emissions in every country; non-combustion CO₂ in national CO₂ series; Tier 3 CO₂ levels | All non-U.S. countries | Release v_2025_03_18 | 2017 to the latest year in the release | CC BY 4.0 | [@hoeslyCEDSAggregate2025; @hoeslyHistorical17502014Anthropogenic2018] |
| IEA, Greenhouse Gas Emissions from Energy: CO₂ emissions from fuel combustion by country | National fuel-combustion CO₂: scales the ten EDGAR-based FIGARO countries' CO₂, moves CO₂ intensities between years, and sets Tier 3 levels | All non-U.S. countries the IEA covers | Country charts retrieved 20 November 2026 | 2017–2024 | CC BY 4.0 | [@ieaGreenhouseGasEmissions2026] |
| JRC, Emissions Database for Global Atmospheric Research (EDGAR): CH₄, N₂O, and fluorinated gases | Moving non-CO₂ emissions between years; China's farm and fluorinated-gas trends | All non-U.S. countries | EDGAR 2025 | 2017–2024 | CC BY 4.0 | [@schaafEmissionsDatabaseGlobal2025; @crippaGHGEmissionsAll2025] |
| OECD, Air transport emissions and Maritime transport CO₂ emissions (experimental) | International air and water transport CO₂ of each country's resident operators, where the country's source is territorial | United States, China (water), the ten EDGAR-based FIGARO countries | Retrieved 23 November 2026 | 2017–2024 | OECD terms: any use, commercial included, with credit to the OECD | [@oecdMaritimeTransportCO22026] |
| Our World in Data, CO₂ and greenhouse gas emissions dataset | China's national CO₂ from fossil fuels and cement, by fuel | China | Version of 4 December 2025 | 2023 | CC BY 4.0 (third-party data under their own licenses) | [@ritchieCO2GreenhouseGas2023] |
| People's Republic of China, First Biennial Transparency Report and its common reporting tables | China's fluorinated gases, farm CH₄ and N₂O, lime CO₂, fuel used as feedstock, wastewater level, and sector CO₂ for steel, paper, and minerals | China | 2024 submission | 2020, 2021 | UNFCCC terms: free use with acknowledgment, content unchanged | [@chinaFirstBiennialTransparency2024] |
| Ministry of Ecology and Environment of China, 2023 electricity CO₂ emission factor | China's power-sector CO₂ | China | Announcement No. 47 of 2025 | 2023 | © MEE; no commercial reproduction or alteration | [@meeAnnouncementRelease2025] |
| Civil Aviation Administration of China, Statistical Bulletin of Civil Aviation Industry Development | China's aviation CO₂ on a residence basis | China | 2023 bulletin | 2023 | © CAAC; no license stated | [@caacStatisticalBulletinCivil2024] |
| National Institute for Environmental Studies, 3EID dataset | Japan's emissions by IO sector | Japan | For the 2020 IO tables (June 2025) | 2020 | © NIES; private use or quotation; other use by permission | [@nansai3EID2020IOT2025] |
| Greenhouse Gas Inventory Office of Japan (NIES), national GHG inventory common reporting tables | Japan's coal, oil, and gas fugitive emissions by source; Japan's sector CO₂ between years. Only ratios are used | Japan | 2026 submission | 2017–2024 | © GIO; private use or quotation; other use by permission | [@gioNationalGHGInventoryJapan2026] |
| Greenhouse Gas Inventory and Research Center of Korea, national GHG inventory | South Korea's city gas CH₄; South Korea's sector CO₂ between years. Only ratios are used | South Korea | 2026 release | 2017–2024 | © GIR; KOGL Type 1 (attribution) where marked | [@girNationalGHGInventoryKorea2026] |
| ONS, atmospheric emissions: greenhouse gases by industry and gas | The UK's emissions by industry | United Kingdom | June 2026 release | 2017–2024 | Open Government Licence v3.0 | [@onsAtmosphericEmissionsGreenhouse2026] |
| DESNZ, Final UK greenhouse gas emissions statistics (power stations by fuel); DESNZ, Energy Consumption in the UK (fuel use by manufacturing division); ONS biomass CO₂ by industry and bridging tables | UK power and industry CO₂ without biomass CO₂ | United Kingdom | 1990–2024 statistics | 2017–2024 | Open Government Licence v3.0 | [@desnzFinalUKGreenhouseGas2026; @desnzEnergyConsumptionUK2026] |
| FAO, FAOSTAT Emissions Totals | Splitting farm CH₄ and N₂O among farm sectors by animal and crop | FIGARO and ICIO countries; China; United Kingdom | 2025 | 2017–2023 | CC BY 4.0, with FAO database terms of use | [@faoFAOSTATEmissionsTotals2025] |
| International Fertilizer Association, Fertilizer Use by Crop | Splitting fertilizer N₂O among crops | FIGARO and ICIO countries; China | Reports 1–9 (Ludemann et al. 2022); surveys from 2014 on | Latest survey, held | CC0 1.0 | [@ludemannGlobalDataFertilizer2022] |
| Defra, British Survey of Fertiliser Practice and June survey land use | Splitting UK fertilizer N₂O among crops | United Kingdom | Retrieved November 2026 | 2017–2024 | Open Government Licence v3.0 | [@defraBritishSurveyFertiliserPractice2026] |
| UNFCCC, national inventory common reporting tables, Table 5 (waste) | Open burning's share of waste incineration; wastewater emissions by source outside Europe. Only derived shares are used | All countries with submissions | Retrieved November and December 2026 | 2017–2024 | UNFCCC terms: free use with acknowledgment, content unchanged | [@unfcccCommonReportingTables2026] |
| Eurostat, greenhouse gas emissions by source sector (`env_air_gge`), waste categories | Wastewater emissions by source in Europe | European countries | Retrieved December 2026 | 2017–2024 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatGreenhouseGasEmissionsSource2026] |
| WHO/UNICEF Joint Monitoring Programme (JMP), household sanitation estimates | Households' share of domestic wastewater CH₄ (septic tanks and latrines). Only derived shares are used | All countries | Household data, retrieved December 2026 | 2017–2024 | No license stated; UNICEF site terms apply | [@whoUnicefJMP2026] |
| IPCC, 2006 Guidelines for National Greenhouse Gas Inventories | Direct CO₂ factors for power generation by fuel; methane conversion factors for wastewater | All non-U.S. countries | 2006 | All years | © IPCC; free download; no license stated | [@egglestonIPCCGuidelinesNational2006] |

## Physical volumes and activity data

These sources split a coarse sector into finer ones, or move a table or an emissions intensity from its data year to the model year.
None of them changes a country's total emissions.

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| Ember, yearly electricity data | Power CO₂ as generation by fuel times IPCC direct factors (China, FIGARO countries after their data year, Tier 3 grids); electricity volume for moving tables between years | All non-U.S. countries Ember covers | Retrieved November 2026 | 2017–2024 | CC BY 4.0 | [@emberYearlyElectricityData2026] |
| Our World in Data, energy dataset | Tier 3 grid generation mix where Ember has no data (Timor-Leste) | Tier 3 | Retrieved November 2026 | 2017–2024 | CC BY 4.0 (third-party data under their own licenses) | [@owidEnergyData2026] |
| World Bank, World Development Indicators: GDP in constant 2015 U.S. dollars | Real output for moving emissions intensities and output between years, for sectors without their own volume | All non-U.S. countries | Retrieved November 2026 | 2017–2024 | CC BY 4.0 | [@worldbankWorldDevelopmentIndicators2026] |
| IMF, World Economic Outlook: real GDP growth for Taiwan | The same, for Taiwan, which the World Bank does not report | Taiwan | Retrieved November 2026 | 2017–2024 | IMF terms: use and distribution with attribution; commercial reuse by permission | [@imfWorldEconomicOutlook2026] |
| Andrew, Global CO₂ emissions from cement production (GCP-CEM) | China's clinker and South Korea's cement, for sector CO₂ between years. Used as ratios between years | China, South Korea | Version 260526 | 2017–2024 | CC BY 4.0 | [@andrewGlobalCO2Emissions2026] |
| Ministry of Economy, Trade and Industry (METI), Indices of Industrial Production, via e-Stat; Statistics Korea and Bank of Korea (ECOS); Korea Chemical Industry Association | Sector volumes for Japan and South Korea | Japan, South Korea | Retrieved 24 November 2026 | 2017–2024 | METI: Public Data License 1.0; e-Stat: Government of Japan Standard Terms of Use 2.0; KOSIS: free use with attribution; Bank of Korea: public data free to use with attribution; KCIA: © KCIA, use by permission, no commercial use | [@metiIndicesIndustrialProduction2026; @bokECOS2026; @kciaStatistics2026] |
| National Bureau of Statistics of China, National Data: Annual data | China's physical output and energy by industry; volumes of steel, paper, cement, coal, waste, and water | China | Retrieved 6 October 2026 | 2017–2024 | © NBS; statistical data free to download and use; reproduction only for news or free public-information purposes, with attribution and without distortion | [@nbsNationalDataAnnual2026] |
| National Bureau of Statistics of China, China Energy Statistical Yearbook | China's coal and gas use by industry, refinery fuel, and fuel used as feedstock | China | 2024 yearbook | 2023 | © NBS; no license stated | [@nbsChinaEnergyStatistical2024] |
| National Bureau of Statistics of China, economic census | China's output shares inside the cement, lime and plaster, non-ferrous metals, and machinery sectors | China | Yearbook 2023 (fifth census) | 2023 | © NBS; statistical data free to download and use; reproduction only for news or free public-information purposes, with attribution and without distortion | [@nbsEconomicCensusChina] |
| National Energy Administration of China, national electricity consumption | China's electricity split into generation and delivery | China | Annual releases | 2017–2024 | © NEA; reproduction with attribution | [@neaNationalElectricityConsumption2026] |
| FAO, FAOSTAT agriculture data, including value of agricultural production | Output shares of farm sectors; China's farm volume | FIGARO and ICIO countries; China | Extract of May 2026 | 2017–2024 | CC BY 4.0, with FAO database terms of use | [@faoFAOSTATValueAgricultural2025] |
| Eurostat, Economic Accounts for Agriculture | Output shares of farm sectors | EU countries | Retrieved 2026 | 2017–2023 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatEconomicAccountsAgriculture2026] |
| Defra, Total Income from Farming | Output shares of the UK's farm sectors | United Kingdom | Retrieved November 2026 | 2017–2024 | Open Government Licence v3.0 | [@defraTotalIncomeFarming2026] |
| Eurostat, structural business statistics (`sbs_ovw_act`, `sbs_na_ind_r2`) | Output shares inside FIGARO's mining, basic metals, non-metallic minerals, and waste sectors | FIGARO countries in the statistics | Retrieved 2026 | 2017–2023 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatStructuralBusinessStatistics2026] |
| Eurostat, treatment of waste by waste category (`env_wastrt`) and municipal waste by waste management operation (`env_wasmun`) | Splitting waste output among landfill, incineration, and other treatment | European countries | Retrieved 2026 | 2017–2024 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatTreatmentWaste2026; @eurostatMunicipalWaste2026] |
| OECD, Municipal waste: generation and treatment | The same, outside Europe | Countries outside Europe, including Japan, South Korea, and the UK | Retrieved 2 December 2026 | 2017–2024 | OECD terms: any use, commercial included, with credit to the OECD | [@oecdMunicipalWaste2026] |
| Eurostat, complete energy balances (`nrg_bal_c`) | Splitting FIGARO's electricity, gas, and heat sector | FIGARO countries | Retrieved 2026 | 2017–2023 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatCompleteEnergyBalances2026] |
| Eurostat, electricity prices for household and non-household consumers (`nrg_pc_204`, `nrg_pc_205`) | Splitting electricity into generation and delivery | EU and EEA countries | Retrieved 2026 | 2017–2024 | Eurostat: free reuse, commercial included, with acknowledgment of the source (Decision 2011/833/EU) | [@eurostatElectricityPrices2026] |
| National electricity statistics: DESNZ Digest of UK Energy Statistics and Quarterly Energy Prices; Australia's DCCEEW and AER; Statistics Canada; India's Central Electricity Authority; Mexico's CFE; Vietnam's EVN; Taiwan's Taipower; Ember wholesale prices | Splitting electricity into generation and delivery: kWh by customer group, prices, and losses | United Kingdom and Tier 2 countries outside the EU | Retrieved 2026 | 2017–2024 | OGL v3.0 (DESNZ); CC BY 4.0 (DCCEEW, AER, Ember); Statistics Canada Open Licence; CEA: reproduction with permission and attribution; CFE: personal, non-commercial use; EVN: reuse with attribution; Taipower: terms not found | |

## Other

| Source | Used for | Countries/tier | Edition or vintage | Data years | License | Citation |
|---|---|---|---|---|---|---|
| IPCC, Sixth Assessment Report 100-year global warming potentials | Converting every gas to CO₂e | All countries | AR6; for the U.S. as compiled by the Federal LCA Commons | | CC BY-NC-ND 4.0 | [@forsterEarthsEnergyBudget2021; @flcacIPCCGWP2022] |
| World Bank, World Development Indicators: GDP in current U.S. dollars | Weights of the countries pooled into the rest-of-world region | Rest of world | Retrieved 2026 | Model year | CC BY 4.0 | [@worldbankWorldDevelopmentIndicators2026] |
| IMF, World Economic Outlook, October 2021 | 2018 GDP of Tier 3 countries, the base that their CO₂ per unit of GDP is moved from | Tier 3 | October 2021 | 2018 | IMF terms: use and distribution with attribution; commercial reuse by permission | [@imfWorldEconomicOutlook2021] |
| Standardized Emission and Waste Inventories (StEWI), Cornerstone fork | Reading GHGRP, NEI, and eGRID in one facility format, and matching facilities across them | Tier 0 | Pinned inventory and match-list versions | 2017–2024 | MIT License | [@cornerstoneStandardizedInventories2026] |
| Cornerstone, NAICS year concordance and NAICS 2017 to BEA detail crosswalk | Placing facility records on BEA industries | Tier 0 | 2017 vintage | | Cornerstone Data Pipeline Attribution License 1.0 | |

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
