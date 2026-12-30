#!/usr/bin/env python3
"""Valida las plantillas de aportes/: columnas, evidencia, fuente y privacidad."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APORTES = ROOT / "aportes"
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+\s*\d[\d\s\-./]{6,}")
NIVELES = {"verificado", "declarado", "estimado"}

PLANTILLAS = {
    "correcciones.csv": [
        "archivo_origen", "capitulo", "registro_o_entidad", "campo", "valor_actual",
        "valor_propuesto", "fuente_url", "nivel_evidencia", "nota", "fecha", "autor",
    ],
    "nuevos-fundadores.csv": [
        "startup", "fundador", "rol", "trayectoria_previa", "escuela_o_universidad",
        "fuente_url", "nivel_evidencia", "nota", "fecha", "autor",
    ],
    "nuevas-rondas.csv": [
        "startup", "ronda", "fecha_ronda", "monto_usd", "inversores",
        "fuente_url", "nivel_evidencia", "nota", "fecha", "autor",
    ],
    "nuevos-actores.csv": [
        "nombre", "tipo_actor", "origen", "vinculo_cordoba",
        "fuente_url", "nivel_evidencia", "nota", "fecha", "autor",
    ],
}


def main() -> int:
    errores = []
    for nombre, columnas in PLANTILLAS.items():
        path = APORTES / nombre
        if not path.exists():
            errores.append(f"{nombre}: no existe")
            continue
        with path.open(encoding="utf-8", newline="") as fh:
            reader = csv.DictReader(fh)
            fields = reader.fieldnames or []
            if fields != columnas:
                errores.append(f"{nombre}: columnas {fields} != {columnas}")
                continue
            for i, row in enumerate(reader, 2):
                if not any((row.get(c) or "").strip() for c in columnas):
                    continue
                fuente = (row.get("fuente_url") or "").strip()
                nivel = (row.get("nivel_evidencia") or "").strip()
                if not fuente:
                    errores.append(f"{nombre}:{i} fuente_url vacía")
                if nivel not in NIVELES:
                    errores.append(f"{nombre}:{i} nivel_evidencia inválido: {nivel!r}")
                blob = " ".join(row.get(c) or "" for c in columnas)
                if EMAIL_RE.search(blob):
                    errores.append(f"{nombre}:{i} contiene un correo")
                if PHONE_RE.search(blob):
                    errores.append(f"{nombre}:{i} contiene un teléfono")
    if errores:
        print("errores:")
        for e in errores:
            print(" -", e)
        return 1
    print("ok: plantillas válidas")
    return 0


if __name__ == "__main__":
    sys.exit(main())
