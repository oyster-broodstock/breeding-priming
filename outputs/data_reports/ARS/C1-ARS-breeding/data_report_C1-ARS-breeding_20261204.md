# Data report: C1-ARS-breeding

_04 December 2026. Made by `pipeline/experiment_report.Rmd` (bp-report v1.0.0, bp-build v1.0.0) with dictionary v0.1+amendments. Tables: [`outputs/analysis/ARS/C1-ARS-breeding/`](../../../analysis/ARS/C1-ARS-breeding/)._

> **MOCK DATA.** Synthetic test data: do not analyse or cite.

## The experiment

| | |
|---|---|
| Title | Cycle 1 broodstock priming, crosses, field grow-out and lab challenge (MOCK) |
| Node | ARS |
| Status | in_progress |
| Started | 2027-03-15 |
| Contact | ARS-OP02 |

## What is in the repo

|table              | rows|
|:------------------|----:|
|broodstock         |   18|
|priming_events     |    8|
|families           |    7|
|animals            |   56|
|ebv                |   36|
|challenge_trials   |    1|
|challenge_checks   |   70|
|sensor_deployments |    1|
|env_timeseries     |  432|
|sensor_calibration |    6|
|deployment_units   |   28|
|field_survival     |   56|
|measurements       |  140|
|disease_qpcr       |   36|
|samples            |   54|

Uploads:

|stream    |kind     | files|
|:---------|:--------|-----:|
|env       |logger   |     1|
|lab       |table    |     2|
|breeding  |workbook |     1|
|challenge |workbook |     1|
|env       |workbook |     1|
|field     |workbook |     3|

## Validation

No errors or warnings.

## Quality flags

|table          | rows| flag_3_suspect| flag_4_fail| flag_9_missing|
|:--------------|----:|--------------:|-----------:|--------------:|
|env_timeseries |  432|              2|           0|              0|
|field_survival |   56|              1|           0|              0|

## Broodstock, priming and crosses

Broodstock by priming treatment and sex:

|priming_treatment |sex |  n| spawned|
|:-----------------|:---|--:|-------:|
|ABIO-TPH          |F   |  2|       2|
|CTRL              |F   |  3|       3|
|IMM-PIC-VIB       |F   |  2|       2|
|ABIO-TPH          |M   |  2|       2|
|CTRL              |M   |  3|       3|
|IMM-PIC-VIB       |M   |  3|       3|
|ABIO-TPH          |U   |  2|       0|
|IMM-PIC-VIB       |U   |  1|       0|

Families:

|family_id   |cross_type |priming_treatment |spawn_date | n_parents|n_eyed_larvae_set | n_units| n_stocked|
|:-----------|:----------|:-----------------|:----------|---------:|:-----------------|-------:|---------:|
|C1-ARS-F001 |pair       |CTRL              |2027-05-04 |         2|69027             |       4|      2000|
|C1-ARS-F002 |pair       |CTRL              |2027-05-04 |         2|54526             |       4|      2000|
|C1-ARS-F003 |pair       |CTRL              |2027-05-04 |         2|49654             |       4|      2000|
|C1-ARS-F004 |pair       |IMM-PIC-VIB       |2027-05-04 |         2|69180             |       4|      2000|
|C1-ARS-F005 |pair       |IMM-PIC-VIB       |2027-05-04 |         2|30156             |       4|      2000|
|C1-ARS-F006 |pair       |ABIO-TPH          |2027-05-04 |         2|37520             |       4|      2000|
|C1-ARS-F007 |pair       |ABIO-TPH          |2027-05-04 |         2|22604             |       4|      2000|

Estimated breeding values (mean and SD per trait and priming treatment):

|trait    |ebv_unit             |subject_type |priming_treatment | ebv_n| ebv_mean| ebv_sd|
|:--------|:--------------------|:------------|:-----------------|-----:|--------:|------:|
|growth   |mm shell length      |broodstock   |ABIO-TPH          |     6|   -0.206|  3.628|
|survival |proportion surviving |broodstock   |ABIO-TPH          |     6|   -0.008|  0.045|
|growth   |mm shell length      |broodstock   |CTRL              |     6|    0.623|  3.040|
|survival |proportion surviving |broodstock   |CTRL              |     6|    0.002|  0.048|
|growth   |mm shell length      |broodstock   |IMM-PIC-VIB       |     6|   -0.652|  0.940|
|survival |proportion surviving |broodstock   |IMM-PIC-VIB       |     6|   -0.021|  0.069|

## Field survival

Proportion surviving = live / (stocked - removed so far), per unit; then averaged over the units of each family. Rows flagged 4 are left out.

![Survival by family](data_report_C1-ARS-breeding_20261204_files/survival_by_family_C1-ARS-breeding.png)

By priming treatment:

