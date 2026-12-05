#!/usr/bin/env python3
"""Make the upload templates in docs/templates/ from the data dictionary.

    python3 pipeline/tools/make_templates.py

Writes:
  docs/templates/workbook_columns.csv          every tab and column of every workbook, and the dictionary field each
                                               fills. pipeline/build.Rmd reads this file, so it is the one place the
                                               workbook layout is defined.
  docs/templates/<kind>_TEMPLATE.xlsx          the four workbooks people fill in (breeding, field, env, priming),
                                               with a "Start here" tab, drop-down lists and a note on every column
  docs/templates/<table>_TEMPLATE.csv          one CSV per table, for nodes that upload standard tables instead
  docs/templates/experiment_README.md          (not rewritten if it exists)

Each tab is one dictionary table, with the dictionary's columns, except:
  - a datetime field X_datetime is typed as two columns, X_date (YYYYMMDD) and X_time (HH:MM local time); the pipeline
    joins them with the node's time zone;
  - dates are typed YYYYMMDD (Excel leaves 8 digits alone; it rewrites 2027-05-04);
  - restricted fields are left out (they are NA in this repo);
  - AUTO fields may be left empty: the pipeline fills them in (see AUTO below);
  - the env workbook's Deployments and Handheld tabs have their own columns (CUSTOM below).
Edit WORKBOOKS, AUTO or CUSTOM, then re-run this. Needs openpyxl.
"""
import csv
import os

from openpyxl import Workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "docs", "templates")

# workbook -> (raw/ subfolder, file name, what it is for, [(tab, table)])
WORKBOOKS = {
    "breeding": ("breeding", "breeding_<EXPERIMENT_ID>_v<n>.xlsx",
                 "Parents, crosses, tagged offspring and breeding values. One workbook per cycle: add rows as "
                 "the cycle goes on and upload the whole workbook again as the next version (_v2, _v3 ...).",
                 [("Broodstock", "broodstock"), ("Families", "families"), ("Animals", "animals"), ("EBV", "ebv")]),
    "field": ("field", "field_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx",
              "Field grow-out: the units (bags, baskets, cages) when they are deployed, then survival counts and "
              "growth measurements. One workbook per field day (date = the day in the field).",
              [("Units", "deployment_units"), ("Counts", "field_survival"), ("Measurements", "measurements")]),
    "env": ("env", "env_<EXPERIMENT_ID>_<YYYYMMDD>.xlsx",
            "Environment: which logger was where (with its exported file in the same folder), readings taken by hand, "
            "and sensor calibrations. One workbook per logger download trip (date = the day the loggers came out).",
            [("Deployments", "sensor_deployments"), ("Handheld", "env_timeseries"), ("Calibration", "sensor_calibration")]),
    "priming": ("priming", "priming_<EXPERIMENT_ID>_<trial_id>.xlsx",
                "One priming trial or test: what it is (Trial), its tanks and their target conditions (Tanks), and "
                "the priming exposures of conditioning tanks (Priming events). The daily records can go on the Tank days "
                "and Daily log tabs, or stay in your own daily log files (a Word daily log, a tank-day spreadsheet) "
                "uploaded next to this workbook with the trial ID at the start of their names.",
                [("Trial", "priming_trials"), ("Tanks", "priming_tanks"), ("Tank days", "priming_tank_days"),
                 ("Daily log", "priming_days"), ("Priming events", "priming_events")]),
}

# Fields people may leave empty; the pipeline fills them in
AUTO = {
    ("broodstock", "node"): "Leave empty: taken from the folder",
    ("broodstock", "cycle"): "Leave empty: taken from the experiment ID",
    ("measurements", "measurement_id"): "Leave empty: made from the unit (or animal), the date and the row order, "
                                        "e.g. C1-VIMS-ATL-YRK-U001-20271019-01",
    ("field_survival", "months_post_spawn"): "Leave empty: worked out from the family's spawn date",
    ("priming_tank_days", "day_number"): "Leave empty: worked out from the trial's start_date",
    ("priming_days", "day_number"): "Leave empty: worked out from the trial's start_date",
    ("priming_tank_days", "exposure_h"): "Leave empty: worked out from in_time and out_time",
}
AUTO_QC = "Leave empty if all is well (= 1, pass). 3 = suspect, 4 = fail (say why in notes)"

