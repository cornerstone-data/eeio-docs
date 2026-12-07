---
title: "GHG data by country tier"
---

:::{tip} Summary
The emissions data for each country follow its {term}`tier <Country tier>`: a detailed facility- and inventory-based model for the U.S., national sources for the four Tier 1 countries, the FIGARO or ICIO emissions data for Tier 2, and scaled proxy emissions for Tier 3. Within Tier 2, the detail available differs by source.
:::

:::{note} Draft
:class: dropdown
**Key visuals to add:** world map colored by GHG data source; timeline of emissions data years.
:::

## What each tier starts from

| {term}`Country tier` | Countries | Emissions source | Data year | Gas detail |
|---|---|---|---|---|
| Tier 0 | United States | National GHG inventory, placed on industries with facility, energy, and economic data | 2024 | All 7 gases |
| Tier 1 | China, Japan, South Korea, United Kingdom | National sources for each country | 2018–2023 | All 7 gases, with gaps filled for South Korea |
| Tier 2, FIGARO | 40 countries | FIGARO emissions data from Eurostat | 2023 | 6 gas groups |
| Tier 2, ICIO | 20 countries | OECD emissions data matched to the ICIO tables | 2020 | Total CO₂e only |
| Tier 3 | 83 countries | Proxy emissions scaled to each country's fossil CO₂ per unit of GDP from {term}`EDGAR` | 2018 | CO₂, with other gases from U.S. ratios |
| Rest of world | | Pooled from four Tier 2 countries | 2020–2023 | As for those countries |

## Tier 0: The U.S. GHG model

The U.S. has the most detailed emissions data, and its model is built on all 405 common sectors.

**National totals.** The U.S. greenhouse gas inventory sets the national totals for 2024, by emitting activity and gas. These come from the University of Maryland's GHG inventory analysis [@desaiGreenhouseGasInventory2026], which follows the tables of EPA's *Inventory of U.S. Greenhouse Gas Emissions and Sinks*, with detail from EPA's inventory for 2023 where it is needed (for example, agricultural soils and fluorinated gases) [@epaInventoryUSGreenhouse2025]. The inventory is on a {term}`territorial basis <Territorial basis>`.

**Placing the totals on industries.** The inventory names an industry for some emissions and not others, so each emitting activity is placed on industries by one of these routes:

- **Directly.** Where the inventory names the industry, as for most process and fugitive emissions (petroleum and natural gas systems, cement, and other industrial processes), the emissions go to that industry.
- **Facility reports.** Most fuel burned at industrial plants is placed using what the plants themselves report: emissions reported to EPA's {term}`GHGRP` [@epaGreenhouseGasReporting2026], and to the National Emissions Inventory [@epaNationalEmissionsInventory2025], matched to one record per site. Power plants come from eGRID for 2024 [@cornerstoneEGRID20242026]. For manufacturing natural gas, coal, and petroleum fuels, each industry's share comes from facility reports where they cover at least 80% of the industry's combustion, and from the Manufacturing Energy Consumption Survey (2022) where they don't [@eiaManufacturingEnergyConsumption2025].
- **Physical fuel use.** Fuel burned in vehicles and equipment is placed on the industries that use it, based on fuel volumes. Highway fuel is split by vehicle owner using Federal Highway Administration data for 2024 [@fhwaHighwayStatistics2025], with federal fleets from GSA's Federal Fleet Report [@gsaFederalFleetReport2025] and private trucks by business type from the Census Bureau's Vehicle Inventory and Use Survey (2021) [@censusVehicleInventoryUse2023]. Industrial diesel is split across agriculture, construction, mining, and manufacturing from fuel sales and survey data [@eiaFuelOilKerosene2022; @eiaManufacturingEnergyConsumption2025].
- **Purchases.** The remaining emissions are allocated to the industries that buy the relevant fuel or product, in proportion to their purchases in the U.S. Use table.

**Households.** Emissions the inventory places in homes and personal vehicles go to households and are not in `B` (see [](index.md)).

## Tier 1: National sources

Each Tier 1 country's emissions come from its own national data.

| Country | Source | Data year | Sectors |
|---|---|---|---|
| China | Built from several sources (see below) | 2023 | 211, matching the IO table |
| Japan | NIES 3EID dataset [@nansai3EID2020IOT2025] | 2020 | Matching the IO table |
| South Korea | GHG data published with the Bank of Korea input-output tables [@bokUpdatedInputOutput2020] | 2018 | Matching the IO table |
| United Kingdom | ONS atmospheric emissions accounts [@onsAtmosphericEmissionsGreenhouse2026] | 2023 | By industry |

