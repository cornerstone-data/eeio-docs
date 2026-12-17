---
title: Notation cheat sheet
---

:::{tip} Summary
The same few named variables are used on every page, in our data releases, and in our tools.
:::

In the multi-regional model, every row and column is a country–sector pair. `d` and `n` are the two results most users work with. The [single-region U.S. matrices](../factors/single-region.md) use the same names for the U.S. part of the model, plus the domestic and imported parts listed below.

| Symbol | Name | In words | Units |
|---|---|---|---|
| `A` (`Adom`, `Aimp`) | Direct requirements | Inputs bought per dollar of a sector's output, split into domestic and imported | \$ / \$ |
| `L` (`Ldom`) | Total requirements (Leontief inverse) | All the output needed across the whole supply chain per dollar of final demand; `Ldom` counts domestic output only | \$ / \$ |
| `V` | Supply (Make) table | Production of each commodity by each domestic industry | \$ |
| `U` (`Udom`, `Uimp`) | Use table | Commodities bought by each industry as inputs, split into domestic and imported | \$ |
| `x` | Industry output | Total output of each industry: the row sums of `V` | \$ |
| `q` | Commodity output | Total domestic output of each commodity: the column sums of `V` | \$ |
| `y` (`ydom`, `yimp`) | Final demand | Purchases by households, government, investment, and exports. `ydom` and `yimp` are purchases from domestic producers and of imports by final users at home, without exports | \$ |
| `ynab` | Final demand for the national accounting balance | Final demand for domestic production: `ydom` plus exports | \$ |
| `exports` | Exports | `ynab` less `ydom` | \$ |
| `E` | Emissions | Emissions of each gas by each sector, weighted by AR6 GWPs | kg CO₂e |
| `e_fd` | Final user emissions | Emissions of each gas by final users themselves, such as household vehicles and home heating; not part of `E` | kg CO₂e |
| `B` | Direct emission intensities | Emissions of each gas per dollar of a sector's own output, in CO₂e | kg CO₂e / \$ |
| `M` | Total emission intensities by gas | `B × L` in the multi-region model: emissions of each gas across the supply chain per dollar, in CO₂e. For the U.S. matrices, `Mdom + Mimp × Aimp × Ldom` | kg CO₂e / \$ |
| `Mdom` | Domestic total emission intensities by gas | `B × Ldom`: emissions of each gas in the country itself, across the domestic supply chain | kg CO₂e / \$ |
| `Mimp` (`Mimp_fd`) | Import emission factors by gas | Emissions of each gas abroad per dollar of an imported product, averaged over the countries it comes from; `Mimp_fd` for imports bought by final users | kg CO₂e / \$ |
| **`d`** | **Direct emission factors** | `B` summed over gases: CO₂e emitted by the sector itself per dollar of output | kg CO₂e / \$ |
| **`n`** | **Total emission factors** | `d × L`, or `M` summed over gases: CO₂e across the whole supply chain per dollar of purchases | kg CO₂e / \$ |
| `ndom`, `nimp`, `nimp_fd` | Domestic and import total emission factors | `Mdom`, `Mimp` and `Mimp_fd` summed over gases | kg CO₂e / \$ |
| `A_margin` | Margin coefficients | Trade and transport margins paid to each margin sector per dollar of a commodity at producer price | \$ / \$ |
| `n_margin` | Margin emission factors per producer dollar | `n × A_margin`: emissions of the trade and transport services on each producer dollar | kg CO₂e / \$ |
| `φ` | Producer share of purchaser price | `1 ÷ (1 + Σ A_margin)`: converts producer-price factors to purchaser price | \$ / \$ |
| `PI` | Price index | Each country's price index for each sector's output, in U.S. dollars: national producer prices where published, the Cornerstone price index for the U.S. (BEA's chain-type price indexes for gross output, with EIA retail prices for electricity) | index |

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
