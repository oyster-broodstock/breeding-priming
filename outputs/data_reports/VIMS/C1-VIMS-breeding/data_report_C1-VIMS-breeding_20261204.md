# Data report: C1-VIMS-breeding

_04 December 2026. Made by `pipeline/experiment_report.Rmd` (bp-report v1.0.0, bp-build v1.0.0) with dictionary v0.1+amendments. Tables: [`outputs/analysis/VIMS/C1-VIMS-breeding/`](../../../analysis/VIMS/C1-VIMS-breeding/)._

> **MOCK DATA.** Synthetic test data: do not analyse or cite.

## The experiment

| | |
|---|---|
| Title | Cycle 1 broodstock priming, crosses and field grow-out (MOCK) |
| Node | VIMS |
| Status | in_progress |
| Started | 2027-03-01 |
| Contact | VIMS-OP02 |

## What is in the repo

|table              | rows|
|:------------------|----:|
|broodstock         |   18|
|priming_events     |   10|
|families           |    4|
|ebv                |   36|
|sensor_deployments |    2|
|env_timeseries     |  733|
|sensor_calibration |    7|
|deployment_units   |   16|
|field_survival     |   32|
|measurements       |   80|
|disease_qpcr       |   72|
|samples            |   54|

Uploads:

|stream   |kind     | files|
|:--------|:--------|-----:|
|env      |logger   |     2|
|lab      |table    |     2|
|breeding |workbook |     1|
|env      |workbook |     1|
|field    |workbook |     3|

## Validation

No errors or warnings.

## Quality flags

|table          | rows| flag_3_suspect| flag_4_fail| flag_9_missing|
|:--------------|----:|--------------:|-----------:|--------------:|
|env_timeseries |  733|              3|           0|              0|
|field_survival |   32|              1|           0|              0|

## Broodstock, priming and crosses

Broodstock by priming treatment and sex:

|priming_treatment |sex |  n| spawned|
|:-----------------|:---|--:|-------:|
|CTRL              |F   |  2|       2|
|THERM             |F   |  2|       2|
|CTRL              |M   |  3|       3|
|IMM-PIC           |M   |  1|       1|
|THERM             |M   |  3|       3|
|CTRL              |U   |  1|       0|
|IMM-PIC           |U   |  5|       0|
|THERM             |U   |  1|       0|

Families:

|family_id    |cross_type |priming_treatment |spawn_date | n_parents|n_eyed_larvae_set | n_units| n_stocked|
|:------------|:----------|:-----------------|:----------|---------:|:-----------------|-------:|---------:|
|C1-VIMS-F001 |pair       |CTRL              |2027-04-20 |         2|21661             |       4|      2000|
|C1-VIMS-F002 |pair       |CTRL              |2027-04-20 |         2|51550             |       4|      2000|
|C1-VIMS-F003 |pair       |THERM             |2027-04-20 |         2|61893             |       4|      2000|
|C1-VIMS-F004 |pair       |THERM             |2027-04-20 |         2|63674             |       4|      2000|

Estimated breeding values (mean and SD per trait and priming treatment):

|trait    |ebv_unit             |subject_type |priming_treatment | ebv_n| ebv_mean| ebv_sd|
|:--------|:--------------------|:------------|:-----------------|-----:|--------:|------:|
|growth   |mm shell length      |broodstock   |CTRL              |     6|    0.738|  1.300|
|survival |proportion surviving |broodstock   |CTRL              |     6|    0.054|  0.028|
|growth   |mm shell length      |broodstock   |IMM-PIC           |     6|    0.100|  4.089|
|survival |proportion surviving |broodstock   |IMM-PIC           |     6|    0.013|  0.022|
|growth   |mm shell length      |broodstock   |THERM             |     6|   -0.285|  2.270|
|survival |proportion surviving |broodstock   |THERM             |     6|    0.020|  0.052|

## Field survival

Proportion surviving = live / (stocked - removed so far), per unit; then averaged over the units of each family. Rows flagged 4 are left out.

![Survival by family](data_report_C1-VIMS-breeding_20261204_files/survival_by_family_C1-VIMS-breeding.png)

By priming treatment:

|site_id |priming_treatment | months_post_spawn| n_units| mean_prop_surviving|    se|
|:-------|:-----------------|-----------------:|-------:|-------------------:|-----:|
|ATL-HUN |CTRL              |                 3|       4|               0.861| 0.008|
|ATL-HUN |THERM             |                 3|       4|               0.856| 0.020|
|ATL-HUN |CTRL              |                 6|       4|               0.730| 0.011|
|ATL-HUN |THERM             |                 6|       4|               0.758| 0.018|
|ATL-YRK |CTRL              |                 3|       4|               0.815| 0.021|
|ATL-YRK |THERM             |                 3|       4|               0.885| 0.006|
|ATL-YRK |CTRL              |                 6|       4|               0.677| 0.022|
|ATL-YRK |THERM             |                 6|       4|               0.747| 0.013|

## Growth

