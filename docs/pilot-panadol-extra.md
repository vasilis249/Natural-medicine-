# Pilot NM-0001: Panadol Extra → natural counterpart

> Research and design document. It is not medical advice, and the combined formula has
> not been tested in a clinical trial.

## 1. The medicine

| | Per tablet | Per dose (2 tablets) | Max per 24 h (8 tablets) |
|---|---|---|---|
| Paracetamol | 500 mg | 1000 mg | 4000 mg |
| Caffeine | 65 mg | 130 mg | 520 mg |

Used for headache, migraine, toothache, period pain, muscle pain and fever.

## 2. Chemical analysis of each active ingredient

### Paracetamol: C8H9NO2, 151.16 g/mol, CAS 103-90-2
- **What it is:** N-(4-hydroxyphenyl)acetamide. A fully synthetic molecule.
- **How it works:** it blocks COX enzymes in the brain (not much in the body, so it hardly
  reduces inflammation). Its brain metabolite AM404 acts on TRPV1 and cannabinoid CB1
  receptors and strengthens the serotonin pathways that block pain.
- **Effects:** relieves pain and lowers fever.
- **Natural source:** **none.** No plant makes paracetamol.

### Caffeine: C8H10N4O2, 194.19 g/mol, CAS 58-08-2
- **What it is:** 1,3,7-trimethylxanthine, a purine alkaloid.
- **How it works:** it blocks adenosine A1/A2A receptors and narrows blood vessels in the
  brain. It also helps paracetamol get absorbed and work better.
