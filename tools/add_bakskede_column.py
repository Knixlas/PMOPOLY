"""Add `bakskede` column to all game CSVs.

The new column holds a hex color that visually equals
`skede_color` rendered at 15 % opacity over white — usable as a
solid background fill on card front sides.

Updates two sets of files:
  1. SPELET 2 source of truth (OneDrive)
  2. PMOPOLY/data (app's local copy)

Idempotent: running it twice just overwrites the value with the
same recomputed color.
"""
from __future__ import annotations

import csv
import glob
import os
import sys
from typing import List, Tuple

# ── Skede color blending (15 % over white) ────────────────────────────
ALPHA = 0.15  # 15 % opacity of skede_color over white background


def hex_to_rgb(hex_str: str) -> Tuple[int, int, int]:
    h = hex_str.strip().lstrip("#")
    if len(h) != 6:
        raise ValueError(f"Bad hex: {hex_str!r}")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"


def lighter(skede_hex: str) -> str:
    """Return the solid color equivalent to `skede_hex` at 15 % over white."""
    r, g, b = hex_to_rgb(skede_hex)
    nr = round(ALPHA * r + (1 - ALPHA) * 255)
    ng = round(ALPHA * g + (1 - ALPHA) * 255)
    nb = round(ALPHA * b + (1 - ALPHA) * 255)
    return rgb_to_hex(nr, ng, nb)


# ── Encoding detection (mirrors backend/data_loader.py) ───────────────
def detect_encoding(path: str) -> str:
    for enc in ("utf-8-sig", "utf-8", "cp1252", "latin-1"):
        try:
            with open(path, "r", encoding=enc) as f:
                f.read()
            return enc
        except UnicodeDecodeError:
            continue
    return "latin-1"


def process_file(path: str) -> str:
    """Read CSV, add/update bakskede column, write back. Return status string."""
    enc = detect_encoding(path)
    with open(path, "r", encoding=enc, newline="") as f:
        reader = csv.reader(f, delimiter=";")
        rows = list(reader)
    if not rows:
        return f"SKIP empty: {path}"

    header = rows[0]
    if "skede_color" not in header:
        return f"SKIP no skede_color: {path}"

    skede_idx = header.index("skede_color")
    if "bakskede" in header:
        bakskede_idx = header.index("bakskede")
        added = False
    else:
        # Append new column right after skede_color for tidiness
        bakskede_idx = skede_idx + 1
        header.insert(bakskede_idx, "bakskede")
        added = True

    updates = 0
    for row in rows[1:]:
        # Pad short rows so indexing is safe
        while len(row) < len(header):
            row.append("")

        skede_val = row[skede_idx].strip() if skede_idx < len(row) else ""
        if not skede_val:
            new_val = ""
        else:
            try:
                new_val = lighter(skede_val)
            except ValueError:
                new_val = ""

        if added:
            row.insert(bakskede_idx, new_val)
        else:
            row[bakskede_idx] = new_val
        updates += 1

    # Write back with same encoding & delimiter; preserve BOM if utf-8-sig
    with open(path, "w", encoding=enc, newline="") as f:
        writer = csv.writer(f, delimiter=";", lineterminator="\n")
        writer.writerows(rows)

    verb = "ADDED" if added else "UPDATED"
    return f"{verb} bakskede ({updates} rows): {path}"


def collect_targets() -> List[str]:
    targets: List[str] = []

    # PMOPOLY/data
    pmo_root = r"C:\PMOPOLY\data"
    targets += sorted(glob.glob(os.path.join(pmo_root, "*.csv")))
    targets += sorted(glob.glob(os.path.join(pmo_root, "**", "*.csv"), recursive=True))

    # SPELET 2 source
    spelet2 = r"C:\Users\niklas.sviden\OneDrive - Åke Sundvalls Byggnads AB\SPELET 2"
    for sub in (
        "0. Ledning",
        "1. Projektutveckling",
        "2. Planering",
        "3. Genomförande",
        "4. Förvaltning",
    ):
        targets += sorted(glob.glob(os.path.join(spelet2, sub, "*.csv")))

    # Drop .bak files and dedupe
    seen, uniq = set(), []
    for p in targets:
        if p.endswith(".bak") or p.endswith(".csv.bak"):
            continue
        if p in seen:
            continue
        seen.add(p)
        uniq.append(p)
    return uniq


def main() -> int:
    files = collect_targets()
    if not files:
        print("No CSVs found.", file=sys.stderr)
        return 1

    print(f"Processing {len(files)} CSV files...\n")
    n_added = n_updated = n_skip = 0
    for path in files:
        try:
            status = process_file(path)
        except Exception as exc:
            status = f"ERROR {exc}: {path}"
        print(status)
        if status.startswith("ADDED"):
            n_added += 1
        elif status.startswith("UPDATED"):
            n_updated += 1
        else:
            n_skip += 1

    print(f"\nSummary: {n_added} added, {n_updated} updated, {n_skip} skipped.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
