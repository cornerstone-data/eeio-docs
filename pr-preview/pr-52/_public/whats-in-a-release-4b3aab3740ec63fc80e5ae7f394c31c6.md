---
title: "What's in a release"
---

:::{tip} Summary
The Cornerstone EEIO model is released in numbered versions, each with annual data updates; see [](update-cadence.md). The emission factors are the primary data product of each release, covering 405 sectors across 148 countries, 21 regions and one global average. This page describes the emission factor workbook and the separate US margins factors; how the factors are calculated is in [](calculation.md). To download the latest version, check out [Zenodo](https://zenodo.org/doi/10.5281/zenodo.24951731).
:::

## Spend-based Emission Factors

The Cornerstone EEIO emission factors are published in two Excel workbooks: the main emission factors, and the [US margins factors](#us-margins-factors). The main workbook contains: a cover, a data dictionary, a producer-price tab and a purchaser-price tab for each year the data is available for, and five auxiliary tabs.

### Cover

The first tab introduces the dataset and the release details:

- Description: cradle-to-gate greenhouse gas emission factors in kg CO₂e per USD, by good or service, location and year, in producer and purchaser price. Prices are in current-year dollars, so the dollar year matches the data year.
- Coverage: 148 countries and 21 regions, and 405 categories of goods and services (government services are not covered). The total and each gas (CO₂, CH₄, N₂O, HFCs, PFCs, NF₃, SF₆) are given in CO₂e, annually.
- Version, date and DOI: the release version, its release date and the Zenodo DOI.
- Publisher and license: Cornerstone Sustainability Data Initiative, under a Creative Commons Attribution 4.0 International license.

Below these details, the cover lists every other tab with a one-line description and points readers to the data dictionary and the model documentation.

### Producer and purchaser price tabs

There are two tabs for each year, with identical layouts: `{YEAR}PRO` for producer prices and `{YEAR}PUR` for purchaser prices. The producer price is the cost to the producer plus their profits and taxes paid. The purchaser price adds the value of sales and distribution. Read more about how to choose between purchaser and producer prices in [](user-guidance.md).

Each row is one sector in one location, and the columns are:

| Column | Meaning |
|---|---|
| Code | Good or service code, based on the BEA input-output commodity codes, which derive from NAICS. There are 405 categories. |
| Name | Name of the good or service. |
| Location | A UN three-letter country code, with additions for multi-country regions. |
| Location Name | Full name of the location. |
| Total GHGs | Sum of all greenhouse gases, in kg CO₂e per USD. Totals may not equal the sum of the gas values due to rounding. |
| CO2 | Carbon dioxide, in kg CO₂e per USD. |
| CH4 | Methane, in kg CO₂e per USD. |
| N2O | Nitrous oxide, in kg CO₂e per USD. |
| HFCs | Hydrofluorocarbons, in kg CO₂e per USD. |
| PFCs | Perfluorocarbons, in kg CO₂e per USD. |
| SF6 | Sulfur hexafluoride, in kg CO₂e per USD. |
| NF3 | Nitrogen trifluoride, in kg CO₂e per USD. |

Values are in current-year dollars: a factor in a 2024 tab applies to spend in 2024 dollars.

### Auxiliary tabs

The data dictionary and five other tabs support the data tabs. The data dictionary is the second tab in the workbook; the others follow the price tabs.

| Tab | What it contains |
|---|---|
| Data Dictionary | Definitions of each field in the data tabs. |
| Exchange Rates | Local currency units per US dollar for 221 countries and territories, with the columns Country Code, Country Name, Local currency, Unit, and one column per year. Rates come from Open Exchange Rates (openexchangerates.org) and are Cornerstone's recommended rates for converting spend in local currency before applying the factors. |
| GWP | The 100-year global warming potentials from the IPCC AR6 that express each gas in CO₂e: CO₂ 1, CH₄ 29.8 (fossil) or 27.0 (non-fossil), N₂O 273, SF₆ 24,300 and NF₃ 17,400. HFCs and PFCs are already in CO₂e in the published factors, so their factor is 1. |
| NAICS to Cornerstone mapping | The correspondence between NAICS 2017 codes and Cornerstone codes, with the columns NAICS 2017 Code, NAICS Name, Cornerstone Code, Cornerstone Name and Weight. When a NAICS industry is split across several Cornerstone codes, the weights show each share and add up to 1. |
| Sector Descriptions | The 405 sectors with their Code, Name and Description. Cornerstone recommends using this description to map spend categories to emission factors. |
| Locations | Every location used in the model, with the columns Location, Location Name, Region, Region Name and Has Country EFs (whether the location has its own country factors). It lists 249 locations, 148 of which have country factors. |

(us-margins-factors)=
### US margins factors

Margin factors are published in their own workbook, separate from the main one. They give the gate-to-shelf emissions of the wholesale, retail and transportation services that deliver a good to its buyer, in kg CO₂e per USD at purchaser price. They cover U.S. commodities only, for each year from 2017 to 2026.

The workbook has a cover, a data dictionary and one `{YEAR}PUR` tab per year. Each row is one U.S. commodity, with its total margin factor and the wholesale, retail and transportation parts.

A margin factor can be added to the U.S. purchaser-price factor for the same good and year. Do not add it to a producer-price factor, or when you count transport and distribution separately. See [](margins.md) for the columns and the method.

Read more about the update cadence of the model, including how long each version is supported, in [](update-cadence.md).

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
