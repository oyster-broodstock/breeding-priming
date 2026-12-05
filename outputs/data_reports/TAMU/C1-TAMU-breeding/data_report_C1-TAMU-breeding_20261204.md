# Data report: C1-TAMU-breeding

_04 December 2026. Made by `pipeline/experiment_report.Rmd` (bp-report v1.0.0, bp-build v1.0.0) with dictionary v0.1+amendments. Tables: [`outputs/analysis/TAMU/C1-TAMU-breeding/`](../../../analysis/TAMU/C1-TAMU-breeding/)._

> **MOCK DATA.** Synthetic test data: do not analyse or cite.

## The experiment

| | |
|---|---|
| Title | Cycle 1 broodstock priming, crosses, field grow-out and lab challenge (MOCK) |
| Node | TAMU |
| Status | in_progress |
| Started | 2027-02-15 |
| Contact | TAMU-OP02 |

## What is in the repo

|table              | rows|
|:------------------|----:|
|broodstock         |   12|
|priming_events     |    4|
|families           |    2|
|animals            |   16|
|ebv                |   24|
|challenge_trials   |    1|
|challenge_checks   |   20|
|sensor_deployments |    1|
|env_timeseries     |  434|
|sensor_calibration |    6|
|deployment_units   |    8|
|field_survival     |   16|
|measurements       |   40|
|disease_qpcr       |   24|
|samples            |   36|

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
|env_timeseries |  434|              2|           0|              0|
|field_survival |   16|              1|           0|              0|

## Broodstock, priming and crosses

Broodstock by priming treatment and sex:

|priming_treatment |sex |  n| spawned|
|:-----------------|:---|--:|-------:|
|CTRL              |F   |  3|       3|
|LOWSAL            |F   |  2|       2|
|CTRL              |M   |  2|       2|
|LOWSAL            |M   |  3|       3|
|CTRL              |U   |  1|       0|
|LOWSAL            |U   |  1|       0|

Families:

|family_id    |cross_type  |priming_treatment |spawn_date | n_parents|n_eyed_larvae_set | n_units| n_stocked|
|:------------|:-----------|:-----------------|:----------|---------:|:-----------------|-------:|---------:|
|C1-TAMU-F001 |strip_batch |CTRL              |2027-04-06 |         5|153137            |       4|      2000|
|C1-TAMU-F002 |strip_batch |LOWSAL            |2027-04-06 |         5|257109            |       4|      2000|

Estimated breeding values (mean and SD per trait and priming treatment):

|trait    |ebv_unit             |subject_type |priming_treatment | ebv_n| ebv_mean| ebv_sd|
|:--------|:--------------------|:------------|:-----------------|-----:|--------:|------:|
|growth   |mm shell length      |broodstock   |CTRL              |     6|    1.103|  3.462|
|survival |proportion surviving |broodstock   |CTRL              |     6|   -0.012|  0.057|
|growth   |mm shell length      |broodstock   |LOWSAL            |     6|    1.037|  2.445|
|survival |proportion surviving |broodstock   |LOWSAL            |     6|   -0.034|  0.028|

## Field survival

Proportion surviving = live / (stocked - removed so far), per unit; then averaged over the units of each family. Rows flagged 4 are left out.

![Survival by family](data_report_C1-TAMU-breeding_20261204_files/survival_by_family_C1-TAMU-breeding.png)

By priming treatment:

|site_id  |priming_treatment | months_post_spawn| n_units| mean_prop_surviving|    se|
|:--------|:-----------------|-----------------:|-------:|-------------------:|-----:|
|GULF-CCB |CTRL              |                 3|       2|               0.756| 0.011|
|GULF-CCB |LOWSAL            |                 3|       2|               0.851| 0.027|
|GULF-CCB |CTRL              |                 6|       2|               0.577| 0.013|
|GULF-CCB |LOWSAL            |                 6|       2|               0.731| 0.078|
|GULF-P02 |CTRL              |                 3|       2|               0.832| 0.024|
|GULF-P02 |LOWSAL            |                 3|       2|               0.915| 0.005|
|GULF-P02 |CTRL              |                 6|       2|               0.665| 0.016|
|GULF-P02 |LOWSAL            |                 6|       2|               0.786| 0.009|

