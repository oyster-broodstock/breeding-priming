# C1-TAMU-breeding

> **MOCK DATA.** Synthetic test data for the breeding-priming repo layout, upload workbooks, validator and reports (except the ARS priming data sheet, an example file from ARS).
> Values are plausible but meaningless. Do not analyse or cite. Replace with real uploads.

| | |
|---|---|
| **Experiment ID** | C1-TAMU-breeding |
| **Title** | Cycle 1 broodstock priming, crosses, field grow-out and lab challenges (MOCK) |
| **Node** | TAMU |
| **Contact (operator code)** | TAMU-OP02 |
| **Cycle** | C1 |
| **Dates** | 2027 to ongoing |
| **Status** | in_progress |
| **Drive folder** | NA (mock) |

## Purpose

Mock Cycle 1 data for TAMU: broodstock, crosses and EBVs, field deployment with survival counts and growth measurements, site sensors, and priming trials.

## Files

| folder | what is in it |
|---|---|
| `raw/breeding/` | `breeding_C1-TAMU-breeding_v1.xlsx`: Broodstock, Families, Animals and EBV tabs |
| `raw/field/` | one `field_C1-TAMU-breeding_<YYYYMMDD>.xlsx` per field day: deployment, then counts and measurements |
| `raw/env/` | the YSI EXO export (and, at VIMS, a HOBO export) with `env_C1-TAMU-breeding_<YYYYMMDD>.xlsx` |
| `raw/priming/` | `priming_C1-TAMU-breeding_TAMU-PT001.xlsx`: the cycle's broodstock priming (Trial, Tanks, Priming events). At VIMS and ARS also trial PT002, a temperature test whose daily records are the node's own files: VIMS Word daily logs (`VIMS-PT002_daily_log_<date>.docx`, mock values in the VIMS form) and the ARS data sheet (`ARS-PT002_...xlsx`, the example file from ARS) |
| `processed/` | the standard tables, built by `pipeline/build.Rmd` |

## Data quality

A few rows are flagged 3 or 4 on purpose, to test the checks. The sonde files include readings taken in the air before deployment and after retrieval; the pipeline drops them.

## Change log

- 20261204: mock data moved into the experiment layout (from the flat 20271015 mock files)
- 20261204: priming/ folder (priming trials, VIMS daily logs, ARS data sheet); challenge/ and lab/ removed