China's data are on a territorial basis, except air and water transport, which are on a residence basis like its IO table. The UK's are on a residence basis. Japan's 3EID data are built on the same 2020 IO table and reconciled to Japan's national GHG inventory.

**China** has no published emissions table matching its IO table, so we build one for 2023.

*CO₂.* National CO₂ from fossil fuels and cement, from Our World in Data [@ritchieCO2GreenhouseGas2023], sets the total for each fuel. Each fuel's total is placed on sectors by physical fuel use where China publishes it, and by purchases in the IO table within each industry:

- Coal and natural gas follow each industry's tonnes and cubic meters from the National Bureau of Statistics [@nbsChinaEnergyStatistical2024]. Coal burned in companies' own power plants is moved from their parent industries to thermal power. Liquefied natural gas burned by heavy trucks, about two-thirds of transport's gas in 2023, goes to road freight.
- Refineries' own fuel (refinery gas, petroleum coke, fuel oil, and crude) is taken from the energy statistics; the rest of oil follows purchases of refined products.
- Fuel used as feedstock is not burned and is left out: crude bought outside refining from the energy statistics, and 5% of coal and 90% of chemicals' refined products from China's first Biennial Transparency Report (BTR1) [@chinaFirstBiennialTransparency2024].
- Power-sector CO₂ is set to match China's official 2023 grid emission factor of 0.5306 kg CO₂/kWh [@meeAnnouncementRelease2025], with the difference taken from heat supply.
- Lime production CO₂, which China's national CO₂ total does not show as a separate line, is added from BTR1. Lime made for sale goes to cement, lime, and plaster, and lime made on site goes to the industries that make it.
- Aviation is on a residence basis: Chinese airlines' CO₂ on all routes, from the Civil Aviation Administration of China [@caacStatisticalBulletinCivil2024], in place of domestic flights. International shipping CO₂ of Chinese ship operators is added from the OECD's maritime transport CO₂ emissions, which give each voyage's CO₂ to the operator's country [@oecdMaritimeTransportCO22026].

Households' coal and gas are separated in the energy statistics and left out of `B`. Households' oil, including private cars, is not separated, so its CO₂ is spread over the industries.

*CH₄ and N₂O* come from the Community Emissions Data System ({term}`CEDS`) [@hoeslyCEDSAggregate2025; @hoeslyHistorical17502014Anthropogenic2018]. Coal mine methane goes to coal mining. Farm CH₄ and N₂O come from BTR1 for 2021, grown to 2023 by each category's {term}`EDGAR` trend [@crippaGHGEmissionsAll2025], and are split among the farm sectors by FAOSTAT emissions by animal and crop [@faoFAOSTATEmissionsTotals2025] and fertilizer nitrogen by crop.

*Fluorinated gases* come from BTR1 for 2021, grown to 2023 with EDGAR trends. Process gases go to the sector that makes the product. Refrigerant and air-conditioning gases follow each industry's purchases of the equipment, as for the U.S., with the share for household equipment left out as final demand.

**South Korea's** source covers six gases. The missing gas (NF₃) is estimated from the sector's CO₂ using the U.S. ratio.

Each country's emissions are then mapped to the common sectors with {term}`structural reflection <Structural reflection>`, the same as its IO table. Each national total is kept.

(china-in-other-years)=
### China in other years

China's emissions table is for 2023, like its IO table. For every other year from 2017 to 2024, each sector's emissions per dollar (`B`) moves by the change in its sector group's emissions per unit of volume, and its output moves by the same volume (see [](../io/country-tiers.md#china)). Each group's emissions (`B` × `q`) then follow that group's own emissions series.

| Sector group | Gases | Emissions series | Volume |
|---|---|---|---|
| Electricity | CO₂ | Ember generation by fuel [@emberYearlyElectricityData2026] at IPCC 2006 direct emission factors [@egglestonIPCCGuidelinesNational2006] | Ember total generation |
| Steel | CO₂ | BTR1 inventory for 2020 and 2021, moved to other years by steel's energy use from the National Bureau of Statistics | Crude steel output |
| Paper | CO₂ | BTR1 for 2020 and 2021, moved by paper's energy use | Paper and paperboard output |
| Non-metallic minerals | CO₂ | BTR1 for 2020 and 2021, moved by tonnes of clinker [@andrewGlobalCO2Emissions2026] | Cement output |
| All other sectors | CO₂ | The rest of national CO₂: IEA fuel combustion plus CEDS non-combustion CO₂, less the groups above | Real GDP |
| Farms | Non-CO₂ | FAOSTAT Tier 1 CH₄ and N₂O | FAOSTAT gross production value at constant prices |
| Coal mining | Non-CO₂ | EDGAR coal mining fugitives (IPCC 1.B.1) [@crippaGHGEmissionsAll2025] | Coal output |
| Waste | Non-CO₂ | EDGAR solid waste disposal, treatment, and incineration (4.A–4.C) | Municipal solid waste collected |
| Water and sewerage | Non-CO₂ | EDGAR wastewater (4.D) | City water supply |
| Electricity | Non-CO₂ | EDGAR power-plant CH₄ and N₂O (1.A.1.a) and electrical equipment SF₆ (2.G) | Ember total generation |
| All other sectors | Non-CO₂ | EDGAR's other non-CO₂, less agriculture | Real GDP |