|site_id |priming_treatment | months_post_spawn| n_units| mean_prop_surviving|    se|
|:-------|:-----------------|-----------------:|-------:|-------------------:|-----:|
|PAC-NET |ABIO-TPH          |                 3|       4|               0.885| 0.019|
|PAC-NET |CTRL              |                 3|       6|               0.842| 0.016|
|PAC-NET |IMM-PIC-VIB       |                 3|       4|               0.899| 0.028|
|PAC-NET |ABIO-TPH          |                 6|       4|               0.737| 0.012|
|PAC-NET |CTRL              |                 6|       6|               0.677| 0.015|
|PAC-NET |IMM-PIC-VIB       |                 6|       4|               0.815| 0.035|
|PAC-WIL |ABIO-TPH          |                 3|       4|               0.886| 0.023|
|PAC-WIL |CTRL              |                 3|       6|               0.801| 0.018|
|PAC-WIL |IMM-PIC-VIB       |                 3|       4|               0.909| 0.012|
|PAC-WIL |ABIO-TPH          |                 6|       4|               0.753| 0.033|
|PAC-WIL |CTRL              |                 6|       6|               0.633| 0.013|
|PAC-WIL |IMM-PIC-VIB       |                 6|       4|               0.833| 0.006|

## Growth

![Growth by family](data_report_C1-ARS-breeding_20261204_files/growth_by_family_C1-ARS-breeding.png)

|site_id |family_id   |priming_treatment |obs_date   |  n| mean_shell_length_mm|   se|
|:-------|:-----------|:-----------------|:----------|--:|--------------------:|----:|
|PAC-NET |C1-ARS-F001 |CTRL              |2027-11-02 | 10|                 38.0| 2.09|
|PAC-NET |C1-ARS-F002 |CTRL              |2027-11-02 | 10|                 41.7| 1.35|
|PAC-NET |C1-ARS-F003 |CTRL              |2027-11-02 | 10|                 41.7| 0.89|
|PAC-NET |C1-ARS-F004 |IMM-PIC-VIB       |2027-11-02 | 10|                 41.8| 1.49|
|PAC-NET |C1-ARS-F005 |IMM-PIC-VIB       |2027-11-02 | 10|                 40.6| 1.90|
|PAC-NET |C1-ARS-F006 |ABIO-TPH          |2027-11-02 | 10|                 44.0| 1.66|
|PAC-NET |C1-ARS-F007 |ABIO-TPH          |2027-11-02 | 10|                 42.1| 1.34|
|PAC-WIL |C1-ARS-F001 |CTRL              |2027-11-02 | 10|                 41.6| 1.10|
|PAC-WIL |C1-ARS-F002 |CTRL              |2027-11-02 | 10|                 41.5| 1.86|
|PAC-WIL |C1-ARS-F003 |CTRL              |2027-11-02 | 10|                 44.0| 1.79|
|PAC-WIL |C1-ARS-F004 |IMM-PIC-VIB       |2027-11-02 | 10|                 43.5| 0.97|
|PAC-WIL |C1-ARS-F005 |IMM-PIC-VIB       |2027-11-02 | 10|                 41.9| 0.89|
|PAC-WIL |C1-ARS-F006 |ABIO-TPH          |2027-11-02 | 10|                 41.6| 1.49|
|PAC-WIL |C1-ARS-F007 |ABIO-TPH          |2027-11-02 | 10|                 43.0| 1.01|

## Environment

![Environmental time series](data_report_C1-ARS-breeding_20261204_files/environment_C1-ARS-breeding.png)

Per site, sensor and parameter (mean, min and max leave out flagged readings):

|site_id |sensor_id   |parameter  |  n|first_utc            |last_utc             |  mean|   min|    max| pct_flagged|
|:-------|:-----------|:----------|--:|:--------------------|:--------------------|-----:|-----:|------:|-----------:|
|PAC-NET |ARS-EXO2-02 |depth_m    | 72|2027-08-02T00:00:00Z |2027-08-04T23:00:00Z |  1.00|  1.00|   1.00|         0.0|
|PAC-NET |ARS-EXO2-02 |do_mg_l    | 72|2027-08-02T00:00:00Z |2027-08-04T23:00:00Z |  6.48|  4.87|   8.15|         1.4|
|PAC-NET |ARS-EXO2-02 |do_pct_sat | 72|2027-08-02T00:00:00Z |2027-08-04T23:00:00Z | 84.87| 63.80| 106.80|         1.4|
|PAC-NET |ARS-EXO2-02 |ph_total   | 72|2027-08-02T00:00:00Z |2027-08-04T23:00:00Z |  7.90|  7.81|   7.98|         0.0|
|PAC-NET |ARS-EXO2-02 |sal_psu    | 72|2027-08-02T00:00:00Z |2027-08-04T23:00:00Z | 31.00| 30.07|  31.87|         0.0|
|PAC-NET |ARS-EXO2-02 |temp_c     | 72|2027-08-02T00:00:00Z |2027-08-04T23:00:00Z | 15.01| 13.71|  16.52|         0.0|

Deployments:

|sensor_id   |site_id |deploy_datetime           |retrieve_datetime         |n_readings |n_flagged |logger_file              |
|:-----------|:-------|:-------------------------|:-------------------------|:----------|:---------|:------------------------|
|ARS-EXO2-02 |PAC-NET |2027-08-01T16:30:00-07:00 |2027-08-04T16:30:00-07:00 |72         |2         |ARS-EXO2-02_20270804.csv |