# Tabs whose columns are not one dictionary table's: (column, required, what to write, example, vocab)
CUSTOM = {
    "Deployments": [
        ("sensor_id", "yes", "Logger or sonde code, as registered in metadata/sensors.csv", "VIMS-HOBO03", None),
        ("site_id", "yes", "Site code (data/hub site list)", "ATL-HUN", None),
        ("depth_m", "yes", "Sensor depth, m", "1.0", None),
        ("deploy_date", "yes", "Day it went in the water, YYYYMMDD", "20270719", None),
        ("deploy_time", "yes", "Clock time it went in the water, HH:MM, local time (readings before this are dropped)", "10:00", None),
        ("retrieve_date", "cond", "Day it came out, YYYYMMDD (empty while it is still out)", "20270722", None),
        ("retrieve_time", "cond", "Clock time it came out, HH:MM, local time (readings after this are dropped)", "09:30", None),
        ("logger_file", "cond", "Name of the exported logger file you put in the same env/ folder (empty only while it is still out)", "VIMS-HOBO03_20270722.csv", None),
        ("logger_clock", "no", "Clock of the times in the logger file: local, UTC, or an offset like -04:00. Empty = "
                               "read from the file header, else local", "local", None),
        ("qc_flag", "no", AUTO_QC, "", "qc_flag"),
        ("notes", "no", "Anything else (fouling, logger found out of the water ...)", "", None),
    ],
    "Handheld": [
        ("date", "yes", "Day of the reading, YYYYMMDD", "20270719", None),
        ("time", "yes", "Clock time, HH:MM, local time", "10:15", None),
        ("site_id", "yes", "Site code", "ATL-YRK", None),
        ("sensor_id", "yes", "Meter code, as registered in metadata/sensors.csv (a refractometer is a meter too)", "VIMS-YSI01", None),
        ("depth_m", "yes", "Depth of the reading, m (0 = surface)", "0.5", None),
        ("temp_c", "no", "Water temperature, degC", "26.4", None),
        ("sal_psu", "no", "Salinity, PSU (ppt from a refractometer is fine)", "18.2", None),
        ("do_mg_l", "no", "Dissolved oxygen, mg/L", "6.8", None),
        ("do_pct_sat", "no", "Dissolved oxygen, % saturation", "92", None),
        ("ph_total", "no", "pH (total scale; say NBS in notes if NBS)", "7.9", None),
        ("chl_ug_l", "no", "Chlorophyll, ug/L", "", None),
        ("turb_fnu", "no", "Turbidity, FNU", "", None),
        ("notes", "no", "Anything else", "", None),
    ],
}

MUST = PatternFill("solid", fgColor="FFE699")      # yellow: fill in
COND = PatternFill("solid", fgColor="FCE4D6")      # orange: fill in when it applies
OPTIONAL = PatternFill("solid", fgColor="E7E6E6")  # grey: optional or filled in by the pipeline


def read(path):
    with open(path, encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h))


def letter(i):
    s = ""
    i += 1
    while i:
        i, r = divmod(i - 1, 26)
        s = chr(65 + r) + s
    return s


def help_text(f):
    what = f["description"]
    if f["unit"] and f["unit"] not in ("count",) and not f["unit"].startswith("see "):
        what += f", {f['unit']}"
    if f["type"] == "date":
        what += ". YYYYMMDD"
    if f["format"] == "HH:MM":
        what += ". HH:MM, 24 h, local time"
    if f["vocab"]:
        what += ". Pick from the list"
    if f["multivalue"] == "yes":
        what += " (several: separate with ;)"
    if f["notes"] and len(f["notes"]) < 160:
        what += f". {f['notes']}"
    return what


