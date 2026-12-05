# <EXPERIMENT_ID>

<!-- Copy this file to data/<NODE>/<EXPERIMENT_ID>/README.md and fill in every section.
     Write for someone reading it in five years who was not in the room. Update it when something changes. -->

| | |
|---|---|
| **Experiment ID** | C1-NODE-shortname |
| **Title** | |
| **Node** | |
| **Contact (operator code)** | |
| **Cycle** | C1 |
| **Dates** | YYYYMMDD to YYYYMMDD (or "ongoing") |
| **Status** | planned / in_progress / complete |
| **Drive folder** | <link: photos, field notebooks, randomization files, logger launch files> |

## Purpose

What this experiment is for, in two or three sentences.

## Broodstock and crosses

Where the parents came from, how they were conditioned, how the crosses were made. The details are in `raw/breeding/`.

## Priming

Each priming trial (ID `<NODE>-PT###`): what it tested, the tanks and their targets, the oysters, how often the tanks were checked. The trial workbooks and the daily records are in `raw/priming/`.

## Field grow-out

Sites, gear, stocking density, replication, how often units are counted and measured. The details are in `raw/field/`.

## Environment

Which loggers and meters are at which sites, how often they are downloaded and calibrated. The details are in `raw/env/`.

## Files

| folder | what is in it |
|---|---|
| `raw/breeding/` | `breeding_<EXPERIMENT_ID>.xlsx` (one for the whole cycle, updated as it goes) |
| `raw/field/` | `field_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx`, one per field day |
| `raw/env/` | logger exports and `env_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx`, one per download trip |
| `raw/priming/` | `priming_<EXPERIMENT_ID>_<trial_id>.xlsx`, one per trial, and the daily logs and data sheets (`<trial_id>_...`) |
| `processed/` | the standard tables, built by `pipeline/build.Rmd` (never edited by hand) |

Data reports and figures: `outputs/data_reports/<NODE>/<EXPERIMENT_ID>/` and `outputs/analysis/<NODE>/<EXPERIMENT_ID>/`.

## Data quality

Anything flagged 3 (suspect) or 4 (fail), lost units, failed loggers, and why.

## Change log

- YYYYMMDD: what was uploaded (PR #...)
