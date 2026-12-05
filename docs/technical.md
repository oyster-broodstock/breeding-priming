# Technical guide

For data managers, analysts and repo admins: how the pipeline, the data dictionary and the validator work, and the one-time GitHub settings. **Uploaders don't need this page**; they use the [upload guide](upload_guide.md).

[← Back to the main page](../README.md)

**Contents:** [1. Pipeline](#1-pipeline) · [2. Data dictionary](#2-data-dictionary) · [3. Validator rules](#3-validator-rules) · [4. Repo setup (admins, one time)](#4-repo-setup-admins-one-time) · [5. Verification](#5-verification)

---

## 1. Pipeline

The pipeline is R Markdown notebooks in base R (plus `readxl` to read workbooks), the same design as predictive-phenotyping: each notebook is a function library that other notebooks load with `source_rmd()`, and knitting one on its own shows its documentation and a worked example.

```
data/<NODE>/<EXP>/raw/<folder>/      workbooks, logger files, standard CSVs
        │   pipeline/build.Rmd          build_experiment(): workbook tabs and CSVs → dictionary tables
        │     pipeline/loggers.Rmd       read_logger(), qartod(): logger exports → env_timeseries
        │   pipeline/validate.Rmd       the same reading, then every rule; posts the PR comment
        ▼
data/<NODE>/<EXP>/processed/{table}_{EXP}_{YYYYMMDD}_v1.csv
        │   pipeline/experiment_report.Rmd
        ▼
outputs/analysis/<NODE>/<EXP>/tables/, figures/        replaced on every run
outputs/data_reports/<NODE>/<EXP>/data_report_<EXP>_<YYYYMMDD>.md   one per date, kept
metadata/ID_LOG.md                                      pipeline/id_log.Rmd
```

| Notebook | Role |
|---|---|
| `oystercap.Rmd` | Shared helpers: constants (nodes, time zones, upload folders, file-name patterns), reading CSV as text, the dictionary, dates and times, the file inventory, `load_table()`, `write_csv_std()` |
| `loggers.Rmd` | Reads logger exports of any brand; the automatic quality tests |
| `build.Rmd` | Uploads → standard tables (`build_experiment()`, `write_processed()`); run it to rebuild `processed/` |
| `validate.Rmd` | Every check, the PR comment and the annotations |
| `experiment_report.Rmd` | Rebuilds, validates and writes the summary tables, figures and dated data report per experiment |
| `id_log.Rmd` | Rebuilds `metadata/ID_LOG.md` |
| `tests/test_pipeline.Rmd` | Known-answer tests (logger formats, build, validator on broken uploads) |
| `tools/make_templates.py` | Writes the workbook templates, `docs/templates/workbook_columns.csv` and the CSV templates from the dictionary |
| `tools/sync_dictionary.py` | Brings the shared dictionary in from predictive-phenotyping and applies this repo's amendments |

**Workbooks → tables.** `docs/templates/workbook_columns.csv` (written by `make_templates.py`) maps every workbook tab to a dictionary table and every column to a field. `build.Rmd` reads every tab as text, matches column names without regard to case or spaces, and converts:

- dates typed `YYYYMMDD` (or Excel dates, `YYYY-MM-DD`, `M/D/YYYY`) → `YYYY-MM-DD`;
- a datetime typed as `<x>_date` + `<x>_time`, local → ISO 8601 with the node's UTC offset that day (`NODE_TZ` in `oystercap.Rmd`, daylight saving included);
- `Y`/`N` → `TRUE`/`FALSE`; Excel float noise trimmed;
- empty `qc_flag` → `1`; `broodstock.node` and `cycle` from the folder; `field_survival.months_post_spawn` from the unit's family's spawn date (days / 30.4375, rounded); `measurements.measurement_id` = `<unit or animal>-<YYYYMMDD>-<nn>` in row order;
- restricted fields → `NA`.

Every row keeps `.file` (`path::Tab`) and `.row` (the Excel row), so the validator's messages point at the cell people typed.

**Versions.** The newest version of each workbook (per date or challenge) and of each standard table (per date) is used; older versions stay in `raw/` as the record. The breeding workbook has one series per experiment, so its newest version is the whole truth.

**Loggers.** Each Deployments row names a logger file in the same `raw/env/` folder. `read_logger()` finds the header (the first line with a date/time column and a parameter column), maps column names to `env_parameter` codes (`PARAM_RULES`), converts °F and feet, and works out the clock: from the header (`GMT-04:00`, `(EDT)`, `UTC`), else `logger_clock` on the Deployments row, else the node's local time (with a warning). Readings outside the deployment window are dropped and counted in the deployment's `notes`. `qartod()` then flags each reading (worst of: gross range 4, suspect range 3, spike 3, flat line 3, missing 9); limits are at the top of the *Automatic quality tests* section of `loggers.Rmd`. Handheld readings get the range test only. Each env workbook's readings go into their own `env_timeseries_<EXP>_<workbook date>_v1.csv`, so no file grows past GitHub's limits.

**Processed files** are deleted and rewritten on every build, one per table, named with the experiment's `start_date` from `metadata/experiments.csv` (`env_timeseries`: one per env workbook). They are never edited by hand. Analysts read them with `load_table("field_survival")`.

**Data report** (`experiment_report.Rmd`): broodstock by treatment and sex; families with units and numbers stocked; EBV means by trait and treatment; survival per unit (live / (stocked − removed so far)), per family and per treatment, with a figure per site; units missing a count on the site's latest field day; growth by family; environment summary and time-series figure (flagged readings marked); deployments and calibrations; challenge survival curves; disease prevalence by target, site and family; the validation result and the quality-flag counts.

## 2. Data dictionary

The dictionary is **shared with predictive-phenotyping**, which is its home: there it is built from the EC-reviewed workbook plus that repo's amendments. Here:

| File | What |
|---|---|
| `metadata/shared/` | verbatim copies of predictive-phenotyping's `data_dictionary.csv`, `vocab.csv`, `tables.csv`, `id_scheme.csv`, `conventions.csv`, `open_questions.csv`, `DICTIONARY_VERSION`, `dictionary_amendments.csv` (and `SYNCED_FROM`) |
| `metadata/breeding_amendments.csv` | changes this repo needs that aren't in the shared dictionary yet (same columns and actions as `dictionary_amendments.csv`; for `add_table`, the `type` column says where the table lives: `raw`, `processed` or `registry`) |
| `metadata/data_dictionary.csv`, `vocab.csv`, `tables.csv` ... | the merged result, which the pipeline and validator read |

`python3 pipeline/tools/sync_dictionary.py ../predictive-phenotyping` copies the shared files and merges; without a path it re-merges from `metadata/shared/`. Then run `python3 pipeline/tools/make_templates.py`, so the templates follow the dictionary. The **Dictionary sync** workflow does both every Monday and opens a pull request when anything changed.

**Current breeding amendments** (all `Proposed`; send them to the Standardization Coordinator for the workbook, then delete them here once they are in the shared dictionary):

- `ebv`: a new table, one breeding value of one parent or family for one trait from one genetic evaluation (`subject_type`, `subject_id`, `trait`, `ebv`, `ebv_unit`, `accuracy`, `evaluation_date`, `evaluation_model`, `qc_flag`, `notes`), and the vocabulary `ebv_trait`. Each node calculates its own EBVs. The shared `families.ebv_source` column (a single number) is left as it is.
- `sensors`: a registry (`metadata/sensors.csv`) of every logger, sonde and handheld meter; `env_timeseries.sensor_id` and `sensor_calibration.sensor_id` now reference it.
- `sensor_deployments`: a processed table, one sensor at one site for one period, built from the Deployments tab (with `n_readings` and `n_flagged`).

## 3. Validator rules

`validate.Rmd` reads every experiment with `build_experiment()` and then checks:

- **Layout:** files only in `raw/<folder>/` (nodes: `breeding`, `field`, `env`, `challenge`, `lab`; hub: `sites`) and `processed/`; workbook names and folders match; standard tables in their folder; logger files only in `env/`; nothing over 50 MB; README and registration of each experiment.
- **Reading:** missing columns, unreadable workbooks or CSVs, logger files missing, unreadable or with no readings in the window, unknown logger clocks, logger files nobody names.
- **Every field** (from the dictionary): required, restricted tier, type, vocabulary, ID pattern, range, length; duplicate keys; `qc_flag` 3/4 explained in `notes`.
- **Breeding-priming rules:** IDs carry the folder's node and the experiment's cycle; broodstock node and cycle; pair crosses have dam and sire, batch crosses `parent_ids`; dam female, sire male, parents conditioned before the spawn (warnings); unit IDs contain their site; units deployed after the spawn, with the family's priming treatment (warning); counts after deployment and before retrieval, live count never up, full counts add up (warning); measurements after deployment; challenge checks after the start, `n_at_risk` consistent (warning); a calibration within 30 days of each deployment, ≤ 10 % of a logger's readings flagged (warnings).
- **Keys and links:** primary keys unique across files; every reference found (sites in the hub list, sensors in the registry, families, broodstock, units, samples, `ebv.subject_id` by `subject_type`).
- **Write-once:** a merged raw file changed or deleted is an error unless the PR has the `raw-change-approved` label.

Known, accepted warnings go in `metadata/known_warnings.csv`.

## 4. Repo setup (admins, one time)

1. **Branch protection** on `main` (Settings → Branches): require a pull request, require the **Validate data** check, and (once `.github/CODEOWNERS` has real usernames) review from code owners.
2. **Secrets** (Settings → Secrets and variables → Actions):
   - `REPORTS_TOKEN`: a fine-grained personal access token with *Contents: read and write* on this repo, so the reports workflow's commits re-run the validator.
   - `DICTIONARY_TOKEN`: if predictive-phenotyping is private, a token with *Contents: read* on it (and *Contents* + *Pull requests* write here, so the sync pull request runs its checks).
3. **Label** `raw-change-approved` (Issues → Labels), for deliberate changes to merged raw files.
4. **Actions permissions** (Settings → Actions → General): *Read and write permissions*, and *Allow GitHub Actions to create and approve pull requests* (for the dictionary sync).

## 5. Verification

After any change to `pipeline/`, run the tests and the validator; the **Validate data** workflow runs both on every pull request.

```bash
Rscript -e 'e <- new.env(); rmarkdown::render("pipeline/tests/test_pipeline.Rmd", output_dir = "outputs/html", envir = e); quit(status = as.integer(e$fails > 0))'
Rscript -e 'e <- new.env(); rmarkdown::render("pipeline/validate.Rmd", output_dir = "outputs/html", envir = e); quit(status = as.integer(e$n_err > 0))'
python3 pipeline/tests/fixtures/make_fixtures.py      # after changing the templates or the mock data
```
