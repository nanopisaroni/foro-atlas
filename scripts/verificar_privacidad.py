#!/usr/bin/env python3
"""Comprueba que no queden correos ni teléfonos personales en datos/ y site/."""
from __future__ import annotations

import re
import sys
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+\s*\d[\d\s\-./]{6,}")
SKIP_SUFFIX = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".woff", ".woff2"}


def scan_text(path: Path, text: str, hits: list) -> None:
    for i, line in enumerate(text.splitlines(), 1):
        for m in EMAIL_RE.finditer(line):
            hits.append((str(path.relative_to(ROOT)), i, "correo", m.group(0)))
        for m in PHONE_RE.finditer(line):
            hits.append((str(path.relative_to(ROOT)), i, "telefono", m.group(0).strip()))


def main() -> int:
    hits = []
    for folder in (ROOT / "datos", ROOT / "site"):
        for path in folder.rglob("*"):
            if not path.is_file() or path.suffix.lower() in SKIP_SUFFIX:
                continue
            if path.suffix.lower() == ".xlsx":
                wb = load_workbook(path, data_only=True)
                for ws in wb.worksheets:
                    for r_i, row in enumerate(ws.iter_rows(values_only=True), 1):
                        for val in row:
                            if val is None:
                                continue
                            scan_text(path, str(val), hits)
                            # scan_text uses line numbers from the cell string; rewrite with row
                            if hits and hits[-1][0] == str(path.relative_to(ROOT)):
                                pass
                # redo xlsx more carefully
                hits[:] = [h for h in hits if h[0] != str(path.relative_to(ROOT))]
                for ws in wb.worksheets:
                    for r_i, row in enumerate(ws.iter_rows(values_only=True), 1):
                        blob = " | ".join("" if v is None else str(v) for v in row)
                        for m in EMAIL_RE.finditer(blob):
                            hits.append((str(path.relative_to(ROOT)), r_i, "correo", m.group(0)))
                        for m in PHONE_RE.finditer(blob):
                            hits.append((str(path.relative_to(ROOT)), r_i, "telefono", m.group(0).strip()))
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            scan_text(path, text, hits)

    correos = [h for h in hits if h[2] == "correo"]
    telefonos = [h for h in hits if h[2] == "telefono"]
    print(f"correos: {len(correos)}")
    print(f"telefonos: {len(telefonos)}")
    for h in hits[:50]:
        print(f"  {h[0]}:{h[1]} {h[2]} {h[3]}")
    if correos or telefonos:
        return 1
    print("ok: 0 correos y 0 telefonos personales")
    return 0


if __name__ == "__main__":
    sys.exit(main())