## Growth

![Growth by family](data_report_C1-TAMU-breeding_20261204_files/growth_by_family_C1-TAMU-breeding.png)

|site_id  |family_id    |priming_treatment |obs_date   |  n| mean_shell_length_mm|   se|
|:--------|:------------|:-----------------|:----------|--:|--------------------:|----:|
|GULF-CCB |C1-TAMU-F001 |CTRL              |2027-10-05 | 10|                 39.3| 1.71|
|GULF-CCB |C1-TAMU-F002 |LOWSAL            |2027-10-05 | 10|                 37.7| 1.13|
|GULF-P02 |C1-TAMU-F001 |CTRL              |2027-10-05 | 10|                 38.3| 1.32|
|GULF-P02 |C1-TAMU-F002 |LOWSAL            |2027-10-05 | 10|                 36.6| 2.44|

## Environment

![Environmental time series](data_report_C1-TAMU-breeding_20261204_files/environment_C1-TAMU-breeding.png)

Per site, sensor and parameter (mean, min and max leave out flagged readings):

|site_id  |sensor_id    |parameter  |  n|first_utc            |last_utc             |  mean|   min|    max| pct_flagged|
|:--------|:------------|:----------|--:|:--------------------|:--------------------|-----:|-----:|------:|-----------:|
|GULF-CCB |TAMU-EXO2-01 |depth_m    | 72|2027-07-05T00:00:00Z |2027-07-07T23:00:00Z |  1.00|  1.00|   1.00|         0.0|
|GULF-CCB |TAMU-EXO2-01 |do_mg_l    | 72|2027-07-05T00:00:00Z |2027-07-07T23:00:00Z |  6.46|  4.85|   8.11|         1.4|
|GULF-CCB |TAMU-EXO2-01 |do_pct_sat | 72|2027-07-05T00:00:00Z |2027-07-07T23:00:00Z | 84.62| 63.50| 106.20|         1.4|
|GULF-CCB |TAMU-EXO2-01 |ph_total   | 72|2027-07-05T00:00:00Z |2027-07-07T23:00:00Z |  7.90|  7.81|   8.00|         0.0|
|GULF-CCB |TAMU-EXO2-01 |sal_psu    | 72|2027-07-05T00:00:00Z |2027-07-07T23:00:00Z | 23.99| 23.07|  24.96|         0.0|
|GULF-CCB |TAMU-REF01   |sal_psu    |  2|2027-07-04T23:35:00Z |2027-07-07T23:35:00Z | 29.50| 29.00|  30.00|         0.0|
|GULF-CCB |TAMU-EXO2-01 |temp_c     | 72|2027-07-05T00:00:00Z |2027-07-07T23:00:00Z | 29.97| 28.64|  31.36|         0.0|

Deployments:

|sensor_id    |site_id  |deploy_datetime           |retrieve_datetime         |n_readings |n_flagged |logger_file               |
|:------------|:--------|:-------------------------|:-------------------------|:----------|:---------|:-------------------------|
|TAMU-EXO2-01 |GULF-CCB |2027-07-04T18:30:00-05:00 |2027-07-07T18:30:00-05:00 |72         |2         |TAMU-EXO2-01_20270707.csv |

Calibrations:

