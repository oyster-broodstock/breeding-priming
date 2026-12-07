# Upload guide

Step-by-step instructions for adding your data, written for people who have never used GitHub or any data system before. Follow the steps in order and do exactly what each one says. **You can't break anything:** your files only join the shared data after the data manager checks and approves them.

[← Back to the main page](../README.md)

**Contents**

1. [Once: get access](#1-once-get-access)
2. [How the folders are organized and named](#2-how-the-folders-are-organized-and-named)
3. [Get your files ready](#3-get-your-files-ready)
4. [Upload: pick one way](#4-upload-pick-one-way): [website](#4a-github-website-recommended) · [GitHub Desktop](#4b-github-desktop) · [terminal](#4c-terminal)
5. [Exact steps for each kind of data](#5-exact-steps-for-each-kind-of-data)
6. [Read the robot's comment](#6-read-the-robots-comment)
7. [If the robot finds a problem](#7-if-the-robot-finds-a-problem)
8. [Rules worth knowing](#8-rules-worth-knowing)

---

## 1. Once: get access

1. Go to [github.com/signup](https://github.com/signup) and make a free account (use your work email).
2. Email or Slack your GitHub **username** to the data manager.
3. You'll get an email invitation from GitHub. Click **View invitation**, then **Accept invitation**.
4. Bookmark the repository: **https://github.com/oyster-broodstock/breeding-priming**

**Five words you'll see** (you don't need to understand Git to use them):

| Word | What it means here |
|---|---|
| **Repository** (repo) | The shared project folder on GitHub, with every file and its full history |
| **main** | The official, checked copy of the data. You never change it directly |
| **Branch** | Your own temporary copy where your upload waits to be checked |
| **Pull request** (PR) | Your request to add your upload to `main`. The robot and the data manager look at it there |
| **Commit** | Saving your changes, with a short note of what they are |

## 2. How the folders are organized and named

All data live in the `data` folder. It is organized like a set of nested boxes:

```
data/                                   all the project's data
└── VIMS/                               1. your node: ARS, TAMU or VIMS
    ├── protocols/                         your node's protocols (Word, PDF …): see below
    └── C1-VIMS-breeding/               2. the experiment: cycle 1 of VIMS's breeding program
        ├── README.md                      a description of the experiment (the data manager writes it)
        ├── raw/                        3. what people upload: YOU PUT FILES HERE
        │   ├── breeding/               4. one folder per kind of data
        │   ├── field/
        │   ├── env/
        │   └── priming/
        └── processed/                     made by the robot from your files: never touch
```

(`data/hub/` holds the shared list of sites, kept by the Standardization Coordinator.)

**How to read the experiment name `C1-VIMS-breeding`:**

| Part | Means | Notes |
|---|---|---|
| `C1` | **Cycle 1**, i.e. year 1 of the project | Next year's data go in a new experiment, `C2-VIMS-breeding`, which the data manager sets up |
| `VIMS` | Your **node** | Always the same as the node folder it sits in |
| `breeding` | The node's **breeding program** for that cycle | Everything from the cycle goes here: broodstock, crosses, priming, field, environment |

So each node has one experiment folder per cycle. You never create or rename these folders: the data manager does.

**The four upload folders** (inside `raw/`):

| Folder | Put here |
|---|---|
| `breeding/` | Anything about the **parents and crosses**: broodstock lists, spawning and cross records, tagged offspring, EBVs |
| `field/` | Anything from the **grow-out sites**: bags/cages put out, gear, survival counts, shell lengths and weights |
| `env/` | **Site environment**: logger and sonde files, readings taken by hand (YSI, refractometer), sensor calibrations |
| `priming/` | **Priming trials**: tank set-ups and targets, daily logs (temperatures, oysters in/out, feeding), mortality, exposure records (the protocol itself goes in `protocols/`) |

**The `protocols` folder** sits directly in your node's folder (`data/VIMS/protocols/`), not inside an experiment, because a protocol is used across cycles. Put there the protocols your node follows: priming, broodstock conditioning, spawning and crosses, field deployment and counts, logger deployment and calibration … in any format (Word, PDF, Excel). Name each one clearly, no spaces: `VIMS_priming_temperature_test_protocol.docx`. To update a protocol, upload the new version with the same name (write the version and date inside the document).

**How to read a file name.** Template files are named from parts joined by `_` (underscore), with no spaces:

```
field_C1-VIMS-breeding_20271019.xlsx
│     │                │
│     │                └── the date: YYYYMMDD = year 2027, month 10, day 19 (19 October 2027)
│     └── the experiment it belongs to (same as its folder)
└── which template it is (breeding, field, env or priming)
```

| Template | File name | Example | One file per |
|---|---|---|---|
| breeding | `breeding_` + experiment | `breeding_C1-VIMS-breeding.xlsx` | cycle (keep adding rows to the same file) |
| field | `field_` + experiment + `_` + field day | `field_C1-VIMS-breeding_20271019.xlsx` | day in the field |
| env | `env_` + experiment + `_` + download day | `env_C1-VIMS-breeding_20271019.xlsx` | logger download trip |
| priming | `priming_` + experiment + `_` + trial ID | `priming_C1-VIMS-breeding_VIMS-PT002.xlsx` | priming trial |

- **Dates** are always 8 digits, `YYYYMMDD`: `20271019`, never `10/19/27` or `2027-10-19`.
- **Trial IDs** look like `VIMS-PT002`: your node, `PT` for *priming trial*, and a 3-digit number. The next free number is in the [ID log](../metadata/ID_LOG.md).
- **Your own priming records** (daily logs, data sheets) keep their own name but **start with the trial ID**: `VIMS-PT002_daily_log_20261201.docx`.
- **Logger files** keep the name your logger program gives them.
- **Your own files that aren't templates:** any clear name with your node, what it is and the date, no spaces: `VIMS_broodstock_list_20261207.xlsx`.

## 3. Get your files ready

Before you upload, check:

- [ ] I used the template if I could ([download templates](../README.md#upload-data-in-4-steps)). If not, my own file is fine for now.
- [ ] The file name follows [section 2](#2-how-the-folders-are-organized-and-named) (template files exactly; own files: clear, no spaces).
- [ ] I know which of the four folders it goes in.
- [ ] The file is saved and **closed** in Excel/Word.
- [ ] Photos and videos are on Drive, not in my upload.

## 4. Upload: pick one way

All three ways do exactly the same thing. **If you're not sure, use the website.**

| Way | Install anything? | Best for |
|---|---|---|
| 🌐 **[GitHub website](#4a-github-website-recommended)** | No | Everyone; the simplest |
| 🖥 **[GitHub Desktop](#4b-github-desktop)** | A free app | Uploading often or many files at once |
| ⌨️ **[Terminal](#4c-terminal)** | Git | People who already use the command line |

### 4a. GitHub website (recommended)

1. Open **https://github.com/oyster-broodstock/breeding-priming** and sign in (top right, **Sign in**).
2. Click your way to your upload folder, one folder name at a time: **`data`** → your node (e.g. **`VIMS`**) → your experiment (e.g. **`C1-VIMS-breeding`**) → **`raw`** → the folder (e.g. **`field`**). The path at the top of the page should now read `breeding-priming / data / VIMS / C1-VIMS-breeding / raw / field`.
3. Click the **Add file** button (top right, next to the green **Code** button) → **Upload files**.
4. Drag your file(s) from your computer into the box (or click **choose your files**). Wait until each file shows in the list below the box.
5. Scroll down to the **Commit changes** box:
   - In the first line, type what it is, e.g. `VIMS field counts 20271019`.
   - Select **Create a new branch for this commit and start a pull request**. Leave the branch name it suggests.
   - Click the green **Propose changes** button.
6. A page titled **Open a pull request** appears. In the big box, answer the three short questions (a few words each). Click the green **Create pull request** button.

✅ Done. Keep this page open (or bookmark it): within a few minutes the robot's comment appears at the bottom. Go to [section 6](#6-read-the-robots-comment).

**Files for a second folder in the same upload** (e.g. logger files in `env` after field data in `field`):

1. On your pull request page, find the line under the title that says *"… wants to merge 1 commit into `main` from `your-branch-name`"*. Click the **blue branch name**.
2. You're now in your own copy. Click your way to the second folder (step 2 above).
3. **Add file** → **Upload files** → drag the files in.
4. In **Commit changes**, leave **Commit directly to the `your-branch-name` branch** selected, and click **Commit changes**.

### 4b. GitHub Desktop

**Once: install and copy the repository to your computer**

1. Download GitHub Desktop from **https://desktop.github.com**, install it and open it.
2. Click **Sign in to GitHub.com** and sign in with your GitHub account. Click **Finish**.
3. In the top menu: **File** → **Clone repository…** → the **GitHub.com** tab → click **oyster-broodstock/breeding-priming** → **Clone**.
4. Wait until it finishes. The repository is now a normal folder on your computer: `Documents/GitHub/breeding-priming`.

**Every upload**

1. **Start from the latest data.** Top bar: click **Current Branch** → choose **main**. Then click **Fetch origin**; if the button changes to **Pull origin**, click it.
2. **Make your branch.** Click **Current Branch** → **New Branch**. Type a name with no spaces, e.g. `vims-field-20271019` → **Create Branch**. Then click **Publish branch** (top bar).
3. **Open the folder on your computer.** Top menu: **Repository** → **Show in Finder** (Windows: **Show in Explorer**).
4. **Copy your files in.** In that window, open `data` → your node → your experiment → `raw` → the folder (e.g. `field`), and copy your file(s) into it.
5. **Check the list.** Back in GitHub Desktop, the left panel (**Changes**) lists your files. Only your files should be ticked. Untick anything else, e.g. `.DS_Store` or a file starting with `~$` (Excel makes these while a file is open).
6. **Save (commit).** Bottom left, in **Summary**, type what it is, e.g. `VIMS field counts 20271019`. Click **Commit to vims-field-20271019**.
7. **Send it to GitHub.** Click **Push origin** (top bar).
8. **Open the pull request.** Click **Create Pull Request** (or **Preview Pull Request** → **Create pull request**). Your browser opens; answer the three short questions and click the green **Create pull request** button.

✅ Done. Go to [section 6](#6-read-the-robots-comment).

**After the data manager merges it:** click **Current Branch** → **main** → **Fetch origin** → **Pull origin**, so your next upload starts from the latest data.

### 4c. Terminal

**Once: set up**

1. Check that Git is installed: open **Terminal** (Mac) or **Git Bash** (Windows; install it from **https://git-scm.com** if needed) and type `git --version`. On a Mac, if it asks to install the developer tools, click **Install**.
2. Install the GitHub command-line tool from **https://cli.github.com**, then sign in:
   ```bash
   gh auth login        # choose: GitHub.com → HTTPS → Yes → Login with a web browser
   ```
3. Copy the repository to your computer:
   ```bash
   mkdir -p ~/Documents/GitHub && cd ~/Documents/GitHub
   gh repo clone oyster-broodstock/breeding-priming
   ```

**Every upload.** Copy these lines one at a time. Change the three things marked `← change`: the branch name, the file and the folder ([section 5](#5-exact-steps-for-each-kind-of-data) has the exact lines for each kind of data).

```bash
cd ~/Documents/GitHub/breeding-priming
git switch main                                   # start from the official copy
git pull                                          # get the latest data
git switch -c vims-field-20271019                 # ← change: a name for your upload, no spaces

cp ~/Downloads/field_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/field/   # ← change: your file and folder

git status                                        # check: only your file(s) listed in red
git add data/VIMS/C1-VIMS-breeding/raw/           # ← change: your node and experiment
git commit -m "VIMS field counts 20271019"        # ← change: what it is
git push -u origin HEAD                           # send it to GitHub
gh pr create --fill --base main                   # open the pull request
```

The last line prints a link: open it to see your pull request. ✅ Then go to [section 6](#6-read-the-robots-comment).

(On Windows, your Downloads folder in Git Bash is `/c/Users/<your name>/Downloads/`.)

**After the data manager merges it:** `git switch main && git pull`.

**Optional: check before uploading** (needs R and RStudio): open `pipeline/validate.Rmd` in RStudio and click **Knit**. It runs the robot's checks on your computer.

## 5. Exact steps for each kind of data

The examples use **VIMS** and cycle **C1**: put in your own node instead (`ARS` or `TAMU`). For each kind of data: what to upload, the folder to click through on the website, and the terminal lines (GitHub Desktop: copy the files into the same folder).

### Breeding: broodstock, families, tagged oysters, EBVs

- **Upload:** `breeding_C1-VIMS-breeding.xlsx` (the [breeding template](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/breeding_TEMPLATE.xlsx)). One file for the whole cycle: next time, add rows to the same file and upload it again with the **same name**.
- **Website:** `data` → `VIMS` → `C1-VIMS-breeding` → `raw` → `breeding` → **Add file** → **Upload files**
- **Terminal:**
  ```bash
  git switch main && git pull && git switch -c vims-breeding-20271207
  cp ~/Downloads/breeding_C1-VIMS-breeding.xlsx data/VIMS/C1-VIMS-breeding/raw/breeding/
  git add data/VIMS/C1-VIMS-breeding/raw/breeding/ && git commit -m "VIMS breeding workbook" && git push -u origin HEAD && gh pr create --fill --base main
  ```

### Field: bags/cages deployed, survival counts, shell measurements

- **Upload:** `field_C1-VIMS-breeding_20271019.xlsx` (the [field template](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/field_TEMPLATE.xlsx)), one per field day; the date is the day in the field.
- **Website:** `data` → `VIMS` → `C1-VIMS-breeding` → `raw` → `field` → **Add file** → **Upload files**
- **Terminal:**
  ```bash
  git switch main && git pull && git switch -c vims-field-20271019
  cp ~/Downloads/field_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/field/
  git add data/VIMS/C1-VIMS-breeding/raw/field/ && git commit -m "VIMS field 20271019" && git push -u origin HEAD && gh pr create --fill --base main
  ```

### Environment: logger files, readings by hand, calibrations

- **Upload, together:** the logger files exactly as your logger program exports them (CSV or Excel; names unchanged), **and** `env_C1-VIMS-breeding_20271019.xlsx` (the [env template](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/env_TEMPLATE.xlsx)), one per download trip, with a row on its Deployments tab for each logger file.
- **Website:** `data` → `VIMS` → `C1-VIMS-breeding` → `raw` → `env` → **Add file** → **Upload files** → drag in **all** the logger files and the env workbook at once.
- **Terminal:**
  ```bash
  git switch main && git pull && git switch -c vims-env-20271019
  cp ~/Downloads/VIMS-HOBO03_20271019.csv ~/Downloads/env_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/env/
  git add data/VIMS/C1-VIMS-breeding/raw/env/ && git commit -m "VIMS logger download 20271019" && git push -u origin HEAD && gh pr create --fill --base main
  ```

### Priming: a trial's workbook and your daily records

- **First upload of a trial:** `priming_C1-VIMS-breeding_VIMS-PT002.xlsx` (the [priming template](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/priming_TEMPLATE.xlsx)), with the **Trial** and **Tanks** tabs filled in (tank labels exactly as on your daily records). Get the trial number from the [ID log](../metadata/ID_LOG.md).
- **Then each day (or each week):** your own records, named with the trial ID first: Word daily logs (`VIMS-PT002_daily_log_20261201.docx`, the [Word form](https://github.com/oyster-broodstock/breeding-priming/raw/main/docs/templates/priming_daily_log_TEMPLATE.docx)) or your spreadsheet (`ARS-PT002_data_sheet.xlsx`; upload it again with the same name as days are added).
- **Website:** `data` → `VIMS` → `C1-VIMS-breeding` → `raw` → `priming` → **Add file** → **Upload files**
- **Terminal:**
  ```bash
  git switch main && git pull && git switch -c vims-priming-pt002-20261201
  cp ~/Downloads/priming_C1-VIMS-breeding_VIMS-PT002.xlsx ~/Downloads/VIMS-PT002_daily_log_20261201.docx data/VIMS/C1-VIMS-breeding/raw/priming/
  git add data/VIMS/C1-VIMS-breeding/raw/priming/ && git commit -m "VIMS-PT002 trial workbook and day 1 log" && git push -u origin HEAD && gh pr create --fill --base main
  ```

### Protocols

- **Upload:** your protocol document in any format (Word, PDF, Excel), named clearly with no spaces: `VIMS_priming_temperature_test_protocol.docx`. A new version: upload it again with the **same name**.
- **Website:** `data` → `VIMS` → `protocols` → **Add file** → **Upload files**
- **Terminal:**
  ```bash
  git switch main && git pull && git switch -c vims-protocol-priming
  cp ~/Downloads/VIMS_priming_temperature_test_protocol.docx data/VIMS/protocols/
  git add data/VIMS/protocols/ && git commit -m "VIMS priming temperature test protocol" && git push -u origin HEAD && gh pr create --fill --base main
  ```
- **Tip:** in a priming workbook's **Trial** tab, write the protocol's file name in the `protocol` column, so the trial points to the protocol it followed.

### Anything else, in your own format

- **Upload:** your own file (spreadsheet, Word document, PDF), with a clear name, no spaces: `VIMS_broodstock_list_20261207.xlsx`. Choose the folder with the table in [section 2](#2-how-the-folders-are-organized-and-named). The robot will add a reminder, *"not in a template format"*: nothing to fix.
- **Website:** the same clicks as above, ending in the folder that fits.
- **Terminal:** the same lines as above, with your file name and folder.

## 6. Read the robot's comment

Open your pull request (on the repository page, click the **Pull requests** tab, then your pull request). Within a few minutes a comment from **github-actions** appears at the bottom of the **Conversation** tab:

- ✅ **Data check passed**: nothing to do. The data manager will review and merge it. You'll get an email when it's merged.
- ⚠️ **Passed, with warnings**: read them. Fix what you can, or type a reply in the comment box at the bottom (e.g. *the heater failed that day*) and click **Comment**. *"Not in a template format"* is just a reminder: nothing to fix.
- ❌ **Problems to fix**: each line says the file, the tab, the row and the column, and what's wrong. Go to [section 7](#7-if-the-robot-finds-a-problem).

A second robot adds a **data report** to your upload (survival, growth, environment and tank-temperature figures). To see it: **Files changed** tab → find the file named `data_report_…md` → click **⋯** → **View file**. It's a quick way to spot a typo.

## 7. If the robot finds a problem

Fix the file **on your computer**, save it with the **same name**, and put it on the **same branch** again. Don't open a new pull request.

- **Website:**
  1. Open your pull request. Under its title, click the **blue branch name**.
  2. Click your way to the folder (as in [4a](#4a-github-website-recommended), step 2).
  3. **Add file** → **Upload files** → drag in the fixed file (same name: it replaces the old one).
  4. Leave **Commit directly to the `your-branch-name` branch** selected → **Commit changes**.
- **GitHub Desktop:**
  1. **Current Branch** → choose your upload's branch (not main).
  2. **Fetch origin** → **Pull origin** (the report robot adds files to your branch).
  3. Replace the file in the folder on your computer.
  4. **Commit to your-branch** → **Push origin**.
- **Terminal:**
  ```bash
  cd ~/Documents/GitHub/breeding-priming
  git switch vims-field-20271019      # ← change: your upload's branch
  git pull
  cp ~/Downloads/field_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/field/
  git add data/VIMS/C1-VIMS-breeding/raw/ && git commit -m "fix" && git push
  ```

The robot checks again by itself and posts a new comment (the old ones fold away).

**Common messages**

| The robot says | Do this |
|---|---|
| Date must be YYYYMMDD | Retype the date as 8 digits, e.g. `20271019` |
| Not in the list of allowed values | Use the drop-down list in that column |
| Required value is empty | Fill in that cell (yellow columns must be filled) |
| Not found in families (or broodstock, units …) | The ID doesn't exist yet: check for a typo, or upload the breeding workbook that defines it first |
| Tank not on the Tanks tab | Add the tank to the trial's Tanks tab, or make the label match your daily log |
| Logger file … is not in raw/env/ | Upload the logger file to the same folder, spelled exactly as on the Deployments tab |
| Put this file in one of the upload folders / belongs in raw/… | Wrong folder: put it in the folder named, and delete the misplaced copy (website: click the file → **⋯** (top right) → **Delete file** → **Commit changes**) |
| Photos and videos go on Drive | Put them on Drive and paste the link in your pull request |
| WARNING Not in a template format | Nothing to fix. The file is kept; it joins the shared tables once it's in a template |

Stuck? Post the link to your pull request (copy it from your browser's address bar) in the project Slack channel.

## 8. Rules worth knowing

- **One file, one name.** To fix or add to a file, even one merged long ago, upload it again **with the same name**: it replaces the old one, and GitHub keeps every earlier version.
- **Never create, rename or delete the node, experiment or protocols folders.** Ask the data manager.
- **One upload = one pull request.** Several files from the same day can go in one upload.
- **New logger or meter?** Just use it; the robot will remind the data manager to register it.
- **Photos and videos:** Drive, not GitHub. Other files (your own spreadsheets, Word logs, PDFs) are welcome here for now.

What every tab and column of the workbooks means, and how logger files and your own priming records are read: [what to upload](data_types.md).
