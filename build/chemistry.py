#!/usr/bin/env python3
"""Derive molecular formula / molar mass / InChIKey per ATC code from DrugBank open data (InChI) using RDKit.

Usage: python3 build/chemistry.py /path/to/drugbank.tsv
Source TSV: https://github.com/dhimmel/drugbank (data/drugbank.tsv, DrugBank open data, CC BY-NC 4.0).
Only the computed values are stored in data/sources/chemistry.csv.
"""
import csv, os, sys
from rdkit import Chem, RDLogger
from rdkit.Chem.rdMolDescriptors import CalcMolFormula
from rdkit.Chem.Descriptors import MolWt
from rdkit.Chem.MolStandardize import rdMolStandardize
RDLogger.DisableLog("rdApp.*")
UNCHARGE = rdMolStandardize.Uncharger()
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
atc_names = {r["atc_code"]: r["atc_name"].lower()
             for r in csv.DictReader(open(os.path.join(ROOT, "data/sources/who_atc_ddd.csv"), encoding="utf-8"))}


SYN = {"acetaminophen": "paracetamol", "cyclosporine": "ciclosporin", "nitroglycerin": "glyceryl trinitrate",
       "cholecalciferol": "colecalciferol", "acyclovir": "aciclovir", "rifampin": "rifampicin",
       "albuterol": "salbutamol", "valacyclovir": "valaciclovir", "glyburide": "glibenclamide",
       "epinephrine": "epinephrine", "meperidine": "pethidine", "cefalexin": "cefalexin", "cephalexin": "cefalexin",
       "furosemide": "furosemide", "levothyroxine": "levothyroxine", "methimazole": "thiamazole",
       "dicyclomine": "dicycloverine", "phytonadione": "phytomenadione", "simethicone": "silicones",
       "chlorpheniramine": "chlorphenamine", "ipratropium": "ipratropium bromide", "estradiol": "estradiol",
       "mesalamine": "mesalazine", "sulfamethoxazole": "sulfamethoxazole", "valproic acid": "valproic acid",
       "isoproterenol": "isoprenaline", "norepinephrine": "norepinephrine", "lidocaine": "lidocaine",
       "beclomethasone dipropionate": "beclometasone", "cromolyn": "cromoglicic acid", "guaifenesin": "guaifenesin"}


def same_drug(db_name, atc_name):
    a, b = SYN.get(db_name.lower(), db_name.lower()), atc_name.lower()
    return a in b or b in a or a.split()[0] == b.split()[0]


out = {}
by_name = {}
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t"):
    if not r["inchi"]:
        continue
    mol = Chem.MolFromInchi(r["inchi"])
    if mol is None:
        continue
    mol = UNCHARGE.uncharge(rdMolStandardize.FragmentParent(mol))
    row = {"drugbank_id": r["drugbank_id"], "name": r["name"], "formula": CalcMolFormula(mol),
           "molar_mass_g_mol": f"{MolWt(mol):.2f}", "inchikey": Chem.MolToInchiKey(mol)}
    nm = r["name"].lower()
    by_name.setdefault(SYN.get(nm, nm), row)
    for code in r["atc_codes"].split("|"):
        code = code.strip()
        # DrugBank sometimes lists combination/related codes; keep only codes whose WHO name is this drug
        if code in atc_names and same_drug(r["name"], atc_names[code]):
            out.setdefault(code, row)
# second pass: WHO substances matched by exact (synonym-normalised) name
for code, nm in atc_names.items():
    if len(code) == 7 and code not in out and nm in by_name:
        out[code] = by_name[nm]
with open(os.path.join(ROOT, "data/sources/chemistry.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["atc_code", "drugbank_id", "name", "formula", "molar_mass_g_mol", "inchikey"])
    w.writeheader()
    for code in sorted(out):
        w.writerow({"atc_code": code, **out[code]})
print(len(out), "ATC codes with chemistry")
