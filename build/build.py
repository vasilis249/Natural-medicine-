#!/usr/bin/env python3
"""Build the Natural Medicine database.

Inputs
  data/sources/who_atc_ddd.csv               WHO ATC/DDD index (via github.com/fabkury/atcd)
  data/sources/who_atc_ddd_combinations.csv  WHO DDDs for combination products
  data/sources/chemistry.csv                 formula / MW / InChIKey (derived from DrugBank open data with RDKit)
  data/curated/*.txt                         curated products, strengths, brands, combinations
  build/botanicals.py, identical.py, class_rules.py

Outputs
  data/medicines.jsonl     every record (WHO substances, products, combinations, brand products)
  data/medicines.csv       flat table of the same
  data/botanicals.json     botanical monograph library
  docs/coverage.md         statistics
  docs/catalogue/*.md      human-readable catalogue per ATC anatomical group
"""
import csv
import json
import os
import re
import sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from botanicals import B  # noqa: E402
from greek import build_greek  # noqa: E402
from class_rules import R, match as rule_match  # noqa: E402
import identical  # noqa: E402

SEVERITY = ["do_not_substitute", "not_applicable", "no_equivalent", "adjunct_only",
            "supervised_alternative", "functional", "is_botanical", "identical"]
STATUS_LABEL = {
    "identical": "Natural source of the SAME molecule - exact dose possible",
    "is_botanical": "The medicine IS a herbal preparation",
    "functional": "Botanical alternative with evidence (self-care conditions)",
    "supervised_alternative": "Botanical option for mild cases ONLY with a doctor - never stop the medicine yourself",
    "adjunct_only": "Botanicals may support alongside the medicine - never instead",
    "no_equivalent": "No reliable botanical equivalent - use the medicine",
    "do_not_substitute": "CRITICAL - do not substitute; replacing it can cause serious harm",
    "not_applicable": "Not applicable (diagnostic, vaccine, IV fluid, contrast, radiopharmaceutical)",
}
FORMS = {
    "tab": "tablet", "cap": "capsule", "eff": "effervescent tablet", "mr": "modified-release tablet/capsule",
    "chew": "chewable tablet", "odt": "orodispersible tablet", "sus": "oral suspension", "sol": "oral solution",
    "syr": "syrup", "drops": "oral drops", "inj": "injection", "inf": "infusion", "cream": "cream", "gel": "gel",
    "oint": "ointment", "lot": "lotion", "patch": "transdermal patch", "inh": "inhaler", "neb": "nebuliser solution",
    "nasal": "nasal spray", "eye": "eye drops", "eyeoint": "eye ointment", "ear": "ear drops", "supp": "suppository",
    "pess": "pessary", "vag": "vaginal preparation", "sach": "sachet", "loz": "lozenge", "sl": "sublingual tablet",
    "spray": "spray", "pen": "prefilled pen/syringe", "implant": "implant", "shampoo": "shampoo", "gran": "granules",
    "powder": "powder", "depot": "depot injection", "rectal": "rectal solution", "buccal": "buccal tablet",
    "mouthwash": "mouthwash", "oral": "oral gel", "sus 10": "oral suspension",
}
LIQUID_ORAL = {"sus", "sol", "syr", "drops"}
# electrolytes / buffer salts that do not drive a combination's therapeutic class
INACTIVE_IN_COMBOS = ("B05", "A12B", "A12C", "V03AN", "V04", "V06")


# ------------------------------------------------------------------ loading
def load_who():
    rows = list(csv.DictReader(open(os.path.join(ROOT, "data/sources/who_atc_ddd.csv"), encoding="utf-8")))
    names, ddd = {}, defaultdict(list)
    for r in rows:
        code = r["atc_code"]
        names.setdefault(code, r["atc_name"])
        if len(code) == 7 and r["ddd"] not in ("NA", ""):
            ddd[code].append({"ddd": r["ddd"], "unit": r["uom"], "route": r["adm_r"],
                              "note": None if r["note"] in ("NA", "") else r["note"]})
    return names, ddd


