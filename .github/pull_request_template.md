<!-- Title: <EXPERIMENT_ID> <what> <date>, e.g. C1-VIMS-breeding field counts 20271019
     Help: docs/upload_guide.md. Adding an analysis script instead of data? Replace everything below with what it does and where it is. -->

## What is in this upload

- **Experiment ID:** <!-- e.g. C1-VIMS-breeding -->
- **What:** <!-- e.g. field counts and measurements 20271019; logger download 20271019 (3 loggers); breeding workbook v3 (EBVs added) -->
- **New IDs used:** <!-- e.g. units C1-VIMS-ATL-YRK-U017 to U024 (checked metadata/ID_LOG.md) -->
- **Drive folder** (photos, notebook scans, logger launch files): <!-- link -->
- **Anything the reviewer should know:** <!-- e.g. unit U012 lost in a storm; logger VIMS-HOBO03 found out of the water on 20271002; a corrected file (_v2) and why -->

## Checklist

- [ ] Each file is in the right folder: `data/<NODE>/<EXPERIMENT_ID>/raw/breeding/`, `field/`, `env/`, `challenge/` or `lab/`
- [ ] Workbooks are saved from the templates, with their names as in the upload guide (a correction is the next version, `_v2`)
- [ ] Logger files are in `raw/env/` and each is named on the env workbook's Deployments tab; new sensors are in `metadata/sensors.csv`
- [ ] A new experiment has a row in `metadata/experiments.csv` and a `README.md`
- [ ] The robot's comment below is ✅ or ⚠️ (if ❌: fix what it lists and upload again to this branch)

<!-- Reviewer (data manager): read the warnings and the data report the robot adds in outputs/data_reports/ (survival, growth, environment, flags) and check that the Drive link works. -->
