#!/usr/bin/env python3
"""Make the test fixtures in pipeline/tests/fixtures/ (run from anywhere; needs openpyxl).

  loggers/   exports in the formats the logger reader must understand, each with a known answer
  broken/    files laid over a copy of the repo's data/ by test_pipeline.Rmd, each with one known mistake
"""
import os
import shutil
from openpyxl import Workbook, load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
L = os.path.join(HERE, "loggers")
B = os.path.join(HERE, "broken")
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

# ---- broken uploads, laid over data/VIMS/C1-VIMS-breeding/
src = os.path.join(ROOT, "data", "VIMS", "C1-VIMS-breeding", "raw")
dst = os.path.join(B, "VIMS", "C1-VIMS-breeding", "raw")
for sub in ["field", "env", "breeding", "lab"]:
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
wb["Priming"]["F2"] = "25:00"                  # not a clock time
wb.save(os.path.join(dst, "breeding", "breeding_C1-VIMS-breeding_v1.xlsx"))
with open(os.path.join(dst, "field", "photo.jpg"), "w") as h:
    h.write("not data")
shutil.copy(os.path.join(src, "lab", "samples_C1-VIMS-breeding_20271019_v1.csv"),
            os.path.join(dst, "breeding", "samples_C1-VIMS-breeding_20271019_v1.csv"))   # wrong folder
print("fixtures written to", os.path.relpath(HERE, ROOT))
