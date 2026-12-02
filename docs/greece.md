# Greek market (EOF-authorised medicines)

Source: Greek Ministry of Health price bulletins, which list every EOF-authorised medicine with a set price:

- *Επικαιροποίηση Δελτίου Τιμών Φαρμάκων* 09-2026 (consolidated bulletin, prescription and hospital medicines) -
  https://www.moh.gov.gr/articles/times-farmakwn/deltia-timwn
- *Αναθεώρηση Καταλόγου ΜΗ.ΣΥ.ΦΑ. 2025* plus the quarterly *Νέα ΜΗ.ΣΥ.ΦΑ.* bulletins up to Q1 2026 (non-prescription medicines) - https://www.moh.gov.gr/articles/times-farmakwn/deltia-timwn-mhsyfa

**8,181 products** (EOF code without pack digits) from **9,665 packs**; 605 non-prescription (ΜΗ.ΣΥ.ΦΑ.) products; 1,069 non-reimbursed packs.

Each record keeps the EOF code, barcode, pack description, retail price (€), reimbursement flag, active substance(s), ATC code and marketing authorisation holder, and is mapped to its natural counterpart like every other record.

## Natural-mapping status of Greek products

| Status | Products |
|---|---|
| `do_not_substitute` | 4,319 |
| `supervised_alternative` | 1,690 |
| `functional` | 949 |
| `no_equivalent` | 421 |
| `adjunct_only` | 404 |
| `not_applicable` | 304 |
| `identical` | 86 |
| `is_botanical` | 8 |

## By ATC group

| Group | Products |
|---|---|
| (  | 5 |
| ?  | 1 |
| A Alimentary Tract And Metabolism | 819 |
| B Blood And Blood Forming Organs | 727 |
| C Cardiovascular System | 1,343 |
| D Dermatologicals | 321 |
| G Genito Urinary System And Sex Hormones | 290 |
| H Systemic Hormonal Preparations, Excl. Sex Hormones And Insulins | 261 |
| J Antiinfectives For Systemic Use | 731 |
| L Antineoplastic And Immunomodulating Agents | 1,126 |
| M Musculo-Skeletal System | 317 |
| N Nervous System | 1,456 |
| P Antiparasitic Products, Insecticides And Repellents | 16 |
| R Respiratory System | 416 |
| S Sensory Organs | 222 |
| V Various | 130 |

## Examples

| Product | Price (€) | Rx | Status | Natural formula |
|---|---|---|---|---|
| ALGINE TAB (500+65)MG/TAB | 2.31 | no (ΜΗ.ΣΥ.ΦΑ.) | `functional` | Paullinia cupana (guarana) seed extract 22% caffeine - 295 mg<br>Peppermint oil 10% (cutaneous) (Mentha x piperita) - apply thinly to forehead and temples, repeat after 15 and 30 min<br>Willow bark (Salix alba / S. purpurea / S. fragilis) - 800 mg (=120 mg salicin) |
| DEPON TAB 500MG/TAB | 0.95 | no (ΜΗ.ΣΥ.ΦΑ.) | `functional` | Peppermint oil 10% (cutaneous) (Mentha x piperita) - apply thinly to forehead and temples, repeat after 15 and 30 min<br>Willow bark (Salix alba / S. purpurea / S. fragilis) - 800 mg (=120 mg salicin)<br>Ginger (Zingiber officinale) - 250 mg dried powder at headache onset |
| PANADOL EXTRA EF.TAB (500+65)MG/TAB | 3.60 | no (ΜΗ.ΣΥ.ΦΑ.) | `functional` | Paullinia cupana (guarana) seed extract 22% caffeine - 295 mg<br>Peppermint oil 10% (cutaneous) (Mentha x piperita) - apply thinly to forehead and temples, repeat after 15 and 30 min<br>Willow bark (Salix alba / S. purpurea / S. fragilis) - 800 mg (=120 mg salicin) |
| APOTEL SYR 120MG/5ML | 1.80 | no (ΜΗ.ΣΥ.ΦΑ.) | `functional` | No botanical alternative is established for children for this medicine. Use the medicine as directed by a doctor or pharmacist. |
| GLUCOPHAGE F.C.TAB 850MG/TAB | 2.31 | yes | `supervised_alternative` | Berberine (Berberis aristata / Coptis chinensis) - 500 mg 2–3 times daily with meals<br>Psyllium (ispaghula) husk (Plantago ovata) - 3.5–5 g<br>Ceylon cinnamon (Cinnamomum verum (Ceylon; low coumarin)) - 500 mg twice daily |
| LEXOTANIL TABLET 1,5MG/TAB | 1.69 | yes | `supervised_alternative` | Lavender oil (Silexan) (Lavandula angustifolia) - 80 mg once daily<br>German chamomile (Matricaria chamomilla) - 500 mg extract 3 times daily / tea 1.5–4 g<br>Passionflower (Passiflora incarnata) - tea 1–2 g up to 4 times daily / extract per monograph |
| XOZAL F.C.TAB 5MG/TAB | 4.81 | yes | `functional` | Butterbur (PA-free extract) (Petasites hybridus) - Ze 339 leaf extract: 1 tablet (8 mg petasines) 3 times daily |
| SINTROM TABLET 4MG/TAB | 1.80 | yes | `do_not_substitute` | — |
| EUTHYROX TABLET 25μg/TAB | 2.16 | yes | `do_not_substitute` | — |
| PROSPAN ORAL.SOL 35MG/5ML | 4.92 | no (ΜΗ.ΣΥ.ΦΑ.) | `functional` | Ivy leaf (Hedera helix) - 35 mg twice daily (adults)<br>Thyme (Thymus vulgaris / T. zygis) - 1–2 g herb as tea 3 times daily |

## Children's products

Oral liquids, drops, suspensions, suppositories and products named for children/infants (βρεφικό, παιδικό) only receive botanicals with established use in children. Adult-only herbs such as willow bark (a salicylate) are excluded; `build/validate.py` enforces this.

## Curated Greek brands checked against the bulletins

130 earlier curated Greek brand entries were not found in the current bulletins (withdrawn, renamed, or sold under another name in Greece, e.g. glimepiride is Dialosa/Adinsulin-S, not Amaryl) and were removed: see [greece_removed_brands.txt](greece_removed_brands.txt).

## Refresh

```bash
python3 -I build/import_gr.py data/sources/gr_moh_bulletin.csv RX.xlsx OTC_2025.xlsx OTC_Q*.xlsx
python3 build/build.py && python3 build/validate.py && python3 build/export_web.py
```