def load_chemistry():
    p = os.path.join(ROOT, "data/sources/chemistry.csv")
    chem = {}
    if os.path.exists(p):
        for r in csv.DictReader(open(p, encoding="utf-8")):
            chem[r["atc_code"]] = {k: r[k] for k in ("drugbank_id", "formula", "molar_mass_g_mol", "inchikey")}
    return chem


# ------------------------------------------------------------------ mapping logic
def expand(components, extra_note=None):
    out = []
    for c in components:
        b = B.get(c["botanical"])
        if not b:
            raise KeyError(f"unknown botanical {c['botanical']}")
        out.append({"botanical": b["id"], "latin": b["latin"], "name": b["common"], "use": c["use"],
                    "preparation": b["preparation"], "dose": c.get("dose") or b["dose"], "max_per_day": b["max_per_day"],
                    "route": b["route"], "evidence_grade": b["evidence_grade"], "dois": b["verified_dois"]})
    return out


def map_substance(code, name):
    prefix, rule = rule_match(code)
    if rule is None:
        rule = {"status": "no_equivalent", "rationale": "No class rule.", "components": [], "avoid": [], "note": ""}
    status = rule["status"]
    comps = list(rule["components"])
    origin = None
    hit = identical.lookup(name)
    if hit and hit[1]["kind"] != "synthetic":
        key, idm = hit
        origin = {"kind": idm["kind"], "source": idm["source"], "feasibility": idm["feasibility"],
                  "note": idm["note"] or None}
        usable = idm["feasibility"] in ("recommended", "with_care")
        if usable and status not in ("do_not_substitute", "not_applicable") and idm["kind"] in ("identical", "is_botanical"):
            status = "is_botanical" if idm["kind"] == "is_botanical" else "identical"
            if idm["botanical"]:
                comps = [{"botanical": idm["botanical"], "use": "same substance"}] + \
                        [c for c in comps if c["botanical"] != idm["botanical"]]
        elif idm["kind"] == "precursor" and idm["botanical"] and usable is False and \
                status not in ("do_not_substitute", "not_applicable") and \
                idm["botanical"] not in [c["botanical"] for c in comps]:
            comps.insert(0, {"botanical": idm["botanical"], "use": "natural precursor (not equivalent)"})
    note = rule["note"] or None
    if status in ("functional", "supervised_alternative", "adjunct_only") and not comps:
        status = "no_equivalent"
        note = ((note + " ") if note else "") + "No specific botanical is mapped for this substance yet."
    return {"status": status, "status_label": STATUS_LABEL[status], "rule": prefix,
            "rationale": rule["rationale"], "natural_origin": origin,
            "botanicals": expand(comps), "avoid_with_this_medicine": rule["avoid"],
            "note": note}


def to_mg(value, unit):
    u = unit.strip().split("/")[0].strip()
    f = {"mg": 1, "g": 1000, "µg": 0.001, "mcg": 0.001}.get(u)
    return None if f is None else value * f


def identical_dose(name, value, unit):
    """Exact natural-source dose for an identical-compound ingredient, or None."""
    hit = identical.lookup(name)
    if not hit:
        return None
    idm = hit[1]
    if idm["kind"] not in ("identical", "is_botanical") or idm["feasibility"] not in ("recommended", "with_care"):
        return None
    if unit.strip().upper() == "IU" and "calciferol" in name:
        return {"botanical": idm["botanical"], "source": idm["source"], "amount": f"{value:g} IU",
                "calculation": "1:1 (same molecule)"}
    if idm["marker_fraction"] and value is not None:
        mg = to_mg(value, unit)
        if mg is None:
            return None
        mass = mg / idm["marker_fraction"]
        amount = f"{mass:.0f} mg" if mass < 10000 else f"{mass/1000:.1f} g"
        out = {"botanical": idm["botanical"], "source": idm["source"], "amount": amount,
               "calculation": f"{mg:g} mg ÷ {idm['marker_fraction']} = {amount}"}
        if idm["note"]:
            out["note"] = idm["note"]
        if mass > 2500:
            out["practicality"] = ("Large mass per dose - split over the day, or use a more concentrated "
                                   "standardised extract (recalculate with its % content).")
        return out
    return None


