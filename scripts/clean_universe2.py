import csv, json, re, unicodedata, collections, difflib

B = "/home/nanobot/projects/cordoba-inversiones/"
OUT = "/home/nanobot/foro-atlas/"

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


raw = collections.defaultdict(lambda: {"years": set(), "n": 0, "disp": "", "domains": collections.Counter()})
for y in ["2018", "2019", "2022", "2023", "2024", "2025", "2026"]:
    for r in csv.DictReader(open(B + f"data/foro/ediciones/{y}.csv")):
        k = norm(r.get("empresa"))
        if not k:
            continue
        rec = raw[k]; rec["years"].add(int(y)); rec["n"] += 1
        if not rec["disp"] or len(r["empresa"]) < len(rec["disp"]):
            rec["disp"] = r["empresa"].strip().title()
        em = (r.get("email") or "").lower().strip()
        if "@" in em:
            rec["domains"][em.split("@")[-1]] += 1

dropped = {k for k in raw if k in MARKERS or len(k) < 3}
keys = [k for k in raw if k not in dropped]

# union-find: suffix + fuzzy >= 0.94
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

# merge records per group
merc = {}
for root, ks in groups.items():
    yrs = set(); n = 0; dom = collections.Counter(); disp = ""
    for k in ks:
        yrs |= raw[k]["years"]; n += raw[k]["n"]; dom.update(raw[k]["domains"])
        d = raw[k]["disp"]
        if not disp or len(d) < len(disp):
            disp = d
    merc[root] = {"years": yrs, "n": n, "domains": dom, "disp": disp, "keys": ks}

print("raw", len(raw), "dropped", len(dropped), "groups", len(merc))
rec = collections.Counter(min(len(v["years"]), 4) for v in merc.values())
print("recurrencia", {k: rec.get(k, 0) for k in [1, 2, 3, 4]})
first = collections.Counter(min(v["years"]) for v in merc.values())
print("primera", dict(sorted(first.items())))
edu = sum(1 for v in merc.values() if any(d.endswith(".edu.ar") or d == "edu.ar" for d in v["domains"]))
gob = sum(1 for v in merc.values() if any(d.endswith(".gob.ar") or d.endswith(".gov.ar") for d in v["domains"]))
print("edu domains", edu, "gob", gob)
json.dump({k: {"disp": v["disp"], "years": sorted(v["years"]), "n": v["n"], "domains": dict(v["domains"])} for k, v in merc.items()},
          open("/tmp/universe_groups.json", "w"), ensure_ascii=False)
