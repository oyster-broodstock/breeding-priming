# C1-HUB-sites

> **MOCK DATA.** Synthetic site list for testing. Replace with the real list.

The shared list of Oyster CAP sites (hatcheries, nurseries, field grow-out sites and lab challenge facilities), kept by the Standardization Coordinator. Every `site_id` used in any node's data must be in this list.

| | |
|---|---|
| **Experiment ID** | C1-HUB-sites |
| **Contact** | Standardization Coordinator (interim: Gavery) |
| **Status** | in_progress |

## Files

| folder | what is in it |
|---|---|
| `raw/sites/` | `sites_C1-HUB-sites_<YYYYMMDD>_v<n>.csv`: the newest version is the current list |
| `processed/` | the current list, copied by `pipeline/build.Rmd` |

Exact coordinates (`lat_dd`, `lon_dd`) and partner codes are restricted: they stay `NA` here and are kept on Drive. Public coordinates are rounded (`lat_public`, `lon_public`).

## Change log

- 20261204: mock site list moved into the experiment layout
