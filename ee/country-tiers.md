---
title: "GHG data by country tier"
---

:::{tip} Summary
The emissions data for each country follow its {term}`tier <Country tier>`: a detailed facility- and inventory-based model for the U.S., national sources for the four Tier 1 countries, the FIGARO or ICIO emissions data for Tier 2, and scaled proxy emissions for Tier 3. Within Tier 2, the detail available differs by source. Where a country's emissions data are for another year than the model year, its intensities are scaled to the model year.
:::

:::{note} Draft
:class: dropdown
**Key visuals to add:** world map colored by GHG data source; timeline of emissions data years for each model year.
:::

## What each tier starts from

| {term}`Country tier` | Countries | Emissions source | Data year | Gas detail |
|---|---|---|---|---|
| Tier 0 | United States | National GHG inventory, placed on industries with facility, energy, and economic data | Each model year, 2017–2024 | All 7 gases |
| Tier 1 | China, Japan, South Korea, United Kingdom | National sources for each country | UK: each model year; China 2023, Japan 2020, South Korea 2018, scaled to each model year | All 7 gases, with gaps filled for South Korea |
| Tier 2, FIGARO | 40 countries | FIGARO emissions data from Eurostat; CO₂ of ten non-EU countries rebuilt from CEDS and IEA | Each model year to 2023; 2023 scaled to 2024 | 6 gas groups |
| Tier 2, ICIO | 20 countries | OECD emissions data matched to the ICIO tables | Each model year to 2022; 2022 scaled to 2023 and 2024 | Total CO₂e only |
| Tier 3 | 83 countries | Proxy emissions from three Tier 2 countries, scaled to each country's CO₂ per unit of GDP | 2018 country levels, scaled to each model year | As the three countries, scaled with CO₂ |
| Rest of world | | OECD emissions data for the ICIO economies not modeled separately, pooled | As ICIO | Total CO₂e only |

## Tier 0: The U.S. GHG model

The U.S. has the most detailed emissions data. Its model is built on all 405 common sectors, for each year from 2017 to 2024. Each year uses that year's inventory, facility reports, and IO tables, so each year's emissions are divided by the same year's output.

**National totals.** The U.S. greenhouse gas inventory sets the national totals, by emitting activity and gas, for each year. These come from the University of Maryland's GHG inventory analysis [@desaiGreenhouseGasInventory2026], which follows the tables of EPA's *Inventory of U.S. Greenhouse Gas Emissions and Sinks*, with detail from EPA's inventory where it is needed, for example for agricultural soils [@epaInventoryUSGreenhouse2025]. The inventory is on a {term}`territorial basis <Territorial basis>`. Two sources replace or add to it:

- **Power plants** come plant by plant from EPA's eGRID [@epaEGRID2026; @cornerstoneEGRID20242026], in place of the inventory's electric power emissions.
- **International flights and shipping** by U.S. airlines and ship operators are added from the OECD [@oecdMaritimeTransportCO22026], so that air and water transport are on a {term}`residence basis <Residence basis>`, like other countries'. This adds CO₂ only, to air and water transport. It is left out of the margin factors, which cover delivery within the U.S.

**Placing the totals on industries.** The inventory names an industry for some emissions and not others, so each emitting activity is placed on industries by one of these routes:

- **Directly.** Where the inventory names the industry, as for most process and fugitive emissions (petroleum and natural gas systems, cement, and other industrial processes), the emissions go to that industry. Wastewater is split three ways: centralized treatment goes to water and sewerage; industrial wastewater goes to the industries that treat their own, such as meat packing, pulp and paper, and ethanol; and septic systems go to households.
- **Power plants.** Each plant's emissions go to electricity generation. Sulfur hexafluoride from transmission equipment goes to electricity delivery.
- **Facility reports.** Most fuel burned at industrial plants is placed using what the plants themselves report: emissions reported to EPA's {term}`GHGRP` [@epaGreenhouseGasReporting2026], and to the National Emissions Inventory [@epaNationalEmissionsInventory2025], matched to one record per site.
  - Fuel that never changed hands goes to the facilities that burned it: gas burned at oil and gas wells and processing plants, refinery gas burned at refineries, natural gas made into hydrogen, and gas burned at LNG export terminals.
  - For manufacturing natural gas, coal, and other petroleum fuels, each industry's share comes from facility reports where they cover at least 80% of the industry's combustion, and from the Manufacturing Energy Consumption Survey where they don't [@eiaManufacturingEnergyConsumption2025]. The choice is made once for each industry, on its typical coverage over 2017–2024, so an industry does not switch between sources from year to year.
