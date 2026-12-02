"""Greek market layer: EOF-authorised medicines from the Ministry of Health price bulletins.

Input : data/sources/gr_moh_bulletin.csv (made by build/import_gr.py)
Output: one `gr_product` record per EOF product presentation (EOF code without the 2 pack digits),
        with all its packs, barcodes and retail prices, mapped to its natural counterpart.
"""
import csv
import os
import re
from collections import defaultdict

LOOKALIKE = str.maketrans("ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ", "ABEZHIKMNOPTYX")
PACK = re.compile(r"\s(?:BT|BR|FL|TUB|BOX|SET|KIT)\b|\s(?:BT|FL)?\s*X\s*\d|\s\d+\s*X\s", re.I)
STRENGTH = re.compile(r"\(?\d[\d.,+\s]*\)?\s*(?:MG|G|MCG|µG|IU|I\.U\.|MIU|U|%|MMOL|ML)(?![A-Z])[^\s]*", re.I)
FORMWORDS = {"TAB", "TABS", "TABLET", "TABLETS", "CAP", "CAPS", "CAPSULE", "CAPSULES", "SYR", "SYRUP", "CREAM", "GEL",
             "OINT", "OINTMENT", "SUPP", "SOL", "DROPS", "SPRAY", "POWDER", "LOZ", "LOZENGE", "PATCH", "SACHET", "GRAN",
             "EMULSION", "LOTION", "SHAMPOO", "FOAM", "IMPLANT", "INJ", "PEN", "VIAL", "AMP", "ORAL", "CHEW", "EFF",
             "DISP", "PLAST", "MOUTHWASH", "PASTE", "ELIXIR", "SUSP", "INFUSION", "CONC", "PD", "PWD", "INH", "AER",
             "NASPR", "EMUL", "SUS", "PESS", "OVULES", "ENEMA", "GAS", "LIQUID", "FILM", "TOPICAL", "SOLUTION"}
LIQUID = ("SYR", "OR.SOL", "OR.SUS", "OR.SO", "ORAL SOL", "ORAL SUS", "DROPS", "OR.DR", "OR.GTT", "SUSP")
ALIAS = {"cholecalciferol": "colecalciferol", "acetylsalicylic acid": "acetylsalicylic acid",
         "ascorbic acid (vitamin c)": "ascorbic acid"}


def parse(desc):
    d = desc.translate(LOOKALIKE)  # same length: match on Latin look-alikes, slice the original text
    m = PACK.search(d)
    cut_at = m.start() if m else len(d)
    pres, pack = desc[:cut_at].strip(), desc[cut_at:].strip()
    sm = STRENGTH.search(d[:cut_at])
    head = desc[:sm.start()].strip() if sm else pres
    strength = desc[sm.start():sm.end()].strip() if sm else ""
    toks = head.split()
    cut = len(toks)
    for i, t in enumerate(toks):
        bare = t.strip("().,").upper()
        if i > 0 and ("." in t or "/" in t or bare in FORMWORDS):
            cut = i
            break
    brand = " ".join(toks[:cut]) or (toks[0] if toks else desc)
    form = " ".join(toks[cut:])
    return brand.strip(" ,"), form, strength, pres, pack


def strengths(strength, substances):
    """Pair parsed numeric strengths with substance names -> [(name, value_or_None, unit)]."""
    names = [s.strip().lower() for s in re.split(r"[,:;]", substances) if s.strip()]
    names = [ALIAS.get(n, n) for n in names if n not in ("combinations",)]
    s = strength.replace(",", ".")
    m = re.match(r"\(?([\d.+\s]+)\)?\s*(MG|G|MCG|µG|IU|I\.U\.|MIU|U|%|MMOL|ML)", s, re.I)
    if not m:
        return [(n, None, "") for n in names]
    vals = [v for v in m.group(1).split("+") if v.strip()]
    unit = m.group(2).lower().replace("i.u.", "IU").replace("iu", "IU").replace("mcg", "µg")
    try:
        vals = [float(v) for v in vals]
    except ValueError:
        return [(n, None, "") for n in names]
    if len(vals) == len(names):
        return list(zip(names, vals, [unit] * len(vals)))
    if len(names) == 1 and vals:
        return [(names[0], vals[0], unit)]
    return [(n, None, "") for n in names]


PAED_WORDS = ("CHILD", "PAED", "PED.", "INFANT", "JUNIOR", "KIDS", "BABY", "ΒΡΕΦ", "ΠΑΙΔ")


def form_code(form, name=""):
    f, n = form.upper(), name.upper()
    if any(w in n for w in PAED_WORDS):
        return "paed"
    if "SUPP" in f:
        return "supp"
    if "SUS" in f:
        return "sus"
    if re.search(r"DR\b|DRO|GTT|DROPS", f) and "EY" not in f and "NAS" not in f and "EAR" not in f:
        return "drops"
    if "SYR" in f or "ELIX" in f or re.search(r"OR(AL)?[ .]*(SOL|SO\b|SO\.|SUS|DR|GTT|EMUL|LIQ)", f):
        return "syr"
    return "tab"


def build_greek(root, subst, map_substance, natural_formula):
    path = os.path.join(root, "data/sources/gr_moh_bulletin.csv")
    if not os.path.exists(path):
        return [], set()
    groups = defaultdict(list)
    for r in csv.DictReader(open(path, encoding="utf-8")):
        groups[r["product_key"]].append(r)
    records, brands = [], set()
    for key in sorted(groups):
        packs = groups[key]
        first = packs[0]
        brand, form, strength, pres, _ = parse(first["description"])
        brands.add(brand.split()[0].upper())
        atc = first["atc"]
        mapping = subst[atc]["mapping"] if atc in subst else map_substance(atc or "Z", first["substances"])
        ings = strengths(strength, first["substances"])
        nf = natural_formula(mapping, [i for i in ings if i[1] is not None] or [], form_code(form, first["description"]))
        records.append({
            "id": f"NM-G{key}", "type": "gr_product", "market": "GR", "brand": brand,
            "name": pres, "dosage_form": form, "strength": strength, "atc": atc,
            "who_name": subst[atc]["name"] if atc in subst else None,
            "chemistry": subst[atc].get("chemistry") if atc in subst else None,
            "ingredients": [{"name": n, "strength": (f"{v:g} {u}" if v is not None else None)} for n, v, u in ings],
            "marketing_authorisation_holder": first["mah"],
            "prescription": "no (ΜΗ.ΣΥ.ΦΑ.)" if any(p["otc"] == "yes" for p in packs) else "yes",
            "packs": [{"eof_code": p["eof_code"], "barcode": p["barcode"],
                       "pack": parse(p["description"])[4] or p["description"],
                       "retail_price_eur": p["retail_price_eur"], "reimbursed": p["reimbursed"]} for p in packs],
            "source": "Greek Ministry of Health price bulletins of EOF-authorised medicines (" +
                      ", ".join(sorted({p["source"] for p in packs})) + ")",
            "mapping": mapping, "natural_formula": nf,
        })
    return records, brands
