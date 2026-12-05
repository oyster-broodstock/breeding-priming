# ID log

_Rebuilt by `pipeline/id_log.Rmd` on 20261204 from every upload in the repo. Don't edit by hand._

Before giving out new IDs, take the **next free** number of the series and count up. IDs are never reused, even for an animal that died or a unit that was lost.
The ID patterns are in `metadata/id_scheme.csv`.

## ARS

|kind                        |series              | in_use|highest             |next_free           |
|:---------------------------|:-------------------|------:|:-------------------|:-------------------|
|Broodstock                  |C1-ARS-Bnnnn        |     18|C1-ARS-B0018        |C1-ARS-B0019        |
|Families                    |C1-ARS-Fnnn         |      7|C1-ARS-F007         |C1-ARS-F008         |
|Tagged animals (per family) |C1-ARS-F001-Tnnnn   |      8|C1-ARS-F001-T0008   |C1-ARS-F001-T0009   |
|Tagged animals (per family) |C1-ARS-F002-Tnnnn   |      8|C1-ARS-F002-T0008   |C1-ARS-F002-T0009   |
|Tagged animals (per family) |C1-ARS-F003-Tnnnn   |      8|C1-ARS-F003-T0008   |C1-ARS-F003-T0009   |
|Tagged animals (per family) |C1-ARS-F004-Tnnnn   |      8|C1-ARS-F004-T0008   |C1-ARS-F004-T0009   |
|Tagged animals (per family) |C1-ARS-F005-Tnnnn   |      8|C1-ARS-F005-T0008   |C1-ARS-F005-T0009   |
|Tagged animals (per family) |C1-ARS-F006-Tnnnn   |      8|C1-ARS-F006-T0008   |C1-ARS-F006-T0009   |
|Tagged animals (per family) |C1-ARS-F007-Tnnnn   |      8|C1-ARS-F007-T0008   |C1-ARS-F007-T0009   |
|Units (per site)            |C1-ARS-PAC-NET-Unnn |     14|C1-ARS-PAC-NET-U014 |C1-ARS-PAC-NET-U015 |
|Units (per site)            |C1-ARS-PAC-WIL-Unnn |     14|C1-ARS-PAC-WIL-U028 |C1-ARS-PAC-WIL-U029 |
|Samples                     |C1-ARS-Snnnnn       |     54|C1-ARS-S00936       |C1-ARS-S00937       |
|Priming events              |ARS-PEnnnn          |      8|ARS-PE0008          |ARS-PE0009          |
|Challenges                  |ARS-CHnnn           |      1|ARS-CH001           |ARS-CH002           |

Sensors (`metadata/sensors.csv`):

|sensor_id   |sensor_type |make |model |parameters                                                           |
|:-----------|:-----------|:----|:-----|:--------------------------------------------------------------------|
|ARS-EXO2-02 |sonde       |YSI  |EXO2  |temp_c;sal_psu;do_mg_l;do_pct_sat;ph_total;chl_ug_l;turb_fnu;depth_m |

## TAMU

|kind                        |series                | in_use|highest               |next_free             |
|:---------------------------|:---------------------|------:|:---------------------|:---------------------|
|Broodstock                  |C1-TAMU-Bnnnn         |     12|C1-TAMU-B0012         |C1-TAMU-B0013         |
|Families                    |C1-TAMU-Fnnn          |      2|C1-TAMU-F002          |C1-TAMU-F003          |
|Tagged animals (per family) |C1-TAMU-F001-Tnnnn    |      8|C1-TAMU-F001-T0008    |C1-TAMU-F001-T0009    |
|Tagged animals (per family) |C1-TAMU-F002-Tnnnn    |      8|C1-TAMU-F002-T0008    |C1-TAMU-F002-T0009    |
|Units (per site)            |C1-TAMU-GULF-CCB-Unnn |      4|C1-TAMU-GULF-CCB-U004 |C1-TAMU-GULF-CCB-U005 |
|Units (per site)            |C1-TAMU-GULF-P02-Unnn |      4|C1-TAMU-GULF-P02-U008 |C1-TAMU-GULF-P02-U009 |
|Samples                     |C1-TAMU-Snnnnn        |     36|C1-TAMU-S00924        |C1-TAMU-S00925        |
|Priming events              |TAMU-PEnnnn           |      4|TAMU-PE0004           |TAMU-PE0005           |
|Challenges                  |TAMU-CHnnn            |      1|TAMU-CH001            |TAMU-CH002            |

Sensors (`metadata/sensors.csv`):

|sensor_id    |sensor_type |make    |model               |parameters                                                           |
|:------------|:-----------|:-------|:-------------------|:--------------------------------------------------------------------|
|TAMU-EXO2-01 |sonde       |YSI     |EXO2                |temp_c;sal_psu;do_mg_l;do_pct_sat;ph_total;chl_ug_l;turb_fnu;depth_m |
|TAMU-REF01   |handheld    |Vee Gee |STX-3 refractometer |sal_psu                                                              |

## VIMS

|kind             |series               | in_use|highest              |next_free            |
|:----------------|:--------------------|------:|:--------------------|:--------------------|
|Broodstock       |C1-VIMS-Bnnnn        |     18|C1-VIMS-B0018        |C1-VIMS-B0019        |
|Families         |C1-VIMS-Fnnn         |      4|C1-VIMS-F004         |C1-VIMS-F005         |
|Units (per site) |C1-VIMS-ATL-HUN-Unnn |      8|C1-VIMS-ATL-HUN-U016 |C1-VIMS-ATL-HUN-U017 |
|Units (per site) |C1-VIMS-ATL-YRK-Unnn |      8|C1-VIMS-ATL-YRK-U008 |C1-VIMS-ATL-YRK-U009 |
|Samples          |C1-VIMS-Snnnnn       |     54|C1-VIMS-S00936       |C1-VIMS-S00937       |
|Priming events   |VIMS-PEnnnn          |     10|VIMS-PE0010          |VIMS-PE0011          |

Sensors (`metadata/sensors.csv`):

|sensor_id    |sensor_type |make  |model                          |parameters                                                           |
|:------------|:-----------|:-----|:------------------------------|:--------------------------------------------------------------------|
|VIMS-EXO2-01 |sonde       |YSI   |EXO2                           |temp_c;sal_psu;do_mg_l;do_pct_sat;ph_total;chl_ug_l;turb_fnu;depth_m |
|VIMS-HOBO03  |logger      |Onset |HOBO U22-001 Water Temp Pro v2 |temp_c                                                               |
|VIMS-YSI01   |handheld    |YSI   |Pro2030                        |temp_c;sal_psu;do_mg_l;do_pct_sat                                    |