- **Physical fuel use.** Fuel burned in vehicles and equipment is placed on the industries that use it, based on fuel volumes. Highway gasoline and diesel are split by vehicle owner using Federal Highway Administration data [@fhwaHighwayStatistics2025], with federal fleets from GSA's Federal Fleet Report [@gsaFederalFleetReport2025] and private trucks by business type and personal use from the Census Bureau's Vehicle Inventory and Use Survey (2021) [@censusVehicleInventoryUse2023]. Industrial diesel is split across agriculture, construction, mining, and manufacturing from fuel sales and survey data [@eiaFuelOilKerosene2022; @censusbureau2017EconomicCensus2025; @eiaManufacturingEnergyConsumption2025]. Aircraft, rail, and ship fuel goes to air, rail, and water transport.
- **Purchases.** The remaining emissions are allocated to the industries that buy the relevant fuel or product, in proportion to their purchases in the same year's U.S. Use table. For example, commercial buildings' fuel follows purchases of each fuel, and farm and construction equipment fuel follows purchases of farm and construction machinery.

**Facility floor and ceiling.** After allocation, every manufacturing, mining, and utility industry has at least the emissions its own facilities report to the {term}`GHGRP`. Industries whose facilities report nearly all their combustion (at least 95%) have no more combustion CO₂ than they report. CO₂ moves between industries within each fuel, so each national total is unchanged.

**Households.** Emissions the inventory places in homes, from fuel and wood burned and from septic systems, and in personal vehicles go to households. They are tracked as household emissions and are not in `B` (see [](index.md)).

(us-ghg-by-year)=
### U.S. emissions data in each year

Each model year takes its own year of each source where one is published. Where it is not, the nearest year is used.

| Data | Year used for each model year |
|---|---|
| National totals (University of Maryland) | The model year, 2017–2024 |
| EPA inventory detail | The model year; 2023 for 2024 |
| Power plants (eGRID) | The model year for 2018–2024. EPA published no eGRID for 2017, so 2017 averages the 2016 and 2018 editions, each moved to 2017 by the inventory's change in power-sector CO₂ |
| Facility reports (GHGRP) | The model year |
| Facility reports (National Emissions Inventory) | The model year through 2022; 2022 for 2023 and 2024, because EPA dropped CO₂ from later editions |
| Manufacturing energy (MECS) | The 2022 survey's totals in every year. Before 2022, each industry's share moves in a straight line from the 2018 survey's toward the 2022 survey's |
| Highway fuel (FHWA, GSA) | The model year |
| Private trucks (VIUS) | 2021 |
| Industrial diesel | EIA fuel sales for the model year, through 2020; the 2017 Economic Census and 2018 MECS through 2021, and the 2022 editions from 2022 |
| Cropland and farms (Census of Agriculture) [@nassCensusAgriculture2017] | 2017 for 2017–2020; 2022 for 2021–2024 |
| Purchases (U.S. Use table) | The model year's own table |
| International flights and shipping (OECD) | The model year for 2019–2024. 2017 and 2018 move the 2019 values by the world's international aviation and shipping CO₂ from {term}`CEDS` [@hoeslyCEDSAggregate2025] |

## Tier 1: National sources

Each Tier 1 country's emissions come from its own national data.

| Country | Source | Data year | Sectors |
|---|---|---|---|
| China | Built from several sources (see below) | 2023 | 211, matching the IO table |
| Japan | NIES 3EID dataset [@nansai3EID2020IOT2025] | 2020 | Matching the IO table |
| South Korea | GHG data published with the Bank of Korea input-output tables [@bokUpdatedInputOutput2020] | 2018 | Matching the IO table |
| United Kingdom | ONS atmospheric emissions accounts [@onsAtmosphericEmissionsGreenhouse2026] | Each model year, 2017–2024 | By industry |

