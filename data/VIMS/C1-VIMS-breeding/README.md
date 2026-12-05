# C1-VIMS-breeding

> **MOCK DATA.** Synthetic test data for the breeding-priming repo layout, upload workbooks, validator and reports.
> Values are plausible but meaningless. Do not analyse or cite. Replace with real uploads.

| | |
|---|---|
| **Experiment ID** | C1-VIMS-breeding |
| **Title** | Cycle 1 broodstock priming, crosses, field grow-out and lab challenges (MOCK) |
| **Node** | VIMS |
| **Contact (operator code)** | VIMS-OP02 |
| **Cycle** | C1 |
| **Dates** | 2027 to ongoing |
| **Status** | in_progress |
| **Drive folder** | NA (mock) |

## Purpose

Mock Cycle 1 data for VIMS: broodstock conditioning and priming, crosses, field deployment with survival counts and growth measurements, site sensors, and (where the node runs them) a lab challenge.

## Files

| folder | what is in it |
|---|---|
| `raw/breeding/` | `breeding_C1-VIMS-breeding_v1.xlsx`: Broodstock, Priming, Families, Animals and EBV tabs |
| `raw/field/` | one `field_C1-VIMS-breeding_<YYYYMMDD>.xlsx` per field day: deployment, then counts and measurements |
| `raw/env/` | the YSI EXO export (and, at VIMS, a HOBO export) with `env_C1-VIMS-breeding_<YYYYMMDD>.xlsx` |
| `raw/challenge/` | one workbook per lab challenge (ARS and TAMU) |
| `raw/lab/` | `samples_...csv` and `disease_qpcr_...csv` uploaded as standard tables |
| `processed/` | the standard tables, built by `pipeline/build.Rmd` |

## Data quality

A few rows are flagged 3 or 4 on purpose, to test the checks. The sonde files include readings taken in the air before deployment and after retrieval; the pipeline drops them.

## Change log

- 20261204: mock data moved into the experiment layout (from the flat 20271015 mock files)
