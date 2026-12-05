# Oyster CAP: breeding and priming data

Where the ARS, TAMU and VIMS nodes share their broodstock, priming, field and environmental data. You upload your files on the GitHub website; a robot checks them and tells you if anything needs fixing.

> **MOCK DATA:** everything in `data/` is test data for now.

## Upload data in 4 steps

| | Step | |
|---|---|---|
| **1** | **Get the template** for your kind of data and fill it in | [breeding](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/breeding_TEMPLATE.xlsx) · [field](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/field_TEMPLATE.xlsx) · [env](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/env_TEMPLATE.xlsx) · [priming](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/priming_TEMPLATE.xlsx) |
| **2** | **Name the file** as shown in the table below | |
| **3** | **Upload it** to your folder on this website | 📘 [Upload guide](docs/upload_guide.md) (one page) |
| **4** | **Read the robot's comment** and fix anything it lists | [Fixing problems](docs/upload_guide.md#if-the-robot-finds-a-problem) |

The data manager then checks it and adds it to the shared data. That's all.

## Which folder, which name

Your folder: `data/<your node>/C1-<your node>-breeding/raw/<folder>/`, e.g. `data/VIMS/C1-VIMS-breeding/raw/field/`

| Folder | What goes in it | Name it |
|---|---|---|
| `breeding/` | Broodstock, families (crosses), tagged oysters, EBVs | `breeding_C1-VIMS-breeding.xlsx` (one for the whole cycle: add rows and upload it again) |
| `field/` | Bags/cages put out, survival counts, shell measurements | `field_C1-VIMS-breeding_20271019.xlsx` (the field day) |
| `env/` | Logger files as exported, plus the env workbook (where each logger was, readings by hand, calibrations) | `env_C1-VIMS-breeding_20271019.xlsx` (the download day); logger files keep any name |
| `priming/` | The priming workbook for each trial, plus your own daily logs or data sheets **as they are** (Word, Excel) | `priming_C1-VIMS-breeding_VIMS-PT002.xlsx`; your files start with the trial ID: `VIMS-PT002_daily_log_20261201.docx` |

Not sure? Upload it anyway: the robot will tell you exactly what to change. Photos and scans go on Drive, not here.

What each workbook tab and column means: [what to upload](docs/data_types.md).

## Help

Ask in the project Slack channel, with the link to your upload (pull request). Contacts: ARS – Louis Plough / Sam Gurr · TAMU – Hollenbeck · VIMS – Hamish Small / Walton · site list – Standardization Coordinator.

---

<details><summary><b>For analysts and the data manager</b></summary>

- **Results:** each experiment's data report, with figures, is in [`outputs/data_reports/`](outputs/data_reports/); summary tables in `outputs/analysis/`.
- **Data in R:** `source(knitr::purl("pipeline/oystercap.Rmd", output = tempfile(), quiet = TRUE)); surv <- load_table("field_survival")`. Your own scripts go in [`analyses/`](analyses/README.md).
- **IDs** in use and the next free ones: [ID log](metadata/ID_LOG.md). **Columns:** [data dictionary](metadata/data_dictionary.csv) (shared with predictive-phenotyping) and [allowed values](metadata/vocab.csv).
- **How it works** (pipeline, dictionary, rules, repo setup): [technical guide](docs/technical.md). Other ways to upload (GitHub Desktop, terminal): [upload guide, last section](docs/upload_guide.md#other-ways-to-upload).

</details>
