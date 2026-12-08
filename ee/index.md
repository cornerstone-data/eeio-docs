---
title: "The GHG extension: overview"
---

:::{tip} Summary
The GHG extension attaches each sector's own greenhouse gas emissions to the IO model, as CO₂-equivalent emissions of each gas per dollar of output (`B`). The model is built for each year from 2017 to 2024. Every country follows the same steps, but the emissions data behind them, how much detail they carry, and how far they must be scaled to reach each model year depend on the country's tier.
:::

:::{figure} ../figures/diagrams/ghg-pipeline.svg
:label: fig-ghg-pipeline
:alt: Seven boxes in a row joined by arrows: 1, source emissions by source sector; 2, split broad sectors; 3, allocate to the common sectors; 4, fill in gas detail where needed, drawn dashed, with a note that it is not needed for the U.S., China, Japan, or the UK; 5, convert to CO₂-equivalent with AR6 GWPs; 6, divide by output, first industry output x and then per commodity output q; 7, scale to the model year, drawn dashed, with a note that it is skipped where the data year is the model year. The result is B, kilograms of CO₂-equivalent of each gas per dollar. A bracket under steps 2 to 4 notes that each country's source totals are kept through them.
From source emissions to direct emission intensities (`B`). Every country follows the same steps; step 4 is needed only where a source does not separate every gas, and step 7 only where the emissions data are for another year than the model year.
:::

## What the extension adds

The IO model traces the dollars that flow through supply chains. The GHG extension adds what each sector emits while making its output. For each country and sector it records:

- **Emissions** (`E`): the emissions of each gas by the sector in a year, in kilograms of CO₂-equivalent.
- **Direct emission intensities** (`B`): those emissions divided by output, so kilograms of CO₂-equivalent of each gas per dollar of output.

`B` holds direct emissions only: what the sector emits from its own fuel use, processes, and other activities. Emissions from the sector's suppliers come in through the supply chain ([`L`](../io/index.md#total-requirements)), not through `B`. For example, the emissions from generating electricity stay with power generation, and other sectors' purchased electricity reaches them through `L`. Where electricity is split into generation and delivery (transmission, distribution, and retail supply), the emissions stay with generation; delivery carries no emissions of fuel burned to make power.

Each gas is weighted by its global warming potential as its emissions enter the model, so `E` and `B` are already in CO₂-equivalent and no separate weighting step is needed. Adding up the gases in `B` gives the direct emission factors `D` (see [](../reference/notation.md)).

## Gases and global warming potentials

`B` has a row for each of seven gases or gas groups: carbon dioxide (CO₂), methane (CH₄), nitrous oxide (N₂O), hydrofluorocarbons (HFCs), perfluorocarbons (PFCs), sulfur hexafluoride (SF₆), and nitrogen trifluoride (NF₃).

Each gas is converted to CO₂-equivalent as its emissions are loaded, with 100-year {term}`GWPs <GWP>` from the IPCC's Sixth Assessment Report (AR6) [@forsterEarthsEnergyBudget2021]. Methane is valued two ways: fossil methane, from fuel production and use, at 29.8, and non-fossil methane, from farming and waste, at 27.0. Fossil methane is valued higher because, once it breaks down, it leaves CO₂ that was not already in the atmosphere.

Several sources report emissions as CO₂-equivalent using older GWPs from the Fifth Assessment Report (AR5) [@myhreAnthropogenicNaturalRadiative2013]. These are converted to AR6, gas by gas.

## What is and isn't counted

`B` covers emissions from producing goods and services. Some emissions in national inventories do not come from a producing sector, and they are left out:

- **Household direct emissions.** Fuel burned in homes and in personal vehicles is emitted by households, not by an industry, so it is not in `B`.
- **Households' own waste and wastewater.** Open burning of waste, mostly by households and informal burning, and methane from septic tanks, latrines, and untreated household wastewater are households' own activities, not a waste or water business. They are kept out of `B` as memo amounts. Methane from public sewage treatment, landfills, and the industries that treat their own wastewater is counted.
- **Biogenic CO₂.** CO₂ from burning wood, biofuels, and other biomass is not counted, as national inventories report it only as a memo item. Every source the model uses is on this basis. The UK's air emissions accounts include biomass CO₂, so the UK's is taken out using the UK inventory's power-station CO₂ by fuel and the UK's statistics on bioenergy use. Methane and N₂O from biomass are counted.
- **Land use, land-use change, and forestry (LULUCF).** National inventories, following IPCC guidelines [@egglestonIPCCGuidelinesNational2006], report farming and LULUCF as separate sectors. Farming emissions are counted, in the farm sectors: methane from livestock and rice, N₂O from agricultural soils, CO₂ from liming and urea, and methane and N₂O from burning crop residues in the field. The LULUCF sector is not counted. This leaves out changes in the carbon stored in forests, soils, and other land, including CO₂ removed from the atmosphere, along with emissions from flooded lands and from forest and grassland fires.

## Accounting basis

Emissions data are compiled on one of two bases:

