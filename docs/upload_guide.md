# Upload guide

How to add breeding, field, environmental, challenge and lab data to the repository, in plain steps. You can upload on the GitHub website (nothing to install), with the GitHub Desktop app, or from a terminal: [pick your way](#5-upload-pick-your-way).

[← Back to the main page](../README.md)

**Contents**

1. [One-time setup](#1-one-time-setup)
2. [Your experiment folder](#2-your-experiment-folder)
3. [What goes in each folder](#3-what-goes-in-each-folder)
4. [Fill in the workbooks](#4-fill-in-the-workbooks)
5. [Upload: pick your way](#5-upload-pick-your-way): [website](#5a-github-website) · [GitHub Desktop](#5b-github-desktop) · [terminal](#5c-terminal)
6. [If the check finds a problem](#6-if-the-check-finds-a-problem)
7. [Adding more later, and fixing mistakes](#7-adding-more-later-and-fixing-mistakes)
8. [Names and IDs](#8-names-and-ids)
9. [Quick reference](#9-quick-reference)

Appendices: [A. Standard tables instead of a workbook](#appendix-a-standard-tables-instead-of-a-workbook) · [B. Logger files](#appendix-b-logger-files) · [C. GitHub words](#appendix-c-github-words)

---

## 1. One-time setup

1. **Make a GitHub account** at [github.com/signup](https://github.com/signup), with your university email.
2. **Send your username to the lead data manager**, who adds you to the repo. Accept the email invitation.
3. **Bookmark the repo:** `https://github.com/oyster-broodstock/breeding-priming`.
4. **Choose how you'll upload** ([section 5](#5-upload-pick-your-way)) and do that way's one-time setup.

How it works, in one paragraph: the repo is a shared folder that keeps every version. You never change the official copy (`main`) directly. You put your files on a **branch** (your own working copy), open a **pull request** ("please add my files"), a robot **checks** the files and **comments** with anything to fix, another robot adds a **data report**, and the data manager **merges** them into `main`. Nothing you do on your branch can break anyone else's data.

## 2. Your experiment folder

Each node has **one experiment per breeding cycle**, e.g. `C1-VIMS-breeding`: everything from that cycle (broodstock, priming, crosses, field grow-out, loggers, challenges, samples) goes into its folder, all cycle long. A study run on its own (say a separate lab challenge with its own question) can get its own experiment, e.g. `C1-TAMU-heatchallenge`, with the same layout.

```
data/VIMS/C1-VIMS-breeding/
├── README.md                     what the experiment is (copy docs/templates/experiment_README.md)
├── raw/                          what people upload: never edited after it is merged
│   ├── breeding/                 parents, priming, crosses, tagged offspring, EBVs
│   ├── field/                    units deployed, survival counts, growth measurements
│   ├── env/                      logger files + where each logger was, readings by hand, calibrations
│   ├── challenge/                lab challenges
│   └── lab/                      tissue samples, disease qPCR
└── processed/                    the standard tables, written by the robot (don't touch)
```

`data/hub/C1-HUB-sites/` holds the shared **site list**, kept by the Standardization Coordinator. Every `site_id` you use must be in it: ask the coordinator to add a new site.

**A new experiment** needs two extra things in the same pull request:

- a `README.md` in the experiment folder, copied from the [experiment README template](templates/experiment_README.md);
- a row in [`metadata/experiments.csv`](../metadata/experiments.csv) (copy the last line and change it; write dates as `YYYYMMDD` so Excel can't change them):

  | Column | Example |
  |---|---|
  | `experiment_id`, `node`, `cycle` | `C1-VIMS-breeding`, `VIMS`, `C1` |
  | `title` | `Cycle 1 broodstock priming, crosses and field grow-out` |
  | `assays` | the tables it will have, separated by `;` (e.g. `broodstock;families;field_survival`) |
  | `start_date`, `end_date` | `20270301`, `NA` (while it's running) |
  | `status` | `in_progress` |
  | `contact_operator_id` | your operator code, e.g. `VIMS-OP02` |
  | `drive_folder`, `notes` | link to the Drive folder, or `NA` |

**A new logger, sonde or handheld meter** needs a row in [`metadata/sensors.csv`](../metadata/sensors.csv) (its code, node, type, make, model, serial and the parameters it measures), in the same pull request as its first readings.

## 3. What goes in each folder

| Folder | Upload | Name it | One per |
|---|---|---|---|
| `raw/breeding/` | the **breeding workbook**: tabs Broodstock, Priming, Families, Animals, EBV | `breeding_<EXPERIMENT_ID>_v<n>.xlsx` | experiment. It grows through the cycle: each time you add rows, upload the **whole** workbook again as the next version (`_v2`, `_v3` ...). The newest version is used |
| `raw/field/` | a **field workbook**: tabs Units, Counts, Measurements | `field_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx` | field day (the date is the day in the field). Units only on the day they're deployed (or changed) |
| `raw/env/` | the **logger files** exactly as exported, and an **env workbook**: tabs Deployments, Handheld, Calibration | logger files: `<sensor_id>_<YYYYMMDD>.csv` (date it came out); workbook: `env_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx` | logger download trip |
| `raw/challenge/` | a **challenge workbook**: tabs Trial, Checks | `challenge_<EXPERIMENT_ID>_<challenge_id>.xlsx` | lab challenge |
| `raw/lab/` | a **lab workbook**: tabs Samples, Disease qPCR | `lab_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx` | batch of samples or qPCR plates |

Download the templates: [breeding](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/breeding_TEMPLATE.xlsx) · [field](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/field_TEMPLATE.xlsx) · [env](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/env_TEMPLATE.xlsx) · [challenge](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/challenge_TEMPLATE.xlsx) · [lab](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/lab_TEMPLATE.xlsx).

If your node keeps a table in its own database or breeding software (EBVs exported by the genetic evaluation, samples from a LIMS), you can upload that table as a **standard CSV** instead of the workbook tab ([Appendix A](#appendix-a-standard-tables-instead-of-a-workbook)).

**Not in the repo:** photos, field notebook scans, logger launch files, PDFs, anything restricted (exact coordinates, partner names, storage locations). They go on Drive in `Oyster CAP/03_supporting_data/<NODE>/<EXPERIMENT_ID>/`; link the folder from the README.

## 4. Fill in the workbooks

Every template has a **Start here** tab with every column explained, and a note on each column name (hover over it).

- **Yellow** columns: fill in. **Orange**: fill in when it applies (e.g. `dam_id` for a pair cross). **Grey**: optional, or filled in by the robot if you leave it empty.
- **Dates** are `YYYYMMDD` (e.g. `20270719`): 8 digits, no dashes. The date columns are text, so Excel won't change them.
- **Times** are `HH:MM`, 24 h, **local time** (the robot converts them with your node's time zone, daylight saving included). A datetime in the dictionary (e.g. `start_datetime`) is typed as two columns, `start_date` and `start_time`.
- **Codes** (sites, priming treatments, gear, tissues ...) come from the drop-down lists. A code that isn't there yet: ask the data manager.
- **Numbers** only in number columns: no units, no `~`, no `<`. Leave a cell **empty** when something wasn't measured.
- **`qc_flag`**: leave it empty if all is well. `3` = suspect, `4` = fail; say why in `notes`.
- **IDs** follow the ID scheme ([section 8](#8-names-and-ids)); the [ID log](../metadata/ID_LOG.md) lists the next free number of each series.

What each tab holds, in short:

| Tab | One row per | Notes |
|---|---|---|
| Broodstock | parent oyster | `node` and `cycle` are filled in for you |
| Priming | exposure session of one conditioning tank | |
| Families | family (pair cross) or spawn batch | pair: `dam_id` + `sire_id`; batch or mass spawn: `parent_ids` separated by `;` |
| Animals | tagged offspring | only for tagged animals |
| EBV | parent or family × trait × evaluation | each node calculates its own EBVs. A new evaluation is **new rows** with its `evaluation_date`; keep the older rows |
| Units | bag, basket or cage | on the field day it is deployed |
| Counts | unit × field day | `months_post_spawn` is worked out from the family's spawn date if you leave it empty. Live + dead + removed should add up to the previous live count (or the number stocked) |
| Measurements | oyster measured | `measurement_id` is made for you (`<unit>-<date>-<nn>`) |
| Deployments | logger at a site for one stretch | the `logger_file` you put in the same `env/` folder, and the times it went in and came out: readings outside that window (on the boat, in the lab) are dropped |
| Handheld | visit with a meter (YSI, refractometer ...) | one column per parameter |
| Calibration | sensor × parameter × check | pre- and post-deployment checks; `pass` is `Y` or `N` |
| Trial / Checks | challenge / tank × family × check | |
| Samples / Disease qPCR | tissue sample / sample × pathogen | |

## 5. Upload: pick your way

All three ways do the same thing. Pick the one you're comfortable with and follow only its section:

| Way | Install anything? | Best for | Instructions |
|---|---|---|---|
| 🌐 **GitHub website** | No | Occasional uploads; anyone new to GitHub | [5a. GitHub website](#5a-github-website) |
| 🖥 **GitHub Desktop** | Yes, a free app | Frequent uploads; people who also run the R notebooks | [5b. GitHub Desktop](#5b-github-desktop) |
| ⌨️ **Terminal** (`git`) | Git | People who use the command line | [5c. Terminal](#5c-terminal) |

Whichever way: one upload = one branch = one pull request, the branch is named `upload/<EXPERIMENT_ID>-<what>-<YYYYMMDD>` (e.g. `upload/C1-VIMS-breeding-field-20271019`), and you never work on `main`. Then continue with [5d](#5d-after-the-pull-request-is-open).

### 5a. GitHub website

Nothing to install.

1. **Go to the upload folder** on GitHub: the repo → `data` → your node → your experiment → `raw` → the folder (e.g. `field`).
   - **New experiment:** stay in the node folder. On your computer, make a folder named with the experiment ID, holding the `README.md` and a `raw` folder with the upload folders inside; drag in that whole folder.
2. **Add file → Upload files**, and drag in your files. Check the paths look like `data/VIMS/C1-VIMS-breeding/raw/field/…`. At most 100 files at a time.
3. Under **Commit changes**: write `C1-VIMS-breeding field 20271019`, choose **Create a new branch for this commit and start a pull request**, name the branch `upload/C1-VIMS-breeding-field-20271019`, and click **Propose changes**. The pull request form opens ([5d](#5d-after-the-pull-request-is-open)).
4. **Files for another folder in the same upload** (e.g. the logger files and env workbook from the same trip): switch the branch menu (top left of the file list) to your `upload/…` branch, go to that folder, **Add file → Upload files**, and choose **Commit directly to the `upload/…` branch**.
5. **A new experiment or sensor:** on your branch, open [`metadata/experiments.csv`](../metadata/experiments.csv) or [`metadata/sensors.csv`](../metadata/sensors.csv), click the pencil ✎, add the row, then **Commit changes… → Commit directly to the `upload/…` branch**.

### 5b. GitHub Desktop

**Once:** install [GitHub Desktop](https://desktop.github.com) and sign in. Then **File → Clone repository… → GitHub.com** → `oyster-broodstock/breeding-priming` → **Clone**. It lands in `Documents/GitHub/breeding-priming`, a normal folder.

For each upload:

1. **Current Branch** → **main** → **Fetch origin**; click **Pull origin** if it appears.
2. **Current Branch → New Branch**: `upload/<EXPERIMENT_ID>-<what>-<YYYYMMDD>` → **Create Branch** → **Publish branch**.
3. **Repository → Show in Finder** (Windows: **Show in Explorer**). Copy your files into `data/<NODE>/<EXPERIMENT_ID>/raw/<folder>/`. Add rows to `metadata/experiments.csv` or `metadata/sensors.csv` in a text editor if needed.
4. Back in GitHub Desktop, check every path under **Changes**; untick anything you didn't mean to add (`.DS_Store`, `~$…` Excel lock files).
5. Bottom left: a summary (`C1-VIMS-breeding field 20271019`) → **Commit to upload/…** → **Push origin**.
6. **Create Pull Request**: the form opens in your browser ([5d](#5d-after-the-pull-request-is-open)).
7. The report robot adds a commit to your branch: **Fetch origin → Pull origin** before changing anything else. After merging: switch to **main**, pull, and delete the old branch.

To check before opening the pull request, open `pipeline/validate.Rmd` in RStudio and click **Knit**: the same checks as the robot.

### 5c. Terminal

```bash
cd ~/Documents/GitHub/breeding-priming
git switch main && git pull
git switch -c upload/C1-VIMS-breeding-env-20271019

cp ~/Downloads/VIMS-HOBO03_20271019.csv ~/Desktop/env_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/env/

git status                                           # only your files
git add data/VIMS/C1-VIMS-breeding metadata/sensors.csv
git commit -m "C1-VIMS-breeding logger download 20271019"
git push -u origin upload/C1-VIMS-breeding-env-20271019
gh pr create --fill --base main                      # or follow the link git push prints
```

To check locally first: `Rscript -e 'rmarkdown::render("pipeline/validate.Rmd", output_dir = "outputs/html")'`, then open `outputs/html/validate.html`.

### 5d. After the pull request is open

1. **Title:** `<EXPERIMENT_ID> <what> <date>`, e.g. `C1-VIMS-breeding field counts 20271019`. **Description:** answer the few questions already there. **Create pull request**, and post its link in the project Slack channel.
2. **Read the robot's comment.** Within a few minutes the **Validate data** check comments in the **Conversation** tab: ✅ all good, ⚠️ passed with warnings to read, or ❌ problems to fix ([section 6](#6-if-the-check-finds-a-problem)). Every push gets a new comment; the older ones are collapsed.
3. **Look at your data report.** The **Experiment reports** check adds `data_report_<EXPERIMENT_ID>_<date>.md` to the branch (**Files changed** tab → the file → **⋯ → View file**). Check the survival and growth figures, the environment plot (red crosses are readings the automatic checks flagged), the quality-flag table and any units missing a count.
4. **The data manager reviews and merges.** Once merged, your data are part of the official dataset.

### 5e. Fixing files on your branch

Until the pull request is merged you can replace **your own new files**: fix the file and keep the **same name**, then upload it again to the same branch (website: switch the branch menu to your branch first; Desktop: pull, replace, commit, push; terminal: `git pull`, replace, `git add`, `git commit`, `git push`). The check reruns by itself.

## 6. If the check finds a problem

The robot's comment lists every problem: the file (for a workbook, its **tab**), the **Excel row** and the **column**, and what's wrong.

```
❌ Data check: 2 problems to fix before this can be merged

| | File and place                                                      | What's wrong                                        |
| 1 | field_C1-VIMS-breeding_20271019.xlsx, tab Counts row 2 column n_live | More live oysters than at the previous count (or than were stocked) |
| 2 | env_C1-VIMS-breeding_20271019.xlsx, tab Deployments row 3 column logger_file | Logger file 'VIMS-HOBO3_20271019.csv' is not in raw/env/ ... |
```

- **Errors** (❌) stop the merge: fix the file and upload it again to the same branch with the same name ([5e](#5e-fixing-files-on-your-branch)).
- **Warnings** (⚠️) don't stop the merge, but read them; explain anything expected in the pull request description.
- **A warning you know about and won't fix:** the data manager can add it to [`metadata/known_warnings.csv`](../metadata/known_warnings.csv) (file, a piece of the message, reason, initials, date). Errors can't be accepted this way.
- **"Errors elsewhere in the repo"** are about files your pull request doesn't touch: post the link in Slack.

**Common messages:**

| The comment says | Fix |
|---|---|
| `Date must be YYYYMMDD` | Retype the date as 8 digits, e.g. `20271019`. If Excel turned it into `10/19/27`, set the column to Text first |
| `Needs a real day (YYYYMMDD) and a clock time (HH:MM, 24 h)` | Fill in both columns of the pair (e.g. `start_date` and `start_time`) |
| `Not in the list of allowed values` | Use the drop-down list. A new code: ask the data manager |
| `Does not match the ID scheme` | Check the ID against [section 8](#8-names-and-ids) and the [ID log](../metadata/ID_LOG.md) |
| `The ID is another node's` | An ID with another node's code (copy-paste slip) |
| `Not found in families.family_id` (or broodstock, units, samples ...) | The ID isn't in any uploaded table. Upload the table that defines it (e.g. the breeding workbook before the units), or fix the typo |
| `Not found in sites.site_id` | Ask the coordinator to add the site to the site list |
| `Not found in sensors.sensor_id` | Add the sensor to `metadata/sensors.csv` in the same pull request |
| `Required column(s) missing from this tab` | Copy the header row back in from the template |
| `More live oysters than at the previous count` | Check the count; a recount or a mistake in the earlier file is fixed with a `_v2` of that file ([section 7](#7-adding-more-later-and-fixing-mistakes)) |
| WARNING `doesn't add up to the previous live count` | Live + dead + removed should equal the previous live count for a full count. Fix it, or explain (oysters lost, gaps) |
| `Left empty, and it can't be worked out` (`months_post_spawn`, `measurement_id`) | The unit must be on a Units tab and its family's spawn date known; or fill the value in |
| `Logger file '…' is not in raw/env/` | Upload the logger file to the same `env/` folder, with exactly the name on the Deployments tab (extension included) |
| `None of the readings … fall between the deploy and retrieve times` | Check the dates and times on the Deployments tab, and `logger_clock` (the logger may run on UTC) |
| WARNING `doesn't say which clock its times are in` | Write `local`, `UTC` or the offset (e.g. `-04:00`) in `logger_clock` |
| WARNING `More than 10% of this logger's readings failed the automatic checks` | Look at the environment figure in the report; a fouled or out-of-water logger gets `qc_flag` 3 or 4 on its Deployments row |
| WARNING `No calibration of this sensor within 30 days` | Add the calibration to the Calibration tab, or explain |
| `This is the logger program's own file` | Export it as CSV ([Appendix B](#appendix-b-logger-files)) |
| `belongs in raw/<folder>/` / `Put this file in one of the upload folders` | Move the file to the right folder |
| `Committed raw file was modified` | You changed a merged file. Undo it and upload a `_v2` instead ([section 7](#7-adding-more-later-and-fixing-mistakes)) |
| `The same record (…) is in more than one file` | A correction must be the next version of the **same** file, not a second file with the same rows |

If the comment says **the pipeline tests failed**, the problem is in the code, not your data: post the link in Slack.

## 7. Adding more later, and fixing mistakes

Merged files in `raw/` are **never edited**, so there's always a record of what was submitted.

- **The breeding workbook** grows through the cycle: add the new rows to your copy and upload the whole workbook as the next version (`breeding_C1-VIMS-breeding_v3.xlsx`). The newest version replaces the older ones.
- **A new field day or logger download:** a new workbook with that day's date.
- **A mistake in a merged workbook or table:** upload a **complete** corrected copy with the next version on the end (`field_C1-VIMS-breeding_20271019_v2.xlsx`, `samples_C1-VIMS-breeding_20271019_v2.csv`) on a new branch (e.g. `fix/C1-VIMS-breeding-counts`). Say in the pull request what changed, and add a line to the README's change log.
- **A wrong logger file:** upload the correct export with a new name, and a new version of the env workbook naming it.

## 8. Names and IDs

| What | Pattern | Example |
|---|---|---|
| Experiment | `C<cycle>-<NODE>-<shortname>` | `C1-VIMS-breeding` |
| Broodstock | `C<cycle>-<NODE>-B####` | `C1-VIMS-B0007` |
| Family (or batch) | `C<cycle>-<NODE>-F###` | `C1-VIMS-F012` |
| Tagged animal | `<family_id>-T####` | `C1-ARS-F031-T0458` |
| Unit (bag, basket, cage) | `C<cycle>-<NODE>-<site_id>-U###` (the physical label must match) | `C1-VIMS-ATL-YRK-U045` |
| Sample | `C<cycle>-<NODE>-S#####` (pre-printed labels) | `C1-VIMS-S00412` |
| Priming event | `<NODE>-PE####` | `VIMS-PE0012` |
| Challenge | `<NODE>-CH###` | `TAMU-CH002` |
| Sensor or meter | `<NODE>-<TYPE>##`, registered in `metadata/sensors.csv` | `VIMS-HOBO03`, `VIMS-YSI01` |
| Site | `<REGION>-<SITE3>`, from the hub site list | `ATL-YRK` |
| People | operator code | `VIMS-OP02` |
| Measurement | made for you: `<unit or animal>-<YYYYMMDD>-<nn>` | `C1-VIMS-ATL-YRK-U001-20271019-01` |

The [ID log](../metadata/ID_LOG.md) lists every series in use and its next free number. Never reuse an ID, even for a lost unit or a dead animal. All patterns: [`metadata/id_scheme.csv`](../metadata/id_scheme.csv).

## 9. Quick reference

| | |
|---|---|
| Where files go | `data/<NODE>/<EXPERIMENT_ID>/raw/<breeding · field · env · challenge · lab>/` |
| Workbooks | `breeding_<EXP>_v<n>.xlsx` · `field_<EXP>_<YYYYMMDD>.xlsx` · `env_<EXP>_<YYYYMMDD>.xlsx` · `challenge_<EXP>_<challenge_id>.xlsx` · `lab_<EXP>_<YYYYMMDD>.xlsx` |
| Logger files | as exported (CSV), in `env/`, named on the Deployments tab |
| Dates / times | `YYYYMMDD` / `HH:MM` local |
| QC flags | empty or `1` pass · `2` not checked · `3` suspect · `4` fail · `9` missing (3 and 4 need a reason) |
| Correction after merge | the whole file again as the next version (`_v2`); never edit v1 |
| Branch | `upload/<EXPERIMENT_ID>-<what>-<YYYYMMDD>` |
| Problems | the robot's comment in the pull request's **Conversation** tab |
| Help | project Slack channel, with your pull request link |

---

## Appendix A. Standard tables instead of a workbook

Any tab can instead be uploaded as a **standard table**: a CSV with exactly the data dictionary's columns, in the same upload folder as its workbook. This suits tables that come out of your own database or software (EBVs from the genetic evaluation, sample lists from a LIMS, qPCR results).

- Start from the table's template in [`docs/templates/`](templates/) (e.g. [`ebv_TEMPLATE.csv`](templates/ebv_TEMPLATE.csv)); keep its columns exactly, in order.
- Name it `{table}_{EXPERIMENT_ID}_{YYYYMMDD}_v1.csv`, e.g. `ebv_C1-VIMS-breeding_20270501_v1.csv` in `raw/breeding/`.
- Dates `YYYY-MM-DD`; datetimes with the UTC offset (`2027-03-15T09:00:00-04:00`); `TRUE`/`FALSE`; codes from [`vocab.csv`](../metadata/vocab.csv) copied exactly; `NA` or empty for not measured.
- Save as **CSV UTF-8**.

| Folder | Tables |
|---|---|
| `breeding/` | `broodstock`, `priming_events`, `families`, `animals`, `ebv` |
| `field/` | `deployment_units`, `field_survival`, `measurements` |
| `env/` | `env_timeseries`, `sensor_calibration` |
| `challenge/` | `challenge_trials`, `challenge_checks` |
| `lab/` | `samples`, `disease_qpcr`, `physiology`, `gene_expression_qpcr`, `molecular_libraries`, `genotype_manifest` |

## Appendix B. Logger files

Upload logger files **exactly as the logger's program exports them**, as CSV (or Excel). The robot reads Onset HOBOware and HOBOconnect, YSI KOR (EXO) and any table with a date/time column and one column per parameter; it skips the title lines, finds the columns, converts °F and feet, and converts the times to UTC.

- **HOBOware:** open the file → **File → Export Table Data** → CSV. **HOBOconnect:** the logger → **⋯ → Export** → CSV. **YSI KOR:** **Data → Export** → CSV. Other programs: any CSV with a date/time column.
- The program's own files (`.hobo`, `.dtf`, `.xle`, `.bin`) can't be read: keep them on Drive.
- **Clock:** HOBO exports say which clock they use (`GMT-04:00` in the header). Otherwise write it on the Deployments tab in `logger_clock`: `local`, `UTC` or an offset like `-04:00`.
- **One file per logger per download**, named `<sensor_id>_<YYYYMMDD>.csv` (the day it came out). Files over 50 MB: split the download, or ask the data manager.
- Each reading is checked automatically (range, spikes, flat lines) and gets `qartod_flag` 1, 3 or 4; flagged readings are kept and marked in the report.

To see what the robot reads in a new logger's file before uploading, knit `pipeline/loggers.Rmd` with the `files` parameter set to the file.

## Appendix C. GitHub words

| Word | Means |
|---|---|
| Repository (repo) | The project folder on GitHub, with its full history |
| `main` | The official, reviewed copy |
| Branch | Your own working copy |
| Commit | Saving a set of changes with a short note |
| Pull request | A request to add your branch to `main`; the checks and review happen there |
| Check | An automatic test on every pull request (✓ / ✗); *Validate data* also comments with what it found |
| Merge | Accepting a pull request |
