#!/usr/bin/env python3
"""Aplica correcciones de validación sobre capital, data, encordoba, seriea y fundadores."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def dump(p, data):
    (ROOT / p).write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    cap = load("datos/capital.json")
    for r in cap["rondas"]:
        if r["empresa"] == "clicOH":
            r["inversores"] = "Tiger Global (lead), JAM Fund, Flexport, FundersClub, Vast VC"
            r["fuente"] = "https://www.bloomberglinea.com/2022/05/23/startup-cordobesa-clicoh-cierra-ronda-por-us25-millones-y-apunta-a-colombia/"
            r["confianza"] = "verificado"
            r["nota"] = "Bloomberg Línea, 23/5/2022, nombra a Tiger Global, JAM Fund, Flexport, FundersClub y Vast VC. Carao Ventures no figura en esa nota."
        if r["empresa"] == "Avedian":
            r["etapa"] = "ronda 2025"
            r["nota"] = "Latam Republic, 17/11/2025, no etiqueta la ronda como semilla."
        if r["empresa"] == "Satellites on Fire":
            r["nota"] = "El monto y los inversores se sostienen. LA NACION, 7/4/2026, ubica a los fundadores en la Escuela Técnica ORT de Buenos Aires. La sede no queda en Córdoba."
    for e in cap["empresas"]:
        if e["empresa"] == "clicOH":
            e["inversores"] = "Tiger Global, JAM Fund, Flexport, FundersClub, Vast VC"
        if e["empresa"] == "Splight":
            e["ciudad"] = "San Francisco; fundador cordobés"
            e["inversores"] = "Draper Cygnus, Blue Bear Capital, ZOMA Capital"
            e["empleados"] = "más de 80"
            e["nota"] = "Forbes Argentina, mayo 2026: acumulado US$ 26,5 M y sede en Estados Unidos. PR Newswire, 26/8/2025: sede en San Francisco. El vínculo con Córdoba es Thomas Vadora, egresado de la UNC."
        if e["empresa"] == "Wibond":
            e["capital_usd_m"] = 6.0
            e["nota"] = "El Economista, 30/6/2022: extensión de la seed hasta US$ 6 M. El 6,05 anterior no está en esa nota."
        if e["empresa"] == "Satellites on Fire":
            e["ciudad"] = "Buenos Aires; origen narrativo en incendios de Córdoba"
            e["nota"] = "LA NACION, 7/4/2026: fundadores de la Escuela Técnica ORT. El tracker la ubicaba en Córdoba."
        if e["empresa"] == "One Infinite":
            e["primera_ronda"] = 2025
            e["capital_usd_m"] = 1.2
            e["inversores"] = "Alaya Capital, Draper Cygnus, Sancor Seguros Ventures, BYMA"
            e["estado_dato"] = "con monto"
            e["nota"] = "iProUP, 28/9/2025, y Forbes Argentina, 9/10/2025: seed de US$ 1,2 M. El tracker no publicaba monto."
        if e["empresa"] == "Avedian":
            e["empleados"] = "45"
            e["nota"] = "iProUP, 15/11/2025: equipo de 45 personas. Los tres fundadores se graduaron en la UNC."
    dump("datos/capital.json", cap)

    data = load("site/data.json")
    for r in data["rondas"]:
        if r["empresa"] == "clicOH":
            r["inversores"] = ["Tiger Global", "JAM Fund", "Flexport", "FundersClub", "Vast VC"]
            r["previos"] = []
    old = {i["nombre"]: i for i in data["inversores"]}
    names = []
    for r in data["rondas"]:
        for n in r["inversores"]:
            if n not in names:
                names.append(n)
    new_inv = []
    for n in names:
        rondas = [{"empresa": r["empresa"], "anio": r["anio"]} for r in data["rondas"] if n in r["inversores"]]
        if n in old:
            rec = dict(old[n])
            rec["rondas"] = rondas
            new_inv.append(rec)
        else:
            new_inv.append({
                "nombre": n,
                "clave": n.lower(),
                "anios": [],
                "primera": None,
                "rondas": rondas,
            })
    data["inversores"] = new_inv
    dump("site/data.json", data)
    print("inversores unicos", len(new_inv), "con edicion", sum(1 for i in new_inv if i.get("primera")))

    enc = load("site/encordoba.json")
    for row in enc:
        if row["name"] == "Wise CX":
            row["amount"] = "monto no publicado"
            row["detail"] = "Casa matriz en Las Varillas y oficina en Córdoba. Wayra reinvirtió en 2025 y Telefónica no publicó el monto. Los US$ 16 M de esa nota son ingresos recurrentes de 2024."
            row["conf"] = "Media"
        if row["name"] == "Satellites on Fire":
            row["hq"] = "Buenos Aires"
            row["kind"] = "Origen temático"
            row["detail"] = "Ronda de US$ 2,7 M en abril de 2026. LA NACION ubica a los fundadores en la Escuela Técnica ORT. El vínculo con Córdoba es el origen del problema, los incendios de 2020, y no una sede confirmada."
            row["conf"] = "Media"
        if row["name"] == "Kilimo":
            row["detail"] = "Startup de emprendedores cordobeses. Serie A de US$ 7,5 M en 2024, liderada por Emerald."
        if row["name"] == "Avedian":
            row["detail"] = "Healthtech cordobesa. Ronda de US$ 2,2 M en 2025, liderada por Meet Capital. iProUP informa 45 personas."
    dump("site/encordoba.json", enc)

    serie = load("site/seriea.json")
    for row in serie:
        if row["name"] == "Wise CX":
            row["amount"] = "monto no publicado"
            row["detail"] = "Casa matriz en Las Varillas. Wayra reinvirtió en 2025 sin monto publicado. US$ 16 M es el ARR de 2024."
            row["conf"] = "Media"
        if row["name"] == "clicOH":
            row["detail"] = "Logística de e-commerce, fundada en Córdoba. Serie A de US$ 25 M liderada por Tiger Global, con JAM Fund, Flexport, FundersClub y Vast VC."
    dump("site/seriea.json", serie)

    fun = load("site/fundadores.json")
    for p in fun.get("perfiles", []):
        if p.get("n") == "Eduardo Coll":
            p["f"] = "Ingeniero en Sistemas, UTN; MBA, UNC"
        if p.get("n") == "Pablo Cavallo":
            p["f"] = "Ingeniero en Sistemas. La nota de Endeavor no fija la regional de la UTN."
        if p.get("n") == "David Cabrera":
            p["f"] = "Ingeniería en Sistemas, UTN Facultad Regional Villa María"
        if p.get("n") == "Joaquín Di Mario":
            p["f"] = "Ingeniería en Sistemas, UTN de Córdoba"
        if p.get("n") == "Atilio Cerban":
            p["f"] = "Diseño gráfico, Colegio Universitario IES, sin terminar"
    dump("site/fundadores.json", fun)

    est = load("datos/estudio.json")
    # The study block lives under a nested key; update the known fields if present.
    def walk(obj):
        if isinstance(obj, dict):
            if obj.get("inversores_unicos") == 33:
                obj["inversores_unicos"] = 36
                obj["nota_inversores"] = "Tras cotejar Bloomberg Línea, la Serie A de clicOH suma JAM Fund, Flexport, FundersClub y Vast VC, y sale Carao Ventures. El denominador pasa de 33 a 36. Los 11 con asistencia estrictamente anterior no cambian: ninguno de los cuatro nuevos figura en las listas."
            for v in obj.values():
                walk(v)
        elif isinstance(obj, list):
            for v in obj:
                walk(v)
    walk(est)
    dump("datos/estudio.json", est)
    print("correcciones aplicadas")


if __name__ == "__main__":
    main()
