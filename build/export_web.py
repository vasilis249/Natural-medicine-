#!/usr/bin/env python3
"""Export a compact JSON (one record per line inside one array) for the static browser in docs/browser/."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAT = ["identical", "is_botanical", "functional", "supervised_alternative", "adjunct_only",
        "no_equivalent", "not_applicable", "do_not_substitute"]
T = {"who_substance": "W", "product": "P", "combination": "C", "brand_product": "B"}
out = []
for line in open(os.path.join(ROOT, "data/medicines.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    m = r.get("mapping") or {}
    st = m.get("status") or r.get("mapping_status")
    o = {"i": r["id"], "t": T[r["type"]], "n": r["name"], "a": r.get("atc") or "", "s": STAT.index(st)}
    if r["type"] == "brand_product":
        o.update(b=r["brand"], m=r["market"], p=r.get("see"), q=r.get("available_strengths") if isinstance(r.get("available_strengths"), str) else "")
        out.append(o)
        continue
    nf = r.get("natural_formula") or r.get("natural_formula_for_ddd")
    if nf:
        o["f"] = [[c["source"], c["amount"], c.get("route", "oral"), c.get("evidence_grade", "exact"), c["replaces"],
                   c.get("calculation", ""), c.get("practicality", ""), c.get("dois", [])] for c in nf["components"]]
        if nf.get("condition"): o["c"] = nf["condition"]
        if nf.get("children"): o["k"] = nf["children"]
    if m.get("avoid_with_this_medicine"): o["v"] = m["avoid_with_this_medicine"]
    if m.get("rationale"): o["r"] = m["rationale"]
    if m.get("note"): o["e"] = m["note"]
    org = m.get("natural_origin")
    if org: o["o"] = f"{org['source']} ({org['feasibility'].replace('_', ' ')})" + (f" - {org['note']}" if org.get("note") else "")
    ch = r.get("chemistry")
    if ch: o["x"] = f"{ch['formula']} · {ch['molar_mass_g_mol']} g/mol"
    if r.get("who_defined_daily_dose"):
        o["d"] = "; ".join(f"{d['ddd']} {d['unit']} ({d['route']})" for d in r["who_defined_daily_dose"])
    if r.get("brands"):
        o["g"] = ", ".join(f"{b['brand']} ({b['market']})" for b in r["brands"])
    if r.get("ingredients") and r["type"] == "combination":
        o["h"] = [[i["name"], i.get("strength") or "", STAT.index(i["status"])] for i in r["ingredients"]]
    out.append(o)
with open(os.path.join(ROOT, "docs/browser/medicines.json"), "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False, separators=(",", ":")) for o in out) + "\n]\n")
print(len(out), "records", os.path.getsize(os.path.join(ROOT, "docs/browser/medicines.json")) // 1024, "KB")
