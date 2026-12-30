#!/usr/bin/env python3
"""Convierte site/seriea.json en una planilla XLSX dentro de datos/."""
from __future__ import annotations

import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font

ROOT = Path(__file__).resolve().parents[1]
D = json.loads((ROOT / "site" / "seriea.json").read_text(encoding="utf-8"))
wb = Workbook()
ws = wb.active
ws.title = "Serie A en Cordoba"
ws.append(["Empresa", "Casa matriz", "Anio Serie A", "Monto", "Lead", "Vinculo", "Detalle", "Confianza", "Fuente"])
for c in ws[1]:
    c.font = Font(bold=True)
for x in D:
    ws.append([x["name"], x["hq"], x["year"], x["amount"], x["lead"], x["kind"], x["detail"], x["conf"], x["src"]])
for i, w in enumerate([18, 20, 12, 12, 26, 12, 60, 10, 60], 1):
    ws.column_dimensions[chr(64 + i)].width = w
out = ROOT / "datos" / "startups-serie-a-cordoba.xlsx"
wb.save(out)
print("ok", len(D), out)
