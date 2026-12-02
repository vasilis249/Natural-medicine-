# Coverage

Total records: **19,149**

| Record type | Count |
|---|---|
| gr_product | 8,181 |
| who_substance | 5,678 |
| brand_product | 2,823 |
| product | 2,122 |
| combination | 345 |

## Natural-mapping status (all records)

| Status | Meaning | Count |
|---|---|---|
| `identical` | Natural source of the SAME molecule - exact dose possible | 188 |
| `is_botanical` | The medicine IS a herbal preparation | 74 |
| `functional` | Botanical alternative with evidence (self-care conditions) | 2,929 |
| `supervised_alternative` | Botanical option for mild cases ONLY with a doctor - never stop the medicine yourself | 3,184 |
| `adjunct_only` | Botanicals may support alongside the medicine - never instead | 945 |
| `no_equivalent` | No reliable botanical equivalent - use the medicine | 1,311 |
| `not_applicable` | Not applicable (diagnostic, vaccine, IV fluid, contrast, radiopharmaceutical) | 875 |
| `do_not_substitute` | CRITICAL - do not substitute; replacing it can cause serious harm | 9,643 |

## WHO ATC substances by anatomical group

| Group | identical | is_botanical | functional | supervised_alternative | adjunct_only | no_equivalent | not_applicable | do_not_substitute |
|---|---|---|---|---|---|---|---|---|
| A Alimentary Tract And Metabolism | 17 | 12 | 236 | 89 | 73 | 91 | 0 | 188 |
| B Blood And Blood Forming Organs | 0 | 0 | 0 | 0 | 31 | 9 | 70 | 159 |
| C Cardiovascular System | 9 | 2 | 33 | 297 | 65 | 1 | 0 | 250 |
| D Dermatologicals | 3 | 2 | 330 | 0 | 37 | 0 | 0 | 23 |
| G Genito Urinary System And Sex Hormones | 1 | 4 | 15 | 63 | 25 | 87 | 0 | 96 |
| H Systemic Hormonal Preparations, Excl. Sex Hormones And Insulins | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 92 |
| J Antiinfectives For Systemic Use | 0 | 0 | 0 | 0 | 0 | 0 | 140 | 475 |
| L Antineoplastic And Immunomodulating Agents | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 562 |
| M Musculo-Skeletal System | 2 | 1 | 119 | 0 | 31 | 15 | 16 | 59 |
| N Nervous System | 1 | 5 | 79 | 183 | 14 | 40 | 60 | 284 |
| P Antiparasitic Products, Insecticides And Repellents | 0 | 0 | 0 | 0 | 0 | 62 | 0 | 77 |
| R Respiratory System | 1 | 2 | 247 | 0 | 0 | 0 | 0 | 151 |
| S Sensory Organs | 1 | 0 | 0 | 0 | 0 | 258 | 0 | 57 |
| V Various | 0 | 0 | 0 | 0 | 0 | 0 | 256 | 70 |

Substances with computed chemistry (formula, molar mass): 1,994 of 5,678

Botanical monographs in library: 88

## Build notes

- products_A_B_C.txt: no ATC match for 'iron sucrose' (hint B03AC) - mapped by class
- products_A_B_C.txt: no ATC match for 'ferric carboxymaltose' (hint B03AC) - mapped by class
- products_A_B_C.txt: 'epoetin alfa' -> B03XA01 'erythropoietin' (by hint)
- products_A_B_C.txt: 'methyldopa' -> C02AB01 'methyldopa (levorotatory)' (by hint)
- products_D_G_H_J.txt: no ATC match for 'coal tar' (hint D05AA) - mapped by class
- products_L_M_N.txt: 'orphenadrine' -> M03BC01 'orphenadrine (citrate)' (by hint)
- products_extra.txt: no ATC match for 'bismuth subsalicylate' (hint A07BB) - mapped by class
- products_extra.txt: 'hyoscine' -> A04AD01 'scopolamine' (by hint)
- products_extra.txt: 'thiamine' -> A11DA01 'thiamine (vit B1)' (by hint)
- products_extra.txt: 'iron polymaltose' -> B03AB05 'ferric oxide polymaltose complexes' (by hint)
- products_extra.txt: 'icosapent ethyl' -> C10AX06 'omega-3-triglycerides incl. other esters and acids' (by hint)
- products_extra.txt: 'urea' -> D02AE01 'carbamide' (by hint)
- products_extra.txt: no ATC match for 'zinc oxide' (hint D02AB) - mapped by class
- products_extra.txt: no ATC match for 'crotamiton' (hint D04AX) - mapped by class
- products_extra.txt: 'clorazepate' -> N05BA05 'potassium clorazepate' (by hint)
- products_extra.txt: 'amylmetacresol' -> R02AA03 'dichlorobenzyl alcohol' (by hint)
- products_extra.txt: 'methylene blue' -> V03AB17 'methylthioninium chloride' (by hint)
- 130 curated Greek brand entries removed (not in official bulletins) - see docs/greece_removed_brands.txt
