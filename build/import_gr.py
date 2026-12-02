#!/usr/bin/env python3
"""Normalise Greek Ministry of Health price bulletins (EOF-authorised medicines) into one CSV.

Usage:
  python3 -I build/import_gr.py OUT.csv RX.xlsx [OTC.xlsx ...]

Sources (moh.gov.gr > Τιμές Φαρμάκων):
  RX  : "Επικαιροποίηση Δελτίου Τιμών Φαρμάκων" (consolidated price bulletin, all priced medicines)
  OTC : "Αναθεώρηση Καταλόγου ΜΗ.ΣΥ.ΦΑ." + quarterly "Δελτίο Τιμών Νέων ΜΗ.ΣΥ.ΦΑ." (non-prescription medicines)
The EOF code is 9 digits: 5 product + 2 presentation (form/strength) + 2 pack.
"""
import csv
import re
import sys

import openpyxl

COLS = {
    "code": ("κωδικός", "κωδικοσ"),
    "barcode": ("barcode",),
    "description": ("προϊόν", "περιγραφή προϊόντος", "ονομασία προϊόντος", "ονομασια προϊοντος"),
    "atc": ("atc",),
    "non_reimbursed": ("μη αποζημιούμενο",),
    "otc_flag": ("μησυφα", "μη.συ.φα."),
    "retail_price_eur": ("λιανική τιμή", "ενδεικτική λιανική τιμή"),
    "substances": ("δραστική ουσία", "δραστική/ες"),
    "mah": ("κάτοχος άδειας κυκλοφορίας", "kak", "κακ"),
}


def norm(h):
    return re.sub(r"\s+", " ", str(h or "")).strip().lower()


def read(path, kind):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    out = []
    for ws in wb.worksheets:
        rows = ws.iter_rows(values_only=True)
        head = [norm(h) for h in next(rows)]
        idx = {}
        for key, names in COLS.items():
            for i, h in enumerate(head):
                if h in names:
                    idx[key] = i
                    break
        if "code" not in idx or "description" not in idx:
            continue
        for r in rows:
            def g(k):
                i = idx.get(k)
                v = r[i] if i is not None and i < len(r) else None
                return "" if v is None else str(v).strip()
            code = re.sub(r"\D", "", g("code"))
            if not code:
                continue
            code = code.zfill(9)
            price = g("retail_price_eur").replace(",", ".")
            try:
                price = f"{float(price):.2f}"
            except ValueError:
                price = ""
            out.append({
                "eof_code": code, "product_key": code[:7], "barcode": re.sub(r"\D", "", g("barcode")),
                "description": re.sub(r"\s+", " ", g("description").replace("®", "")),
                "atc": g("atc").replace(" ", "").upper(),
                "substances": re.sub(r"\s+", " ", g("substances")),
                "mah": re.sub(r"\s+", " ", g("mah")),
                "retail_price_eur": price,
                "reimbursed": "no" if (kind == "otc" or g("non_reimbursed").upper() in ("N", "Ν", "X", "Χ", "ΝΑΙ", "YES")) else "yes",
                "otc": "yes" if kind == "otc" else "no",
                "source": path.split("/")[-1],
            })
    return out


def main():
    out_path, rx, *otc = sys.argv[1:]
    rows = {}
    for r in read(rx, "rx"):
        rows[r["eof_code"]] = r
    for p in otc:
        for r in read(p, "otc"):
            if r["eof_code"] in rows:           # already priced: mark as non-prescription
                rows[r["eof_code"]]["otc"] = "yes"
            else:
                rows[r["eof_code"]] = r
    fields = ["eof_code", "product_key", "barcode", "description", "atc", "substances", "mah",
              "retail_price_eur", "reimbursed", "otc", "source"]
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])
    keys = {r["product_key"] for r in rows.values()}
    print(f"{len(rows)} packs, {len(keys)} products, "
          f"{sum(1 for r in rows.values() if r['otc'] == 'yes')} non-prescription packs")


if __name__ == "__main__":
    main()
