#!/usr/bin/env python3
"""Quita correos y teléfonos personales de datos/ y site/.

No reescribe el historial de git. Los valores siguen en commits anteriores.
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")
PHONE_RE = re.compile(r"\+\s*\d[\d\s\-./]{6,}")
PLACEHOLDER = "(correo personal)"
csv.field_size_limit(10_000_000)


def strip_email_column(path: Path) -> int:
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        fieldnames = list(reader.fieldnames or [])
        rows = list(reader)
    if "email" not in fieldnames:
        # still scrub leftover emails in other columns
        changed = 0
        new_fields = fieldnames
    else:
        new_fields = [c for c in fieldnames if c != "email"]
        changed = len(rows)
    out_rows = []
    for row in rows:
        new = {}
        for k in new_fields:
            val = row.get(k) or ""
            new_val = EMAIL_RE.sub(PLACEHOLDER, val)
            new_val = PHONE_RE.sub("", new_val).strip()
            if new_val != val:
                changed += 1
            new[k] = new_val
        out_rows.append(new)
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=new_fields)
        writer.writeheader()
        writer.writerows(out_rows)
    return changed


def scrub_text(text: str) -> str:
    text = EMAIL_RE.sub(PLACEHOLDER, text)
    text = PHONE_RE.sub("", text)
    return text


def scrub_json(path: Path) -> int:
    raw = path.read_text(encoding="utf-8")
    new = scrub_text(raw)
    if path.name == "universe_groups.json":
        data = json.loads(new)
        rebuilt = {}
        n = 1
        for key, val in data.items():
            disp = val.get("disp") or ""
            blob = f"{key} {disp}".lower()
            if (
                PLACEHOLDER in key
                or PLACEHOLDER in disp
                or "gmail com" in blob
                or "hotmail com" in blob
                or "yahoo com" in blob
                or EMAIL_RE.search(key)
                or EMAIL_RE.search(disp)
            ):
                new_key = f"correo personal {n}"
                val = dict(val)
                val["disp"] = PLACEHOLDER
                rebuilt[new_key] = val
                n += 1
            else:
                rebuilt[key] = val
        path.write_text(json.dumps(rebuilt, ensure_ascii=False), encoding="utf-8")
        return n - 1
    if new != raw:
        path.write_text(new, encoding="utf-8")
        return 1
    return 0


def scrub_xlsx(path: Path) -> int:
    wb = load_workbook(path)
    changed = 0
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for cell in row:
                if cell.value is None or not isinstance(cell.value, str):
                    continue
                new = scrub_text(cell.value)
                new = re.sub(r"[ \t]{2,}", " ", new).strip()
                if new != cell.value:
                    cell.value = new
                    changed += 1
    if changed:
        wb.save(path)
    return changed


def scrub_csv_generic(path: Path) -> int:
    raw = path.read_text(encoding="utf-8")
    new = scrub_text(raw)
    if new != raw:
        path.write_text(new, encoding="utf-8")
        return 1
    return 0


def main() -> None:
    foro = ROOT / "datos" / "foro-ediciones"
    for path in sorted(foro.glob("*.csv")):
        n = strip_email_column(path)
        print(f"foro {path.name}: {n}")

    for folder in (ROOT / "datos", ROOT / "site"):
        for path in folder.rglob("*"):
            if not path.is_file():
                continue
            if path.suffix.lower() == ".json":
                n = scrub_json(path)
                if n:
                    print(f"json {path.relative_to(ROOT)}: {n}")
            elif path.suffix.lower() == ".csv" and "foro-ediciones" not in path.parts:
                n = scrub_csv_generic(path)
                if n:
                    print(f"csv {path.relative_to(ROOT)}: {n}")
            elif path.suffix.lower() in {".html", ".js", ".md"}:
                raw = path.read_text(encoding="utf-8")
                new = scrub_text(raw)
                if new != raw:
                    path.write_text(new, encoding="utf-8")
                    print(f"text {path.relative_to(ROOT)}")
            elif path.suffix.lower() == ".xlsx":
                n = scrub_xlsx(path)
                if n:
                    print(f"xlsx {path.relative_to(ROOT)}: {n}")

    # CEO fields in directorio26: leftover slashes after phone strip
    dpath = ROOT / "datos" / "directorio26.json"
    data = json.loads(dpath.read_text(encoding="utf-8"))
    n = 0
    for row in data:
        ceo = row.get("ceo") or ""
        cleaned = PHONE_RE.sub("", ceo)
        cleaned = EMAIL_RE.sub(PLACEHOLDER, cleaned)
        cleaned = re.sub(r"\s*/\s*", " ", cleaned)
        cleaned = re.sub(r"\s{2,}", " ", cleaned).strip(" /")
        if cleaned != ceo:
            row["ceo"] = cleaned
            n += 1
    dpath.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"directorio26 ceo cleaned: {n}")


if __name__ == "__main__":
    main()
