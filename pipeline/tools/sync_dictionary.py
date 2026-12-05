#!/usr/bin/env python3
"""Bring the shared Oyster CAP data dictionary into this repo and add the breeding-priming amendments.

    python3 pipeline/tools/sync_dictionary.py path/to/predictive-phenotyping     # copy the shared files, then merge
    python3 pipeline/tools/sync_dictionary.py                                     # merge again from metadata/shared/

The data dictionary is shared by the Oyster CAP repos. predictive-phenotyping is its home: there it is built from the
EC-reviewed workbook (pipeline/tools/build_dictionary.py) plus that repo's amendments. This script

  1. copies predictive-phenotyping's metadata/{data_dictionary,vocab,tables,id_scheme,conventions,open_questions}.csv,
     DICTIONARY_VERSION and dictionary_amendments.csv, unchanged, into metadata/shared/ (step skipped without a path);
  2. applies metadata/breeding_amendments.csv (same columns and actions as dictionary_amendments.csv): tables and
     fields this repo needs that are not in the shared dictionary yet;
  3. writes the merged files into metadata/, which is what the validator and the pipeline read.

When a breeding amendment is accepted into the shared dictionary (workbook or predictive-phenotyping's amendments),
delete it from breeding_amendments.csv; amendments already present in the shared files are skipped.
For add_table, the `type` column says where the table lives: raw, processed or registry (metadata/<table>.csv).
"""
import csv
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
META = os.path.join(ROOT, "metadata")
SHARED = os.path.join(META, "shared")
SHARED_FILES = ["data_dictionary.csv", "vocab.csv", "tables.csv", "id_scheme.csv", "conventions.csv",
                "open_questions.csv", "DICTIONARY_VERSION", "dictionary_amendments.csv"]

sys.path.insert(0, HERE)
from build_dictionary import parse_format  # noqa: E402  (same format rules as the shared dictionary)

DD_COLS = ["table", "field", "order", "description", "type", "unit", "format", "vocab", "multivalue",
           "pattern", "range", "expected", "max_length", "required", "example", "access", "key",
           "references", "source", "status", "notes"]
REQ = {"Y": "yes", "N": "no", "Cond": "cond"}


def read(path):
    with open(path, encoding="utf-8", newline="") as h:
        return list(csv.DictReader(h))


