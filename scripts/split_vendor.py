# split_vendor.py
import csv, argparse, os, re

def extract_vendor(v: str):
    """Return (vendor_no_digits, vendor_name). Empty vendor_no if not numeric-leading."""
    t = (v or "").strip().strip('"').strip()
    if not t:
        return "", ""
    m = re.match(r"^(\d+)\s*[-–]\s*(.+)$", t)
    if m:
        return m.group(1), m.group(2).strip()
    m = re.match(r"^(\d+)$", t)
    if m:
        return m.group(1), ""
    # no numeric-leading code
    return "", t

def main():
    ap = argparse.ArgumentParser(description="Split vendor number and name into separate columns.")
    ap.add_argument("input", help="input CSV (utf-8/utf-8-sig)")
    ap.add_argument("-o", "--output", help="output CSV (default: <input>_vendor_clean.csv)")
    ap.add_argument("--strip-commas", dest="strip_commas", action="store_true",
                    help="remove commas from Vendor Name so output never gets quoted")
    ap.add_argument("--only-numeric", dest="only_numeric", action="store_true",
                    help="skip rows whose 'Item Vendor' does NOT start with digits")
    args = ap.parse_args()

    out_path = args.output or os.path.splitext(args.input)[0] + "_vendor_clean.csv"

    with open(args.input, "r", encoding="utf-8-sig", newline="") as f_in, \
         open(out_path, "w", encoding="utf-8", newline="") as f_out:

        r = csv.DictReader(f_in)
        required = {"Item No.", "Item Desc", "Item Vendor"}
        missing = [c for c in required if c not in r.fieldnames]
        if missing:
            raise SystemExit(f"Missing columns: {missing}")

        fieldnames = ["Item No.", "Item Desc", "Vendor No", "Vendor Name"]
        w = csv.DictWriter(f_out, fieldnames=fieldnames, quoting=csv.QUOTE_MINIMAL)
        w.writeheader()

        total = kept = split_ok = skipped = 0
        for row in r:
            total += 1
            vno, vname = extract_vendor(row.get("Item Vendor", ""))
            if args.only_numeric and not vno:
                skipped += 1
                continue
            if args.strip_commas and vname:
                vname = vname.replace(",", "")
            w.writerow({
                "Item No.": (row.get("Item No.", "") or "").strip(),
                "Item Desc": (row.get("Item Desc", "") or "").strip(),
                "Vendor No": vno,
                "Vendor Name": (vname or "").strip(),
            })
            kept += 1
            if vno:
                split_ok += 1

    print(f"Wrote {kept} rows → {out_path}")
    print(f"Split successes (numeric vendor no): {split_ok}")
    if args.only_numeric:
        print(f"Skipped non-numeric vendor rows: {skipped} / total {total}")
    else:
        print(f"No-number / no-separator rows kept with empty Vendor No: {kept - split_ok}")

if __name__ == "__main__":
    main()