China's data are on a territorial basis, except air transport, which is on a residence basis like its IO table, and water transport, which gains Chinese shipping companies' international CO₂ (see [](index.md#accounting-basis)). The UK's are on a residence basis, and Japan's and South Korea's are in air and water transport. Japan's 3EID data are built on the same 2020 IO table and reconciled to Japan's national GHG inventory. China's, Japan's, and South Korea's emissions are scaled to the other model years (see [](#scaling-to-the-model-year)).

**China** has no published emissions table matching its IO table, so we build one for 2023.

*CO₂.* National CO₂ from fossil fuels and cement, from Our World in Data [@ritchieCO2GreenhouseGas2023], sets the total for each fuel. Each fuel's total is placed on sectors by physical fuel use where China publishes it, and by purchases in the IO table within each industry:

- Coal and natural gas follow each industry's tonnes and cubic meters from the National Bureau of Statistics [@nbsChinaEnergyStatistical2024]. Coal burned in companies' own power plants is moved from their parent industries to thermal power. Liquefied natural gas burned by heavy trucks, about two-thirds of transport's gas in 2023, goes to road freight.
- Refineries' own fuel (refinery gas, petroleum coke, fuel oil, and crude) is taken from the energy statistics; the rest of oil follows purchases of refined products.
- Fuel used as feedstock is not burned and is left out: crude bought outside refining from the energy statistics, and 5% of coal and 90% of chemicals' refined products from China's first Biennial Transparency Report (BTR1) [@chinaFirstBiennialTransparency2024].
- Power-sector CO₂ is set to match China's official 2023 grid emission factor of 0.5306 kg CO₂/kWh [@meeAnnouncementRelease2025], with the difference taken from heat supply.
- Lime production CO₂, which China's national CO₂ total does not show as a separate line, is added from BTR1. Lime made for sale goes to cement, lime, and plaster, and lime made on site goes to the industries that make it.
- Aviation is on a residence basis: Chinese airlines' CO₂ on all routes, from the Civil Aviation Administration of China [@caacStatisticalBulletinCivil2024], in place of domestic flights. International shipping CO₂ of Chinese ship operators is added from the OECD's maritime transport CO₂ emissions, which give each voyage's CO₂ to the operator's country [@oecdMaritimeTransportCO22026].

Households' coal and gas are separated in the energy statistics and left out of `B`. Households' oil, including private cars, is not separated, so its CO₂ is spread over the industries.

*CH₄ and N₂O* come from the Community Emissions Data System ({term}`CEDS`) [@hoeslyCEDSAggregate2025; @hoeslyHistorical17502014Anthropogenic2018], placed on the stage of the supply chain they come from:

- Coal mine methane goes to coal mining.
- Natural gas leaks follow their stage, as in the U.S. model: production and processing go to oil and gas extraction, transmission and storage to pipeline transport, and distribution to gas supply.
- Methane and N₂O from power plants and heat plants are shared between power and heat by the fuel each burns, using BTR1's emission factors by fuel. CEDS's total is kept.
- Wastewater CH₄ and N₂O are set to BTR1's level, which is well below CEDS's, and CEDS's trend carries it to other years. BTR1 puts about 80% of wastewater methane in industry, so that share moves from sewage treatment to the industries that treat their own wastewater, by the weights used for Tier 2 (see [](#waste-and-wastewater)). Industrial N₂O, which BTR1 does not estimate, stays with sewage treatment.
- Farm CH₄ and N₂O come from BTR1 for 2021, grown to 2023 by each category's {term}`EDGAR` trend [@crippaGHGEmissionsAll2025], and are split among the farm sectors by FAOSTAT emissions by animal and crop [@faoFAOSTATEmissionsTotals2025] and fertilizer nitrogen by crop.

*Fluorinated gases* come from BTR1 for 2021, grown to 2023 with EDGAR trends. Process gases go to the sector that makes the product. Refrigerant and air-conditioning gases follow each industry's purchases of the equipment, as for the U.S., with the share for household equipment left out as final demand.

**Japan.** Japan's table has one row for coal, crude oil, and natural gas. Its leaks and vents are split by source from Japan's national inventory [@gioNationalGreenhouseGas2026]: coal mine emissions go to coal mining, and oil and gas production, processing, venting, and flaring go to oil and gas extraction. Japan's table has no pipeline sector, so pipeline transport is split off city gas. Pipeline gets only the emissions the inventory gives pipelines, gas transmission and storage leaks, and the rest stays with gas supply. Japan's IO table has a row for activities not elsewhere classified, the table's own residual; it goes to government, as in the other sources. Households' own wastewater systems (*johkasou* septic systems, vault toilets, and untreated wastewater) leave sewage treatment as a memo amount, by Japan's inventory. Japan's industrial wastewater is already on the industries that make it.

**South Korea's** source covers six gases. The missing gas (NF₃) is estimated from the sector's CO₂ using the U.S. ratio. City gas methane is set to South Korea's 2018 inventory [@girNationalGreenhouseGas2026], about a quarter of the source's figure. Pipeline transport, split off city gas as for Japan, gets only its inventory emissions. Wastewater methane is split by South Korea's inventory: the industrial share (56% in 2018) goes to the sectors whose wastewater it is, and untreated sewage leaves sewage treatment as a memo amount.

**The United Kingdom's** CO₂ is fossil only. Power stations' CO₂ is set, fuel by fuel, to the UK inventory's [@desnzFinalUKGreenhouse2026], and biomass CO₂ is taken out of the other industries using the ONS's biomass CO₂ by section and DESNZ's bioenergy use by industry [@onsCO2EmissionsBiomassAdhoc1955; @desnzEnergyConsumptionUK2026]. The farm sector is split by Defra's output values, with CH₄ and N₂O from FAOSTAT and fertilizer nitrogen by crop from the British Survey of Fertiliser Practice. Wastewater is split as for Tier 2, by the UK's inventory.

Each country's emissions are then mapped to the common sectors with {term}`structural reflection <Structural reflection>`, the same as its IO table. Each national total is kept. Electricity is split into generation and delivery in all four countries, and the emissions stay with generation (see [](#electricity)). Waste output is split over the seven waste sectors by each country's own tonnes of waste treated (see [](#waste-and-wastewater)).

(china-in-other-years)=
### China in other years

China's emissions table is for 2023, like its IO table. For every other year from 2017 to 2024, each sector's emissions per dollar (`B`) moves by the change in its sector group's emissions per unit of volume, and its output moves by the same volume (see [](../io/country-tiers.md#china)). Each group's emissions (`B` × `q`) then follow that group's own emissions series. Japan and South Korea are scaled the same way (see [](#scaling-to-the-model-year)).

| Sector group | Gases | Emissions series | Volume |
|---|---|---|---|
| Electricity | CO₂ | Ember generation by fuel [@emberYearlyElectricityData2026] at IPCC 2006 direct emission factors [@egglestonIPCCGuidelinesNational2006] | Ember total generation |
| Heat | CO₂ | BTR1 power and heat CO₂ for 2020 and 2021, heat's share by CEDS, moved by CEDS heat-plant CO₂ | Hot water and steam supplied in cities |
| Steel | CO₂ | BTR1 inventory for 2020 and 2021, moved to other years by steel's energy use from the National Bureau of Statistics | Crude steel output |
| Paper | CO₂ | BTR1 for 2020 and 2021, moved by paper's energy use | Paper and paperboard output |
| Non-metallic minerals | CO₂ | BTR1 for 2020 and 2021, moved by tonnes of clinker [@andrewGlobalCO2Emissions2026] | Cement output |
| All other sectors | CO₂ | The rest of national CO₂: IEA fuel combustion [@ieaGreenhouseGasEmissions2026] plus CEDS non-combustion CO₂, less the groups above | Real GDP |
| Farms | Non-CO₂ | FAOSTAT Tier 1 CH₄ and N₂O | FAOSTAT gross production value at constant prices |
| Coal mining | Non-CO₂ | EDGAR coal mining fugitives (IPCC 1.B.1) [@crippaGHGEmissionsAll2025] | Coal output |
| Waste | Non-CO₂ | 2023 CEDS level, moved by EDGAR's change in solid waste disposal, treatment, and incineration (4.A–4.C); landfill methane by first-order decay on landfilled tonnes, fit to BTR1 | Municipal solid waste collected |
| Water and sewerage | Non-CO₂ | 2023 level, moved by EDGAR's change in wastewater (4.D) | City water supply |
| Electricity | Non-CO₂ | EDGAR power-plant CH₄ and N₂O (1.A.1.a) and electrical equipment SF₆ (2.G) | Ember total generation |
| All other sectors | Non-CO₂ | EDGAR's other non-CO₂, less agriculture | Real GDP |

Volumes are from the National Bureau of Statistics [@nbsNationalDataAnnual2026], Ember, FAOSTAT [@faoFAOSTATValueAgricultural2025], and the World Bank [@worldbankWorldDevelopmentIndicators2026]. A group whose emissions series lacks a gas takes the rest's intensity change for that gas. Ember's own emissions are lifecycle estimates, so only its generation is used. Past 2023, the last year of CEDS and the energy statistics, steel, paper, and heat move by their output at 2023's CO₂ per unit. Refining, chemicals, non-ferrous metals, and food stay in the rest: China's energy statistics include feedstock for refining and chemicals, and the non-ferrous series breaks in 2018. Steel, paper, and minerals have no separate non-CO₂ series, so they take the rest's non-CO₂ intensity on their own volumes.

## Tier 2: FIGARO and ICIO emissions data

Tier 2 countries take their emissions from the same source as their IO table, so emissions and output line up sector by sector. The two sources differ a lot in detail.

|  | FIGARO | ICIO |
|---|---|---|
| Publisher | Eurostat [@eurostatGreenhouseGasEmission2026] | OECD [@oecdGreenhouseGasFootprints2025; @yamanoCO2EmissionsEmbodied2020] |
| Version | 2026 edition | 2025 edition |
| Data year | Each model year to 2023; 2023 for 2024 | Each model year to 2022; 2022 for 2023 and 2024 |
| Sectors | 64 industries (NACE Rev. 2) | 50 industries (ISIC Rev. 4) |
| Gases | CO₂, CH₄, N₂O, HFCs, PFCs, and SF₆ with NF₃ | Total CO₂e only |
| GWPs in source | AR5 | AR5 |
| Basis | Residence, except the ten non-EU countries' CO₂ | Residence |

### FIGARO countries

FIGARO emissions come from two kinds of underlying data:

- **Air emissions accounts (30 countries).** The 27 EU member states report emissions by industry in their air emissions accounts [@eurostatAirEmissionsAccounts2026]. For Norway, Switzerland, and Türkiye, Eurostat fills in the industry split.
- **Estimates (10 countries).** For Argentina, Australia, Brazil, Canada, India, Indonesia, Mexico, Russia, Saudi Arabia, and South Africa, Eurostat estimates emissions by industry from {term}`EDGAR` [@crippaGHGEmissionsAll2025; @schaafEmissionsDatabaseGlobal2025]. For these ten, we rebuild CO₂ by industry from {term}`CEDS` [@hoeslyCEDSAggregate2025]. Each CEDS sector goes to its FIGARO industry, or is shared among several industries by what they buy of the fuels it burns, from FIGARO's use table. Fuel combustion CO₂ is then scaled to each country's IEA total [@ieaGreenhouseGasEmissions2026]. Coke-oven CO₂ goes to steel, as in the U.S. model, except in South Africa, where it comes from making liquid fuels from coal and goes to refining. Fuel burned in homes and households' share of road fuel are left out. The other gases stay FIGARO's. CEDS, like national inventories, is on a territorial basis, so these ten countries gain their airlines' and shipping companies' international CO₂ from the OECD (see [](index.md#accounting-basis)).

For both groups, FIGARO's industries are first converted to products using FIGARO's supply table, to match the product-by-product IO table. Where an industry also makes another industry's main product, that secondary output carries the lower of the two industries' intensities, gas by gas, so that a service sold by a heavy industry does not take on its process emissions. The same broad sectors split in the IO table are split here too:

- **Electricity, gas, and heat** are separated using Eurostat energy balances [@eurostatCompleteEnergyBalances2026], published prices, and CEDS gas distribution methane. Electricity is then split into generation and delivery (see [](#electricity)).
- **Water, sewerage, and waste** are separated, and waste is split over the seven waste sectors (see [](#waste-and-wastewater)).
- **Agriculture** is split into farm sectors using FAOSTAT CH₄ and N₂O by animal and crop [@faoFAOSTATEmissionsTotals2025] and Eurostat agricultural accounts [@eurostatEconomicAccountsAgriculture2026]. Fertilizer N₂O follows each country's nitrogen use by crop from the IFA's Fertilizer Use by Crop survey [@ludemannGlobalDataFertilizer2022], where the country has one. Brazil's manure methane is split by animal.
- **Mining** is split into coal, oil and gas, metal ores, quarrying, and support activities at national output shares, with CEDS fugitive emissions on their own slice. Fugitives on a slice with no output go to refining and gas supply. Indonesia's coal mining takes about 1 million tonnes of methane in place of CEDS's 7.9. That is the mean of four independent estimates: Ember's from company reports [@emberChasingVolumeLosing2025], a satellite inversion [@shenNationalQuantificationsMethane2023], Global Energy Monitor's mine tracker [@globalenergymonitorGlobalCoalMine2026], and Climate TRACE [@climatetraceGreenhouseGasEmissions2026]. It also takes the diesel burned at its mines. Both move with coal output in other years.
- **Non-metallic minerals and basic metals** are split as in the IO table, at national output and emission shares.

The products are then mapped to the common sectors with {term}`ABSR`. The last gas group, SF₆ with NF₃, is split using the U.S. share of SF₆ in each sector.

### ICIO countries

The OECD data give one CO₂e total for each of the 50 industries, with no split by gas, for each year to 2022 [@oecdGreenhouseGasFootprints2025]. Farming is split out first, using FAOSTAT CH₄ and N₂O [@faoFAOSTATEmissionsTotals2025], fertilizer nitrogen by crop where the country has a survey, and national farm output where it is published (for example, New Zealand's for each year). Water, sewerage, and waste are placed as for FIGARO (see [](#waste-and-wastewater)). The totals are then mapped to the common sectors with ABSR. The split by gas comes entirely from the U.S. mix for each sector. Electricity is mapped as one sector, with no separate split for gas and heat. Taiwan's and Viet Nam's electricity is split into generation and delivery from national statistics.

(waste-and-wastewater)=
### Waste and wastewater

Outside the U.S., sources give waste one sector, or one with water and sewerage. The model has seven waste sectors (collection, hazardous waste, landfilling, incineration, remediation, recovery, and other treatment) and a sector for water, wastewater treatment, and heat (221300). In every Tier 1 and Tier 2 country, waste and wastewater are placed with each country's own data rather than the U.S. pattern:

- **Output of the waste sectors.** Countries in Eurostat's structural business statistics use their own output by waste class [@eurostatStructuralBusinessStatistics2026], with treatment and disposal split by tonnes landfilled, incinerated, and composted [@eurostatWasteTreatment2026]. Other countries split treatment and disposal by their own tonnes of municipal waste landfilled, incinerated, and composted from the OECD [@oecdMunicipalWaste2026], or by CEDS where the OECD has none. Japan, South Korea, and the UK use their national tonnes of all waste. Where a country's incineration is negligible in every year, it is set to zero.
- **Waste emissions.** The country's waste total from its source is kept and shared over landfilling, incineration, and other treatment by CEDS's landfill, waste combustion, and other waste emissions [@hoeslyCEDSAggregate2025]. Open burning of waste is taken out as a memo amount (see [](index.md#what-is-and-isnt-counted)), at its share of waste combustion in each country's national inventory, or all of it where the country reports no incineration.
- **Wastewater.** CEDS wastewater emissions go to water and wastewater treatment (221300) in every country, as for China. They are then split three ways by each country's national inventory (Eurostat's inventory data for Europe [@eurostatGreenhouseGasEmissionsSource2026], UNFCCC inventory tables elsewhere [@unfcccNationalInventorySubmissions2026]):
  - Industrial wastewater, the inventory's industrial share, goes to the industries that treat their own wastewater. Each industry group's methane per dollar comes from the inventories that report wastewater by industry (the U.S., South Korea, and Japan), and palm oil mills take the methane of their effluent. Industrial N₂O stays on 221300, as no inventory gives it by industry.
  - Septic tanks and latrines leave as a memo amount, at their share of domestic methane from the population using them [@whoUnicefJMP2025] and IPCC methane conversion factors.
  - The rest stays on 221300.

  Where a country's inventory has no split for a gas, the median of countries in the same World Bank income group is used. On the FIGARO and ICIO routes, the inventories change how the source's waste total is shared, not the total.

Landfill methane in national inventories, and in CEDS, is the methane given off in the year by waste landfilled in earlier years, as the IPCC first-order decay method estimates it. It is used as reported. So the landfilling sector's emissions in a year come mostly from waste put in the ground in earlier years, not from the waste it takes in that year, and its intensity per dollar reflects a country's landfilling history as well as its current practice. A country that has cut landfilling recently still shows the methane of the waste it landfilled before. China's landfill methane is estimated the same way, from city landfill tonnes, fit to its inventory (see [](#china-in-other-years)).

(electricity)=
### Electricity

Sources give electricity one sector, which sells both power and its delivery over the grid. In China, Japan, South Korea, the UK, the FIGARO countries Eurostat publishes prices for, and Australia, Canada, India, Mexico, Taiwan, and Viet Nam, electricity is split into generation (221100) and delivery (transmission, distribution, and retail supply). Each buyer's kWh come from published consumption and prices, and generation is paid the same price per kWh by every buyer. The rest of each bill is delivery. See [](../io/country-tiers.md) for how the split is made.

The emissions of power plants stay with generation, so they follow kWh, not dollars spent. Delivery carries no emissions of fuel burned for power. Where a country's bills pay for more than their kWh at published prices, that part is delivery and carries no generation emissions. Argentina, Brazil, Indonesia, Romania, Russia, Saudi Arabia, South Africa, Switzerland, the other ICIO countries, and Tier 3 countries keep one electricity sector.

(tier-3-proxy-emissions)=
## Tier 3: Proxy emissions

Tier 3 countries have no emissions data matched to an IO table. Their direct emission intensities start from the same blend as their proxy table: Mexico (30%), Malaysia (30%), and Tunisia (40%). The proxy emissions are those three countries' own `B` in the model year, all seven gases, as built for Tier 2.

Each country then adjusts the proxy emissions two ways:

- **Overall level.** All intensities are scaled by the country's CO₂ per unit of GDP relative to the proxy's. CO₂ for 2018 is IEA fuel combustion CO₂ [@ieaGreenhouseGasEmissions2026] plus CEDS non-combustion CO₂ [@hoeslyCEDSAggregate2025]; where the IEA has no figures, it is CEDS fossil CO₂ with power plants' CO₂ taken from their generation, as below. GDP for 2018 is from the IMF World Economic Outlook (October 2021) [@imfWorldEconomicOutlook2021]. The 2018 level is then moved to each model year by the country's change in CO₂ per unit of real GDP against the proxy countries' [@worldbankWorldDevelopmentIndicators2026]. Countries without IEA figures move with the proxy. Each sector is also moved by the country's own price change against the proxy countries'.
- **Electricity.** The electricity sector uses the country's own direct CO₂ per MWh in the model year, from Ember's generation by fuel [@emberYearlyElectricityData2026] at IPCC 2006 emission factors for each fuel at fixed efficiencies [@egglestonIPCCGuidelinesNational2006]. Ember's own emissions are lifecycle estimates, so only its generation is used. For countries Ember does not cover, generation by fuel comes from the U.S. Energy Information Administration [@eiaInternationalEnergyStatistics2026]. The CO₂ per MWh is divided by an average electricity price, at least $40 per MWh in 2018 dollars, moved to the model year with the country's electricity prices.

Non-CO₂ gases are scaled with CO₂. Tier 3 countries carry no international air and water transport CO₂ of their own; they take what the proxy countries carry.

## Rest of world

The rest-of-world region covers the economies in the OECD's ICIO tables that are not modeled separately. Their tables and emissions are pooled into one region and go through the ICIO route: one CO₂e total for each of the 50 industries [@oecdGreenhouseGasFootprints2025], the farm split, ABSR, and the U.S. mix of gases. Data years are as for ICIO countries, and the region is scaled to 2023 and 2024 by its own pooled emissions per unit of real GDP. See [](../io/index.md) for how the region is used.

(scaling-to-the-model-year)=
## Scaling to the model year

The model is built for each year from 2017 to 2024. Where a country's emissions data are for that year, they are used as they are. Where they are not, the country's intensities are scaled from the data year to the model year:

- **By gas, for the whole country.** Each gas row of `B` moves by the country's change in that gas's emissions per unit of real GDP [@worldbankWorldDevelopmentIndicators2026]. CO₂ is IEA fuel combustion CO₂ [@ieaGreenhouseGasEmissions2026] plus CEDS non-combustion CO₂ [@hoeslyCEDSAggregate2025]. CEDS ends in 2023, so in 2024 non-combustion CO₂ keeps its 2023 ratio to combustion CO₂. CH₄, N₂O, and fluorinated gases are EDGAR's national totals [@crippaGHGEmissionsAll2025]. This applies to FIGARO countries in 2024, ICIO countries and the rest of world in 2023 and 2024, and Tier 3 countries (see [](#tier-3-proxy-emissions)).
- **By sector group, for China, Japan, and South Korea.** These countries have one emissions table each, so they are scaled in every year but their data year. CO₂ moves by sector group: power, steel, paper, and non-metallic minerals in all three; also refining, chemicals, and food in Japan and South Korea, non-ferrous metals in Japan, and heat in China. Each group's CO₂ comes from the country's national inventory [@gioNationalGreenhouseGas2026; @girNationalGreenhouseGas2026; @chinaFirstBiennialTransparency2024], divided by its physical volume: generation, production indexes, or tonnes of product. All other sectors, transport included, take the rest of the country's CO₂ per unit of real GDP. China's power CO₂ is its generation by fuel at direct emission factors in every year. CH₄ and N₂O follow FAOSTAT for farms and EDGAR by IPCC category for power, coal mining, waste, and wastewater, each over its group's volume; the rest follow the rest of EDGAR's non-CO₂ per unit of real GDP. See [](#china-in-other-years) for China's groups.
- **Power in FIGARO countries in 2024.** FIGARO's emissions end in 2023, and power fell faster than the rest of many economies in 2024. Power CO₂ moves by the country's inventory CO₂ from public electricity and heat plants [@eurostatGreenhouseGasEmissionsSource2026], or, for the ten non-EU countries, by its direct CO₂ from Ember generation. The rest of the country's CO₂ is scaled so that its total stays on the national change.

Output is moved to the model year's volume as well, so the emissions in the model (`B` × `q`) are the model year's. The UK has its own emissions for every model year, so it is not scaled. International air and water transport CO₂ added for territorial sources is the model year's (see [](index.md#accounting-basis)).

(ghg-data-years)=
## Data years

Emissions data are published on different schedules. For each model year, the model uses that year's data where they exist, and otherwise the nearest earlier year, scaled.

| Tier | Countries | 2017–2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Tier 0 | United States | Model year | Model year | Model year | Model year |
| Tier 1 | United Kingdom | Model year | Model year | Model year | Model year |
| Tier 1 | China | 2023, scaled | 2023, scaled | 2023 | 2023, scaled |
| Tier 1 | Japan | 2020, scaled (2020 as is) | 2020, scaled | 2020, scaled | 2020, scaled |
| Tier 1 | South Korea | 2018, scaled (2018 as is) | 2018, scaled | 2018, scaled | 2018, scaled |
| Tier 2 | 40 FIGARO countries | Model year | Model year | Model year | 2023, scaled |
| Tier 2 | 20 ICIO countries | Model year | Model year | 2022, scaled | 2022, scaled |
| Tier 3 | 83 countries | 2018 levels, scaled | 2018 levels, scaled | 2018 levels, scaled | 2018 levels, scaled |
| Rest of world | | Model year | Model year | 2022, scaled | 2022, scaled |

For the data year of each country's IO table, see [](../reference/methods-by-country.md).

:::{important} Key assumptions
:class: dropdown
**Scaled emissions describe production in the model year**

- **Assumption:** Where a country's emissions data are for another year, its intensities move to the model year with its national change in emissions per unit of real output, gas by gas, or by sector group for China, Japan, and South Korea.
- **Why we make it:** Emissions data by sector, matched to each source's IO sectors, are published with a lag, and for China, Japan, and South Korea for one year only.
- **How it affects results:** Sectors that share one scaling factor share one change in intensity, so shifts between them are not seen: a sector whose intensity falls faster than the country's, such as a greening grid, may be too high in years after the data year, and too low in years before it. The gap is largest where the data year is furthest from the model year: South Korea (2018) and Japan (2020) in 2024, China (2023) in 2017, and Tier 3 countries.

**ICIO countries take the U.S. gas mix**

- **Assumption:** For ICIO countries and the rest of world, the split of each sector's CO₂e total into gases follows the U.S. mix for that sector.
- **Why we make it:** The OECD data give only total CO₂e by industry.
- **How it affects results:** Total CO₂e for each sector is unchanged, but results by gas are less reliable. Where a country's methane or fluorinated-gas share differs from the U.S., for example in rice farming, gas-level results could be off. Scaling by gas moves the U.S. mix's gases at each country's own rates.

**One rule for the ten rebuilt FIGARO countries**

- **Assumption:** For the ten FIGARO countries whose emissions Eurostat estimates, CO₂ by industry comes from CEDS by one rule for all ten, scaled to IEA combustion totals. National inventories are used to check the results, not as inputs.
- **Why we make it:** One rule keeps these countries comparable, and CEDS keeps separate some activities that EDGAR merges, such as public power plants and on-site generation.
- **How it affects results:** Where CEDS's sectors are coarse, its fuel is shared by purchases, which can put CO₂ on the wrong industry. For example, unclassified industrial fuel and captive power plants can make some countries' food, chemicals, or electricity factors too high and others too low. Each country's total combustion CO₂ matches the IEA's.

**Tier 3 countries share one set of proxy emissions**

- **Assumption:** Tier 3 countries share one pattern of direct emission intensities. They differ only in their overall level, set by CO₂ per unit of GDP, and in their electricity intensity.
- **Why we make it:** These countries have no emissions data by sector.
- **How it affects results:** Differences between Tier 3 countries in which sectors emit the most are not captured, and non-CO₂ gases are scaled with CO₂. Countries with large airlines or shipping companies, such as the United Arab Emirates and Qatar, carry no international transport CO₂ of their own, so their air and water factors are probably too low. Factors for these countries carry more uncertainty than those for Tiers 0 to 2.
:::

:::{seealso} Checks we run
- Each country's total emissions are kept through splitting and allocation in its data year.
- Fossil-only CO₂: each source's CO₂ is checked for biomass CO₂, and the UK's is taken out.
- **U.S. facility floor and ceiling.** After the U.S. emissions are allocated, every industry's emissions are held at or above what its own facilities report to the {term}`GHGRP`, and industries whose facilities cover nearly all their combustion are held at or below it. U.S. national totals for each activity and gas are unchanged.

See [Validation](#validation-hub).
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