def table_columns(dd, table):
    """[(column, field, required, help, example, vocab)] for a tab that is one dictionary table"""
    out = []
    for f in [x for x in dd if x["table"] == table]:
        name, req = f["field"], f["required"]
        if f["access"] in ("restricted", "confidential"):
            continue
        ex = f["example"]
        if f["type"] == "date" and len(ex) == 10:
            ex = ex.replace("-", "")
        if f["type"] == "datetime":
            stem = name[:-len("_datetime")] if name.endswith("_datetime") else name
            d, t = (ex.split("T") + [""])[:2] if ex else ("", "")
            out.append((stem + "_date", name, req, f["description"] + ": the day, YYYYMMDD", d.replace("-", ""), ""))
            out.append((stem + "_time", name, req, f["description"] + ": clock time, HH:MM, local time", t[:5], ""))
            continue
        if (table, name) in AUTO:
            out.append((name, name, "auto", AUTO[(table, name)], ex, f["vocab"]))
        elif name == "qc_flag":
            out.append((name, name, "auto", AUTO_QC, "", "qc_flag"))
        else:
            out.append((name, name, req, help_text(f), ex, f["vocab"]))
    return out


def main():
    dd = read(os.path.join(ROOT, "metadata", "data_dictionary.csv"))
    vocab = {}
    for v in read(os.path.join(ROOT, "metadata", "vocab.csv")):
        vocab.setdefault(v["vocab"], []).append(v["value"])
    os.makedirs(OUT, exist_ok=True)

    spec = []   # workbook_columns.csv rows
    for kind, (folder, fname, about, tabs) in WORKBOOKS.items():
        for tab, table in tabs:
            if tab in CUSTOM:
                cols = [(c, c, r, w, e, v or "") for c, r, w, e, v in CUSTOM[tab]]
            else:
                cols = table_columns(dd, table)
            for i, (col, field, req, what, ex, voc) in enumerate(cols, 1):
                spec.append(dict(workbook=kind, folder=folder, tab=tab, table=table, order=i, column=col, field=field,
                                 required=req, vocab=voc, example=ex, help=what))
    with open(os.path.join(OUT, "workbook_columns.csv"), "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=list(spec[0].keys()), lineterminator="\n")
        w.writeheader()
        w.writerows(spec)

    for kind, (folder, fname, about, tabs) in WORKBOOKS.items():
        wb = Workbook()
        start = wb.active
        start.title = "Start here"
        lines = [
            (f"Oyster CAP breeding-priming: {kind} workbook", True),
            (about, False),
            (f"Save it as {fname} and upload it to data/<NODE>/<EXPERIMENT_ID>/raw/{folder}/", False),
            ("", False),
            ("1. Keep the tab names and column names. A tab you don't need can stay empty.", False),
            ("2. Yellow columns: fill in. Orange: fill in when it applies. Grey: optional, or filled in by the pipeline "
             "if left empty. Hover over a column name for help.", False),
            ("3. Dates are YYYYMMDD (e.g. 20270719): 8 digits, no dashes. Times are HH:MM, 24 h, local time. The date "
             "columns are already text, so Excel won't change them.", False),
            ("4. Numbers only in number columns: no units, no symbols. Leave a cell empty for not measured.", False),
            ("5. Codes (sites, priming treatments, gear ...) come from the drop-down lists. IDs follow "
             "metadata/ID_LOG.md (next free numbers are listed there).", False),
            ("6. To correct an uploaded workbook, upload the whole workbook again with _v2 (then _v3 ...) at the end "
             "of the name. Never edit an uploaded file.", False),
            ("", False),
            ("Help: docs/upload_guide.md (how to upload) and docs/data_types.md (every tab and column) in the breeding-priming repository.", False),
            ("", False),
            ("Every column", True),
        ]
        for r, (txt, bold) in enumerate(lines, 1):
            c = start.cell(row=r, column=1, value=txt)
            c.font = Font(bold=bold, size=14 if r == 1 else 11)
        r = len(lines) + 1
        for k, hdr in enumerate(["tab", "column", "fill in?", "what to write", "example"]):
            start.cell(row=r, column=k + 1, value=hdr).font = Font(bold=True)
        rows = [s for s in spec if s["workbook"] == kind]
        for s in rows:
            r += 1
            fill = {"yes": "yes", "cond": "when it applies", "auto": "optional (pipeline fills)", "no": "optional"}[s["required"]]
            for k, v in enumerate([s["tab"], s["column"], fill, s["help"], s["example"]]):
                c = start.cell(row=r, column=k + 1, value=v)
                if k == 2:
                    c.fill = {"yes": MUST, "cond": COND}.get(s["required"], OPTIONAL)
        for col, wdt in zip("ABCDE", [14, 24, 22, 100, 28]):
            start.column_dimensions[col].width = wdt

        lists = wb.create_sheet("lists")    # drop-down values (hidden)
        list_col = {}
        for tab, table in tabs:
            ws = wb.create_sheet(tab)
            cols = [s for s in rows if s["tab"] == tab]
            for j, s in enumerate(cols):
                c = ws.cell(row=1, column=j + 1, value=s["column"])
                c.font = Font(bold=True)
                c.fill = {"yes": MUST, "cond": COND}.get(s["required"], OPTIONAL)
                c.alignment = Alignment(horizontal="center")
                note = s["help"] + (f"\nExample: {s['example']}" if s["example"] else "")
                c.comment = Comment(note, "Oyster CAP", width=320, height=120)
                ws.column_dimensions[letter(j)].width = max(12, len(s["column"]) + 4)
                # text format: dates, times, IDs and codes stay as typed
                numeric = any(x["table"] == table and x["field"] == s["field"] and x["type"] in ("decimal", "integer")
                              for x in dd) and s["field"] != "qc_flag"
                if not numeric:
                    for row in range(2, 1001):
                        ws.cell(row=row, column=j + 1).number_format = "@"
                voc = s["vocab"]
                if voc and voc in vocab:
                    if voc not in list_col:
                        k = len(list_col)
                        list_col[voc] = letter(k)
                        lists.cell(row=1, column=k + 1, value=voc)
                        for i, v in enumerate(vocab[voc], 2):
                            lists.cell(row=i, column=k + 1, value=v).number_format = "@"
                    lc = list_col[voc]
                    dv = DataValidation(type="list", formula1=f"lists!${lc}$2:${lc}${len(vocab[voc]) + 1}",
                                        allow_blank=True, showErrorMessage=True, errorStyle="warning",
                                        error=f"Not in the list for {s['column']}", errorTitle=s["column"])
                    ws.add_data_validation(dv)
                    dv.add(f"{letter(j)}2:{letter(j)}1000")
            ws.freeze_panes = "A2"
            ws.sheet_properties.tabColor = "4472C4"
        lists.sheet_state = "hidden"
        wb.move_sheet("lists", offset=len(wb.sheetnames))
        wb.save(os.path.join(OUT, f"{kind}_TEMPLATE.xlsx"))

    # one CSV per table, for standard-table uploads (dictionary columns, in dictionary order)
    tables = sorted({s["table"] for s in spec if s["tab"] not in CUSTOM} | {"sites"})
    for t in tables:
        with open(os.path.join(OUT, f"{t}_TEMPLATE.csv"), "w", newline="", encoding="utf-8") as h:
            csv.writer(h, lineterminator="\n").writerow([x["field"] for x in dd if x["table"] == t])
    print(f"wrote {len(WORKBOOKS)} workbooks, {len(tables)} CSV templates and workbook_columns.csv ({len(spec)} columns) "
          f"to {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