# botanicals with an established use in children (others are adult-only in this database)
CHILD_OK = {"honey_oral", "ivy_leaf", "thyme", "marshmallow", "chamomile", "colloidal_oat", "calendula", "aloe_gel",
            "fennel_caraway", "psyllium"}
PAEDIATRIC = {"sus", "sol", "syr", "drops", "supp", "paed"}  # liquids/suppositories: mostly children's use


def natural_formula(mapping, ingredients, form_code):
    """ingredients: list of (name, value(float|None), unit)."""
    st = mapping["status"]
    if st in ("do_not_substitute", "not_applicable", "no_equivalent"):
        return None
    if form_code in PAEDIATRIC:
        mapping = dict(mapping, botanicals=[b for b in mapping["botanicals"] if b["botanical"] in CHILD_OK])
    parts = []
    for nm, val, unit in ingredients:
        d = identical_dose(nm, val, unit) if val is not None else None
        if d:
            parts.append({"replaces": f"{nm} {val:g} {unit}", "type": "exact (same molecule)", **d})
    used = {p["botanical"] for p in parts}
    for b in mapping["botanicals"]:
        if b["botanical"] in used:
            continue
        parts.append({"replaces": b["use"], "type": "functional (own evidence-based dose; not scaled to drug strength)",
                      "botanical": b["botanical"], "source": f"{b['name']} ({b['latin']}) - {b['preparation']}",
                      "amount": b["dose"], "max_per_day": b["max_per_day"], "route": b["route"],
                      "evidence_grade": b["evidence_grade"], "dois": b.get("dois", [])})
    if not parts:
        if form_code in PAEDIATRIC:
            return {"components": [], "children": "No botanical alternative is established for children for this "
                    "medicine. Use the medicine as directed by a doctor or pharmacist."}
        return None
    f = {"components": parts[:5]}
    if st == "supervised_alternative":
        f["condition"] = "Only for mild cases, decided together with a doctor. Never stop the prescribed medicine on your own."
    if st == "adjunct_only":
        f["condition"] = "Take ALONGSIDE the medicine, not instead. Check interactions with a pharmacist."
    if form_code in PAEDIATRIC:
        f["children"] = ("Children's product / oral liquid: only botanicals with established use in children are listed; "
                         "doses must be "
                         "adjusted for age and weight by a pharmacist. Adult-only herbs (e.g. willow bark, an aspirin "
                         "relative) are deliberately excluded.")
    elif form_code in LIQUID_ORAL:
        f["children"] = "If given to a child: the botanical doses above are adult doses and most are not established for children."
    return f


# ------------------------------------------------------------------ curated parsing
NUM = re.compile(r"^[\d.,\-/]+$")


def parse_forms(spec):
    out = []
    for chunk in [c.strip() for c in spec.split(";") if c.strip()]:
        toks = chunk.split()
        i = 0
        while i < len(toks) and not re.match(r"^\d", toks[i]):
            i += 1
        form = " ".join(toks[:i]) or "unit"
        if i >= len(toks):
            out.append((form, [(None, "")]))
            continue
        vals, unit = toks[i], " ".join(toks[i + 1:])
        if vals.endswith("%"):
            vals, unit = vals[:-1], "%" + ((" " + unit) if unit else "")
        strengths = []
        for v in vals.split(","):
            try:
                strengths.append((float(v), unit))
            except ValueError:
                strengths.append((None, f"{v} {unit}".strip()))
        out.append((form, strengths))
    return out


def parse_brands(spec):
    out = []
    for chunk in [c.strip() for c in spec.split(";") if c.strip()]:
        mk, _, rest = chunk.partition(" ")
        for b in [x.strip() for x in rest.split(",") if x.strip()]:
            out.append((mk, b))
    return out


