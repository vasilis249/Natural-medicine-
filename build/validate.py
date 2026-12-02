#!/usr/bin/env python3
"""Safety and consistency checks for data/medicines.jsonl. Exit code 1 on any failure."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
from botanicals import B  # noqa: E402
from class_rules import R  # noqa: E402

# classes where a natural formula must NEVER be offered (by ATC prefix)
CRITICAL = ["A02BB", "A10A", "B01", "C01A", "C01B", "C03C", "C07", "G03A", "H02", "H03A", "J01", "J02", "J04", "J05",
            "L01", "L02", "L04", "N02A", "N03", "N04", "N05A", "N07BC", "P01B", "R03", "S01E"]

fail = []
ADULT_ONLY = {k for k, b in B.items() if any("under 18" in c or "under 12" in c for c in b["contraindications"])}
recs = [json.loads(l) for l in open(os.path.join(ROOT, "data/medicines.jsonl"), encoding="utf-8")]
ids = set()
for r in recs:
    if r["id"] in ids:
        fail.append(f"duplicate id {r['id']}")
    ids.add(r["id"])
    m = r.get("mapping")
    st = m["status"] if m else r.get("mapping_status")
    if not st:
        fail.append(f"{r['id']}: no status")
    nf = r.get("natural_formula") or r.get("natural_formula_for_ddd")
    if st in ("do_not_substitute", "not_applicable", "no_equivalent") and nf:
        fail.append(f"{r['id']}: status {st} but has a natural formula")
    code = r.get("atc") or ""
    if any(code.startswith(c) for c in CRITICAL) and st != "do_not_substitute":
        # aspirin analgesic, nicotine etc. live outside these prefixes; anything here must be critical
        fail.append(f"{r['id']} {r['name'][:50]} ({code}): critical class but status {st}")
    if nf and str(nf.get("children", "")).startswith("Children's product"):
        for c in nf["components"]:
            if c["botanical"] in ADULT_ONLY and not c["type"].startswith("exact"):
                fail.append(f"{r['id']} {r['name'][:40]}: adult-only botanical {c['botanical']} in a children's product")
    if nf:
        for c in nf["components"]:
            if c["botanical"] and c["botanical"] not in B:
                fail.append(f"{r['id']}: unknown botanical {c['botanical']}")
            if not c.get("amount"):
                fail.append(f"{r['id']}: component without amount")
    if r["type"] == "brand_product" and r.get("see") and r["see"] not in ids and not any(
            x["id"] == r["see"] for x in recs[:0]):
        pass  # checked after loop

for r in recs:
    if r["type"] == "brand_product" and r.get("see") and r["see"] not in ids:
        fail.append(f"{r['id']}: dangling reference {r['see']}")

for p, rule in R.items():
    for c in rule["components"]:
        if c["botanical"] not in B:
            fail.append(f"rule {p}: unknown botanical {c['botanical']}")
for k, b in B.items():
    for f in ("latin", "dose", "evidence_grade", "source"):
        if not b.get(f):
            fail.append(f"botanical {k}: missing {f}")

# golden checks: known answers
golden = {"NM-C00001": "functional"}  # Panadol Extra
for r in recs:
    if r["type"] == "product":
        n = r["name"]
        if n.startswith("warfarin") or n.startswith("insulin") or n.startswith("levothyroxine") \
                or n.startswith("amoxicillin") or n.startswith("levetiracetam"):
            if r["mapping"]["status"] != "do_not_substitute":
                fail.append(f"golden: {n} must be do_not_substitute")
        if n.startswith("caffeine 100 mg tablet"):
            amt = r["natural_formula"]["components"][0]["amount"]
            if amt != "455 mg":
                fail.append(f"golden: caffeine 100 mg -> guarana should be 455 mg, got {amt}")
    if r["type"] == "combination" and any(i.get("atc") == "B01AC06" for i in r["ingredients"]) \
            and r["mapping"]["status"] != "do_not_substitute":
        fail.append(f"golden: {r['name'][:50]} contains antiplatelet aspirin but is {r['mapping']['status']}")
    if r["id"] in golden and r["mapping"]["status"] != golden[r["id"]]:
        fail.append(f"golden: {r['id']} expected {golden[r['id']]}")

print(f"checked {len(recs):,} records, {len(B)} botanicals, {len(R)} rules")
if fail:
    print(f"{len(fail)} FAILURES")
    for f in fail[:60]:
        print("  ", f)
    sys.exit(1)
print("all checks passed")