- **{term}`Territorial basis`:** emissions that occur within the country's borders. National GHG inventories use this basis, and so do the U.S. data, China's data, and the CO₂ of the ten FIGARO countries whose emissions Eurostat estimates rather than takes from national accounts (see [](country-tiers.md#figaro-countries)).
- **{term}`Residence basis`:** emissions by the country's resident businesses, wherever they occur. Air emissions accounts use this basis, as do the UK data and the {term}`FIGARO` and {term}`ICIO` emissions data. The Japan and South Korea data are on this basis in air and water transport, the sectors where the bases differ. Emissions from a country's airlines and shipping companies abroad are counted for that country.

The residence basis matches how IO tables define a country's economy, so it suits an IO model. The two bases differ almost only in air and water transport: a territorial source leaves out the fuel a country's airlines and shipping companies burn on international routes, while their output counts every route. So for every territorial source, the CO₂ of resident airlines and shipping companies on international routes is added to air and water transport, from the OECD's estimates by the operator's country [@oecdMaritimeTransportCO22026]. This applies to the U.S. (air and water), China (water; its air transport is already on a residence basis), and the ten FIGARO countries above. Sources already on the residence basis get nothing added. See [](country-tiers.md) for the basis of each source.

## From source emissions to `B`

Every country's emissions go through the same steps, once for each model year from 2017 to 2024:

1. **Start from source emissions by source sector.** Each source reports emissions on its own sector list, which can be anything from hundreds of activities (the U.S. inventory) to 50 industries (ICIO).
2. **Split broad sectors where better data exist.** Some sources lump together sectors with very different emissions, such as electricity, gas, and heat, the seven waste sectors, or all of farming. Where other data can separate them, the broad sector is split first, keeping its total.
3. **Allocate to the common sectors.** For the U.S., each inventory activity is allocated to the industries that emit it. For other countries, each source sector's emissions are allocated to the matching common sectors with {term}`ABSR`, weighted by U.S. emission intensities. Where the U.S. has none of a gas in any sector of a source sector, that gas follows the U.S. pattern of all gases together. The country's total for each source sector is kept.
4. **Fill in missing gas detail.** Where a source does not separate every gas, the missing split is taken from the U.S. mix for the same sector. This is not needed for the U.S., China, Japan, or the UK, whose sources cover all seven gases.
5. **Convert to CO₂-equivalent** with AR6 GWPs. Sources reported in CO₂-equivalent with other GWPs are converted to AR6.
6. **Divide by output.** Each industry's emissions are divided by its output (`x`), then converted to commodities using market shares (who makes each commodity), giving `B` per dollar of commodity output (`q`). Output is in the model year's dollars, on the country's own prices.
7. **Scale to the model year.** Where a country's emissions data are for another year than the model year, `B` is moved from the data year to the model year by the country's change in emissions per unit of real output, gas by gas. CO₂ follows fuel-combustion CO₂ from the International Energy Agency (IEA) plus CEDS non-combustion CO₂; the other gases follow EDGAR. China, Japan, and South Korea move their CO₂ sector group by sector group. Output is moved to the model year's volume too, so that emissions (`B` × `q`) are the model year's. Where the data year is the model year, nothing changes. See [](country-tiers.md#scaling-to-the-model-year).

[](country-tiers.md) gives the sources, the data year for each model year, and how each step is done for each tier.

:::{important} Key assumptions
:class: dropdown
**U.S. intensities shape detail within each source sector**

- **Assumption:** Within each source sector, a country's emissions are allocated to the common sectors in proportion to U.S. emission intensities.
- **Why we make it:** Outside the U.S., emissions data come on far fewer sectors than the common sectors, and the U.S. data are the most detailed available.
- **How it affects results:** Each country's total for each source sector is correct, but its split between detailed sectors follows the U.S. pattern. Where a country's mix of processes differs from the U.S. (for example, a different steelmaking route), detailed sectors within the same source sector could be too high or too low. Where better national data exist, as for waste, wastewater, farming, mining, and electricity, they replace the U.S. pattern.

**Household emissions are excluded**

- **Assumption:** Direct emissions from homes and personal vehicles, and from households' own waste burning and septic systems, are not assigned to any sector.
- **Why we make it:** They are not emitted in producing goods or services, so they do not belong in emission factors for purchases.
- **How it affects results:** Totals in `B` are lower than national inventory totals. Emissions from fuel *production* for household use, such as refining, are still counted, in the producing sectors.

**Residence basis, with territorial sources topped up for international transport**

- **Assumption:** Each source is used on its published basis, and territorial sources gain their resident airlines' and shipping companies' CO₂ on international routes, from the OECD's estimates. Their other sectors, and their transport CH₄ and N₂O, stay territorial.
- **Why we make it:** The bases differ almost only in air and water transport, and the OECD estimates that CO₂ by the operator's country. Converting other sectors needs data on emissions by residents abroad and non-residents at home, which are not consistently available.
- **How it affects results:** Air and water transport are on close to the same basis in every country. The OECD series are experimental, and before 2019 they are moved back from 2019 with world totals, so year-to-year changes in a country's international transport before 2019 are not seen. Some ship operators the OECD counts may belong in other industries. Tier 3 countries carry no international transport CO₂ of their own (see [](country-tiers.md#tier-3-proxy-emissions)).

**Data-year sector patterns hold in the model year**

- **Assumption:** Where emissions data are for another year, a country's sector pattern of intensities in the data year holds in the model year. Only its level moves, by gas, with national emissions per unit of real output.
- **Why we make it:** Emissions by sector, matched to a source's IO sectors, are published with a lag and for some countries in one year only.
- **How it affects results:** Changes in which sectors' intensities fall fastest do not show, except where a sector group has its own series: power and heavy industry in China, Japan, and South Korea, and power in FIGARO countries in 2024. See [](country-tiers.md#ghg-data-years).
:::

:::{seealso} Checks we run
- Splitting and allocation keep each country's source totals, so its total emissions in the model match its source data in the data year. The exceptions are the sources that [](country-tiers.md) replaces on purpose, such as Indonesia's coal-mine methane.
- Where a FIGARO country's power CO₂ is scaled by its own series, the rest of its CO₂ is scaled so the country's total stays on its national series.
- U.S. totals by gas match the national inventory, except for the two documented changes: power plant emissions come from eGRID, and CO₂ from international flights and shipping is added from the OECD.

See [Validation](#validation-hub).
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