ING = re.compile(r"^(.*?)\s+([\d.]+)\s*(mg/g|µg/g|mg|g|µg|mcg|IU|MIU|U|%|mmol|mL)(?![A-Za-z])(.*)$")
# preferred ATC code for ingredients that have several codes, when the combination hint does not decide
PREFERRED = {"phenylephrine": "R01BA03", "pseudoephedrine": "R01BA02", "chlorphenamine": "R06AB04",
             "codeine": "R05DA04", "caffeine": "N06BC01", "tetracycline": "J01AA07", "metronidazole": "P01AB01",
             "clindamycin": "J01FF01", "naloxone": "V03AB15", "ritonavir": "J05AE03", "ethinylestradiol": "G03CA01",
             "levonorgestrel": "G03AC03", "dextromethorphan": "R05DA09", "guaifenesin": "R05CA03",
             "sodium bicarbonate": "B05XA02", "glucose": "V06DC01", "calcium carbonate": "A12AA04",
             "magnesium carbonate": "A02AA01", "potassium chloride": "A12BA01", "sodium chloride": "B05XA03",
             "acetylsalicylic acid": "N02BA01", "ibuprofen": "M01AE01", "paracetamol": "N02BE01",
             "colecalciferol": "A11CC05", "folic acid": "B03BB01", "timolol": "S01ED01"}


def parse_combo_ingredients(spec):
    out = []
    for part in [p.strip() for p in spec.split("+")]:
        m = ING.match(part)
        if m:
            out.append((m.group(1).strip(), float(m.group(2)), m.group(3)))
        else:
            out.append((part, None, ""))
    return out