Calibrations:

|sensor_id   |cal_date   |phase |parameter  |standard_value |sensor_reading | difference|pass |
|:-----------|:----------|:-----|:----------|:--------------|:--------------|----------:|:----|
|ARS-EXO2-02 |2027-08-01 |pre   |ph_total   |7              |7.02           |       0.02|TRUE |
|ARS-EXO2-02 |2027-08-01 |pre   |sal_psu    |35             |35.08          |       0.08|TRUE |
|ARS-EXO2-02 |2027-08-01 |pre   |do_pct_sat |100            |100.37         |       0.37|TRUE |
|ARS-EXO2-02 |2027-08-05 |post  |ph_total   |7              |6.99           |      -0.01|TRUE |
|ARS-EXO2-02 |2027-08-05 |post  |sal_psu    |35             |34.74          |      -0.26|TRUE |
|ARS-EXO2-02 |2027-08-05 |post  |do_pct_sat |100            |100.23         |       0.23|TRUE |

## Lab challenges

![ARS-CH001](data_report_C1-ARS-breeding_20261204_files/challenge_ARS-CH001_C1-ARS-breeding.png)

|challenge_id |tank_id  |family_id   |priming_treatment | n_start| dead| last_check_day| final_prop_surviving|
|:------------|:--------|:-----------|:-----------------|-------:|----:|--------------:|--------------------:|
|ARS-CH001    |ARS-CT01 |C1-ARS-F001 |CTRL              |      96|   50|             10|                0.479|
|ARS-CH001    |ARS-CT02 |C1-ARS-F002 |CTRL              |      96|   49|             10|                0.490|
|ARS-CH001    |ARS-CT03 |C1-ARS-F003 |CTRL              |      96|   46|             10|                0.521|
|ARS-CH001    |ARS-CT04 |C1-ARS-F004 |IMM-PIC-VIB       |      96|   29|             10|                0.698|
|ARS-CH001    |ARS-CT01 |C1-ARS-F005 |IMM-PIC-VIB       |      96|   33|             10|                0.656|
|ARS-CH001    |ARS-CT02 |C1-ARS-F006 |ABIO-TPH          |      96|   48|             10|                0.500|
|ARS-CH001    |ARS-CT03 |C1-ARS-F007 |ABIO-TPH          |      96|   49|             10|                0.490|

## Disease

Prevalence = share of samples in which the target was detected; samples from field units are grouped by site and family.

|target |site_id |family_id   |  n| n_detected| prevalence| mean_log10_copies_detected|
|:------|:-------|:-----------|--:|----------:|----------:|--------------------------:|
|OSHV1  |PAC-NET |C1-ARS-F001 |  6|          1|       0.17|                       2.91|
|OSHV1  |PAC-NET |C1-ARS-F002 |  6|          1|       0.17|                       2.39|
|OSHV1  |PAC-NET |C1-ARS-F003 |  6|          3|       0.50|                       3.04|
|OSHV1  |PAC-NET |C1-ARS-F004 |  6|          2|       0.33|                       2.04|
|OSHV1  |PAC-NET |C1-ARS-F005 |  6|          1|       0.17|                       3.21|
|OSHV1  |PAC-NET |C1-ARS-F006 |  6|          0|       0.00|                         NA|

## Files

- Standard tables: [`data/ARS/C1-ARS-breeding/processed/`](../../../../data/ARS/C1-ARS-breeding/processed/)
- Summary tables: [`broodstock_summary`](../../../analysis/ARS/C1-ARS-breeding/tables/broodstock_summary_C1-ARS-breeding.csv), [`families`](../../../analysis/ARS/C1-ARS-breeding/tables/families_C1-ARS-breeding.csv), [`ebv_summary`](../../../analysis/ARS/C1-ARS-breeding/tables/ebv_summary_C1-ARS-breeding.csv), [`survival_by_unit`](../../../analysis/ARS/C1-ARS-breeding/tables/survival_by_unit_C1-ARS-breeding.csv), [`survival_by_family`](../../../analysis/ARS/C1-ARS-breeding/tables/survival_by_family_C1-ARS-breeding.csv), [`survival_by_treatment`](../../../analysis/ARS/C1-ARS-breeding/tables/survival_by_treatment_C1-ARS-breeding.csv), [`growth_by_family`](../../../analysis/ARS/C1-ARS-breeding/tables/growth_by_family_C1-ARS-breeding.csv), [`env_summary`](../../../analysis/ARS/C1-ARS-breeding/tables/env_summary_C1-ARS-breeding.csv), [`sensor_deployments`](../../../analysis/ARS/C1-ARS-breeding/tables/sensor_deployments_C1-ARS-breeding.csv), [`calibration`](../../../analysis/ARS/C1-ARS-breeding/tables/calibration_C1-ARS-breeding.csv), [`challenge_survival`](../../../analysis/ARS/C1-ARS-breeding/tables/challenge_survival_C1-ARS-breeding.csv), [`disease_prevalence`](../../../analysis/ARS/C1-ARS-breeding/tables/disease_prevalence_C1-ARS-breeding.csv)