![Growth by family](data_report_C1-VIMS-breeding_20261204_files/growth_by_family_C1-VIMS-breeding.png)

|site_id |family_id    |priming_treatment |obs_date   |  n| mean_shell_length_mm|   se|
|:-------|:------------|:-----------------|:----------|--:|--------------------:|----:|
|ATL-HUN |C1-VIMS-F001 |CTRL              |2027-10-19 | 10|                 37.6| 1.63|
|ATL-HUN |C1-VIMS-F002 |CTRL              |2027-10-19 | 10|                 39.5| 0.87|
|ATL-HUN |C1-VIMS-F003 |THERM             |2027-10-19 | 10|                 39.9| 1.64|
|ATL-HUN |C1-VIMS-F004 |THERM             |2027-10-19 | 10|                 37.1| 1.52|
|ATL-YRK |C1-VIMS-F001 |CTRL              |2027-10-19 | 10|                 38.9| 2.09|
|ATL-YRK |C1-VIMS-F002 |CTRL              |2027-10-19 | 10|                 34.6| 1.01|
|ATL-YRK |C1-VIMS-F003 |THERM             |2027-10-19 | 10|                 38.1| 1.22|
|ATL-YRK |C1-VIMS-F004 |THERM             |2027-10-19 | 10|                 38.3| 1.09|

## Environment

![Environmental time series](data_report_C1-VIMS-breeding_20261204_files/environment_C1-VIMS-breeding.png)

Per site, sensor and parameter (mean, min and max leave out flagged readings):

|site_id |sensor_id    |parameter  |   n|first_utc            |last_utc             |   mean|    min|    max| pct_flagged|
|:-------|:------------|:----------|---:|:--------------------|:--------------------|------:|------:|------:|-----------:|
|ATL-YRK |VIMS-EXO2-01 |depth_m    |  72|2027-07-19T00:00:00Z |2027-07-21T23:00:00Z |   1.00|   1.00|   1.00|         0.0|
|ATL-HUN |VIMS-YSI01   |do_mg_l    |   1|2027-07-19T01:40:00Z |2027-07-19T01:40:00Z |   7.36|   7.36|   7.36|         0.0|
|ATL-YRK |VIMS-EXO2-01 |do_mg_l    |  72|2027-07-19T00:00:00Z |2027-07-21T23:00:00Z |   6.48|   4.69|   8.12|         1.4|
|ATL-YRK |VIMS-YSI01   |do_mg_l    |   2|2027-07-18T23:40:00Z |2027-07-21T23:40:00Z |   6.92|   6.46|   7.38|         0.0|
|ATL-HUN |VIMS-YSI01   |do_pct_sat |   1|2027-07-19T01:40:00Z |2027-07-19T01:40:00Z | 100.00| 100.00| 100.00|         0.0|
|ATL-YRK |VIMS-EXO2-01 |do_pct_sat |  72|2027-07-19T00:00:00Z |2027-07-21T23:00:00Z |  84.83|  61.40| 106.40|         1.4|
|ATL-YRK |VIMS-YSI01   |do_pct_sat |   2|2027-07-18T23:40:00Z |2027-07-21T23:40:00Z |  88.00|  83.00|  93.00|         0.0|
|ATL-YRK |VIMS-EXO2-01 |ph_total   |  72|2027-07-19T00:00:00Z |2027-07-21T23:00:00Z |   7.90|   7.81|   8.00|         0.0|
|ATL-HUN |VIMS-YSI01   |sal_psu    |   1|2027-07-19T01:40:00Z |2027-07-19T01:40:00Z |  19.90|  19.90|  19.90|         0.0|
|ATL-YRK |VIMS-EXO2-01 |sal_psu    |  72|2027-07-19T00:00:00Z |2027-07-21T23:00:00Z |  18.01|  17.10|  18.97|         0.0|
|ATL-YRK |VIMS-YSI01   |sal_psu    |   2|2027-07-18T23:40:00Z |2027-07-21T23:40:00Z |  16.15|  16.10|  16.20|         0.0|
|ATL-HUN |VIMS-HOBO03  |temp_c     | 289|2027-07-18T23:30:00Z |2027-07-21T23:30:00Z |  27.40|  25.74|  29.05|         0.3|
|ATL-HUN |VIMS-YSI01   |temp_c     |   1|2027-07-19T01:40:00Z |2027-07-19T01:40:00Z |  26.70|  26.70|  26.70|         0.0|
|ATL-YRK |VIMS-EXO2-01 |temp_c     |  72|2027-07-19T00:00:00Z |2027-07-21T23:00:00Z |  25.96|  24.56|  27.34|         0.0|
|ATL-YRK |VIMS-YSI01   |temp_c     |   2|2027-07-18T23:40:00Z |2027-07-21T23:40:00Z |  27.40|  26.40|  28.40|         0.0|

Deployments:

|sensor_id    |site_id |deploy_datetime           |retrieve_datetime         |n_readings |n_flagged |logger_file               |
|:------------|:-------|:-------------------------|:-------------------------|:----------|:---------|:-------------------------|
|VIMS-EXO2-01 |ATL-YRK |2027-07-18T19:30:00-04:00 |2027-07-21T19:30:00-04:00 |72         |2         |VIMS-EXO2-01_20270721.csv |
|VIMS-HOBO03  |ATL-HUN |2027-07-18T19:30:00-04:00 |2027-07-21T19:30:00-04:00 |289        |1         |VIMS-HOBO03_20270721.csv  |

Calibrations:

|sensor_id    |cal_date   |phase |parameter  |standard_value |sensor_reading | difference|pass |
|:------------|:----------|:-----|:----------|:--------------|:--------------|----------:|:----|
|VIMS-EXO2-01 |2027-07-18 |pre   |ph_total   |7              |6.98           |      -0.02|TRUE |
|VIMS-EXO2-01 |2027-07-18 |pre   |sal_psu    |35             |35.11          |       0.11|TRUE |
|VIMS-EXO2-01 |2027-07-18 |pre   |do_pct_sat |100            |100.31         |       0.31|TRUE |
|VIMS-EXO2-01 |2027-07-22 |post  |ph_total   |7              |7.01           |       0.01|TRUE |
|VIMS-EXO2-01 |2027-07-22 |post  |sal_psu    |35             |34.97          |      -0.03|TRUE |
|VIMS-EXO2-01 |2027-07-22 |post  |do_pct_sat |100            |100.25         |       0.25|TRUE |
|VIMS-HOBO03  |2027-07-18 |pre   |temp_c     |0              |0.08           |       0.08|TRUE |

## Disease

Prevalence = share of samples in which the target was detected; samples from field units are grouped by site and family.

|target |site_id |family_id    |  n| n_detected| prevalence| mean_log10_copies_detected|
|:------|:-------|:------------|--:|----------:|----------:|--------------------------:|
|HNEL   |ATL-HUN |C1-VIMS-F001 |  6|          3|       0.50|                       4.24|
|HNEL   |ATL-HUN |C1-VIMS-F002 |  6|          3|       0.50|                       3.06|
|HNEL   |ATL-YRK |C1-VIMS-F001 |  6|          1|       0.17|                       2.12|
|HNEL   |ATL-YRK |C1-VIMS-F002 |  6|          0|       0.00|                         NA|
|HNEL   |ATL-YRK |C1-VIMS-F003 |  6|          1|       0.17|                       2.09|
|HNEL   |ATL-YRK |C1-VIMS-F004 |  6|          0|       0.00|                         NA|
|PMAR   |ATL-HUN |C1-VIMS-F001 |  6|          2|       0.33|                       2.62|
|PMAR   |ATL-HUN |C1-VIMS-F002 |  6|          4|       0.67|                       2.77|
|PMAR   |ATL-YRK |C1-VIMS-F001 |  6|          4|       0.67|                       2.70|
|PMAR   |ATL-YRK |C1-VIMS-F002 |  6|          3|       0.50|                       3.46|
|PMAR   |ATL-YRK |C1-VIMS-F003 |  6|          5|       0.83|                       3.61|
|PMAR   |ATL-YRK |C1-VIMS-F004 |  6|          6|       1.00|                       3.29|

## Files

- Standard tables: [`data/VIMS/C1-VIMS-breeding/processed/`](../../../../data/VIMS/C1-VIMS-breeding/processed/)
- Summary tables: [`broodstock_summary`](../../../analysis/VIMS/C1-VIMS-breeding/tables/broodstock_summary_C1-VIMS-breeding.csv), [`families`](../../../analysis/VIMS/C1-VIMS-breeding/tables/families_C1-VIMS-breeding.csv), [`ebv_summary`](../../../analysis/VIMS/C1-VIMS-breeding/tables/ebv_summary_C1-VIMS-breeding.csv), [`survival_by_unit`](../../../analysis/VIMS/C1-VIMS-breeding/tables/survival_by_unit_C1-VIMS-breeding.csv), [`survival_by_family`](../../../analysis/VIMS/C1-VIMS-breeding/tables/survival_by_family_C1-VIMS-breeding.csv), [`survival_by_treatment`](../../../analysis/VIMS/C1-VIMS-breeding/tables/survival_by_treatment_C1-VIMS-breeding.csv), [`growth_by_family`](../../../analysis/VIMS/C1-VIMS-breeding/tables/growth_by_family_C1-VIMS-breeding.csv), [`env_summary`](../../../analysis/VIMS/C1-VIMS-breeding/tables/env_summary_C1-VIMS-breeding.csv), [`sensor_deployments`](../../../analysis/VIMS/C1-VIMS-breeding/tables/sensor_deployments_C1-VIMS-breeding.csv), [`calibration`](../../../analysis/VIMS/C1-VIMS-breeding/tables/calibration_C1-VIMS-breeding.csv), [`disease_prevalence`](../../../analysis/VIMS/C1-VIMS-breeding/tables/disease_prevalence_C1-VIMS-breeding.csv)

