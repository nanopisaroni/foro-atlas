#!/usr/bin/env python3
"""Unifica variantes de ADDventure en universe_groups.json, empresas.json y empresas.csv.

Regla:
- Si el campo empresa nombra solo a ADDventure (cualquier grafia), se fusiona en ADDventure.
- Si nombra dos organizaciones, el registro suma a ADDventure y a la otra organizacion.
  La fila compuesta deja de ser una empresa distinta.
- Si la otra organizacion no existia en el universo, se crea.
"""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

VARIANT_KEYS = {
    "addventure",
    "addventure comunidad de inversores angeles",
    "addventure club",
}
COMPOSITES = {
    "addventure desol": ["desol"],
    "addventure nobracks": ["nobracks"],
    "addventure iaef cluster fintech": ["iaef", "cluster fintech"],
    "corblock addventure club": ["corblock"],
}


def merge_years(*lists):
    years = set()
    for lst in lists:
        years.update(lst or [])
    return sorted(years)


def merge_domains(*dicts):
    out = Counter()
    for d in dicts:
        out.update(d or {})
    return dict(out)


def recompute_empresas_stats(rows):
    tipos = Counter(r["tipo"] for r in rows)
    reglas = Counter(r["regla"] for r in rows)
    rec = Counter(min(r["ed"], 4) for r in rows)
    first = Counter(r["first"] for r in rows)
    mon_rows = [r for r in rows if r["monitor"]]
    sectores = Counter((r["sector"] or "s/d").split(",")[0].strip() for r in mon_rows)
    return {
        "total": len(rows),
        "tipos": tipos.most_common(),
        "reglas": reglas.most_common(),
        "recurrencia": {str(k): rec.get(k, 0) for k in [1, 2, 3, 4]},
        "primeras": [{"y": y, "n": first.get(y, 0)} for y in [2018, 2019, 2022, 2023, 2024, 2025, 2026]],
        "monitor": {
            "n": len(mon_rows),
            "con_empleados": sum(1 for r in mon_rows if r["empleados"] == "Sí"),
            "con_capital": sum(1 for r in mon_rows if r["capital"] == "Sí"),
            "sectores": sectores.most_common(10),
        },
    }


def cohortes_from_rows(rows):
    out = []
    for y in [2018, 2019, 2022, 2023, 2024, 2025, 2026]:
        cohort = [r for r in rows if r["first"] == y]
        n = len(cohort)
        vuelven = sum(1 for r in cohort if r["last"] > y)
        mon = sum(1 for r in cohort if r["monitor"])
        out.append({
            "y": y,
            "n": n,
            "pct_vuelven": round(100.0 * vuelven / n, 1) if n else 0.0,
            "monitor": mon,
        })
    return out


