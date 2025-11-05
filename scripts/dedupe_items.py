#!/usr/bin/env python3
# dedupe_items.py
# Deduplicate a 3-column CSV by "Item No." and produce reports.
# Usage (PowerShell):
#   python .\dedupe_items.py "items.csv" -o items_unique.csv --dups items_duplicates.csv --conflicts items_conflicts.csv
#   python .\dedupe_items.py "items.csv" -o items_unique.csv --keep last

import argparse, csv, sys
from collections import OrderedDict, defaultdict

REQ_COLS = [["Item No.", "Item No"], ["Item Desc"], ["Item Vendor"]]

def find_colnames(header):
    """Map required logical columns to actual header names (tolerate 'Item No.' vs 'Item No')."""
    found = {}
    lower = {h.strip().lower(): h for h in header}
    for choices in REQ_COLS:
        hit = None
        for c in choices:
            key = c.strip().lower()
            if key in lower:
                hit = lower[key]
                break
        if not hit:
            sys.exit(f"Missing required column: one of {choices} not found in header {header}")
        found[choices[0]] = hit
    return found  # keys: 'Item No.', 'Item Desc', 'Item Vendor' -> actual names

def normalize_item_no(s):
    """Trim only. (Do NOT uppercase or strip dashes unless you decide otherwise.)"""
    return (s or "").strip()

def main():
    ap = argparse.ArgumentParser(description="Deduplicate items by 'Item No.' and report duplicates/conflicts.")
    ap.add_argument("input", help="Input CSV path")
    ap.add_argument("-o", "--output", default="items_unique.csv", help="Output deduped CSV path")
    ap.add_argument("--dups", default="items_duplicates.csv", help="Output duplicates CSV path")
    ap.add_argument("--conflicts", default="items_conflicts.csv", help="Output conflicts CSV path")
    ap.add_argument("--keep", choices=["first","last"], default="first", help="Keep first or last occurrence per Item No.")
    args = ap.parse_args()

    with open(args.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        header = reader.fieldnames
        if not header:
            sys.exit("Empty or invalid CSV: no header row found.")
        cols = find_colnames(header)
        itemno_col = cols["Item No."]
        desc_col   = cols["Item Desc"]
        vendor_col = cols["Item Vendor"]

        rows = list(reader)

    # Group by normalized Item No.
    groups = defaultdict(list)
    for r in rows:
        key = normalize_item_no(r.get(itemno_col, ""))
        if key == "":
            # Ignore rows without an item number
            continue
        groups[key].append(r)

    # Build unique set (keep first or last)
    unique_map = OrderedDict()
    for key, lst in groups.items():
        row = lst[-1] if args.keep == "last" else lst[0]
        unique_map[key] = row

    # Write deduped CSV (same header)
    with open(args.output, "w", newline="", encoding="utf-8") as outf:
        w = csv.DictWriter(outf, fieldnames=header)
        w.writeheader()
        for r in unique_map.values():
            w.writerow(r)

    # Write duplicates (only keys with >1 rows)
    dup_rows = []
    for key, lst in groups.items():
        if len(lst) > 1:
            for r in lst:
                dup_rows.append(r)
    if dup_rows:
        with open(args.dups, "w", newline="", encoding="utf-8") as outf:
            w = csv.DictWriter(outf, fieldnames=header)
            w.writeheader()
            w.writerows(dup_rows)
    else:
        # Create an empty file with header to be consistent
        with open(args.dups, "w", newline="", encoding="utf-8") as outf:
            w = csv.DictWriter(outf, fieldnames=header)
            w.writeheader()

    # Write conflicts (same Item No. but differing desc/vendor)
    conflict_header = ["Item No.", "Distinct Item Desc(s)", "Distinct Item Vendor(s)", "Count"]
    conflict_rows = []
    for key, lst in groups.items():
        if len(lst) < 2:
            continue
        descs = { (r.get(desc_col) or "").strip() for r in lst }
        vendors = { (r.get(vendor_col) or "").strip() for r in lst }
        # conflict if more than one unique desc or vendor
        if len(descs) > 1 or len(vendors) > 1:
            conflict_rows.append({
                "Item No.": key,
                "Distinct Item Desc(s)": " | ".join(sorted(d for d in descs if d)),
                "Distinct Item Vendor(s)": " | ".join(sorted(v for v in vendors if v)),
                "Count": len(lst)
            })

    with open(args.conflicts, "w", newline="", encoding="utf-8") as outf:
        w = csv.DictWriter(outf, fieldnames=conflict_header)
        w.writeheader()
        for r in conflict_rows:
            w.writerow(r)

    print(f"Deduped: kept {len(unique_map)} unique items from {sum(len(v) for v in groups.values())} rows.")
    print(f"Duplicates report: {len(dup_rows)} rows written to {args.dups}.")
    print(f"Conflicts report: {len(conflict_rows)} items with mismatched fields written to {args.conflicts}.")
    print(f"Unique output: {args.output}")

if __name__ == "__main__":
    main()
