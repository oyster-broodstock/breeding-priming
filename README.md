# Oyster CAP: breeding and priming data

Where the ARS, TAMU and VIMS nodes share their broodstock, priming, field and environmental data. You upload your files on the GitHub website (or with GitHub Desktop or a terminal); a robot checks them and tells you if anything needs fixing.

> **MOCK DATA:** everything in `data/` is test data for now.

## Upload data in 4 steps

| | Step | |
|---|---|---|
| **1** | **Use the template** for your kind of data if you can (your own format is fine for now, [see below](#no-template-thats-ok-for-now)) | [breeding](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/breeding_TEMPLATE.xlsx) · [field](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/field_TEMPLATE.xlsx) · [env](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/env_TEMPLATE.xlsx) · [priming](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/priming_TEMPLATE.xlsx) |
| **2** | **Name the file** as shown in the table below (your own files: any clear name) | |
| **3** | **Upload it** to your folder: on this website, with GitHub Desktop or in a terminal | 📘 [Upload guide](docs/upload_guide.md): [website](docs/upload_guide.md#4a-github-website-recommended) · [GitHub Desktop](docs/upload_guide.md#4b-github-desktop) · [terminal](docs/upload_guide.md#4c-terminal) |
| **4** | **Read the robot's comment** and fix anything it lists | [Fixing problems](docs/upload_guide.md#7-if-the-robot-finds-a-problem) |

The data manager then checks it and adds it to the shared data. That's all.

## Which folder, which name

Your files go in `data/<your node>/C1-<your node>-breeding/raw/<folder>/`, e.g. `data/VIMS/C1-VIMS-breeding/raw/field/`:

- `VIMS` is your **node** (ARS, TAMU or VIMS);
- `C1-VIMS-breeding` is the **experiment**: **C1 = cycle 1 (year 1)** of the project, your node, and your breeding program. Next year is `C2-VIMS-breeding`; the data manager sets these up;
- `raw` is where **you** put files (`processed` is made by the robot: don't touch);
- the last folder is the **kind of data**: `breeding`, `field`, `env` or `priming`.

**Protocols** (priming, breeding, field, logger … in any format, e.g. Word or PDF) go in your node's own folder, `data/<your node>/protocols/`, e.g. `data/VIMS/protocols/VIMS_priming_temperature_test_protocol.docx`. Updating one? Upload it again with the same name.

Dates in file names are always `YYYYMMDD` (`20271019` = 19 Oct 2027). Full explanation with pictures: [upload guide §2](docs/upload_guide.md#2-how-the-folders-are-organized-and-named).

| Folder | What goes in it | Name it |
|---|---|---|
| `breeding/` | Broodstock, families (crosses), tagged oysters, EBVs | `breeding_C1-VIMS-breeding.xlsx` (one for the whole cycle: add rows and upload it again) |
| `field/` | Bags/cages put out, survival counts, shell measurements | `field_C1-VIMS-breeding_20271019.xlsx` (the field day) |
| `env/` | Logger files as exported, plus the env workbook (where each logger was, readings by hand, calibrations) | `env_C1-VIMS-breeding_20271019.xlsx` (the download day); logger files keep any name |
| `priming/` | The priming workbook for each trial, plus your own daily logs or data sheets **as they are** (Word, Excel) | `priming_C1-VIMS-breeding_VIMS-PT002.xlsx`; your files start with the trial ID: `VIMS-PT002_daily_log_20261201.docx` |

Not sure? Upload it anyway: the robot will tell you exactly what to change. Photos go on Drive, not here.

What each workbook tab and column means: [what to upload](docs/data_types.md).

## No template? That's OK for now

The project is just starting, so **share your data in whatever format you have**: your own spreadsheets, Word logs, logger files, PDFs. Just put each file in the right folder:

| Folder | Put here |
|---|---|
| `breeding/` | Anything about the **parents and crosses**: broodstock lists (IDs, source, sex, size, conditioning tank), spawning and cross records (which dam × sire, dates, larvae set), tagged-offspring lists, **EBVs** |
| `field/` | Anything from **grow-out sites**: what was deployed where (bags, cages, gear, numbers stocked, dates), survival counts, shell lengths and weights |
| `env/` | **Site environment**: logger and sonde files, readings taken by hand (YSI, refractometer), sensor calibrations, notes on where each logger was and when |
| `priming/` | **Priming trials**: tank set-ups and target conditions, daily logs (temperatures, oysters in/out, feeding), mortality and exposure records (the protocol itself goes in your node's `protocols/` folder) |

Use a clear file name with your node and the date (e.g. `VIMS_broodstock_list_20261207.xlsx`). The robot will note *"not in a template format"*: that's just a reminder, not a problem. These files are kept safely but don't appear in the shared tables or the data report until they're in a template, so **please use the templates when you can**.

## Help

Ask in the project Slack channel, with the link to your upload (pull request). Contacts: ARS – Louis Plough / Sam Gurr · TAMU – Hollenbeck · VIMS – Hamish Small / Walton · site list – Standardization Coordinator.

---

<details><summary><b>For analysts and the data manager</b></summary>

- **Results:** each experiment's data report, with figures, is in [`outputs/data_reports/`](outputs/data_reports/); summary tables in `outputs/analysis/`.
- **Data in R:** `source(knitr::purl("pipeline/oystercap.Rmd", output = tempfile(), quiet = TRUE)); surv <- load_table("field_survival")`. Your own scripts go in [`analyses/`](analyses/README.md).
- **IDs** in use and the next free ones: [ID log](metadata/ID_LOG.md). **Columns:** [data dictionary](metadata/data_dictionary.csv) (shared with predictive-phenotyping) and [allowed values](metadata/vocab.csv).
- **How it works** (pipeline, dictionary, rules, repo setup): [technical guide](docs/technical.md). Uploading with GitHub Desktop or a terminal: [upload guide §3](docs/upload_guide.md#4-upload-pick-one-way).

</details>
