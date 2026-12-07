# What to upload

One section per folder. Every template also has a **Start here** tab and a note on each column (hover over the column name).

> **Not using a template yet?** That's fine while the project starts up: upload your own files to the right folder ([what goes in each](../README.md#no-template-thats-ok-for-now)). They're kept as uploaded; only template files are read into the shared tables and the data report, so please switch to the templates when you can.

[← Back to the main page](../README.md) · [Upload guide](upload_guide.md)

**In every workbook:** yellow columns must be filled in, orange ones when they apply, grey ones are optional (some are filled in for you). Dates `YYYYMMDD`, times `HH:MM` (24 h, local time). Numbers without units. Leave a cell empty if it wasn't measured. `qc_flag`: leave empty if all is fine, `3` = suspect, `4` = bad (say why in `notes`).

---

## breeding/

**File:** `breeding_C1-<NODE>-breeding.xlsx` — one per cycle. As the cycle goes on, add rows and upload it again with the same name (it replaces the old one).

| Tab | One row per | Notes |
|---|---|---|
| Broodstock | parent oyster | ID like `C1-VIMS-B0007` |
| Families | family or spawn batch | pair cross: `dam_id` + `sire_id`; batch: `parent_ids` separated by `;` |
| Animals | tagged offspring | only if you tag |
| EBV | parent or family × trait × evaluation | your node's own EBVs. A new evaluation = new rows with its date; keep the old rows |

EBVs exported from your breeding software? Upload that table as a CSV instead of the tab ([standard tables](#standard-tables-instead-of-a-tab)).

## field/

**File:** `field_C1-<NODE>-breeding_<YYYYMMDD>.xlsx` — one per field day.

| Tab | One row per | Notes |
|---|---|---|
| Units | bag, basket or cage | only on the day it goes out; ID like `C1-VIMS-ATL-YRK-U045` (matches its label) |
| Counts | unit | live, dead and removed. They should add up to the last live count |
| Measurements | oyster measured | IDs are made for you |

## env/

**Files:** the logger files **exactly as your logger program exports them** (CSV or Excel), plus `env_C1-<NODE>-breeding_<YYYYMMDD>.xlsx` — one per download trip.

| Tab | One row per | Notes |
|---|---|---|
| Deployments | logger at a site | the logger file's name, and when it went in and came out of the water (readings outside that time are dropped). If the logger runs on UTC, write `UTC` in `logger_clock` |
| Handheld | visit with a meter (YSI, refractometer) | one column per measurement |
| Calibration | sensor × check | before/after deployment checks, `pass` = Y or N |

Readings are checked automatically (out of range, spikes, flat lines) and flagged in the report. The logger program's own files (`.hobo`) can't be read: export to CSV first (HOBOware: *File → Export Table Data*; HOBOconnect: *Export → CSV*; YSI KOR: *Data → Export*).

## priming/

**Files:** a priming workbook for each trial, `priming_C1-<NODE>-breeding_<trial ID>.xlsx`, and, if you keep your own records, those files **as they are**, with the trial ID at the start of the name.

Trial ID = your node + `PT` + a number: `VIMS-PT002` (next free number in the [ID log](../metadata/ID_LOG.md)).

| Tab | One row per | Notes |
|---|---|---|
| Trial | the trial | what it tests, the oysters, start and end dates, how you judge a dead oyster |
| Tanks | tank | the tank label **exactly as on your records** (`Tank 25`, `30-A`) and its target temperature |
| Tank days | tank × day | temperatures, in/out times, deaths. **Leave empty if your own records have them** |
| Daily log | day | feeding, samples, notes. **Leave empty if your own records have them** |
| Priming events | exposure of a conditioning tank | for the cycle's broodstock priming protocol |

**Your own records** — the robot reads:

- **Word daily logs** like the VIMS *Priming Temperature Test – Daily Log* ([blank form](templates/priming_daily_log_TEMPLATE.docx)): the date, each tank's temperature and time, when oysters went in and came out, initials, feeding, and the notes. One file per day: `VIMS-PT002_daily_log_20261201.docx`.
- **Spreadsheets with one row per tank per day** like the ARS data sheet: columns such as *Day, Date, Treatment/Tank, Temp Check 1, Temp Check 2, Mortality?, Notes*. Rows for days not recorded yet are skipped. Name it `ARS-PT002_data_sheet.xlsx`; when you add days, upload it again with the same name.

Fill in the Trial and Tanks tabs once; then each day just upload the day's log. The data report shows each tank's temperature against its target, hours in the tank and deaths.

---

## protocols/ (in your node's folder)

**Where:** `data/<NODE>/protocols/`, directly in your node's folder (not inside an experiment): protocols are used across cycles.

**What:** the protocols your node follows, in any format (Word, PDF, Excel, Markdown): priming, broodstock conditioning, spawning and crosses, field deployment and counts, logger deployment and calibration. Name each clearly, no spaces: `VIMS_broodstock_conditioning_protocol.pdf`. A new version: upload it with the same name, and write the version and date inside the document. Point to it from a priming trial by writing its file name in the Trial tab's `protocol` column. Each experiment's data report lists the node's protocols.

---

## Standard tables instead of a tab

Any tab can instead be uploaded as a CSV with exactly the data dictionary's columns (templates in [`templates/`](templates/), e.g. `ebv_TEMPLATE.csv`), in the same folder, named `<table>_C1-<NODE>-breeding_<YYYYMMDD>_v1.csv`. Dates in these files are `YYYY-MM-DD`. Useful for tables exported from your own database.

## IDs

| What | Looks like |
|---|---|
| Broodstock | `C1-VIMS-B0007` |
| Family | `C1-VIMS-F012` |
| Tagged oyster | `C1-ARS-F031-T0458` |
| Unit (bag, cage) | `C1-VIMS-ATL-YRK-U045` |
| Priming trial | `VIMS-PT002` |
| Logger or meter | `VIMS-HOBO03`, `VIMS-YSI01` |
| Site | `ATL-YRK` (from the shared site list; ask the coordinator to add one) |

Every series in use and its next free number: [ID log](../metadata/ID_LOG.md). Never reuse an ID.
