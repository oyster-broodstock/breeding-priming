# data/

> **MOCK DATA.** Every file in this directory is synthetic (except the ARS priming data sheet, an example file from ARS): plausible but meaningless values, made to exercise the folder layout, upload workbooks, validator and reports before real Cycle 1 data exist. Do not analyse or cite. Replace (don't edit) these files when real submissions arrive; rows carry `notes = MOCK DATA`.

```
data/
  <NODE>/                          ARS, TAMU, VIMS
    protocols/                     the node's protocols (Word, PDF …), used across cycles
    <EXPERIMENT_ID>/               one per node per breeding cycle, e.g. C1-VIMS-breeding (C1 = cycle 1, i.e. year 1)
      README.md
      raw/                         what people upload (fix a file by uploading it again with the same name; git keeps every version)
        breeding/  field/  env/  priming/
      processed/                   the standard tables, written by pipeline/build.Rmd; never edited by hand
  hub/
    C1-HUB-sites/                  the shared site list (Standardization Coordinator)
```

What goes in each upload folder, and how files are named: [upload guide §3](../docs/upload_guide.md#3-what-goes-in-each-folder). How the uploads become the standard tables: [technical guide](../docs/technical.md#1-pipeline).

Conventions (Oyster CAP Data Dictionary, shared with predictive-phenotyping):

- Workbooks: dates `YYYYMMDD`, times `HH:MM` local; the pipeline writes the dictionary's `YYYY-MM-DD`, ISO 8601 datetimes with offset, and UTC (`Z`) for sensor readings.
- Records are flagged (`qc_flag`, `qartod_flag`), never deleted. A few mock rows carry flag 3 on purpose.
- Only **Shared** fields belong in this repo. Restricted fields (exact `lat_dd`/`lon_dd`, `partner_code`, `storage_location`) stay `NA`; Confidential tables never appear.
- To correct a file, upload the corrected file with the same name: it replaces the old one, and git keeps the earlier version.
