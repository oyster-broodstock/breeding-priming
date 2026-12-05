#!/usr/bin/env python3
"""Build the machine-readable data dictionary from the EC-reviewed workbook.

    python3 pipeline/tools/build_dictionary.py path/to/Oyster_CAP_Data_Dictionary_vX.Y.xlsx

The workbook (kept on Drive; it is the document the Executive Committee reviews) is
the source of truth. This script converts it into the CSVs in metadata/ that the
validator and pipeline read, and then applies metadata/dictionary_amendments.csv:
changes proposed in this repo that are not yet in the workbook (status = Proposed).
When an amendment is accepted into the workbook, delete it from the amendments file.

Writes: metadata/data_dictionary.csv, tables.csv, vocab.csv, id_scheme.csv,
        conventions.csv, open_questions.csv
Needs:  openpyxl  (pip install openpyxl)
"""
import csv
import hashlib
import os
import re
import sys

import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
META = os.path.join(ROOT, "metadata")

N = "(UW|VIMS|TAMU|ARS|NOAA)"
CYC = "(C[0-9]+|GAM)"
SITE = "(ATL|GULF|PAC)-[A-Z0-9]{3}"
FAM = f"{CYC}-{N}-F[0-9]{{3}}"
UNIT = f"{CYC}-{N}-{SITE}-U[0-9]{{3}}"
ANIMAL = f"{FAM}-T[0-9]{{4}}"
SAMPLE = f"{CYC}-{N}-S[0-9]{{5}}"
RUN = f"{N}-RZ-[0-9]{{8}}-[0-9]{{2}}"

# "format / allowed values" text -> regular expression
PATTERNS = {
    "ID_Scheme: site_id": f"^{SITE}$",
    "ID_Scheme: broodstock_id": f"^{CYC}-{N}-B[0-9]{{4}}$",
    "ID_Scheme: family_id": f"^({FAM}|POOLED)$",
    "ID_Scheme: animal_id": f"^{ANIMAL}$",
    "ID_Scheme: unit_id": f"^{UNIT}$",
    "ID_Scheme: sample_id": f"^{SAMPLE}$",
    "ID_Scheme: run_id": f"^{RUN}$",
    "{run_id}-P{n}": f"^{RUN}-P[0-9]+$",
    "{node}-PE{nnnn}": f"^{N}-PE[0-9]{{4}}$",
    "{node}-CH{nnn}": f"^{N}-CH[0-9]{{3}}$",
    "{sample_id}-L{n}": f"^{SAMPLE}-L[0-9]+$",
    "{unit_id or animal_id}-{YYYYMMDD}-{nn}": f"^({UNIT}|{ANIMAL})-[0-9]{{8}}-[0-9]{{2}}$",
    "{animal_id}-{YYYYMMDD}-{nn} or {plate_id}-{well}": f"^({ANIMAL}-[0-9]{{8}}-[0-9]{{2}}|({UNIT}|{ANIMAL})-[0-9]{{8}}-[0-9]{{2}}|{RUN}-P[0-9]+-[A-P][0-9]{{1,2}})$",
    "P01-P99": "^P[0-9]{2}$",
    "R####": "^R[0-9]{4}$",
    "RT-C{cycle}-{n}": "^RT-C[0-9]+-[0-9]+$",
    "SAMN########": "^SAMN[0-9]{8}$",
    "SRR########": "^SRR[0-9]+$",
    "YYYY-Qn": "^[0-9]{4}-Q[1-4]$",
    "semver, e.g. 1.0.0": "^[0-9]+\\.[0-9]+\\.[0-9]+$",
    "A1-H12 or cup number": "^([A-H]([1-9]|1[0-2])|[0-9]+)$",
    "{NODE}-OP{nn}": f"^({N[1:-1]}|HUB)-OP[0-9]{{2}}$",
    "{NODE}-{TYPE}{nn}": f"^{N}-[A-Z0-9]+(-[0-9]+)?$",
    "C{cycle}-{NODE}-{shortname}": f"^{CYC}-({N[1:-1]}|HUB)-[a-z0-9]+$",
}
RANGES = {
    "0-120": "[0,120]", "0-1": "[0,1]", "0-10": "[0,10]", ">0": "(0,)", ">=0": "[0,)",
    "1-n": "[1,)", "-1 to 1; pass >= 0.70": "[-1,1]",
    "-90 to 90; 5 dp": "[-90,90]", "-180 to 180; 5 dp": "[-180,180]",
}


def norm(v):
    return "" if v is None else str(v).strip()


def sheet_rows(wb, name):
    rows = [[norm(c) for c in r] for r in wb[name].iter_rows(values_only=True)]
    rows = [r for r in rows if any(r)]
    hdr = rows[0]
    return [dict(zip(hdr, r)) for r in rows[1:]]