- **Proof that it helps:** a Cochrane review found that adding 100 mg or more of caffeine to a
  painkiller gives a small but real extra benefit, with an NNT of about 14
  ([DOI](https://doi.org/10.1002/14651858.CD009281.pub3)).
- **Natural source:** **yes, the same molecule.** Plant caffeine and synthetic caffeine are
  chemically identical.

## 3. The key rule: two kinds of mapping

| Mapping type | Meaning | How the dose is set | Example |
|---|---|---|---|
| **Identical compound** | The plant contains the same molecule | Exact maths: target mg ÷ standardisation % | Caffeine → guarana |
| **Precursor** | The plant contains a molecule the body turns into the drug, or a close relative | Pharmacokinetic conversion | Lovastatin → red yeast rice (monacolin K = lovastatin) |
| **Functional analog** | Different molecule, similar clinical effect | Use the herb's **own** clinical-trial dose, never mg-for-mg | Paracetamol → peppermint oil / willow |
| **None** | No credible natural route | Mark it as a gap | e.g. most antibiotics, insulin analogues |

You cannot simply turn "500 mg paracetamol" into "X mg of a plant". That only works when the
plant contains the drug itself (identical compound).

## 4. Mapping each ingredient

### 4a. Caffeine 65 mg → guarana (exact match)

| Source | Caffeine content | Mass needed for 65 mg |
|---|---|---|
| **Guarana seed extract, standardised 22%** ✅ | 22% | **295 mg** |
| Guarana seed extract 10% | 10% | 650 mg |
| Raw guarana seed powder | 2.5–6% (varies) | 1.1–2.6 g ❌ too variable |
| Green tea leaf | 2–4% | ~2–3 g leaf |

I chose standardised guarana extract because the dose mass is small and every batch is
lab-tested (certificate of analysis), so the 65 mg is reliable.

### 4b. Paracetamol 500 mg → functional botanical analogs

| Rank | Botanical | Dose per use | Evidence | What it matches |
|---|---|---|---|---|
| 1 | **Peppermint oil 10% in ethanol** (topical) | Rub on forehead and temples, repeat at 15 and 30 min | RCT: **no significant difference vs 1000 mg paracetamol** for tension headache (Göbel 1996, [DOI](https://doi.org/10.1007/s001150050040)) | Headache ✅ |
| 2 | **Willow bark extract** (Salix spp.), 15% salicin | 800 mg (= 120 mg salicin), twice a day | 240 mg salicin/day beat placebo for back pain (Chrubasik 2000, [DOI](https://doi.org/10.1016/s0002-9343(00)00442-3)) | General pain ⚠️ slower onset |
| 3 | **Ginger rhizome powder** | 250 mg | Similar to sumatriptan for migraine attacks (Maghbooli 2014, [DOI](https://doi.org/10.1002/ptr.4996)) | Migraine, nausea ✅ |

**Honest caveat on willow bark:** salicin is a prodrug. The gut and liver turn it into
salicylic acid, peaking at about 2 hours. A full day's dose (240 mg salicin) gives only as
much salicylate as **~87 mg of aspirin** (Schmid 2001,
[DOI](https://doi.org/10.1007/s002280100325)). Willow bark still works in trials, probably
thanks to its other polyphenols and flavonoids, but it is **slower and weaker** than
paracetamol for acute pain.

## 5. The natural formula: NM-0001-N

### Oral capsule: one dose = 3 × size-0 capsules

| Component | Standardisation | Amount | Delivers | Replaces |
|---|---|---|---|---|
| Guarana seed dry extract | 22% caffeine | **295 mg** | 65 mg caffeine | Caffeine 65 mg (exact) |
| Willow bark dry extract | 15% salicin | **800 mg** | 120 mg salicin | Paracetamol: pain/fever |
| Ginger rhizome powder | dried | **250 mg** | gingerols/shogaols | Paracetamol: headache/migraine |
| **Total** | | **1345 mg** | | |

**Dosing:** 1 dose (3 capsules), at most **2 doses in 24 h**, which equals 130 mg caffeine
and 240 mg salicin, the dose used in the clinical trial.

### Topical companion: headache roll-on
**Peppermint oil 10% w/w in 90% ethanol** (10 g oil, then ethanol up to 100 g). Apply to
forehead and temples, and again at 15 and 30 minutes. For tension headache this is the
closest evidence-based match to a paracetamol dose.

## 6. Equivalence scorecard

| What Panadol Extra does | Natural equivalence | Notes |
|---|---|---|
| Caffeine effect | ★★★★★ identical | Same molecule, same dose |
| Tension headache | ★★★★☆ | Peppermint oil topical, RCT vs paracetamol |
| Migraine | ★★★☆☆ | Ginger + caffeine |
| General / muscle pain | ★★☆☆☆ | Willow, slower onset (hours to days) |
| **Fever** | ★☆☆☆☆ **gap** | No herb matches paracetamol as a fever reducer |

## 7. Safety: the natural version is *not* automatically safer

The natural formula is **different** from Panadol Extra, and some risks are new:

- **Do not use under 18.** Willow contains salicylates, which carry a Reye's syndrome risk.
  Paracetamol does not have this restriction.
- **Do not use in pregnancy or breast-feeding.**
- **Do not use with an aspirin/salicylate allergy, aspirin-induced asthma, a stomach ulcer, a
  bleeding disorder, or severe kidney or liver disease.**
- **Interactions:** blood thinners (warfarin, clopidogrel, aspirin), because willow and ginger
  raise bleeding risk. Also NSAIDs, methotrexate, and fluvoxamine/ciprofloxacin (which raise
  caffeine levels).
- **Peppermint oil:** never on the face of infants or young children, and keep it away from
  eyes and broken skin.

## 8. Before this becomes a product

1. Buy extracts with a certificate of analysis (HPLC: caffeine %, salicin %).
2. Check against the current EMA/HMPC monographs for willow bark, peppermint oil and ginger.
3. Test the finished capsule for stability and content uniformity.
4. Regulatory route in the EU/Greece: a Traditional Herbal Registration (Directive
   2004/24/EC, via EOF) or a food supplement. The claims you are allowed to make differ a lot
   between the two.
5. Ideally, run a small clinical comparison against Panadol Extra.

*Clinical references retrieved from PubMed.*