def write(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as h:
        w = csv.DictWriter(h, fieldnames=cols, extrasaction="ignore", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def rules_for(table, field, ftype, fmt):
    # "FK by <column>: a=t.f; b=t.f": the referenced table depends on another column (written like samples.source_id)
    if fmt.startswith("FK by "):
        col, rest = fmt[6:].split(":", 1)
        out = dict(vocab="", multivalue="no", pattern="", range="", expected="", max_length="",
                   references=col.strip() + ":" + ";".join(x.strip() for x in rest.split(";")))
        return out, []
    if fmt == "HH:MM":   # a local clock time
        return dict(vocab="", multivalue="no", pattern="^([01][0-9]|2[0-3]):[0-5][0-9]$", range="", expected="",
                    max_length="", references=""), []
    if fmt == "{node}-PT{nnn}":
        return dict(vocab="", multivalue="no", pattern="^(UW|VIMS|TAMU|ARS|NOAA)-PT[0-9]{3}$", range="", expected="",
                    max_length="", references=""), []
    return parse_format(table, field, ftype, fmt)


def main(pp=None):
    if pp:
        src = os.path.join(pp, "metadata")
        os.makedirs(SHARED, exist_ok=True)
        for f in SHARED_FILES:
            shutil.copyfile(os.path.join(src, f), os.path.join(SHARED, f))
        try:
            sha = subprocess.run(["git", "-C", pp, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
        except OSError:
            sha = ""
        with open(os.path.join(SHARED, "SYNCED_FROM"), "w") as h:
            h.write(f"predictive-phenotyping {sha or '(commit unknown)'}\n")

    dd = read(os.path.join(SHARED, "data_dictionary.csv"))
    vocab = read(os.path.join(SHARED, "vocab.csv"))
    tables = read(os.path.join(SHARED, "tables.csv"))
    known_tables = {t["table"] for t in tables}
    pk = {t["table"]: [k.strip() for k in t["primary_key"].split("+")] for t in tables}
    n_applied = 0

    for a in read(os.path.join(META, "breeding_amendments.csv")):
        act, t, f = a["action"], a["table"], a["field"]
        if act == "add_vocab":
            if any(v["vocab"] == t and v["value"] == f for v in vocab):
                continue
            vocab.append(dict(vocab=t, value=f, label=a["description"], description=a["notes"], status=a["status"]))
        elif act == "add_table":
            if t in known_tables:
                continue
            where = {"registry": f"metadata/{t}.csv"}.get(a["type"], a["type"] or "raw")
            tables.append(dict(table=t, grain=a["description"], primary_key=a["format"], submitted_by=a["source"],
                               cadence="", destination="", nodes="", repo_location=where, status=a["status"],
                               notes=a["notes"]))
            known_tables.add(t)
            pk[t] = [k.strip() for k in a["format"].split("+")]
        elif act == "add_field":
            if any(x["table"] == t and x["field"] == f for x in dd):
                continue
            rules, inline = rules_for(t, f, a["type"], a["format"])
            for code in inline:
                if not any(v["vocab"] == rules["vocab"] and v["value"] == code for v in vocab):
                    vocab.append(dict(vocab=rules["vocab"], value=code, label="", description="", status=a["status"]))
            row = dict(table=t, field=f, order="0", description=a["description"], type=a["type"], unit=a["unit"],
                       format=a["format"], **rules, required=REQ[a["required"]], example=a["example"],
                       access=a["access"].lower(), key="pk" if f in pk.get(t, []) else "",
                       source=a["source"], status=a["status"], notes=a["notes"])
            same = [i for i, x in enumerate(dd) if x["table"] == t]
            after = [i for i in same if dd[i]["field"] == a["after"]]
            pos = (after[0] + 1) if after else ((same[-1] + 1) if same else len(dd))
            dd.insert(pos, row)
        elif act == "modify_field":
            hit = [x for x in dd if x["table"] == t and x["field"] == f]
            if not hit:
                sys.exit(f"modify_field: {t}.{f} not found")
            for k in ("description", "example", "notes"):
                if a[k]:
                    hit[0][k] = a[k]
            if a["required"]:
                hit[0]["required"] = REQ[a["required"]]
            if a["type"]:
                hit[0]["type"] = a["type"]
            if a["format"]:
                rules, inline = rules_for(t, f, hit[0]["type"], a["format"])
                for code in inline:
                    vocab.append(dict(vocab=rules["vocab"], value=code, label="", description="", status=a["status"]))
                hit[0]["format"] = a["format"]
                hit[0].update(rules)
            hit[0]["status"] = a["status"] or hit[0]["status"]
        else:
            sys.exit(f"Unknown amendment action: {act}")
        n_applied += 1

    counts = {}
    for x in dd:
        counts[x["table"]] = counts.get(x["table"], 0) + 1
        x["order"] = str(counts[x["table"]])
    write(os.path.join(META, "data_dictionary.csv"), DD_COLS, dd)
    write(os.path.join(META, "vocab.csv"), ["vocab", "value", "label", "description", "status"], vocab)
    write(os.path.join(META, "tables.csv"), ["table", "grain", "primary_key", "submitted_by", "cadence", "destination",
                                             "nodes", "repo_location", "status", "notes"], tables)
    for f in ["id_scheme.csv", "conventions.csv", "open_questions.csv"]:
        shutil.copyfile(os.path.join(SHARED, f), os.path.join(META, f))
    shared_version = open(os.path.join(SHARED, "DICTIONARY_VERSION")).read().rstrip("\n")
    synced = ""
    if os.path.exists(os.path.join(SHARED, "SYNCED_FROM")):
        synced = open(os.path.join(SHARED, "SYNCED_FROM")).read().strip()
    with open(os.path.join(META, "DICTIONARY_VERSION"), "w") as h:
        h.write(shared_version + "\n")
        h.write(f"synced_from: {synced}\n" if synced else "")
        h.write(f"breeding_amendments: metadata/breeding_amendments.csv ({n_applied} applied)\n")
    print(f"{len(dd)} fields in {len({x['table'] for x in dd})} tables; {len(vocab)} vocabulary codes; "
          f"{n_applied} breeding amendment(s) applied")


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit(__doc__)
    main(sys.argv[1] if len(sys.argv) == 2 else None)
