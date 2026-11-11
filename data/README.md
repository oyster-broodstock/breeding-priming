# data/

> **MOCK DATA.** Every file in this directory is synthetic, generated on 2026-11-11 to exercise the folder layout,
> file naming and validator before real Cycle 1 data exist. Values are plausible but meaningless. Do not analyze or cite.
> Replace (do not edit) these files when real submissions arrive; rows carry `notes = MOCK DATA` so stragglers are easy to find.

**Scope:** Broodstock conditioning, environmental and immune priming, crosses, field deployment, survival, growth, disease, lab challenges and site sensors (Cycle 1).

**Nodes:** VIMS (Atlantic), TAMU (Gulf), ARS/OSU (Pacific). `hub/` holds the shared site list.

## Layout

```
data/
  <NODE>/
    raw/         files exactly as submitted by the node; never edited after upload
    processed/   outputs of versioned code (record pipeline_version); regenerate, don't hand-edit
  hub/           Coordinator / cross-node tables
```

## Conventions (Oyster CAP Data Dictionary v0.1)

- File names: `{table}_{NODE}_{CYCLE}_{YYYYMMDD}_v{n}.csv` (date = submission date). A correction is a new version file, never an overwrite.
- UTF-8 CSV, one header row with the exact dictionary field names, in dictionary order.
- `NA` for not measured / not applicable; blank cells are invalid in required fields.
- Dates `YYYY-MM-DD`; manual datetimes ISO 8601 with offset; sensor datetimes UTC (`Z`).
- Records are flagged (`qc_flag`, `qartod_flag`), never deleted. A few mock rows carry flag 3/4 on purpose.
- Access tiers: only **Shared** fields belong in this repo. Restricted fields (e.g. exact `lat_dd`/`lon_dd`, `storage_location`) are left `NA` here; Confidential tables never appear.
- IDs follow the dictionary ID_Scheme (e.g. `C1-VIMS-B0007`, `C1-ARS-F031-T0458`, `VIMS-RZ-20271020-01`).

`processed/survival_summary_*` is an illustrative derived table (not in the dictionary).

## Inventory

| file | rows |
|---|---|
| `ARS/processed/survival_summary_ARS_C1_20271015_v1.csv` | 14 |
| `ARS/raw/animals_ARS_C1_20271015_v1.csv` | 56 |
| `ARS/raw/broodstock_ARS_C1_20271015_v1.csv` | 18 |
| `ARS/raw/challenge_checks_ARS_C1_20271015_v1.csv` | 70 |
| `ARS/raw/challenge_trials_ARS_C1_20271015_v1.csv` | 1 |
| `ARS/raw/deployment_units_ARS_C1_20271015_v1.csv` | 28 |
| `ARS/raw/disease_qpcr_ARS_C1_20271015_v1.csv` | 36 |
| `ARS/raw/env_timeseries_ARS_C1_20271015_v1.csv` | 288 |
| `ARS/raw/families_ARS_C1_20271015_v1.csv` | 7 |
| `ARS/raw/field_survival_ARS_C1_20271015_v1.csv` | 56 |
| `ARS/raw/measurements_ARS_C1_20271015_v1.csv` | 140 |
| `ARS/raw/priming_events_ARS_C1_20271015_v1.csv` | 8 |
| `ARS/raw/samples_ARS_C1_20271015_v1.csv` | 54 |
| `ARS/raw/sensor_calibration_ARS_C1_20271015_v1.csv` | 6 |
| `TAMU/processed/survival_summary_TAMU_C1_20271015_v1.csv` | 4 |
| `TAMU/raw/animals_TAMU_C1_20271015_v1.csv` | 16 |
| `TAMU/raw/broodstock_TAMU_C1_20271015_v1.csv` | 12 |
| `TAMU/raw/challenge_checks_TAMU_C1_20271015_v1.csv` | 20 |
| `TAMU/raw/challenge_trials_TAMU_C1_20271015_v1.csv` | 1 |
| `TAMU/raw/deployment_units_TAMU_C1_20271015_v1.csv` | 8 |
| `TAMU/raw/disease_qpcr_TAMU_C1_20271015_v1.csv` | 24 |
| `TAMU/raw/env_timeseries_TAMU_C1_20271015_v1.csv` | 288 |
| `TAMU/raw/families_TAMU_C1_20271015_v1.csv` | 2 |
| `TAMU/raw/field_survival_TAMU_C1_20271015_v1.csv` | 16 |
| `TAMU/raw/measurements_TAMU_C1_20271015_v1.csv` | 40 |
| `TAMU/raw/priming_events_TAMU_C1_20271015_v1.csv` | 4 |
| `TAMU/raw/samples_TAMU_C1_20271015_v1.csv` | 36 |
| `TAMU/raw/sensor_calibration_TAMU_C1_20271015_v1.csv` | 6 |
| `VIMS/processed/survival_summary_VIMS_C1_20271015_v1.csv` | 8 |
| `VIMS/raw/broodstock_VIMS_C1_20271015_v1.csv` | 18 |
| `VIMS/raw/deployment_units_VIMS_C1_20271015_v1.csv` | 16 |
| `VIMS/raw/disease_qpcr_VIMS_C1_20271015_v1.csv` | 72 |
| `VIMS/raw/env_timeseries_VIMS_C1_20271015_v1.csv` | 288 |
| `VIMS/raw/families_VIMS_C1_20271015_v1.csv` | 4 |
| `VIMS/raw/field_survival_VIMS_C1_20271015_v1.csv` | 32 |
| `VIMS/raw/measurements_VIMS_C1_20271015_v1.csv` | 80 |
| `VIMS/raw/priming_events_VIMS_C1_20271015_v1.csv` | 10 |
| `VIMS/raw/samples_VIMS_C1_20271015_v1.csv` | 54 |
| `VIMS/raw/sensor_calibration_VIMS_C1_20271015_v1.csv` | 6 |
| `hub/sites_HUB_C1_20271015_v1.csv` | 6 |
