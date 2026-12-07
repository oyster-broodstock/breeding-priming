# Upload guide

How to add your files, in plain steps. You can't break anything: your files only join the shared data after the data manager approves them.

[← Back to the main page](../README.md)

**Contents:** [1. Once: get access](#1-once-get-access) · [2. Get your files ready](#2-get-your-files-ready) · [3. Upload: pick your way](#3-upload-pick-your-way) ([website](#3a-github-website) · [GitHub Desktop](#3b-github-desktop) · [terminal](#3c-terminal)) · [4. Read the robot's comment](#4-read-the-robots-comment) · [5. If the robot finds a problem](#5-if-the-robot-finds-a-problem) · [6. Rules worth knowing](#6-rules-worth-knowing)

---

## 1. Once: get access

1. Make a free account at [github.com/signup](https://github.com/signup).
2. Send your username to the data manager. Accept the email invitation that comes back.

How it works, in one paragraph: you never change the official copy of the data (`main`) directly. You put your files on a **branch** (your own working copy), open a **pull request** ("please add my files"), a robot **checks** them and **comments**, and the data manager **merges** them into `main`.

## 2. Get your files ready

- **Use the template** for your data if you can, and name the file as in the [main page's table](../README.md#which-folder-which-name). Dates are `YYYYMMDD` (e.g. `20271019`).
- **No template?** Your own file is fine for now: just pick the [right folder](../README.md#no-template-thats-ok-for-now) and give it a clear name with your node and the date.
- Your folder is `data/<your node>/C1-<your node>-breeding/raw/<folder>/`, where `<folder>` is `breeding`, `field`, `env` or `priming`.

## 3. Upload: pick your way

All three do the same thing. Pick one and follow only its section.

| Way | Install anything? | Best for |
|---|---|---|
| 🌐 **[GitHub website](#3a-github-website)** | No | Most people, and anyone new to GitHub |
| 🖥 **[GitHub Desktop](#3b-github-desktop)** | A free app | Frequent uploads; many files at once |
| ⌨️ **[Terminal](#3c-terminal)** | Git | People who already use the command line |

Whichever you choose: one upload = one branch = one pull request. Any branch name is fine (e.g. `vims-field-20271019`). Never work on `main`.

### 3a. GitHub website

1. **Open your folder** on GitHub: [the repo](https://github.com/oyster-broodstock/breeding-priming) → `data` → your node → `C1-…-breeding` → `raw` → the folder (`breeding`, `field`, `env` or `priming`).
2. Click **Add file** (top right) → **Upload files**, and drag your file(s) in. Several files for the same folder (e.g. logger files and the env workbook) can go in together.
3. At the bottom, choose **Create a new branch for this commit and start a pull request** (keep the suggested branch name or type your own), then click **Propose changes**.
4. On the next page, answer the three short questions and click **Create pull request**.

Files for a **second folder** in the same upload: open your pull request, click the **blue branch name** under its title, go to the other folder, **Add file → Upload files**, leave **Commit directly to the … branch** selected, and click **Commit changes**.

### 3b. GitHub Desktop

**Once:** install [GitHub Desktop](https://desktop.github.com) and sign in with your GitHub account. Then **File → Clone repository… → GitHub.com** → choose `oyster-broodstock/breeding-priming` → **Clone**. It lands in `Documents/GitHub/breeding-priming`, a normal folder on your computer.

**Every upload:**

1. Top bar: **Current Branch → main**, then click **Fetch origin** (and **Pull origin** if it appears), so you start from the latest data.
2. **Current Branch → New Branch**, type a name (e.g. `vims-field-20271019`) → **Create Branch** → **Publish branch**.
3. **Repository → Show in Finder** (Windows: **Show in Explorer**). Copy your files into `data/<NODE>/C1-<NODE>-breeding/raw/<folder>/`.
4. Back in GitHub Desktop, check the list under **Changes**: only your files should be there. Untick anything you didn't mean to add (e.g. `.DS_Store`, or `~$…` files Excel makes while a file is open).
5. Bottom left: write a short summary (e.g. `VIMS field 20271019`) → **Commit to <your branch>** → **Push origin**.
6. Click **Create Pull Request**. Your browser opens the pull request page: answer the three short questions and click **Create pull request**.

**After it's merged:** switch back to **main** and click **Fetch origin → Pull origin** before your next upload.

### 3c. Terminal

**Once:** `git clone https://github.com/oyster-broodstock/breeding-priming.git` (sign in to GitHub when asked, or use the [GitHub CLI](https://cli.github.com): `gh auth login`).

**Every upload:**

```bash
cd ~/Documents/GitHub/breeding-priming
git switch main && git pull                          # start from the latest data
git switch -c vims-field-20271019                    # your branch (any name)

cp ~/Downloads/field_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/field/

git status                                           # only your files should be listed
git add data/VIMS/C1-VIMS-breeding/raw
git commit -m "VIMS field 20271019"
git push -u origin HEAD
gh pr create --fill --base main                      # or open the link that git push prints
```

After it's merged: `git switch main && git pull` before your next upload.

**Check before uploading (optional, needs R):** in RStudio open `pipeline/validate.Rmd` and click **Knit**, or run `Rscript -e 'rmarkdown::render("pipeline/validate.Rmd", output_dir = "outputs/html")'`. It runs the robot's checks on your computer.

## 4. Read the robot's comment

Within a few minutes a robot posts a comment on your pull request (the **Conversation** tab):

- ✅ **Data check passed**: nothing to do. The data manager will review and merge it.
- ⚠️ **Passed, with warnings**: read them. Fix what you can, or reply in the comment box to say why it's fine (e.g. *the heater failed that day*). *"Not in a template format"* is just a reminder: nothing to fix.
- ❌ **Problems to fix**: each line says the file, the tab, the row and the column, and what's wrong. See [section 5](#5-if-the-robot-finds-a-problem).

A second robot adds a **data report** to your upload (survival, growth, environment and tank-temperature figures). Have a look: it's a quick way to spot a typo.

## 5. If the robot finds a problem

Fix the file on your computer, **keep the same name**, and put it on the same branch again. The robot checks again and posts a new comment.

- **Website:** open your pull request → click the **blue branch name** under its title → go to the folder → **Add file → Upload files** → drag the file in → leave **Commit directly to the … branch** selected → **Commit changes**.
- **GitHub Desktop:** make sure your branch is selected (**Current Branch**), click **Fetch origin → Pull origin** (the report robot adds files to your branch), replace the file in the folder, then **Commit** → **Push origin**.
- **Terminal:** `git pull`, replace the file, then `git add`, `git commit -m "fix"`, `git push`.

**Common messages**

| The robot says | Do this |
|---|---|
| Date must be YYYYMMDD | Retype the date as 8 digits, e.g. `20271019` |
| Not in the list of allowed values | Use the drop-down list in that column |
| Required value is empty | Fill in that cell (yellow columns must be filled) |
| Not found in families (or broodstock, units …) | The ID doesn't exist yet: check for a typo, or upload the breeding workbook that defines it first |
| Tank not on the Tanks tab | Add the tank to the trial's Tanks tab, or make the label match your daily log |
| Logger file … is not in raw/env/ | Upload the logger file to the same folder, spelled exactly as on the Deployments tab |
| Put this file in one of the upload folders / belongs in raw/… | Wrong folder: put it in the folder named, and delete the misplaced copy (website: open it → **⋯** → **Delete file**) |
| Photos and videos go on Drive | Put them on Drive and paste the link in your pull request |
| WARNING Not in a template format | Nothing to fix. The file is kept; it joins the shared tables once it's in a template |

Stuck? Post the link to your pull request in the project Slack channel.

## 6. Rules worth knowing

- **One file, one name.** To fix or add to a file, even one merged long ago, upload it again **with the same name**: it replaces the old one, and GitHub keeps every earlier version.
- **The breeding workbook grows** over the cycle: add rows to your copy and upload it again with the same name.
- **New logger or meter?** Just use it; the robot will remind the data manager to register it.
- **New priming trial?** Its ID is your node + `PT` + the next number in the [ID log](../metadata/ID_LOG.md), e.g. `VIMS-PT003`.
- **Photos and videos:** Drive, not GitHub. Other files (your own spreadsheets, Word logs, PDFs) are welcome here for now.

What every tab and column of the workbooks means, how logger files and your own priming records are read: [what to upload](data_types.md).
