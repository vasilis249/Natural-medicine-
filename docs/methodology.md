# Methodology

## 1. Building the medicine list

1. **Backbone: the WHO ATC/DDD index.** It is the international classification of medicines. Every level-5 code
   (5,678 substances or fixed combinations) becomes a record, with the WHO *defined daily dose* (DDD) where WHO
   gives one (2,765 dose rows).
2. **Curated products** (`data/curated/products_*.txt`). About 640 of the most-used active ingredients worldwide,
   with their standard marketed strengths and forms. That gives 2,122 product records.
3. **Combinations** (`data/curated/combinations.txt` + the WHO combined-DDD list). This covers OTC analgesic and
   cold combinations, cardiometabolic fixed-dose combinations, inhalers, HIV/HCV regimens, contraceptives, eye
   and skin combinations.
4. **Brands.** Well-known international brands per market (US, GB, GR, DE, FR, IT, ES, IN, JP and others), each
   linked to its product record.

5. **Greece (official).** All 9,665 packs in the Greek Ministry of Health price bulletins of EOF-authorised
   medicines, grouped by EOF code (5-digit product + 2-digit presentation) into 8,181 products. The ATC code and
   active substance come from the bulletin. Strengths are parsed from the EOF description, so same-molecule doses
   are calculated per product.

Products and brands are linked to the WHO record by exact substance name, with the ATC code as a tie-breaker.
Build notes list every ingredient that could not be matched exactly.

## 2. Chemistry

The molecular formula, molar mass and InChIKey are computed with RDKit from DrugBank open-data InChI strings.
Salts are reduced to the parent molecule and neutralised. Matching is by ATC code and drug name (with INN/USAN
synonyms such as acetaminophen = paracetamol). That gives 1,994 substances. Biologics, vaccines and mixtures have
no single formula.

## 3. Natural mapping: three layers

1. **Class rules** (`build/class_rules.py`, about 200 ATC prefixes, longest match wins). Each rule gives a
   status, the clinical reasoning, the botanical options with their indication, and the **herbs to avoid** with
   that drug class. Examples:
   - St John's wort with contraceptives, transplant drugs, HIV drugs and warfarin.
   - Liquorice with diuretics, digoxin and corticosteroids.
   - Ginkgo, garlic, turmeric and willow bark with anticoagulants.
2. **Identical-compound map** (`build/identical.py`). Substances whose exact molecule occurs in nature:
   - caffeine from guarana, vitamin C from acerola, D3 from lichen, calcium from red algae, omega-3 from microalgae,
     alginate from seaweed, monacolin K (lovastatin) from red yeast rice;
   - and herbal medicines with their own ATC codes: senna, psyllium, valerian, St John's wort, ginkgo, hawthorn,
     horse chestnut, ivy, black cohosh, chasteberry.

   Each entry has a feasibility level. When the natural source is toxic or controlled (foxglove, belladonna, opium
   poppy, ephedra, yew, colchicum, ergot), the record states the natural origin of the molecule but **never**
   suggests using the plant.
3. **Botanical library** (`build/botanicals.py`, 88 monographs). For each botanical it holds: the preparation and
   standardisation, the adult dose per administration, the maximum per day, the evidence grade (A–D), the source,
   contraindications, interactions and verified DOIs.

## 4. Safety rules built into the code

- Critical classes always get `do_not_substitute` and no natural formula. These are insulin, anticoagulants,
  antiplatelets, antiarrhythmics, loop diuretics, beta-blockers, hormonal contraceptives, systemic corticosteroids,
  thyroid hormone, all systemic anti-infectives, oncology, immunosuppressants, opioids, antiepileptics,
  anti-Parkinson drugs, antipsychotics, opioid-dependence treatment, antimalarials, asthma/COPD inhalers and
  glaucoma drugs. `build/validate.py` fails the build if any of them gets a natural formula.
- Low-dose aspirin (antiplatelet) is kept separate from analgesic aspirin, including inside cardiovascular
  combinations.
- When a class is "functional" but no botanical is actually mapped, the record is downgraded to `no_equivalent`
  rather than implying an alternative exists.
- Combination status = the most restrictive of (the therapeutic class of the product, each active ingredient).
  Electrolytes and buffer salts are excluded.
- Children's forms (oral liquids, drops, suspensions, suppositories, and products named for children/infants)
  only receive botanicals with established use in children (honey ≥1 year, ivy, thyme, marshmallow, chamomile,
  fennel, oat, calendula, aloe, psyllium) plus same-molecule matches. Adult-only herbs such as willow bark are
  excluded, and the validator enforces this.
- Supervised and adjunct statuses carry an explicit condition text.

## 5. Evidence grades

| Grade | Meaning |
|---|---|
| A | Systematic review / meta-analysis supports the use |
| B | At least one good randomised controlled trial |
| C | Traditional use (EMA "TU"), monograph only, or mixed results |
| D | Negative or insufficient evidence; listed so users know (e.g. saw palmetto, Cochrane 2023) |

## 6. Known limitations

- Greek products come from the official bulletins. Brand-to-market assignments for other countries come from expert
  knowledge, not a registry download. Verify them before you publish.
- Functional botanicals are not bioequivalent. Onset, strength and safety differ from the drug they replace.
- Botanical doses assume standardised extracts. Raw herbs vary several-fold in active content.
- No botanical in this database is established for children unless stated.
- Some items marked "verify" in the monographs (e.g. Chios mastic posology, dried bilberry dosing) should be
  confirmed against the current EMA monograph.
- The database does not assess pregnancy safety in detail. Most botanicals are flagged to avoid in pregnancy.

## 7. Next steps

- Load further national registries (EMA, FDA NDC) the same way as Greece.
- Pharmacist/physician review of the class rules, starting with the `supervised_alternative` classes.
- Extend the botanical library (currently 88), e.g. with Greek and Mediterranean herbs that have EMA monographs.
