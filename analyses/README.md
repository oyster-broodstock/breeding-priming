# Analyses: your own scripts

This folder is for **extra analyses** anyone on the project writes: a figure for a talk, a question about one experiment, a comparison across nodes. Put any R code that is **not** part of the shared pipeline here.

[← Back to the main page](../README.md)

| Folder | What it is | Who changes it |
|---|---|---|
| `data/` | The uploads (`raw/`) and the standard tables built from them (`processed/`) | Uploaders and the pipeline |
| `pipeline/` | The **shared** code that checks, builds and reports on every experiment | Data manager only, through a reviewed pull request |
| `outputs/` | The pipeline's results: data reports, summary tables and figures. **Rewritten on every run** | The pipeline only |
| **`analyses/`** | **Your own scripts and their results.** They read `data/` and `outputs/` and change nothing else | Anyone |

```
analyses/
├── _template/analysis_TEMPLATE.Rmd     ← copy this to start
├── VIMS/C1-VIMS-breeding/              ← one folder per experiment (same ID as in data/)
│   ├── survival_vs_ebv.Rmd               your script
│   ├── survival_vs_ebv.md                its results page (made by Knit; readable on GitHub)
│   └── output/                           tables and figures your script saves
└── project/<topic>/                    ← analyses across experiments or nodes
```

## The rules

1. **Only read the data. Never change it.** If you find a mistake in the data, fix it the normal way ([upload guide §7](../docs/upload_guide.md#7-adding-more-later-and-fixing-mistakes)).
2. **Start from the standard tables** (`load_table()`, or `outputs/analysis/.../tables/`), not the workbooks: they are checked, and your numbers will match the data report.
3. **Keep each analysis together** in `analyses/<NODE>/<EXPERIMENT_ID>/` or `analyses/project/<topic>/`: the `.Rmd`, its results page and `output/`.
4. **R Markdown (`.Rmd`) with `output: github_document`**, so code, notes and results are one page anyone can read on GitHub.
5. **One analysis = one branch (`analysis/<EXPERIMENT_ID>-<topic>`) = one pull request.** Don't commit copies of data or files over about 50 MB.

## Which data to start from

| Where | What |
|---|---|
| `load_table("<table>")` | any dictionary table, every node: `broodstock`, `families`, `ebv`, `deployment_units`, `field_survival`, `measurements`, `env_timeseries`, `sensor_deployments`, `priming_tanks`, `priming_tank_days`, `priming_days` ... (columns typed, plus `node`, `experiment_id`, `source_file`) |
| `outputs/analysis/<NODE>/<EXP>/tables/` | per experiment: `survival_by_unit`, `survival_by_family`, `survival_by_treatment`, `growth_by_family`, `ebv_summary`, `env_summary`, `calibration`, `priming_tank_summary`, `priming_daily_log` ... |

Linking tables: a count's `unit_id` → `deployment_units` (site, family, priming treatment, gear, number stocked) → `families` (spawn date, parents) → `broodstock` and `ebv`. Environment: `env_timeseries` by `site_id` and time (UTC). QC flags: 1 pass · 2 not checked · 3 suspect · 4 fail · 9 missing; leave out 4 and 9 as the pipeline does. Column meanings: [data dictionary](../metadata/data_dictionary.csv).

## When the pipeline itself should change

If an analysis should be part of every report, or a pipeline step looks wrong, don't copy pipeline code here: tell the data manager, or open a separate pull request that changes `pipeline/` and says why.
