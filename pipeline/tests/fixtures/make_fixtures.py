#!/usr/bin/env python3
"""Make the test fixtures in pipeline/tests/fixtures/ (run from anywhere; needs openpyxl and python-docx).

  loggers/   exports in the formats the logger reader must understand, each with a known answer
  records/   priming records (Word daily log, tank-day CSV) with known answers
  broken/    files laid over a copy of the repo's data/ by test_pipeline.Rmd, each with one known mistake
"""
import os
import shutil
import docx
from openpyxl import Workbook, load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
L = os.path.join(HERE, "loggers")
B = os.path.join(HERE, "broken")
R = os.path.join(HERE, "records")
shutil.rmtree(R, ignore_errors=True)
os.makedirs(R)
shutil.rmtree(L, ignore_errors=True)
shutil.rmtree(B, ignore_errors=True)
os.makedirs(L)

# HOBOconnect: clock in the column name as a zone abbreviation, temperature in deg F
with open(os.path.join(L, "hoboconnect_PDT_degF.csv"), "w", encoding="utf-8", newline="") as h:
    h.write('"#","Date-Time (PDT)","Temperature (°F)"\r\n')
    for i, (t, f) in enumerate([("07/19/2027 09:00:00", "68.0"), ("07/19/2027 09:15:00", "68.9"), ("07/19/2027 09:30:00", "69.8")], 1):
        h.write(f'{i},"{t}",{f}\r\n')
# answer: 3 readings, first 2027-07-19T16:00:00Z, 20.0 C

# European spreadsheet export: semicolons, decimal commas, ISO time, clock given as UTC in the env workbook
with open(os.path.join(L, "semicolon_decimal_comma.csv"), "w", encoding="utf-8", newline="") as h:
    h.write("Logger;SN 123\n\nTimestamp;Temp (°C);Salinity (psu);Battery (V)\n")
    h.write("2027-07-19 09:00;21,5;30,1;3,6\n2027-07-19 10:00;21,7;30,0;3,6\n")
# answer with clock UTC: 2 times, temp 21.5 and 21.7, sal 30.1, battery skipped

# Excel export: date and time in separate columns, Excel day numbers, depth in feet
wb = Workbook(); ws = wb.active
ws.append(["Sonde export"]); ws.append([])
ws.append(["Date", "Time", "Depth (ft)", "ODO (mg/L)", "ODO (% sat)", "pH"])
for k in range(3):
    ws.append([46587 + 0, 0.375 + k / 24, 3.28084, 7.0 + k, 90 + k, 7.9])   # 46587 = 2027-07-19; 09:00, 10:00, 11:00
wb.save(os.path.join(L, "excel_serial_feet.xlsx"))
# answer with clock -04:00: first time 2027-07-19T13:00:00Z, depth 1.0 m, do_mg_l 7, do_pct_sat 90

with open(os.path.join(L, "not_a_logger.csv"), "w") as h:
    h.write("a,b,c\n1,2,3\n")

# ---- priming records
FORM = os.path.join(ROOT, "docs", "templates", "priming_daily_log_TEMPLATE.docx")


def set_cell(cell, text):
    if not text:
        return
    p = cell.paragraphs[0]
    for r in p.runs[1:]:
        r._r.getparent().remove(r._r)
    if p.runs:
        p.runs[0].text = text
    else:
        p.add_run(text)


def daily_log(out, date, temps, hand, feed, notes, rename=None):
    d = docx.Document(FORM)
    for p in d.paragraphs:
        if p.text.strip().startswith("Date:"):
            for r in p.runs[1:]:
                r._r.getparent().remove(r._r)
            p.runs[0].text = "Date: " + date
    for row in d.tables[0].rows[1:]:
        t = row.cells[0].text.strip()
        if rename and t in rename:
            set_cell(row.cells[0], rename[t]); t = rename[t]
        for c, v in zip(row.cells[1:4], temps.get(t, ())):
            set_cell(c, v)
    for row in d.tables[1].rows[1:]:
        t = row.cells[0].text.strip()
        if rename and t in rename:
            set_cell(row.cells[0], rename[t]); t = rename[t]
        for c, v in zip(row.cells[1:5], hand.get(t, ())):
            set_cell(c, v)
    for row, v in zip(d.tables[2].rows, feed):
        set_cell(row.cells[1], v)
    if notes:
        d.add_paragraph(notes)
    d.save(out)


