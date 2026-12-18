import json
from openpyxl import Workbook
from openpyxl.styles import Font

D = json.load(open("/home/nanobot/foro-atlas/seriea.json"))
wb = Workbook(); ws = wb.active; ws.title = "Serie A en Cordoba"
ws.append(["Empresa", "Casa matriz", "Anio Serie A", "Monto", "Lead", "Vinculo", "Detalle", "Confianza", "Fuente"])
for c in ws[1]:
    c.font = Font(bold=True)
for x in D:
    ws.append([x["name"], x["hq"], x["year"], x["amount"], x["lead"], x["kind"], x["detail"], x["conf"], x["src"]])
for i, w in enumerate([18, 20, 12, 12, 26, 12, 60, 10, 60], 1):
    ws.column_dimensions[chr(64 + i)].width = w
wb.save("/home/nanobot/startups-serie-a-cordoba.xlsx")
print("ok", len(D))
