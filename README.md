# Oyster CAP: breeding and priming data

The shared home for the Oyster CAP project's broodstock conditioning and priming, crosses, field grow-out (survival and growth), site environment (loggers and readings by hand), lab challenges and disease data from the ARS, TAMU and VIMS nodes, with the shared code that checks and summarises them.

> **MOCK DATA:** everything in `data/` is synthetic test data, and so are the results in `outputs/`.

It works like the [predictive-phenotyping](https://github.com/oyster-broodstock/predictive-phenotyping) repo, and shares its data dictionary: people upload workbooks and logger files on a branch, open a **pull request**, a robot checks every file and comments on anything to fix, another robot adds a data report, and the data manager merges.

```
 Fill in the workbook   →   Upload to a branch   →   Robot comments   →   Data report added   →   Data manager
 (+ logger files)           (pull request)           ✅ / ⚠️ / ❌          to the pull request       merges
```

---

## What goes where

Each node has one experiment folder per breeding cycle, e.g. `data/VIMS/C1-VIMS-breeding/`, with one upload folder per kind of data:

| Upload folder | What you upload | Template |
|---|---|---|
| `raw/breeding/` | Broodstock, priming exposures, families (crosses), tagged animals, EBVs: one workbook, uploaded again as `_v2`, `_v3` ... as the cycle goes on | [breeding workbook](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/breeding_TEMPLATE.xlsx) |
| `raw/field/` | Units deployed, survival counts, growth measurements: one workbook per field day | [field workbook](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/field_TEMPLATE.xlsx) |
| `raw/env/` | Logger files as exported, plus one workbook per download trip: where each logger was, readings by hand, calibrations | [env workbook](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/env_TEMPLATE.xlsx) |
| `raw/challenge/` | One workbook per lab challenge: conditions and mortality checks | [challenge workbook](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/challenge_TEMPLATE.xlsx) |
| `raw/lab/` | Tissue samples and disease qPCR | [lab workbook](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/lab_TEMPLATE.xlsx) |

`data/hub/C1-HUB-sites/` holds the shared site list. Any table can also be uploaded as a standard CSV with the dictionary's columns, e.g. EBVs exported from your genetic evaluation ([upload guide, Appendix A](docs/upload_guide.md#appendix-a-standard-tables-instead-of-a-workbook)).

The robot turns the uploads into the standard tables of the data dictionary in each experiment's `processed/` folder, and writes a data report per experiment with survival, growth, environment, challenge and disease summaries.

## I want to…

| I want to… | Go here |
|---|---|
| **Upload data** (first time: start at section 1) | [Upload guide](docs/upload_guide.md): on the [website](docs/upload_guide.md#5a-github-website), with [GitHub Desktop](docs/upload_guide.md#5b-github-desktop) or in a [terminal](docs/upload_guide.md#5c-terminal) |
| **Know which file goes in which folder** | [Upload guide §3](docs/upload_guide.md#3-what-goes-in-each-folder) |
| **Upload logger files** | [Upload guide, Appendix B](docs/upload_guide.md#appendix-b-logger-files) |
| **Fix a problem the robot found** | [Upload guide §6](docs/upload_guide.md#6-if-the-check-finds-a-problem) |
| **Add data later, or correct merged data** | [Upload guide §7](docs/upload_guide.md#7-adding-more-later-and-fixing-mistakes) |
| **Get the next free ID** (broodstock, family, unit, sample …) | [ID log](metadata/ID_LOG.md) |
| **Register a new logger or meter** | [`metadata/sensors.csv`](metadata/sensors.csv) |
| **See the results for an experiment** | [`outputs/data_reports/`](outputs/data_reports/): one report per experiment, with figures |
| **Analyse the data in R** | [Using the data in R](#using-the-data-in-r) below, and the [analysis guide](analyses/README.md) |
| **Know exactly what each column means** | [Data dictionary](metadata/data_dictionary.csv) and [allowed values](metadata/vocab.csv) |
| **Understand how the pipeline, dictionary and rules work** | [Technical guide](docs/technical.md) (data managers and analysts) |

## Where things live

| | **GitHub** (this repo) | **Google Drive** | **Slack** |
|---|---|---|---|
| For | The permanent, checked record | Working files and anything that isn't a table | Coordination |
| Holds | Workbooks, logger exports, standard tables, code, guides | Photos, field notebook scans, logger launch files, the programs' own logger files (`.hobo`), restricted values (exact coordinates, partner names, storage locations) | Pull request links, questions |

The **experiment ID** (e.g. `C1-VIMS-breeding`) ties everything together: the GitHub folder, the Drive folder (`Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`), the file names and the pull requests.

## Who's who

| Node / role | Contact |
|---|---|
| ARS | Louis Plough / Sam Gurr (OSU) |
| TAMU | Hollenbeck |
| VIMS | Hamish Small / Walton |
| hub (site list) | Standardization Coordinator (interim: Gavery) |

- **Uploaders** (each node): fill in the workbooks, upload, fix anything the robot flags.
- **Lead data manager**: reviews and merges pull requests, looks after `metadata/` and `pipeline/`, gives repo access.

**Help:** ask in the project Slack channel, with your pull request link.

---

## Using the data in R

You don't need R to upload data. To analyse it, clone the repo (GitHub Desktop → **File → Clone repository**), run `install.packages(c("rmarkdown", "readxl"))` once, then:

```r
setwd("~/Documents/GitHub/breeding-priming")              # wherever you cloned it
source(knitr::purl("pipeline/oystercap.Rmd", output = tempfile(), quiet = TRUE))
surv <- load_table("field_survival")                       # every node, typed columns
fams <- load_table("families", nodes = c("VIMS", "TAMU"))
env  <- load_table("env_timeseries")                       # datetime_utc as POSIXct, UTC
```

Each experiment's summary tables (survival by family, growth, environment ...) are in `outputs/analysis/<NODE>/<EXPERIMENT_ID>/tables/`. Your own scripts go in `analyses/` ([analysis guide](analyses/README.md)). The shared pipeline in `pipeline/` is changed only by the data manager.
