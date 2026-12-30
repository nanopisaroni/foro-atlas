#!/usr/bin/env python3
"""Deduplica avisos de LinkedIn y escribe datos/avisos-tech-cordoba.csv."""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
J = json.loads((ROOT / "datos" / "linkedin_cordoba2.json").read_text(encoding="utf-8")) + json.loads(
    (ROOT / "datos" / "linkedin_cordoba.json").read_text(encoding="utf-8")
)
seen = {}
for j in J:
    seen[(j["company"], j["title"])] = j
rows = list(seen.values())

factory = {"FullStack","Formulated Automation","Bluelight","AgileEngine","Reboot Monkey","Darwoft","Coderio | Software Company","EPAM Systems","Endava","Nortal","SEGULA Technologies","Solvo Global","Somewhere","100Hires.com - Attract, Interview, and Hire the Best Candidates Faster by Using AI","DEINSA GLOBAL","PROXIMO","BlackBox Strategies","Sweat Pants Agency","ANJOR","Hi Next","Alignerr","C-Serv","Snowheap","Huzzle.com","Trafilea","UN/COMMON","Superside","Kraken","Reap","CookUnity","TuxCare"}
techmult = {"Claro Argentina","Marvell Technology","Celero Communications","Mercado Libre","SecurityScorecard","Cloudbeds","Proofpoint","PedidosYa","Halter","PadSplit","Yakú Chile","Hornetsecurity","Minor Hotels Europe and Americas","KONE","Verisure","Propio Language Services","Cencosud"}
fin = {"Naranja X","Banco Supervielle","IOL Inversiones","Grupo Sancor Seguros","Suizo Argentina","Félix","Spines","Yalo","CoverGo | Insurtech"}
industria = {"Grupo Arcor","Molinos Fénix Alimentos","Porta Hnos. S.A.","BIC","Sika","Veolia | Water Tech","Cervecería y Maltería Quilmes","Grupo Cepas","Laboratorio Elea","Grido","Adecoagro","CALYCON S.A.","GS BIO Implantes Quirúrgicos S.A","SanCor Salud Grupo de Medicina Privada","Sanatorio Allende S.A.","SIPSSA Medicina Personalizada"}
edu = {"Universidad Siglo 21","Universia Argentina","Universidad Blas Pascal","CITES","Universidad Católica De Córdoba","UNC"}


def cat(co):
    if co in edu:
        return "Universidades"
    if co in fin:
        return "Fintech, banca y seguros"
    if co in factory:
        return "Software factory y agencias"
    if co in techmult:
        return "Multinacionales tech y producto"
    if co in industria:
        return "Industria, agro y consumo"
    return "Logística, comercio y servicios"


out = ROOT / "datos" / "avisos-tech-cordoba.csv"
with out.open("w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["empresa", "categoria", "puesto", "fecha", "ubicacion", "url"])
    for r in sorted(rows, key=lambda x: (cat(x["company"]), x["company"], x["title"])):
        w.writerow([r["company"], cat(r["company"]), r["title"], r["date"], r["loc"], r["url"]])
print("ok", len(rows), out)