def main() -> None:
    ug_path = ROOT / "datos" / "universe_groups.json"
    U = json.loads(ug_path.read_text(encoding="utf-8"))
    before = len(U)

    add = U["addventure"]
    for key in VARIANT_KEYS:
        if key == "addventure":
            continue
        rec = U.pop(key)
        add["years"] = merge_years(add["years"], rec["years"])
        add["n"] += rec["n"]
        add["domains"] = merge_domains(add["domains"], rec["domains"])
    add["disp"] = "ADDventure"

    created = []
    for key, others in COMPOSITES.items():
        rec = U.pop(key)
        add["years"] = merge_years(add["years"], rec["years"])
        add["n"] += rec["n"]
        add["domains"] = merge_domains(add["domains"], rec["domains"])
        for other in others:
            if other in U:
                U[other]["years"] = merge_years(U[other]["years"], rec["years"])
                U[other]["n"] += rec["n"]
                U[other]["domains"] = merge_domains(U[other]["domains"], rec["domains"])
            else:
                disp = "Corblock" if other == "corblock" else other.title()
                U[other] = {
                    "disp": disp,
                    "years": list(rec["years"]),
                    "n": rec["n"],
                    "domains": dict(rec["domains"]),
                }
                created.append(other)
    U["addventure"] = add
    ug_path.write_text(json.dumps(U, ensure_ascii=False), encoding="utf-8")

    emp_path = ROOT / "site" / "empresas.json"
    E = json.loads(emp_path.read_text(encoding="utf-8"))
    rows = E["empresas"]

    def find_row(pred):
        for i, r in enumerate(rows):
            if pred(r["nombre"]):
                return i
        return None

    def is_addventure_variant(name: str) -> bool:
        n = name.lower()
        return "addventure" in n or n.startswith("corblock / addventure")

    variants = [r for r in rows if is_addventure_variant(r["nombre"])]
    rows = [r for r in rows if not is_addventure_variant(r["nombre"])]

    def bump(nombre_substr, years, n, create_tipo="Empresa"):
        idx = find_row(lambda nm: nm.lower() == nombre_substr.lower() or nm.lower().startswith(nombre_substr.lower()))
        # more precise
        idx = None
        for i, r in enumerate(rows):
            if r["nombre"].lower() == nombre_substr.lower() or r["nombre"].lower().replace("á", "a") == nombre_substr.lower():
                idx = i
                break
        if idx is None:
            # try contains for desol/nobracks
            for i, r in enumerate(rows):
                if nombre_substr.lower() in r["nombre"].lower() and "addventure" not in r["nombre"].lower():
                    idx = i
                    break
        if idx is None:
            rows.append({
                "nombre": nombre_substr,
                "first": min(years),
                "last": max(years),
                "ed": len(years),
                "n": n,
                "years": years,
                "tipo": create_tipo,
                "regla": "resto",
                "monitor": False,
                "ronda": False,
                "agencia": False,
                "sector": "",
                "anio": "",
                "empleados": "",
                "capital": "",
            })
            return
        r = rows[idx]
        r["years"] = merge_years(r["years"], years)
        r["first"] = min(r["years"])
        r["last"] = max(r["years"])
        r["ed"] = len(r["years"])
        r["n"] += n

    # rebuild ADDventure row from universe
    add_u = U["addventure"]
    rows.append({
        "nombre": "ADDventure",
        "first": min(add_u["years"]),
        "last": max(add_u["years"]),
        "ed": len(add_u["years"]),
        "n": add_u["n"],
        "years": add_u["years"],
        "tipo": "Fondo o inversor",
        "regla": "nombre",
        "monitor": False,
        "ronda": False,
        "agencia": False,
        "sector": "",
        "anio": "",
        "empleados": "",
        "capital": "",
    })

    # apply composite extras from original variant records
    name_map = {
        "Addventure / Desol": [("Desol", [2024], 1)],
        "Addventure / DESOL": [("Desol", [2024], 1)],
        "Addventure / Nobracks": [("Nobracks", [2025], 1)],
        "Addventure / nobracks": [("Nobracks", [2025], 1)],
        "Addventure | Iaef | Cluster Fintech": [("Iaef", [2025], 1), ("Cluster Fintech", [2025], 1)],
        "Addventure | IAEF | Cluster fintech": [("Iaef", [2025], 1), ("Cluster Fintech", [2025], 1)],
        "Corblock / Addventure Club": [("Corblock", [2025], 1)],
        "Corblock / Addventure club": [("Corblock", [2025], 1)],
    }
    applied = set()
    for v in variants:
        extras = name_map.get(v["nombre"])
        if not extras:
            continue
        for nombre, years, n in extras:
            key = (nombre, tuple(years), n)
            if key in applied:
                continue
            bump(nombre, years, n)
            applied.add(key)

    rows.sort(key=lambda r: r["nombre"].lower())
    stats = recompute_empresas_stats(rows)
    E.update(stats)
    E["empresas"] = rows
    E["cohortes"] = cohortes_from_rows(rows)
    E["addventure_merge"] = {
        "antes_universo": before,
        "despues_universo": len(U),
        "registros_addventure": add_u["n"],
        "variantes_fusionadas": 7,
        "entidades_creadas": created,
        "regla": "Variantes solo de ADDventure se fusionan. En declaraciones compuestas el registro suma a ADDventure y a la otra organizacion.",
    }
    emp_path.write_text(json.dumps(E, ensure_ascii=False), encoding="utf-8")

    csv_path = ROOT / "site" / "empresas.csv"
    with csv_path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fields = reader.fieldnames
        old = list(reader)
    old = [r for r in old if "addventure" not in (r.get("nombre") or "").lower() and "corblock / addventure" not in (r.get("nombre") or "").lower()]

    def csv_bump(nombre, years, n):
        for r in old:
            if r["nombre"].lower() == nombre.lower() or nombre.lower() in r["nombre"].lower() and "addventure" not in r["nombre"].lower():
                anios = sorted(set((r.get("anios") or "").split()) | {str(y) for y in years})
                r["anios"] = " ".join(anios)
                r["ediciones"] = str(len(anios))
                r["registros"] = str(int(r.get("registros") or 0) + n)
                return
        old.append({
            "nombre": nombre,
            "tipo": "Empresa",
            "regla": "sin señal (se deja Empresa)",
            "ediciones": str(len(years)),
            "anios": " ".join(str(y) for y in years),
            "registros": str(n),
            "variantes": "1",
            "monitor": "",
            "ronda": "",
            "agencia": "",
            "sector": "",
        })

    csv_bump("Desol", [2024], 1)
    csv_bump("Nobracks", [2025], 1)
    csv_bump("Iaef", [2025], 1)
    csv_bump("Cluster Fintech", [2025], 1)
    csv_bump("Corblock", [2025], 1)
    old.append({
        "nombre": "ADDventure",
        "tipo": "Fondo o inversor",
        "regla": "nombre (palabra completa)",
        "ediciones": str(len(add_u["years"])),
        "anios": " ".join(str(y) for y in add_u["years"]),
        "registros": str(add_u["n"]),
        "variantes": "7",
        "monitor": "",
        "ronda": "",
        "agencia": "",
        "sector": "",
    })
    old.sort(key=lambda r: r["nombre"].lower())
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields)
        w.writeheader()
        w.writerows(old)

    print("universe", before, "->", len(U))
    print("empresas", stats["total"], "addventure n", add_u["n"], "years", add_u["years"])
    print("tipos", stats["tipos"])
    print("recurrencia", stats["recurrencia"])
    print("primeras", stats["primeras"])
    print("created", created)
    print("csv rows", len(old))


if __name__ == "__main__":
    main()