def parse_format(table, field, ftype, fmt):
    """Split the free-text format column into structured rules."""
    out = dict(vocab="", multivalue="no", pattern="", range="", expected="",
               max_length="", references="")
    inline = []
    if fmt.startswith("vocab:"):
        out["vocab"] = fmt[6:]
    elif fmt.startswith("semicolon list from vocab:"):
        out["vocab"], out["multivalue"] = fmt.split("vocab:")[1], "yes"
    elif fmt == "semicolon list of broodstock_id":
        out["multivalue"], out["references"] = "yes", "broodstock.broodstock_id"
    elif fmt == "range;spike;flat_line;gradient":
        out["multivalue"], inline = "yes", fmt.split(";")
    elif " | " in fmt and ftype != "boolean":
        inline = [x.strip() for x in fmt.split("|")]
    elif fmt.startswith("FK "):
        ref = fmt[3:]
        if ref.startswith("registry"):
            out["references"] = ("operators.operator_id" if "operator" in field or "operator" in ref
                                 else "instruments.instrument_id")
        elif ref == "broodstock":
            out["references"] = "broodstock.broodstock_id"
        else:
            out["references"] = ref
    elif fmt == "FK":  # samples.source_id: target depends on source_type
        out["references"] = ("source_type:broodstock=broodstock.broodstock_id;"
                             "animal=animals.animal_id;unit_pool=deployment_units.unit_id")
    elif fmt in PATTERNS:
        out["pattern"] = PATTERNS[fmt]
    elif fmt in RANGES:
        out["range"] = RANGES[fmt]
    elif fmt.startswith("expected "):
        out["expected"] = fmt.split()[1]
    elif fmt.startswith("max ") and fmt.endswith(" chars"):
        out["max_length"] = fmt.split()[1]
    if inline:
        out["vocab"] = f"{table}.{field}"
    return out, inline