Volumes are from the National Bureau of Statistics [@nbsNationalDataAnnual2026], Ember, FAOSTAT [@faoFAOSTATValueAgricultural2025], and the World Bank [@worldbankWorldDevelopmentIndicators2026]. A group whose emissions series lacks a gas takes the rest's intensity change for that gas. Ember's own emissions are lifecycle estimates, so only its generation is used. China's 2024 sector CO₂ for steel, paper, and minerals moves by its national CO₂ per real GDP, as the inventory and energy statistics do not yet reach 2024. Refining, chemicals, non-ferrous metals, and food stay in the rest: China's energy statistics include feedstock for refining and chemicals, and the non-ferrous series breaks in 2018. Steel, paper, and minerals have no separate non-CO₂ series, so they take the rest's non-CO₂ intensity on their own volumes.

## Tier 2: FIGARO and ICIO emissions data

Tier 2 countries take their emissions from the same source as their IO table, so emissions and output line up sector by sector. The two sources differ a lot in detail.

|  | FIGARO | ICIO |
|---|---|---|
| Publisher | Eurostat [@eurostatGreenhouseGasEmission2026] | OECD [@oecdGreenhouseGasFootprints2025; @yamanoCO2EmissionsEmbodied2020] |
| Version | 2025 FIGARO tables | 2025 |
| Data year | 2023 | 2020 |
| Sectors | 64 industries (NACE Rev. 2) | 50 industries (ISIC Rev. 4) |
| Gases | CO₂, CH₄, N₂O, HFCs, PFCs, and SF₆ with NF₃ | Total CO₂e only |
| GWPs in source | AR5 | AR5 |
| Basis | Residence | Residence |

### FIGARO countries

FIGARO emissions come from two kinds of underlying data:

- **Air emissions accounts (30 countries).** The 27 EU member states report emissions by industry in their air emissions accounts [@eurostatAirEmissionsAccounts2026]. For Norway, Switzerland, and Türkiye, Eurostat fills in the industry split.
- **EDGAR estimates (10 countries).** For Argentina, Australia, Brazil, Canada, India, Indonesia, Mexico, Russia, Saudi Arabia, and South Africa, Eurostat estimates emissions by industry from {term}`EDGAR` [@crippaGHGEmissionsAll2025; @schaafEmissionsDatabaseGlobal2025]. EDGAR groups some activities together, so we correct the split. Within mining, refining, and the power and gas utilities, CO₂, CH₄, and N₂O are re-split using {term}`CEDS` shares [@hoeslyCEDSAggregate2025], holding the combined total fixed. Shares for steel, chemicals, and non-metallic minerals are also reset to CEDS, and process CO₂ is kept off trade and service industries.

For both groups, FIGARO's industries are first converted to products using FIGARO's supply table, to match the product-by-product IO table. The same broad sectors split in the IO table are split here too:

- Electricity, gas, and heat are separated using Eurostat energy balances [@eurostatCompleteEnergyBalances2026] and CEDS gas distribution methane.
- Agriculture is split into farm sectors using FAOSTAT CH₄ and N₂O [@faoFAOSTATEmissionsTotals2025] and Eurostat agricultural accounts [@eurostatEconomicAccountsAgriculture2026].
- Mining, non-metallic minerals, and basic metals are split as in the IO table.

The emissions are built on the 2025 FIGARO tables, while the FIGARO IO tables are the 2026 edition. Only each country's direct emissions by industry are used, so the difference matters mainly for non-EU countries, where Eurostat estimates the emissions.

The products are then mapped to the common sectors with {term}`ABSR`. The last gas group, SF₆ with NF₃, is split using the U.S. share of SF₆ in each sector.

### ICIO countries

The OECD data give one CO₂e total for each of the 50 industries, with no split by gas. Farming is split out first, using FAOSTAT CH₄ and N₂O [@faoFAOSTATEmissionsTotals2025], before the totals are mapped to the common sectors with ABSR. The split by gas comes entirely from the U.S. mix for each sector. Electricity is mapped as one sector, with no separate split for gas and heat.