# ------------------------------------------------------------------ main build
def main():
    names, ddd = load_who()
    chem = load_chemistry()
    level5 = {c: n for c, n in names.items() if len(c) == 7}
    by_name = defaultdict(list)
    for c, n in level5.items():
        by_name[n.lower()].append(c)

    def group_path(code):
        return [{"code": code[:n], "name": names.get(code[:n])} for n in (1, 3, 4, 5) if code[:n] in names]

    records, problems = [], []
    subst = {}

    # 1. WHO substances ----------------------------------------------------------
    for code in sorted(level5):
        name = level5[code]
        m = map_substance(code, name)
        rec = {"id": f"WHO-{code}", "type": "who_substance", "name": name, "atc": code,
               "atc_path": group_path(code), "chemistry": chem.get(code),
               "who_defined_daily_dose": ddd.get(code) or None, "mapping": m}
        if ddd.get(code):
            d = ddd[code][0]
            try:
                val = float(d["ddd"])
            except ValueError:
                val = None
            rec["natural_formula_for_ddd"] = natural_formula(m, [(name, val, d["unit"])] if val else [], "tab")
        else:
            rec["natural_formula_for_ddd"] = natural_formula(m, [], "tab")
        records.append(rec)
        subst[code] = rec

    def resolve(name, hint):
        n = name.lower()
        if n == "acetylsalicylic acid" and hint and hint[0] in "BC":
            return "B01AC06"  # antiplatelet use in cardiovascular combinations
        cands = by_name.get(n, [])
        if cands:
            pref = [c for c in cands if hint and c.startswith(hint[:4])] or \
                   [c for c in cands if hint and c.startswith(hint[:3])] or \
                   ([PREFERRED[n]] if n in PREFERRED and PREFERRED[n] in cands else []) or \
                   [c for c in cands if hint and c[0] == hint[0]] or cands
            return pref[0]
        if hint in level5:
            return hint
        return None

    # 2. curated single-ingredient products ------------------------------------------
    pid = 0
    bid = 0
    for fn in sorted(os.listdir(os.path.join(ROOT, "data/curated"))):
        if not fn.startswith("products_"):
            continue
        for line in open(os.path.join(ROOT, "data/curated", fn), encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = [p.strip() for p in line.split("|")]
            if len(parts) != 4:
                problems.append(f"{fn}: bad line {line[:60]}")
                continue
            name, hint, forms, brands = parts
            code = resolve(name, hint)
            if code is None:
                problems.append(f"{fn}: no ATC match for '{name}' (hint {hint}) - mapped by class")
                m = map_substance(hint, name)
                atc_name = names.get(hint, name)
            else:
                if level5[code].lower() != name.lower():
                    problems.append(f"{fn}: '{name}' -> {code} '{level5[code]}' (by hint)")
                m = subst[code]["mapping"]
                atc_name = level5[code]
            prod_ids = []
            for form, strengths in parse_forms(forms):
                fcode = form.split()[0]
                for val, unit in strengths:
                    pid += 1
                    strength = f"{val:g} {unit}".strip() if val is not None else unit
                    rid = f"NM-P{pid:05d}"
                    prod_ids.append(rid)
                    records.append({
                        "id": rid, "type": "product", "name": f"{name} {strength} {FORMS.get(form, form)}",
                        "ingredients": [{"name": name, "strength": strength, "atc": code or hint}],
                        "dosage_form": FORMS.get(form, form), "atc": code or hint, "who_name": atc_name,
                        "chemistry": chem.get(code) if code else None, "mapping": m,
                        "natural_formula": natural_formula(m, [(name, val, unit)], fcode),
                        "brands": [{"market": mk, "brand": b} for mk, b in parse_brands(brands)]})
            for mk, b in parse_brands(brands):
                bid += 1
                records.append({"id": f"NM-B{bid:05d}", "type": "brand_product", "brand": b, "market": mk,
                                "name": f"{b} ({name})", "ingredients": [{"name": name, "atc": code or hint}],
                                "atc": code or hint, "available_strengths": forms, "product_ids": prod_ids,
                                "mapping_status": m["status"], "status_label": m["status_label"],
                                "see": prod_ids[0] if prod_ids else None})

    # 3. combinations (curated + WHO) ---------------------------------------------------
    cid = 0

    def combo_record(hint, ings, form, brands, source):
        nonlocal cid, bid
        cid += 1
        rid = f"NM-C{cid:05d}"
        maps, ing_out = [], []
        for nm, val, unit in ings:
            code = resolve(nm, hint)
            mm = subst[code]["mapping"] if code else map_substance(hint, nm)
            maps.append(mm)
            ing_out.append({"name": nm, "strength": (f"{val:g} {unit}" if val is not None else None),
                            "atc": code, "status": mm["status"]})
        hint_rule = rule_match(hint)[1]
        pool = [hint_rule["status"]] if hint_rule else []
        pool += [mm["status"] for mm, io in zip(maps, ing_out)
                 if not (io["atc"] or "").startswith(INACTIVE_IN_COMBOS)]
        worst = min(pool or [mm["status"] for mm in maps], key=SEVERITY.index)
        active = [mm["status"] for mm, io in zip(maps, ing_out) if not (io["atc"] or "").startswith(INACTIVE_IN_COMBOS)]
        if active and all(a in ("identical", "is_botanical") for a in active) and \
                worst not in ("do_not_substitute", "not_applicable"):
            worst = "identical"
        comps, seen, avoid = [], set(), []
        for mm in maps:
            for b in mm["botanicals"]:
                if b["botanical"] not in seen:
                    seen.add(b["botanical"])
                    comps.append(b)
            avoid += [a for a in mm["avoid_with_this_medicine"] if a not in avoid]
        combined = {"status": worst, "status_label": STATUS_LABEL[worst], "botanicals": comps,
                    "avoid_with_this_medicine": avoid,
                    "rationale": " | ".join(sorted({mm["rationale"] for mm in maps}))}
        fcode = form.split()[0] if form else "tab"
        label = " + ".join(f"{nm} {val:g} {unit}" if val is not None else nm for nm, val, unit in ings)
        rec = {"id": rid, "type": "combination", "name": label, "dosage_form": FORMS.get(fcode, form),
               "atc": hint, "who_group": names.get(hint) or names.get(hint[:5]) or names.get(hint[:4]),
               "ingredients": ing_out, "mapping": combined,
               "natural_formula": natural_formula(combined, ings, fcode),
               "brands": [{"market": mk, "brand": b} for mk, b in brands], "source": source}
        records.append(rec)
        for mk, b in brands:
            bid += 1
            records.append({"id": f"NM-B{bid:05d}", "type": "brand_product", "brand": b, "market": mk,
                            "name": f"{b} ({label})", "ingredients": ing_out, "atc": hint,
                            "available_strengths": label, "product_ids": [rid],
                            "mapping_status": worst, "status_label": STATUS_LABEL[worst], "see": rid})

    for line in open(os.path.join(ROOT, "data/curated/combinations.txt"), encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 4:
            problems.append(f"combinations: bad line {line[:60]}")
            continue
        hint, ings, form, brands = parts
        combo_record(hint, parse_combo_ingredients(ings), form, parse_brands(brands), "curated")

    for r in csv.DictReader(open(os.path.join(ROOT, "data/sources/who_atc_ddd_combinations.csv"), encoding="utf-8")):
        ings = []
        for part in r["ingredients"].split("/"):
            m = re.match(r"^(.*?)[\s,(]*([\d.]+)\s*(mg|g|µg|mcg|IU|MIU|U|mmol|mL)\b", part.strip())
            if m:
                ings.append((m.group(1).strip(" ,(") or part, float(m.group(2)), m.group(3)))
            elif part.strip():
                ings.append((part.strip(), None, ""))
        if not any(v is not None for _, v, _ in ings):
            continue  # explanatory note rows in the WHO list, not products
        brand = r["brand_name"].strip()
        combo_record(r["atc_code"], ings, r["dosage_form"].split(",")[0].strip(),
                     [("WHO-DDD-list", brand)] if brand and brand != "NA" else [], "WHO DDD combinations list")

    # 4. Greek market: every EOF-authorised medicine in the Ministry of Health price bulletins ------
    gr_records, gr_brands = build_greek(ROOT, subst, map_substance, natural_formula)
    records += gr_records
    # curated Greek brands: keep only those confirmed by the official bulletins (the GR layer supersedes them)
    removed_gr = []
    if gr_records:
        kept = []
        for r in records:
            if r["type"] == "brand_product" and r["market"] == "GR":
                if r["brand"].split()[0].upper() in gr_brands:
                    r["gr_registry"] = "confirmed in Greek MoH/EOF price bulletin"
                else:
                    removed_gr.append(f"{r['brand']} ({r['ingredients'][0]['name']})")
                    continue
            if r.get("brands") and r["type"] in ("product", "combination"):
                r["brands"] = [b for b in r["brands"] if b["market"] != "GR" or b["brand"].split()[0].upper() in gr_brands]
            kept.append(r)
        records[:] = kept
    with open(os.path.join(ROOT, "docs/greece_removed_brands.txt"), "w", encoding="utf-8") as f:
        f.write("# Curated Greek brand entries removed: not found in the current Greek MoH/EOF price bulletins\n")
        f.write("\n".join(sorted(set(removed_gr))) + "\n")
    problems.append(f"{len(set(removed_gr))} curated Greek brand entries removed (not in official bulletins) - "
                    "see docs/greece_removed_brands.txt")

    # ------------------------------------------------------------------ write
    os.makedirs(os.path.join(ROOT, "docs/catalogue"), exist_ok=True)
    with open(os.path.join(ROOT, "data/medicines.jsonl"), "w", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    with open(os.path.join(ROOT, "data/botanicals.json"), "w", encoding="utf-8") as f:
        json.dump(B, f, ensure_ascii=False, indent=1)

    def summary(r):
        nf = r.get("natural_formula") or r.get("natural_formula_for_ddd")
        if not nf:
            return ""
        return "; ".join(f"{c['source'].split(' - ')[0]}: {c['amount']}" for c in nf["components"])

    with open(os.path.join(ROOT, "data/medicines.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "type", "name", "brand", "market", "atc", "status", "natural_formula", "avoid"])
        for r in records:
            m = r.get("mapping") or {}
            w.writerow([r["id"], r["type"], r["name"], r.get("brand", ""), r.get("market", ""), r.get("atc", ""),
                        m.get("status") or r.get("mapping_status", ""), summary(r),
                        "; ".join(m.get("avoid_with_this_medicine", [])[:4])])

    write_docs(records, names, problems)
    write_greece(records, names, removed_gr)
    print(f"records: {len(records)}")
    print(Counter(r["type"] for r in records))
    print(f"problems: {len(problems)}")
    for p in problems:
        print("  ", p)


def write_greece(records, names, removed):
    gr = [r for r in records if r["type"] == "gr_product"]
    if not gr:
        return
    packs = [p for r in gr for p in r["packs"]]
    st = Counter(r["mapping"]["status"] for r in gr)
    grp = Counter((r["atc"] or "?")[0] for r in gr)
    L = ["# Greek market (EOF-authorised medicines)", "",
         "Source: Greek Ministry of Health price bulletins, which list every EOF-authorised medicine with a set price:",
         "", "- *Επικαιροποίηση Δελτίου Τιμών Φαρμάκων* 09-2026 (consolidated bulletin, prescription and hospital medicines) -",
         "  https://www.moh.gov.gr/articles/times-farmakwn/deltia-timwn",
         "- *Αναθεώρηση Καταλόγου ΜΗ.ΣΥ.ΦΑ. 2025* plus the quarterly *Νέα ΜΗ.ΣΥ.ΦΑ.* bulletins up to Q1 2026 "
         "(non-prescription medicines) - https://www.moh.gov.gr/articles/times-farmakwn/deltia-timwn-mhsyfa", "",
         f"**{len(gr):,} products** (EOF code without pack digits) from **{len(packs):,} packs**; "
         f"{sum(1 for r in gr if r['prescription'] != 'yes'):,} non-prescription (ΜΗ.ΣΥ.ΦΑ.) products; "
         f"{sum(1 for p in packs if p['reimbursed'] == 'no'):,} non-reimbursed packs.", "",
         "Each record keeps the EOF code, barcode, pack description, retail price (€), reimbursement flag, active "
         "substance(s), ATC code and marketing authorisation holder, and is mapped to its natural counterpart like every "
         "other record.", "", "## Natural-mapping status of Greek products", "", "| Status | Products |", "|---|---|"]
    L += [f"| `{k}` | {v:,} |" for k, v in st.most_common()]
    L += ["", "## By ATC group", "", "| Group | Products |", "|---|---|"]
    L += [f"| {k} {names.get(k, '').title()} | {v:,} |" for k, v in sorted(grp.items())]
    L += ["", "## Examples", "", "| Product | Price (€) | Rx | Status | Natural formula |", "|---|---|---|---|---|"]
    for key in ("ALGINE", "DEPON TAB", "PANADOL EXTRA", "APOTEL SYR 120", "GLUCOPHAGE", "LEXOTANIL", "XOZAL",
                "SINTROM", "EUTHYROX", "PROSPAN ORAL"):
        for r in gr:
            if r["name"].upper().startswith(key):
                nf = r["natural_formula"]
                cell = "<br>".join(f"{c['source'].split(' - ')[0]} - {c['amount']}" for c in nf["components"][:3]) if nf else "—"
                if nf and not nf["components"]:
                    cell = nf.get("children", "—")
                L.append(f"| {r['name']} | {r['packs'][0]['retail_price_eur']} | {r['prescription']} | "
                         f"`{r['mapping']['status']}` | {cell} |")
                break
    L += ["", "## Children's products", "",
          "Oral liquids, drops, suspensions, suppositories and products named for children/infants (βρεφικό, παιδικό) only "
          "receive botanicals with established use in children. Adult-only herbs such as willow bark (a salicylate) are "
          "excluded; `build/validate.py` enforces this.", "",
          "## Curated Greek brands checked against the bulletins", "",
          f"{len(set(removed))} earlier curated Greek brand entries were not found in the current bulletins (withdrawn, "
          "renamed, or sold under another name in Greece, e.g. glimepiride is Dialosa/Adinsulin-S, not Amaryl) and were "
          "removed: see [greece_removed_brands.txt](greece_removed_brands.txt).", "",
          "## Refresh", "", "```bash",
          "python3 -I build/import_gr.py data/sources/gr_moh_bulletin.csv RX.xlsx OTC_2025.xlsx OTC_Q*.xlsx",
          "python3 build/build.py && python3 build/validate.py && python3 build/export_web.py", "```"]
    open(os.path.join(ROOT, "docs/greece.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


def write_docs(records, names, problems):
    types = Counter(r["type"] for r in records)
    st = Counter((r.get("mapping") or {}).get("status") or r.get("mapping_status") for r in records)
    who = [r for r in records if r["type"] == "who_substance"]
    by_group = defaultdict(Counter)
    for r in who:
        by_group[r["atc"][0]][r["mapping"]["status"]] += 1
    L = ["# Coverage", "", f"Total records: **{len(records):,}**", "", "| Record type | Count |", "|---|---|"]
    L += [f"| {k} | {v:,} |" for k, v in types.most_common()]
    L += ["", "## Natural-mapping status (all records)", "", "| Status | Meaning | Count |", "|---|---|---|"]
    L += [f"| `{s}` | {STATUS_LABEL[s]} | {st[s]:,} |" for s in reversed(SEVERITY) if st[s]]
    L += ["", "## WHO ATC substances by anatomical group", "",
          "| Group | " + " | ".join(reversed(SEVERITY)) + " |", "|---" * (len(SEVERITY) + 1) + "|"]
    for g in sorted(by_group):
        L.append(f"| {g} {names.get(g, '').title()} | " + " | ".join(str(by_group[g][s]) for s in reversed(SEVERITY)) + " |")
    L += ["", f"Substances with computed chemistry (formula, molar mass): "
          f"{sum(1 for r in who if r.get('chemistry')):,} of {len(who):,}", "",
          f"Botanical monographs in library: {len(B)}", "", "## Build notes", ""]
    L += [f"- {p}" for p in problems] or ["- none"]
    open(os.path.join(ROOT, "docs/coverage.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")

    # catalogue per anatomical group (products + combinations)
    groups = defaultdict(list)
    for r in records:
        if r["type"] in ("product", "combination"):
            groups[(r.get("atc") or "?")[0]].append(r)
    for g, items in groups.items():
        L = [f"# {g} - {names.get(g, 'Other').title()}", "",
             "Status key: see [coverage](../coverage.md). Doses are adult doses. Not medical advice.", ""]
        cur = None
        for r in sorted(items, key=lambda x: (x.get("atc") or "", x["name"])):
            ing = r["ingredients"][0]["name"] if r["type"] == "product" else r["name"]
            if ing != cur:
                cur = ing
                m = r["mapping"]
                brands = ", ".join(sorted({f"{b['brand']} ({b['market']})" for b in r.get("brands", [])}))
                L += ["", f"## {ing} `{r.get('atc')}`", "", f"**{m['status_label']}**", "", m["rationale"]]
                if brands:
                    L += ["", f"Brands: {brands}"]
                if m.get("avoid_with_this_medicine"):
                    L += ["", "Avoid: " + "; ".join(m["avoid_with_this_medicine"])]
                L += ["", "| Product | Natural formula |", "|---|---|"]
            nf = r.get("natural_formula")
            cell = "<br>".join(f"{c['source'].split(' - ')[0]} - **{c['amount']}**" for c in nf["components"]) if nf else "—"
            if nf and nf.get("condition"):
                cell += f"<br>_{nf['condition']}_"
            L.append(f"| {r['name']} | {cell} |")
        open(os.path.join(ROOT, f"docs/catalogue/{g}.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