def main(xlsx):
    wb = openpyxl.load_workbook(xlsx, data_only=True)
    version = re.search(r"v[0-9.]+[0-9]", os.path.basename(xlsx))
    version = version.group(0) if version else "unknown"
    sha = hashlib.sha256(open(xlsx, "rb").read()).hexdigest()[:12]

    tables = sheet_rows(wb, "Tables")
    tables = [t for t in tables if t["table"] and t["table"] != "TOTAL"]
    pk = {t["table"]: [k.strip() for k in t["primary key"].split("+")] for t in tables}
    vocab_rows = [dict(vocab=v["vocabulary"], value=v["code"], label=v["label"],
                       description=v["definition / note"], status="Draft")
                  for v in sheet_rows(wb, "Vocabularies")]

    fields, order = [], {}
    for d in sheet_rows(wb, "Dictionary"):
        t, f = d["table"], d["field"]
        if not t:
            continue
        order[t] = order.get(t, 0) + 1
        rules, inline = parse_format(t, f, d["data_type"], d["format / allowed values"])
        for code in inline:
            vocab_rows.append(dict(vocab=rules["vocab"], value=code, label="", description="", status="Draft"))
        fields.append(dict(
            table=t, field=f, order=order[t], description=d["description"], type=d["data_type"],
            unit=d["unit"], format=d["format / allowed values"], **rules,
            required={"Y": "yes", "N": "no", "Cond": "cond"}.get(d["required"], d["required"].lower()),
            example=d["example"], access=d["access_tier"].lower(),
            key="pk" if f in pk.get(t, []) else "",
            source=d["source"], status=d["status"], notes=d["notes"]))

    # ------------------------------------------------------------- amendments
    for a in csv.DictReader(open(os.path.join(META, "dictionary_amendments.csv"), encoding="utf-8")):
        if a["action"] == "add_vocab":
            vocab_rows.append(dict(vocab=a["table"], value=a["field"], label=a["description"],
                                   description=a["notes"], status=a["status"]))
        elif a["action"] == "add_table":
            tables.append({"table": a["table"], "grain (one row =)": a["description"],
                           "primary key": a["format"], "submitted by": a["source"],
                           "cadence": "", "destination": "", "nodes": "", "_status": a["status"],
                           "_notes": a["notes"]})
            pk[a["table"]] = [k.strip() for k in a["format"].split("+")]
        elif a["action"] == "add_field":
            t, f = a["table"], a["field"]
            if any(x["table"] == t and x["field"] == f for x in fields):
                continue
            rules, inline = parse_format(t, f, a["type"], a["format"])
            for code in inline:
                vocab_rows.append(dict(vocab=rules["vocab"], value=code, label="", description="", status=a["status"]))
            row = dict(
                table=t, field=f, order=0, description=a["description"], type=a["type"], unit=a["unit"],
                format=a["format"], **rules,
                required={"Y": "yes", "N": "no", "Cond": "cond"}[a["required"]], example=a["example"],
                access=a["access"].lower(), key="pk" if f in pk.get(t, []) else "",
                source=a["source"], status=a["status"], notes=a["notes"])
            same = [i for i, x in enumerate(fields) if x["table"] == t]
            after = [i for i in same if fields[i]["field"] == a["after"]]
            pos = (after[0] + 1) if after else ((same[-1] + 1) if same else len(fields))
            fields.insert(pos, row)
        elif a["action"] == "modify_field":
            # change the description, example, notes, required, type and/or format (and the rules made from it) of a field that already exists (empty cells leave it as is)
            hit = [x for x in fields if x["table"] == a["table"] and x["field"] == a["field"]]
            if not hit:
                sys.exit(f"modify_field: {a['table']}.{a['field']} not found")
            for k in ("description", "example", "notes"):
                if a[k]:
                    hit[0][k] = a[k]
            if a["required"]:
                hit[0]["required"] = {"Y": "yes", "N": "no", "Cond": "cond"}[a["required"]]
            if a["type"]:
                hit[0]["type"] = a["type"]
            if a["format"]:
                # a new format replaces all the rules made from the old one (pattern, vocab, references ...)
                rules, inline = parse_format(a["table"], a["field"], hit[0]["type"], a["format"])
                for code in inline:
                    vocab_rows.append(dict(vocab=rules["vocab"], value=code, label="", description="", status=a["status"]))
                hit[0]["format"] = a["format"]
                hit[0].update(rules)
            hit[0]["status"] = a["status"] or hit[0]["status"]

        else:
            sys.exit(f"Unknown amendment action: {a['action']}")
    # renumber order within each table
    counts = {}
    for x in fields:
        counts[x["table"]] = counts.get(x["table"], 0) + 1
        x["order"] = counts[x["table"]]

    # ------------------------------------------------------------- write
    cols = ["table", "field", "order", "description", "type", "unit", "format", "vocab", "multivalue",
            "pattern", "range", "expected", "max_length", "required", "example", "access", "key",
            "references", "source", "status", "notes"]
    write(os.path.join(META, "data_dictionary.csv"), cols, fields)

    # built by code; resazurin_runs, resazurin_reads and measurements are made from the upload sheets (pipeline/resazurin/build.Rmd)
    processed = {"resazurin_summary", "resazurin_metabolism", "resazurin_curve_features",
                 "resazurin_runs", "resazurin_reads", "measurements"}
    registry = {"experiments"}
    trows = []
    for t in tables:
        name = t["table"]
        acc = {x["access"] for x in fields if x["table"] == name}
        if name in registry:
            where = "metadata/" + name + ".csv"
        elif "confidential" in acc or acc == {"restricted"}:
            where = "never in this repo"
        elif name in processed:
            where = "processed"
        else:
            where = "raw"
        trows.append(dict(table=name, grain=t["grain (one row =)"], primary_key=" + ".join(pk[name]),
                          submitted_by=t["submitted by"], cadence=t["cadence"], destination=t["destination"],
                          nodes=t["nodes"], repo_location=where,
                          status=t.get("_status", "Draft"),
                          notes=t.get("_notes", "") or ("built by pipeline/resazurin/build.Rmd from the plate-reader exports and the datasheet in raw/ (proposed 2026-12-02)"
                                                        if name in {"resazurin_runs", "resazurin_reads", "measurements"} else "")))
    write(os.path.join(META, "tables.csv"),
          ["table", "grain", "primary_key", "submitted_by", "cadence", "destination", "nodes",
           "repo_location", "status", "notes"], trows)
    write(os.path.join(META, "vocab.csv"), ["vocab", "value", "label", "description", "status"], vocab_rows)

    for sheet, fname in [("ID_Scheme", "id_scheme.csv"), ("Conventions", "conventions.csv"),
                         ("Open_Questions", "open_questions.csv")]:
        rows = sheet_rows(wb, sheet)
        hdr = [h for h in rows[0].keys() if h]
        write(os.path.join(META, fname), hdr, rows)

    with open(os.path.join(META, "DICTIONARY_VERSION"), "w") as h:
        h.write(f"source_workbook: {os.path.basename(xlsx)}\nworkbook_version: {version}\n"
                f"workbook_sha256_12: {sha}\namendments: metadata/dictionary_amendments.csv\n")
    print(f"{len(fields)} fields in {len({x['table'] for x in fields})} tables; "
          f"{len(vocab_rows)} vocabulary codes; workbook {version} ({sha})")


def write(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
