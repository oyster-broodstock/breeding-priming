# Upload guide

Everything happens on the GitHub website. Nothing to install, and you can't break anything: your files only join the shared data after the data manager approves them.

[← Back to the main page](../README.md)

## Once: get access

1. Make a free account at [github.com/signup](https://github.com/signup).
2. Send your username to the data manager. Accept the email invitation that comes back.

## Every time: upload

1. **Fill in the template** for your data and name the file as in the [main page's table](../README.md#which-folder-which-name). Dates are `YYYYMMDD` (e.g. `20271019`).
2. **Open your folder** on GitHub: [the repo](https://github.com/oyster-broodstock/breeding-priming) → `data` → your node → `C1-…-breeding` → `raw` → the folder (`breeding`, `field`, `env` or `priming`).
3. Click **Add file** (top right) → **Upload files**, and drag your file(s) in.
4. At the bottom, choose **Create a new branch for this commit and start a pull request** (any branch name is fine), then click **Propose changes**.
5. On the next page, write one line about what it is (e.g. *VIMS field counts 19 Oct*) and click **Create pull request**.

Done. Within a few minutes a robot posts a comment on that page.

> Uploading several files from the same day (e.g. logger files and the env workbook)? Drag them all in together in step 3. Files for two folders? Upload to the first folder as above, then see [adding a file to the same upload](#add-or-replace-a-file-in-your-upload).

## Read the robot's comment

- ✅ **Data check passed**: nothing to do. The data manager will review and merge it.
- ⚠️ **Passed, with warnings**: read them. Fix what you can, or reply in the comment box to say why it's fine (e.g. *the heater failed that day*).
- ❌ **Problems to fix**: each line says the file, the tab, the row and the column, and what's wrong. Fix it, then [upload the corrected file](#add-or-replace-a-file-in-your-upload).

A second robot adds a **data report** to your upload (survival, growth, environment and tank-temperature figures). Have a look: it's a quick way to spot a typo.

## If the robot finds a problem

Fix the file on your computer, **keep the same name**, and upload it again into your pull request:

### Add or replace a file in your upload

1. Open your pull request (it's in the **Pull requests** tab at the top of the repo).
2. Under its title, click the **blue branch name** (e.g. `ashuffmyer-patch-1`). You're now in your own copy.
3. Go to the folder → **Add file** → **Upload files** → drag the file in.
4. Leave **Commit directly to the … branch** selected and click **Commit changes**.

The robot checks again and posts a new comment.

**Common messages**

| The robot says | Do this |
|---|---|
| Date must be YYYYMMDD | Retype the date as 8 digits, e.g. `20271019` |
| Not in the list of allowed values | Use the drop-down list in that column |
| Required value is empty | Fill in that cell (yellow columns must be filled) |
| Not found in families (or broodstock, units …) | The ID doesn't exist yet: check for a typo, or upload the breeding workbook that defines it first |
| Tank not on the Tanks tab | Add the tank to the trial's Tanks tab, or make the label match your daily log |
| Start the file name with the trial ID | Rename your daily log, e.g. `VIMS-PT002_daily_log_20261201.docx` |
| Logger file … is not in raw/env/ | Upload the logger file to the same folder, spelled exactly as on the Deployments tab |
| Put this file in one of the upload folders / belongs in raw/… | Wrong folder: upload it to the folder named, then delete the misplaced copy (open it → **⋯** → **Delete file**) |
| Scans and photos … go on Drive | Only typed files can be read; keep scans on Drive |

Stuck? Post the link to your pull request in the project Slack channel.

## Rules worth knowing

- **One file, one name.** Don't change a file's name after uploading it.
- **Fixing something already merged:** upload the whole file again with `_v2` at the end (`field_C1-VIMS-breeding_20271019_v2.xlsx`). Never edit the old one.
- **The breeding workbook grows** over the cycle: add rows to your copy and upload it again as `_v2`, `_v3` …
- **New logger or meter?** Just use it; the robot will remind the data manager to register it.
- **New priming trial?** Its ID is your node + `PT` + the next number in the [ID log](../metadata/ID_LOG.md), e.g. `VIMS-PT003`.
- **Photos, scans, notebooks, `.hobo` files:** Drive, not GitHub.

What every tab and column of the workbooks means, how logger files and your own priming records are read: [what to upload](data_types.md).

---

## Other ways to upload

If you upload often or already use Git, these do the same as the website. Name your branch anything; open a pull request at the end.

- **GitHub Desktop:** clone `oyster-broodstock/breeding-priming` → **Current Branch → New Branch** → copy the files into the folder → **Commit** → **Push origin** → **Create Pull Request**. Before the next upload: switch to **main** and **Fetch/Pull origin**.
- **Terminal:**
  ```bash
  git switch main && git pull
  git switch -c upload-vims-field-20271019
  cp ~/Downloads/field_C1-VIMS-breeding_20271019.xlsx data/VIMS/C1-VIMS-breeding/raw/field/
  git add data && git commit -m "VIMS field 20271019" && git push -u origin HEAD
  ```
  then open the pull request from the link `git push` prints.
- **Check before uploading** (needs R): knit `pipeline/validate.Rmd` in RStudio; it runs the robot's checks on your computer.
