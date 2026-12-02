#!/usr/bin/env python3
"""Export compact data for the static browser in docs/browser/.

medicines.json : one array, one record per line (short keys)
lookups.json   : shared tables - class rules (rationale/avoid/note) and botanicals (source/route/grade/DOIs)
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAT = ["identical", "is_botanical", "functional", "supervised_alternative", "adjunct_only",
        "no_equivalent", "not_applicable", "do_not_substitute"]
T = {"who_substance": "W", "product": "P", "combination": "C", "brand_product": "B", "gr_product": "G"}

rules, bots, out = {}, {}, []


def rule_ref(m):
    """Store rationale/avoid/note once per distinct combination; return its key."""
    key = json.dumps([m.get("rationale"), m.get("avoid_with_this_medicine") or [], m.get("note")], ensure_ascii=False)
    if key not in rules:
        rules[key] = len(rules)
    return rules[key]


for line in open(os.path.join(ROOT, "data/medicines.jsonl"), encoding="utf-8"):
    r = json.loads(line)
    m = r.get("mapping") or {}
    st = m.get("status") or r.get("mapping_status")
    o = {"i": r["id"], "t": T[r["type"]], "n": r["name"], "a": r.get("atc") or "", "s": STAT.index(st)}
    if r["type"] == "brand_product":
        o.update(b=r["brand"], m=r["market"], p=r.get("see"),
                 q=r.get("available_strengths") if isinstance(r.get("available_strengths"), str) else "")
        out.append(o)
        continue
    nf = r.get("natural_formula") or r.get("natural_formula_for_ddd")
    if nf and nf["components"]:
        f = []
        for c in nf["components"]:
            bid = c.get("botanical") or c["source"]
            bots.setdefault(bid, [c["source"], c.get("route", "oral"), c.get("evidence_grade", "exact"), c.get("dois", [])])
            f.append([bid, c["amount"], c["replaces"], c.get("calculation", ""), c.get("practicality", "")])
        o["f"] = f
    if nf:
        if nf.get("condition"): o["c"] = nf["condition"]
        if nf.get("children"): o["k"] = nf["children"]
    if m:
        o["r"] = rule_ref(m)
    org = m.get("natural_origin")
    if org:
        o["o"] = f"{org['source']} ({org['feasibility'].replace('_', ' ')})" + (f" - {org['note']}" if org.get("note") else "")
    ch = r.get("chemistry")
    if ch: o["x"] = f"{ch['formula']} · {ch['molar_mass_g_mol']} g/mol"
    if r.get("who_defined_daily_dose"):
        o["d"] = "; ".join(f"{d['ddd']} {d['unit']} ({d['route']})" for d in r["who_defined_daily_dose"])
    if r.get("brands"):
        o["g"] = ", ".join(f"{b['brand']} ({b['market']})" for b in r["brands"])
    if r["type"] == "gr_product":
        o.update(b=r["brand"], m="GR", y=r["prescription"], z=r["marketing_authorisation_holder"],
                 u=", ".join(i["name"] + (f" {i['strength']}" if i["strength"] else "") for i in r["ingredients"]),
                 pk=[[p["eof_code"], p["barcode"], p["pack"], p["retail_price_eur"], p["reimbursed"]] for p in r["packs"]])
    if r.get("ingredients") and r["type"] == "combination":
        o["h"] = [[i["name"], i.get("strength") or "", STAT.index(i["status"])] for i in r["ingredients"]]
    out.append(o)

d = os.path.join(ROOT, "docs/browser")
with open(os.path.join(d, "medicines.json"), "w", encoding="utf-8") as f:
    f.write("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False, separators=(",", ":")) for o in out) + "\n]\n")
with open(os.path.join(d, "lookups.json"), "w", encoding="utf-8") as f:
    json.dump({"rules": [json.loads(k) for k in sorted(rules, key=rules.get)], "bots": bots}, f,
              ensure_ascii=False, separators=(",", ":"))
print(len(out), "records", os.path.getsize(os.path.join(d, "medicines.json")) // 1024, "KB;",
      len(rules), "rule texts,", len(bots), "botanicals", os.path.getsize(os.path.join(d, "lookups.json")) // 1024, "KB")