# a filled day, written the way people write: 8:50am, 12:10 pm, a long date
daily_log(os.path.join(R, "daily_log_filled.docx"), "December 2, 2026",
          {"Tank 25": ("25.2", "8:45", "AH"), "Tank 30": ("30.1 C", "8:47", ""), "Tank 35": ("34.6", "8:50am", "")},
          {"Tank 25": ("9:00", "AH", "12:00", "JS"), "Tank 30": ("9:05", "", "12:05", ""), "Tank 35": ("9:10", "", "12:10 pm", "")},
          ("1:00 PM", "2 L Shellfish Diet 1800", "3:00 PM"), "Two oysters gaping in Tank 35; 3 gill samples taken from Tank 35.")
# answer: 3 tanks, 2026-12-02, 35 at 08:50, out 12:10, exposure 3 h, initials AH;JS on every tank (merged Initials box), fed 13:00
# the Date line left empty, but the date in the file name
daily_log(os.path.join(R, "daily_log_20261203_nodate.docx"), "", {"Tank 25": ("25.0", "9:00", "AH")}, {}, ("", "", ""), "")
# a tank-day CSV with other column names, lower-case tank labels and counts of dead oysters
with open(os.path.join(R, "tank_days_other_names.csv"), "w", newline="") as h:
    h.write("Day,Date,Tank,Temp (C),Time,Salinity,Dead,Initials,Comments\n")
    h.write("1,12/01/2026,tank 25,24.9,0915,20.1,0,AH,\n1,12/01/2026,tank 30,30.2,9:20,20.0,2,AH,two gaping\n2,12/02/2026,tank 25,,,,,,\n")
# answer: 2 rows (day 2 is empty), 09:15, n_dead 0 and 2

# ---- broken uploads, laid over data/VIMS/C1-VIMS-breeding/
src = os.path.join(ROOT, "data", "VIMS", "C1-VIMS-breeding", "raw")
dst = os.path.join(B, "VIMS", "C1-VIMS-breeding", "raw")
for sub in ["field", "env", "breeding", "priming"]:
    os.makedirs(os.path.join(dst, sub))
wb = load_workbook(os.path.join(src, "field", "field_C1-VIMS-breeding_20271019.xlsx"))
wb["Counts"]["D2"] = 999                       # n_live up from the previous count
wb["Counts"]["G4"] = "fullish"                 # not in the list
wb["Measurements"]["D2"] = "10/19/27"          # date Excel-mangled
wb.save(os.path.join(dst, "field", "field_C1-VIMS-breeding_20271019.xlsx"))
wb = load_workbook(os.path.join(src, "env", "env_C1-VIMS-breeding_20270721.xlsx"))
wb["Deployments"]["H3"] = "VIMS-HOBO3_20270721.csv"     # misspelt logger file
wb.save(os.path.join(dst, "env", "env_C1-VIMS-breeding_20270721.xlsx"))
wb = load_workbook(os.path.join(src, "breeding", "breeding_C1-VIMS-breeding_v1.xlsx"))
wb["Families"]["C2"] = None                    # pair cross without a dam
wb.save(os.path.join(dst, "breeding", "breeding_C1-VIMS-breeding_v1.xlsx"))
wb = load_workbook(os.path.join(src, "priming", "priming_C1-VIMS-breeding_VIMS-PT001.xlsx"))
wb["Priming events"]["F2"] = "25:00"           # not a clock time
wb.save(os.path.join(dst, "priming", "priming_C1-VIMS-breeding_VIMS-PT001.xlsx"))
with open(os.path.join(dst, "field", "photo.jpg"), "w") as h:
    h.write("not data")
with open(os.path.join(dst, "field", "priming_tanks_C1-VIMS-breeding_20261201_v1.csv"), "w") as h:   # wrong folder
    h.write("trial_id,tank_id,priming_treatment,target_temp_c,target_salinity_psu,target_ph_total,replicate,contents,n_animals_start,qc_flag,notes\n"
            "VIMS-PT002,Tank 40,NA,40,NA,NA,NA,NA,10,1,NA\n")
daily_log(os.path.join(dst, "priming", "VIMS-PT002_daily_log_20261206.docx"), "12/6/2026",       # a tank not on the Tanks tab
          {"Tank 40": ("39.8", "8:40", "AH")}, {"Tank 40": ("9:00", "AH", "8:00", "JS")}, ("", "", ""), "", rename={"Tank 35": "Tank 40"})
daily_log(os.path.join(dst, "priming", "daily_log_20261207.docx"), "12/7/2026", {"Tank 25": ("25", "9:00", "AH")}, {}, ("", "", ""), "")  # no trial ID
with open(os.path.join(dst, "priming", "notebook_page_scan.pdf"), "w") as h:
    h.write("%PDF-1.4 not data")
print("fixtures written to", os.path.relpath(HERE, ROOT))
