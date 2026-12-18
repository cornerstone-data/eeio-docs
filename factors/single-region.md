---
title: "US Matrices"
---

:::{tip} Summary
The U.S. matrices are a single-region version of the U.S. part of the multi-region model, for each model year. They have one row and column per U.S. commodity, like a national EEIO model, but imported inputs carry the emissions of the countries they come from. This page shows how each matrix in the U.S. Matrices release is derived from the multi-region model.
:::

The multi-region model links the supply chains of every country in one table (see [](../io/index.md#from-single-country-tables-to-the-multi-region-model)). Its total emission factors for U.S. commodities follow U.S. purchases across every border. Many users, though, want a model the size of the U.S. economy: 405 commodities, with domestic and imported inputs shown apart, as in earlier U.S. models. The U.S. matrices give that view. They keep the U.S. economy whole and fold the rest of the world into two things: how much each U.S. commodity imports, and the emissions per dollar of those imports.

In this page, `A_mrio` and `M_mrio` are the matrices of the multi-region model, with a row and column for each country–commodity pair. `US` labels the U.S. rows or columns, and `c` any other country.

## Direct and total requirements

The domestic direct requirements `Adom` are the U.S.-to-U.S. block of the multi-region table:

$$
A_{\mathrm{dom}} = A_{\mathrm{mrio}}[\mathrm{US}, \mathrm{US}]
$$ (eq-adom)

The import direct requirements `Aimp` add up, for each U.S. commodity `j`, the inputs of product `i` it buys from every other country:

$$
A_{\mathrm{imp}}[i, j] = \frac{\sum_{c} A_{\mathrm{mrio}}[(c, i), (\mathrm{US}, j)]}{1 - t_i - f_i}
$$ (eq-aimp)

In the multi-region table, imports are valued without customs duties, freight and insurance, on the same basis as the exporter's producer price (see [](../io/country-tiers.md)). `A_mrio` is the balanced multi-region table. Balancing moves U.S. imports, so the U.S. import matrix the multi-region model starts from does not give the same `Aimp`. The denominator moves `Aimp` to U.S. port value, the value of the imports when they reach the United States: `t_i` is the share of customs duties and `f_i` the share of freight and insurance in U.S. imports of product `i`. It scales the value of each import; it does not show freight, insurance and duty as purchases from transport, insurance or government. [](#eq-mimp) moves the import emission factors the other way, so their product is unchanged.

The domestic total requirements are the Leontief inverse of `Adom`:

$$
L_{\mathrm{dom}} = (I - A_{\mathrm{dom}})^{-1}
$$ (eq-ldom)

A column of `Ldom` is the output of U.S. producers, direct and indirect, needed for \$1 of final demand for one U.S. commodity.

The release also includes the total direct requirements `A = Adom + Aimp` and their inverse `L = (I − A)⁻¹`. U.S. port value is to an import what producer price is to a U.S. product: the price before U.S. trade and transport margins, as in BEA's Use tables. So `Adom` and `Aimp` add up on one basis. `L` treats imports as if they were made like U.S. goods, as earlier U.S. models did. It is there for comparison only: none of the emission factors below uses it.

## Emission factors by gas

The direct emission intensities `B` are the U.S. columns of the GHG extension: the emissions of each gas by U.S. producers per dollar of each commodity they make (see [](../ee/index.md)). They include U.S. carriers' international air and water CO₂.

### Domestic emissions

Multiplying `B` by `Ldom` gives the emissions in the United States across the domestic supply chain:

$$
M_{\mathrm{dom}} = B \, L_{\mathrm{dom}}
$$ (eq-mdom)

(us-import-emission-factors)=
### Import emission factors

The import emission factors `Mimp` are the emissions abroad per dollar of each imported product. For product `j`, they average the total emission factors of every country that supplies it, weighted by each country's share of U.S. imports of `j`:

$$
M_{\mathrm{imp}}[:, j] = (1 - t_j - f_j) \sum_{c} w_{cj} \, M_{\mathrm{mrio}}[:, (c, j)]
$$ (eq-mimp)

- `w_cj` is country `c`'s share of U.S. industries' imports of `j`. The shares of each product add up to 1.
- `M_mrio[:, (c, j)]` is the total emission factor by gas of `j` made in country `c`. It covers that country's whole supply chain, including any inputs it buys from other countries and from the United States.
- `(1 - t_j - f_j)` moves the factor from per dollar at the exporter's price to per dollar at U.S. port value, the same basis as `Aimp`.

`Mimp_fd` is the same calculation with `w_cj` replaced by each country's share of imports bought by U.S. final users. The two differ only in these weights. Where a product is imported by both industries and final users, the two factors are within 5% of each other in every year, except for insurance (`5241XX`), 7% to 22% lower for final users, and air transportation (`481000`), 6% lower in 2023 and 2024. Where a product is imported for only one of the two uses, both factors use the weights of that use, so they are equal. Products the United States does not import at all have an average country mix in both; it multiplies no imports.

### Total emissions

The total emission factors by gas `M` add the emissions of imported inputs to the domestic ones:

$$
M = M_{\mathrm{dom}} + M_{\mathrm{imp}} \, A_{\mathrm{imp}} \, L_{\mathrm{dom}}
$$ (eq-m)

Reading the second term from the right: `Ldom` gives the U.S. output needed per dollar of final demand, `Aimp` the imports that output buys, and `Mimp` the emissions abroad per dollar of those imports.

[](#eq-m) gives the same result as the U.S. columns of `M_mrio`. Splitting the multi-region inverse into its U.S. and foreign blocks gives

$$
M_{\mathrm{mrio}}[:, \mathrm{US}] = B \, L_{\mathrm{dom}} + \sum_{c} M_{\mathrm{mrio}}[:, c] \, A_{\mathrm{mrio}}[c, \mathrm{US}] \, L_{\mathrm{dom}}
$$ (eq-m-mrio)

and the second term equals `Mimp Aimp Ldom` because every U.S. industry buys each product from the same mix of countries (see [](../io/index.md#from-single-country-tables-to-the-multi-region-model)). The import emission factors carry the multi-region supply chains, so `M` keeps every border crossing while the matrices stay U.S.-sized.

## Total GHGs

Each matrix by gas is already in kg CO₂e, so adding up its rows gives one row of Total GHGs:

$$
d = \mathbf{1}^\top B, \qquad n_{\mathrm{dom}} = \mathbf{1}^\top M_{\mathrm{dom}}, \qquad n = \mathbf{1}^\top M, \qquad n_{\mathrm{imp}} = \mathbf{1}^\top M_{\mathrm{imp}}
$$ (eq-totals)

and in the same way `nimp_fd` from `Mimp_fd`. `n` matches the U.S. total emission factors of the multi-region model for the model year (see [](calculation.md)).

The margin emission factors per producer dollar multiply the total emission factors of the margin sectors by the margins paid to them:

$$
n_{\mathrm{margin}} = n_{\mathrm{dm}} \, A_{\mathrm{margin}}
$$ (eq-nmargin)

`A_margin[i, j]` is the margin paid to margin sector `i` per dollar of commodity `j` at producer price. `n_dm` is `n` calculated without U.S. carriers' international air and water CO₂, which `B` includes but which serves no domestic margin. So `n_margin` covers domestic margins only, including the emissions abroad in the supply chains of the margin services. `n + n_margin` gives the emissions per producer dollar including the trade and transport services that deliver the good.

The producer share of the purchaser price, `phi`, moves a factor from per producer dollar to per purchaser dollar:

$$
\varphi_j = \frac{1}{1 + \sum_i A_{\mathrm{margin}}[i, j]}
$$ (eq-phi)

`phi × n_margin` is [the margin emission factor](margins.md), and `phi × n` the U.S. [purchaser-price factor](calculation.md#purchaser-price). Electricity is the exception. In the release, its delivery is a separate commodity, `42ELEC`, so for electricity (`221100`) `n_margin` is the emissions of delivery and `phi` is below 1. The published factors put delivery inside the electricity factor instead (see [](#us-matrices-checks)).

## Output, final demand and emissions

Final demand on U.S. producers `ynab` is U.S. final users' purchases from U.S. producers, `ydom`, plus exports (see [](../io/index.md#final-demand-for-the-national-accounting-balance)). Purchases of imports by final users are `yimp`, moved from the multi-region model to U.S. port value by dividing by `(1 - t_i - f_i)`, just as in [](#eq-aimp). Exports in the release are `ynab - ydom`, covering both intermediate and final exports as balanced in the multi-region model.

Running `ynab` through the domestic supply chain gives commodity output:

$$
q = L_{\mathrm{dom}} \, y_{\mathrm{nab}}
$$ (eq-q)

and the emissions by gas and commodity follow from `B`:

$$
E = B \, \hat{q}
$$ (eq-e)

where `q̂` is `q` on the diagonal of a matrix. `E` is the emissions of U.S. producers, by the commodity they make. Emissions of final users themselves, such as from household vehicles, home heating, septic systems and refrigerants, are not made by any producer and are not in `E`. They are given separately as `e_fd`.

Together, these give the U.S. consumption-based GHG footprint by gas: `M ydom + Mimp_fd yimp + e_fd`, where `M ydom + Mimp_fd yimp` reproduces the multi-region model's U.S. consumption footprint (which excludes final users' direct emissions `e_fd`).

## Import shares

The import shares give where U.S. imports of each commodity come from: each country's share of U.S. imports of the commodity, for industry and final use together. They add up to 1 for each commodity. They are the same at the exporter's price and at U.S. port value, since the port conversion is the same for every country a product comes from. `Mimp` and `Mimp_fd` each use the shares of their own use, which differ for only a few products (see [](#us-import-emission-factors)).

## Small negative values

Balancing the multi-region table can leave a few coefficients slightly below zero. In the 2024 release, 19 cells of `Adom` in the column for water, wastewater treatment, and heat (`221300`) are between −0.0000007 and 0 dollars per dollar. Final demand `ynab` and exports also have a few values a fraction of a cent below zero. Before the release is written:

- negative coefficients in `Adom` and `Aimp` down to −0.000001 are set to 0;
- negative values of `ynab` and exports down to −\$1 are set to 0;
- anything more negative stops the release, as an error to fix rather than round.

Every matrix that uses them, `A`, `Ldom`, `L`, `Mdom`, `M`, `q` and `E`, is computed from the values after this step. This removes all negative values from the release. In 2024 it changes `M` by at most 0.0003% in any cell.

(us-matrices-checks)=
## Checks

Each release is checked before it is written:

- `M`, computed as `Mdom + Mimp Aimp Ldom` ([](#eq-m)) before small negatives are set to 0, equals the U.S. columns of `M_mrio` for every gas and commodity. So does `M ydom + Mimp_fd yimp` with the multi-region model's U.S. consumption-based GHG footprint for every gas.
- After small negatives are set to 0, every cell of the published `M` is within 0.001% of the U.S. columns of `M_mrio`.
- `M` equals `Mdom + Mimp Aimp Ldom` again when computed from the matrices as published.
- `M` is at least `Mdom` in every cell, since imports can only add emissions.

For 2017 to 2024, `M` and `n` also match the U.S. producer-price factors in the [published emission factors](../releases/2026.md#spend-based-ghg-emission-factors), for every gas and commodity, to the three significant figures they are published at. `phi × n` matches the U.S. purchaser-price factors and `phi × n_margin` the [margin emission factors](margins.md) in the same way, apart from a few values a year that sit on a rounding boundary and differ by one in the third digit. Two commodities differ by design:

- **Electricity.** The published factors give one factor per dollar of electricity bill, under `221100`, which combines generation and delivery (see [](../io/country-tiers.md#electricity-generation-and-delivery)). The U.S. matrices keep them apart: `221100` is generation and `42ELEC` is delivery, which is a margin on `221100` in `A_margin`. The published margin factor of electricity is 0.
- **Waste.** The published factors also give `562000`, the seven waste sectors combined (see the sector question in [](../faq.md)). The U.S. matrices give the seven sectors only.

## What's in the release

[Download from Zenodo](https://doi.org/10.5281/zenodo.25261443). Each workbook covers one model year (2017 to 2024); the release also includes a single Parquet file with every year's matrices and vectors in long form (`year`, `matrix`, `row`, `column`, `value`), along with a shared metadata JSON file. All values are in U.S. dollars of the model year.

| Sheet | Symbol | Rows × columns | Unit | Valuation |
|---|---|---|---|---|
| `Adom` | $A_{\mathrm{dom}}$ | commodity × commodity | \$ / \$ | producer |
| `Aimp` | $A_{\mathrm{imp}}$ | commodity × commodity | \$ / \$ | U.S. port value |
| `A` | $A$ | commodity × commodity | \$ / \$ | producer |
| `Ldom` | $L_{\mathrm{dom}}$ | commodity × commodity | \$ / \$ | producer |
| `L` | $L$ | commodity × commodity | \$ / \$ | producer |
| `A_margin` | $A_{\mathrm{margin}}$ | commodity × commodity | \$ / \$ | producer |
| `B` | $B$ | gas × commodity | kg CO₂e / \$ | producer |
| `Mdom` | $M_{\mathrm{dom}}$ | gas × commodity | kg CO₂e / \$ | producer |
| `M` | $M$ | gas × commodity | kg CO₂e / \$ | producer |
| `Mimp` | $M_{\mathrm{imp}}$ | gas × commodity | kg CO₂e / \$ | U.S. port value |
| `Mimp_fd` | $M_{\mathrm{imp,fd}}$ | gas × commodity | kg CO₂e / \$ | U.S. port value |
| `d`, `ndom`, `n` | $d$, $n_{\mathrm{dom}}$, $n$ | Total GHGs × commodity | kg CO₂e / \$ | producer |
| `nimp`, `nimp_fd` | $n_{\mathrm{imp}}$, $n_{\mathrm{imp,fd}}$ | Total GHGs × commodity | kg CO₂e / \$ | U.S. port value |
| `n_margin` | $n_{\mathrm{margin}}$ | Total GHGs × commodity | kg CO₂e / \$ | producer |
| `phi` | $\varphi$ | commodity | \$ / \$ | producer / purchaser |
| `E` | $E$ | gas × commodity | kg CO₂e | |
| `e_fd` | $e_{\mathrm{fd}}$ | gas | kg CO₂e | |
| `q` | $q$ | commodity | \$ | producer |
| `ydom`, `ynab`, `exports` | $y_{\mathrm{dom}}$, $y_{\mathrm{nab}}$ | commodity | \$ | producer |
| `yimp` | $y_{\mathrm{imp}}$ | commodity | \$ | U.S. port value |
| `import_shares` | | commodity, country, share | share | |

Row vectors such as `n` are shown as columns in the workbook, for readability. The workbook's Contents sheet gives the same list with each formula, and its Data Dictionary sheet defines the fields of the tables.

## Reading the matrices efficiently in code

For work in code, use the Parquet file, `Cornerstone_EEIO_v1_0_US.parquet`, rather than the workbooks. It holds every year's matrices and vectors, one row per cell:

| Column | Holds |
|---|---|
| `year` | Model year |
| `matrix` | The sheet name, such as `Ldom`, `M`, `n` or `import_shares` |
| `row` | Commodity code, gas, or `Total GHGs` |
| `column` | Commodity code, or a country for `import_shares`; null for a column vector (`q`, `ydom`, `yimp`, `ynab`, `exports`, `e_fd`) |
| `value` | The value, in the unit given in the table above |

Zeros are kept, so a missing cell never stands for a zero, except in `import_shares`, which has a cell only for each country a commodity is imported from. The metadata file, `Cornerstone_EEIO_v1_0_US_metadata.json`, holds everything else: titles, units and formulas (`contents`), the commodity names (`dimensions`), and the build of each year (`years`).

Parquet readers can filter on `year` and `matrix` while reading, so getting one matrix does not load the rest of the file. In Python, pandas reads Parquet files through the pyarrow package, which must be installed alongside it:

```{code-block} bash
:caption: Install pandas and pyarrow

pip install pandas pyarrow
```

Then read the cells of one matrix and pivot them into a matrix. Set `FOLDER` to the folder you downloaded the Parquet and metadata files to:

```{code-block} python
:caption: Python (pandas): read one matrix

import json
from pathlib import Path

import pandas as pd

FOLDER = Path('path/to/your/download')  # the folder holding both files
PARQUET = FOLDER / 'Cornerstone_EEIO_v1_0_US.parquet'
with open(FOLDER / 'Cornerstone_EEIO_v1_0_US_metadata.json', encoding='utf-8') as f:
    meta = json.load(f)
codes = [c['Code'] for c in meta['dimensions']['commodities_meta']]

# The names of the matrices and vectors in the file, spelled as `read` expects them
print(sorted(pd.read_parquet(PARQUET, columns=['matrix'])['matrix'].unique()))


def read(name, year):
    """One matrix as a table, or a column vector as a series."""
    cells = pd.read_parquet(
        PARQUET, filters=[('year', '=', year), ('matrix', '=', name)]
    )
    if cells['column'].isna().all():  # a column vector
        return cells.set_index('row')['value']
    return cells.pivot(index='row', columns='column', values='value')


Ldom = read('Ldom', 2024).reindex(index=codes, columns=codes)
ynab = read('ynab', 2024).reindex(codes)
M = read('M', 2024)[codes]  # gas x commodity
```

`pivot` sorts the labels, so `reindex` puts the commodities back in the order of the metadata's commodity list. The result is a labelled table; `.to_numpy()` gives the bare matrix for linear algebra, in that same order:

```{code-block} python
:caption: Python: use it as a matrix

q = Ldom.to_numpy() @ ynab.to_numpy()  # commodity output, q = Ldom ynab
n = M.sum(axis=0)                      # total emission factors, n
names = pd.DataFrame(meta['dimensions']['commodities_meta']).set_index('Code')['Name']
n.rename(index=names).sort_values(ascending=False).head(10)
```

For `import_shares`, `read('import_shares', 2024).fillna(0.0)` gives a commodity × country matrix of shares.

The same filters work in other tools that read Parquet. In SQL with DuckDB, the file can be queried directly, by its path or from the folder that holds it:

```{code-block} sql
:caption: SQL (DuckDB)

SELECT "column" AS commodity, value
FROM 'Cornerstone_EEIO_v1_0_US.parquet'
WHERE year = 2024 AND matrix = 'n'
ORDER BY value DESC
LIMIT 10;
```

In R with the arrow package:

```{code-block} r
:caption: R (arrow)

# install.packages(c("arrow", "dplyr", "tidyr")) the first time
library(arrow); library(dplyr); library(tidyr)
Ldom <- open_dataset("path/to/your/download/Cornerstone_EEIO_v1_0_US.parquet") |>
  filter(year == 2024, matrix == "Ldom") |>
  collect() |>
  pivot_wider(names_from = column, values_from = value)
```

Polars, a Python library built for large tables, reads the file the same way with `pl.scan_parquet(...).filter(...)`.

:::{dropdown} Key assumptions
**Imported products are made the way the multi-region model makes them**

- **Assumption:** The emissions of an imported product are the total emission factors of the countries that supply it, averaged by their share of U.S. imports of that product.
- **Why we make it:** It keeps the supply chains of the multi-region model while giving a matrix the size of the U.S. economy.
- **How it affects results:** All U.S. industries are taken to buy a product from the same mix of countries, as in the multi-region model. Where one industry really buys from a cleaner or dirtier supplier than the average, its factor is off by that difference.

**`L` is for comparison only**

- **Assumption:** None of the published emission factors uses `L`.
- **Why we make it:** `L` treats imports as if made with U.S. technology and U.S. emissions per dollar, which the multi-region model replaces with each country's own.
- **How it affects results:** Multiplying `B` by `L` gives a domestic-technology footprint like earlier U.S. models, not `M`.
:::

:::{seealso} Learn more
- How the multi-region model links countries: [](../io/index.md#from-single-country-tables-to-the-multi-region-model)
- How the published total emission factors are calculated: [](calculation.md)
- Margin emission factors: [](margins.md)
- The symbols used here: [](../reference/notation.md)
- The standard textbook on IO analysis, including multi-region models [@millerInputoutputAnalysisFoundations2022]
:::

+++

:::{div}
:class: page-status
Applies to: v1-2026
:::