## Tier 3: Proxy emissions

Tier 3 countries have no emissions data matched to an IO table. Their direct emission intensities start from the same blend as their proxy table: Mexico (30%), Malaysia (30%), and Tunisia (40%). The proxy emissions use those countries' CO₂ emissions by industry for 2018, from the OECD's 2021 edition of CO₂ emissions embodied in international trade [@oecdCarbonDioxideEmissions2021]. Other gases are added using the U.S. ratio of total CO₂e to CO₂ in each sector.

Each country then adjusts the proxy emissions two ways:

- **Overall level.** All intensities are scaled by the country's fossil CO₂ per unit of GDP relative to the proxy's. Fossil CO₂ is from EDGAR (version 6.0) for 2018 [@crippaGHGEmissionsAll2021; @monfortiferrarioEDGARV60Greenhouse2021], and GDP from the IMF World Economic Outlook (October 2021) [@imfWorldEconomicOutlook2021].
- **Electricity.** The electricity sector uses the country's own power-sector CO₂ from EDGAR for 2018, divided by the value of its electricity output: 2018 generation from the U.S. Energy Information Administration [@eiaInternationalEnergyStatistics2026] times an average electricity price from the World Bank.

## Rest of world

The rest-of-world region's direct emission intensities are the output-weighted average of four Tier 2 countries: Colombia and Chile (from ICIO) and Mexico and Türkiye (from FIGARO). See [](../io/index.md) for how the region is used.

(ghg-data-years)=
## Data years

Emissions data are published on different schedules, and the model uses the most recent for each country.

| Tier | Countries | Emissions data year |
|---|---|---|
| Tier 0 | United States | 2024 |
| Tier 1 | China, United Kingdom | 2023 |
| Tier 1 | Japan | 2020 |
| Tier 1 | South Korea | 2018 |
| Tier 2 | FIGARO countries | 2023 |
| Tier 2 | ICIO countries | 2020 |
| Tier 3 | 83 countries | 2018 |
| Rest of world | | 2020–2023, from its four countries |

China's 2023 emissions are moved to each model year by sector group (see [](#china-in-other-years)). For the data year of each country's IO table, see [](../reference/methods-by-country.md).

:::{important} Key assumptions
:class: dropdown
**Data-year emissions describe current production**

- **Assumption:** Each country's emissions from its data year still describe 2024 production.
- **Why we make it:** Emissions data by sector, matched to each source's IO sectors, are published with a lag, in some cases of several years.
- **How it affects results:** Where emissions per unit of output have fallen since the data year, for example as electricity grids get cleaner, factors may be too high. The gap is largest for South Korea and Tier 3 countries (2018) and for Japan and ICIO countries (2020). China's emissions are moved to each year by sector group, so for China the assumption applies only within each group: sectors in the same group share one change in emissions per unit of volume.

**ICIO countries take the U.S. gas mix**

- **Assumption:** For ICIO countries, the split of each sector's CO₂e total into gases follows the U.S. mix for that sector.
- **Why we make it:** The OECD data give only total CO₂e by industry.
- **How it affects results:** Total CO₂e for each sector is unchanged, but results by gas are less reliable. Where a country's methane or fluorinated-gas share differs from the U.S., for example in rice farming, gas-level results could be off.

**EDGAR-based FIGARO countries are re-split with CEDS**

- **Assumption:** For the 10 FIGARO countries whose emissions Eurostat estimates from EDGAR, CEDS gives a better split between mining, refining, and power and gas utilities.
- **Why we make it:** EDGAR merges some activities that CEDS keeps separate, such as public power plants and on-site generation, and refining and extraction.
- **How it affects results:** The split between these industries changes, but the country's total for the group is unchanged.

**Tier 3 countries share one set of proxy emissions**

- **Assumption:** Tier 3 countries share one pattern of direct emission intensities. They differ only in their overall level, set by fossil CO₂ per unit of GDP, and in their electricity intensity.
- **Why we make it:** These countries have no emissions data by sector.
- **How it affects results:** Differences between Tier 3 countries in which sectors emit the most are not captured, and non-CO₂ gases are scaled with fossil CO₂. Factors for these countries carry more uncertainty than those for Tiers 0 to 2.
:::

:::{seealso} Checks we run
- Each country's total emissions are kept through splitting and allocation.
- **U.S. facility floor and ceiling.** After the U.S. emissions are allocated, every industry's emissions are held at or above what its own facilities report to the {term}`GHGRP`, and industries whose facilities cover nearly all their combustion are held at or below it. U.S. national totals for each activity and gas are unchanged.

See [Validation](#validation-hub).
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026-rc
:::
