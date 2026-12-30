#!/usr/bin/env python3
"""Arma universe_groups.json desde las listas del foro.

Las listas publicadas ya no tienen columna de correo. Los dominios del
universo previo se conservan si existe datos/universe_groups.json.
"""
from __future__ import annotations

import csv
import collections
import difflib
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATOS = ROOT / "datos"
EDICIONES = DATOS / "foro-ediciones"
OUT = DATOS / "universe_groups.json"

MARKERS = {"ninguna", "nadie", "estudiante", "no aplica", "no aplicable", "startup", "startups", "emprendedor",
           "emprendedora", "particular", "independiente", "profesional independiente", "autonomo", "freelance",
           "no corresponde", "sin dato", "sin datos", "na", "n a", "ninguno", "otro", "otros"}
SUFFIX = [" sas", " s a s", " sa", " s a", " srl", " s r l", " sr l", " sc", " s c", " sas.", " sa.", " srl."]


def norm(s):
    s = unicodedata.normalize("NFKD", (s or "")).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9 ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def strip_suffix(k):
    k2 = k
    for suf in SUFFIX:
        if k2.endswith(suf) and len(k2) > len(suf) + 2:
            k2 = k2[: -len(suf)].strip()
    return k2


prev_domains = {}
if OUT.exists():
    prev = json.loads(OUT.read_text(encoding="utf-8"))
    prev_domains = {k: v.get("domains") or {} for k, v in prev.items()}

raw = collections.defaultdict(lambda: {"years": set(), "n": 0, "disp": "", "domains": collections.Counter()})
for y in ["2018", "2019", "2022", "2023", "2024", "2025", "2026"]:
    with (EDICIONES / f"{y}.csv").open(encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            k = norm(r.get("empresa"))
            if not k:
                continue
            rec = raw[k]
            rec["years"].add(int(y))
            rec["n"] += 1
            if not rec["disp"] or len(r["empresa"]) < len(rec["disp"]):
                rec["disp"] = r["empresa"].strip().title()
            em = (r.get("email") or "").lower().strip()
            if "@" in em:
                rec["domains"][em.split("@")[-1]] += 1

dropped = {k for k in raw if k in MARKERS or len(k) < 3}
keys = [k for k in raw if k not in dropped]

allkeys = set(keys) | {strip_suffix(k) for k in keys}
parent = {k: k for k in allkeys}


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    ra, rb = find(a), find(b)
    if ra != rb:
        parent[max(ra, rb)] = min(ra, rb)


for k in keys:
    union(k, strip_suffix(k))

canon = sorted(set(strip_suffix(k) for k in keys))
for i, a in enumerate(canon):
    for b in canon[i + 1:]:
        if abs(len(a) - len(b)) > 3:
            continue
        if difflib.SequenceMatcher(None, a, b).ratio() >= 0.94:
            union(a, b)

groups = collections.defaultdict(list)
for k in keys:
    groups[find(k)].append(k)

merc = {}
for root, ks in groups.items():
    yrs = set()
    n = 0
    dom = collections.Counter()
    disp = ""
    for k in ks:
        yrs |= raw[k]["years"]
        n += raw[k]["n"]
        if raw[k]["domains"]:
            dom.update(raw[k]["domains"])
        elif k in prev_domains:
            dom.update(prev_domains[k])
        d = raw[k]["disp"]
        if not disp or len(d) < len(disp):
            disp = d
    merc[root] = {"years": yrs, "n": n, "domains": dom, "disp": disp, "keys": ks}

print("raw", len(raw), "dropped", len(dropped), "groups", len(merc))
rec = collections.Counter(min(len(v["years"]), 4) for v in merc.values())
print("recurrencia", {k: rec.get(k, 0) for k in [1, 2, 3, 4]})
first = collections.Counter(min(v["years"]) for v in merc.values())
print("primera", dict(sorted(first.items())))
json.dump({k: {"disp": v["disp"], "years": sorted(v["years"]), "n": v["n"], "domains": dict(v["domains"])} for k, v in merc.items()},
          OUT.open("w", encoding="utf-8"), ensure_ascii=False)
print("wrote", OUT)
