# Natural Medicine Database

This project maps conventional medicines to their botanical or natural counterparts, **with doses**. It also says
honestly where **no** natural substitute exists and which herbs are dangerous alongside a medicine.

**19,149 records**: international (built on the WHO ATC/DDD index) plus **every EOF-authorised medicine on the Greek market**:

| Record type | Count | What it is |
|---|---|---|
| Greek product (EOF) | 8,181 | Every product in the Greek Ministry of Health price bulletins (9,665 packs) with EOF code, barcode, retail price, Rx/OTC status, licence holder: see [docs/greece.md](docs/greece.md) |
| WHO substance | 5,678 | Every substance in the WHO ATC index, with the WHO defined daily dose where one exists |
| Product | 2,122 | A real marketed strength and form, e.g. *paracetamol 500 mg tablet* |
| Combination | 345 | Fixed-dose combinations, e.g. *Panadol Extra = paracetamol 500 mg + caffeine 65 mg* |
| Brand product | 2,823 | International brand × market, e.g. *Depon (GR)*, *Doliprane (FR)*, *Tylenol (US)* |

See [docs/coverage.md](docs/coverage.md) for the full statistics.

## Browse it

- **Search page:** [`docs/browser/index.html`](docs/browser/index.html). Serve the folder (`python3 -m http.server`
  inside `docs/browser`) and search by medicine, brand, ATC code or plant.
- **Catalogue (markdown):** [`docs/catalogue/`](docs/catalogue), one file per ATC anatomical group (A, B, C, …).
- **Raw data:** [`data/medicines.jsonl`](data/medicines.jsonl) (full detail) and [`data/medicines.csv`](data/medicines.csv) (flat).
- **Botanical library:** [`data/botanicals.json`](data/botanicals.json), 88 monographs with doses, evidence grades,
  contraindications, interactions and PubMed-verified DOIs.

## The eight statuses

| Status | Meaning | Example |
|---|---|---|
| `identical` | A natural source contains the **same molecule**, so the dose can be matched exactly | caffeine 100 mg → guarana extract 22% **455 mg** |
| `is_botanical` | The medicine **is** a herbal preparation | senna, St John's wort, ginkgo EGb 761 |
| `functional` | A different botanical with clinical evidence for the same self-care condition | paracetamol (headache) → peppermint oil 10% topical |
| `supervised_alternative` | A botanical option for **mild** cases, only with a doctor; never stop the drug yourself | statin (low-risk) → red yeast rice / plant sterols |
| `adjunct_only` | Botanicals may help **alongside** the medicine, never instead | SGLT2 inhibitors, ginkgo with donepezil |
| `no_equivalent` | No reliable botanical; the condition needs the medicine | erectile dysfunction drugs, glaucoma eye drops |
| `do_not_substitute` | **Critical**: replacing it can cause serious harm or death; lists herbs to avoid | insulin, warfarin, antiepileptics, antibiotics |
| `not_applicable` | Diagnostics, vaccines, IV fluids, contrast media, radiopharmaceuticals | |

## How doses are calculated

- **Identical compound:** `botanical mass = drug dose ÷ marker fraction`. For example, 65 mg caffeine ÷ 0.22 =
  295 mg guarana extract, and 1250 mg calcium carbonate ÷ 0.78 = 1603 mg algal calcium. When the mass is too large
  for one dose, the record is flagged.
- **Functional analog:** the botanical's **own** evidence-based dose from EMA/HMPC monographs or clinical trials.
  It is **never** converted mg-for-mg from the drug, because the molecules and mechanisms differ.

Full method, sources and limitations: [docs/methodology.md](docs/methodology.md).
The original pilot is in [docs/pilot-panadol-extra.md](docs/pilot-panadol-extra.md).

## Rebuild

```bash
pip install rdkit                         # only needed to regenerate chemistry
python3 build/chemistry.py drugbank.tsv   # optional: formula / molar mass from DrugBank open data
python3 build/build.py                    # builds data/medicines.* and docs/
python3 build/validate.py                 # safety checks (critical classes never get a natural formula)
python3 build/export_web.py               # compact JSON for the search page
```

To add or correct data, edit `data/curated/*.txt` (products, strengths, brands, combinations),
`build/botanicals.py` (monographs), `build/class_rules.py` (class → mapping rules) or `build/identical.py`
(natural sources of identical molecules), then rebuild.

## Sources and licences

- WHO ATC/DDD index (WHO Collaborating Centre for Drug Statistics Methodology), via the
  [fabkury/atcd](https://github.com/fabkury/atcd) scrape. WHO permits non-commercial use; check WHO terms before commercial use.
- Chemistry is computed with RDKit from InChI in DrugBank open data (CC BY-NC 4.0). Only derived values are stored.
- Botanical doses come from EMA/HMPC community herbal monographs, ESCOP, Commission E and the cited clinical
  trials. The key trials were checked against PubMed.
- **Greece:** Greek Ministry of Health price bulletins of EOF-authorised medicines (consolidated bulletin 09-2026;
  ΜΗ.ΣΥ.ΦΑ. catalogue 2025 plus new non-prescription bulletins to Q1 2026), imported with `build/import_gr.py`.
  Curated Greek brand entries not found there were removed (`docs/greece_removed_brands.txt`).
- International brand names (outside Greece) are well-known examples. **Verify them against each national
  medicines registry** (MHRA, FDA, ANSM…) before you publish them.

> **Research reference only. This is not medical advice.** Natural formulas are not bioequivalent to the original
> medicines unless the status is `identical`. Never stop or change a prescribed medicine without your doctor.