|sensor_id    |cal_date   |phase |parameter  |standard_value |sensor_reading | difference|pass |
|:------------|:----------|:-----|:----------|:--------------|:--------------|----------:|:----|
|TAMU-EXO2-01 |2027-07-04 |pre   |ph_total   |7              |6.98           |      -0.02|TRUE |
|TAMU-EXO2-01 |2027-07-04 |pre   |sal_psu    |35             |35.32          |       0.32|TRUE |
|TAMU-EXO2-01 |2027-07-04 |pre   |do_pct_sat |100            |100.32         |       0.32|TRUE |
|TAMU-EXO2-01 |2027-07-08 |post  |ph_total   |7              |6.97           |      -0.03|TRUE |
|TAMU-EXO2-01 |2027-07-08 |post  |sal_psu    |35             |34.88          |      -0.12|TRUE |
|TAMU-EXO2-01 |2027-07-08 |post  |do_pct_sat |100            |100.68         |       0.68|TRUE |

## Lab challenges

![TAMU-CH001](data_report_C1-TAMU-breeding_20261204_files/challenge_TAMU-CH001_C1-TAMU-breeding.png)

|challenge_id |tank_id   |family_id    |priming_treatment | n_start| dead| last_check_day| final_prop_surviving|
|:------------|:---------|:------------|:-----------------|-------:|----:|--------------:|--------------------:|
|TAMU-CH001   |TAMU-CT01 |C1-TAMU-F001 |CTRL              |      96|   52|             10|                0.458|
|TAMU-CH001   |TAMU-CT02 |C1-TAMU-F002 |LOWSAL            |      96|   37|             10|                0.615|

## Disease

Prevalence = share of samples in which the target was detected; samples from field units are grouped by site and family.

|target |site_id  |family_id    |  n| n_detected| prevalence| mean_log10_copies_detected|
|:------|:--------|:------------|--:|----------:|----------:|--------------------------:|
|PMAR   |GULF-CCB |C1-TAMU-F001 |  6|          2|       0.33|                       3.76|
|PMAR   |GULF-CCB |C1-TAMU-F002 |  6|          4|       0.67|                       3.11|
|PMAR   |GULF-P02 |C1-TAMU-F001 |  6|          3|       0.50|                       4.27|
|PMAR   |GULF-P02 |C1-TAMU-F002 |  6|          3|       0.50|                       3.74|

## Files

- Standard tables: [`data/TAMU/C1-TAMU-breeding/processed/`](../../../../data/TAMU/C1-TAMU-breeding/processed/)
- Summary tables: [`broodstock_summary`](../../../analysis/TAMU/C1-TAMU-breeding/tables/broodstock_summary_C1-TAMU-breeding.csv), [`families`](../../../analysis/TAMU/C1-TAMU-breeding/tables/families_C1-TAMU-breeding.csv), [`ebv_summary`](../../../analysis/TAMU/C1-TAMU-breeding/tables/ebv_summary_C1-TAMU-breeding.csv), [`survival_by_unit`](../../../analysis/TAMU/C1-TAMU-breeding/tables/survival_by_unit_C1-TAMU-breeding.csv), [`survival_by_family`](../../../analysis/TAMU/C1-TAMU-breeding/tables/survival_by_family_C1-TAMU-breeding.csv), [`survival_by_treatment`](../../../analysis/TAMU/C1-TAMU-breeding/tables/survival_by_treatment_C1-TAMU-breeding.csv), [`growth_by_family`](../../../analysis/TAMU/C1-TAMU-breeding/tables/growth_by_family_C1-TAMU-breeding.csv), [`env_summary`](../../../analysis/TAMU/C1-TAMU-breeding/tables/env_summary_C1-TAMU-breeding.csv), [`sensor_deployments`](../../../analysis/TAMU/C1-TAMU-breeding/tables/sensor_deployments_C1-TAMU-breeding.csv), [`calibration`](../../../analysis/TAMU/C1-TAMU-breeding/tables/calibration_C1-TAMU-breeding.csv), [`challenge_survival`](../../../analysis/TAMU/C1-TAMU-breeding/tables/challenge_survival_C1-TAMU-breeding.csv), [`disease_prevalence`](../../../analysis/TAMU/C1-TAMU-breeding/tables/disease_prevalence_C1-TAMU-breeding.csv)

