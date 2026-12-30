#!/usr/bin/env python3
"""Clasifica el universo y escribe site/empresas.json."""
from __future__ import annotations

import collections
import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
U = json.loads((ROOT / "datos" / "universe_groups.json").read_text(encoding="utf-8"))
mon = {}
for x in json.loads((ROOT / "datos" / "directorio26.json").read_text(encoding="utf-8")):
    k = unicodedata.normalize("NFKD", x["nombre"]).encode("ascii", "ignore").decode().lower()
    mon[re.sub(r"[^a-z0-9 ]+", " ", k).strip()] = x
coins = {unicodedata.normalize("NFKD", c["nombre"]).encode("ascii", "ignore").decode().lower()
         for c in json.loads((ROOT / "datos" / "coinvertidas.json").read_text(encoding="utf-8"))}
actores = json.loads((ROOT / "datos" / "actores.json").read_text(encoding="utf-8"))["actores"]
act = {}
for a in actores:
    for nm in (a.get("nombre"), a.get("corto")):
        if nm:
            k = unicodedata.normalize("NFKD", nm).encode("ascii", "ignore").decode().lower()
            act[re.sub(r"[^a-z0-9 ]+", " ", k).strip()] = a["tipo"]


def wb(n, words):
    return any(re.search(r"\b" + re.escape(w) + r"\b", n) for w in words)


EDU = ["universidad", "facultad", "colegio", "escuela", "instituto", "campus", "siglo 21", "blas pascal", "utn", "unvm",
       "catolica", "educativa", "ipem", "isec", "proa", "ingles", "inacap"]
PUB = ["gobierno", "municipalidad", "ministerio", "legislatura", "intendencia", "bancor", "pami", "epec", "vialidad",
       "anses", "defensoria", "tribunal", "justicia", "policia", "senado", "diputados", "provincia", "ciudad de cordoba",
       "agencia cordoba innovar", "pro cordoba", "procordoba", "secretaria", "poder judicial", "banco de cordoba"]
INV = ["ventures", "vc", "capital", "fondos", "fondo", "angel", "angeles", "inversores", "inversiones", "draper", "alaya",
       "incutex", "pampa start", "meet capital", "kalei", "sf500", "addventure", "embarca", "explorer", "kaszek", "cygnus",
       "cofund", "wayra", "telefonica", "endeavor", "aceleradora", "acelerador"]
CAM = ["camara", "cluster", "clúster", "asociacion", "consejo", "fundacion", "uic", "adec", "cacec", "amcham",
       "bolsa de", "union industrial", "federacion", "colegio profesional"]
CORP = ["globant", "deloitte", "pwc", "kpmg", "konecta", "sancor", "la voz", "cadena 3", "infonegocios", "punto a punto",
        "promedon", "dulcor", "renault", "fiat", "stellantis", "arcor", "molinos", "mabe", "bunge", "cisco", "microsoft",
        "google", "aws", "accenture", "ibm", "telecom", "claro", "movistar", "personal", "galicia", "santander", "macro",
        "naranja", "mercadolibre", "mercado libre", "lenovo", "intel", "foxconn", "nacar", "bitter", "el hogar"]
SERV = ["estudio", "abogado", "contador", "consultora", "consultores", "auditor", "asesor", "legal", "juridico", "notarial"]
MEDIA = ["diario", "radio", "revista", "periodico", "portal", "prensa", "canal"]

ACT_MAP = {"Fondo VC": "Fondo o inversor", "Inversor semilla": "Fondo o inversor", "Ángeles": "Fondo o inversor",
           "Corporate VC": "Fondo o inversor", "DFI": "Fondo o inversor", "Aceleradora": "Fondo o inversor",
           "Acelerador": "Fondo o inversor", "Sector público": "Sector público", "Empresa pública": "Sector público",
           "Cámara": "Cámara, clúster o fundación", "Corporativo": "Corporación", "Empresa": "Corporación",
           "Banca": "Corporación"}

rows = []
rules = collections.Counter()
for k, v in U.items():
    name = v["disp"].lower()
    n = " " + re.sub(r"[^a-z0-9 ]+", " ", name).strip() + " "
    doms = v["domains"]
    tipo = None
    rule = None
    if any(d.endswith(".edu.ar") for d in doms):
        tipo, rule = "Institución educativa", "dominio"
    elif any(d.endswith(".gob.ar") or d.endswith(".gov.ar") for d in doms):
        tipo, rule = "Sector público", "dominio"
    elif k in act:
        tipo, rule = ACT_MAP.get(act[k], "Corporación"), "actor"
    elif k in mon or k in coins:
        tipo, rule = "Startup", "cruce"
    elif wb(n, CAM):
        tipo, rule = "Cámara, clúster o fundación", "nombre"
    elif wb(n, EDU):
        tipo, rule = "Institución educativa", "nombre"
    elif wb(n, PUB):
        tipo, rule = "Sector público", "nombre"
    elif wb(n, INV):
        tipo, rule = "Fondo o inversor", "nombre"
    elif wb(n, CORP):
        tipo, rule = "Corporación", "nombre"
    elif wb(n, SERV):
        tipo, rule = "Servicio profesional", "nombre"
    elif wb(n, MEDIA):
        tipo, rule = "Medio de comunicación", "nombre"
    elif k in ("independiente", "particular", "profesional independiente"):
        tipo, rule = "Independiente", "nombre"
    else:
        tipo, rule = "Empresa", "resto"
    rules[rule] += 1
    m = mon.get(k)
    rows.append({
        "nombre": v["disp"], "first": min(v["years"]), "last": max(v["years"]), "ed": len(v["years"]),
        "n": v["n"], "years": v["years"], "tipo": tipo, "regla": rule, "monitor": bool(m),
        "ronda": False, "agencia": k in coins, "sector": (m or {}).get("sector", ""), "anio": (m or {}).get("anio", ""),
        "empleados": (m or {}).get("empleados", ""), "capital": (m or {}).get("capital", ""),
    })

tc = collections.Counter(r["tipo"] for r in rows)
rec = collections.Counter(min(r["ed"], 4) for r in rows)
first = collections.Counter(r["first"] for r in rows)
data = {
    "total": len(rows), "tipos": tc.most_common(), "reglas": rules.most_common(),
    "recurrencia": {str(k): rec.get(k, 0) for k in [1, 2, 3, 4]},
    "primeras": [{"y": y, "n": first.get(y, 0)} for y in [2018, 2019, 2022, 2023, 2024, 2025, 2026]],
    "monitor": {"n": sum(1 for r in rows if r["monitor"]),
                "con_empleados": sum(1 for r in rows if r["monitor"] and r["empleados"] == "Sí"),
                "con_capital": sum(1 for r in rows if r["monitor"] and r["capital"] == "Sí"),
                "sectores": collections.Counter((r["sector"] or "s/d").split(",")[0].strip() for r in rows if r["monitor"]).most_common(10)},
    "empresas": rows,
}
out = ROOT / "site" / "empresas.json"
# keep cohortes if present
if out.exists():
    prev = json.loads(out.read_text(encoding="utf-8"))
    if "cohortes" in prev:
        data["cohortes"] = prev["cohortes"]
    if "addventure_merge" in prev:
        data["addventure_merge"] = prev["addventure_merge"]
out.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
print(len(rows), tc.most_common(8), rules.most_common())
print("monitor", data["monitor"]["n"], data["monitor"]["con_empleados"], data["monitor"]["con_capital"])
print("wrote", out)
