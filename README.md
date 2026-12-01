# Natural Medicine Database

This project maps conventional medicines to evidence-based botanical formulas, **with doses**.

## How it works

1. **Medicine:** brand, dosage form, and every active ingredient with its mg per unit.
2. **Ingredient analysis:** formula, molar mass, CAS, ATC code, mechanism. Each ingredient is
   stored once and reused by every medicine that contains it.
3. **Natural mapping:** each ingredient gets a mapping type:
   - `identical_compound`: the plant contains the same molecule. The dose is exact:
     `extract mg = target mg ÷ standardisation fraction`.
   - `precursor`: the plant contains a molecule the body turns into the drug, or a close
     relative.
   - `functional_analog`: a different molecule with a similar effect. The dose comes from the
     herb's own trials or monographs, **never mg-for-mg**.
   - `none`: an honest gap.
4. **Natural formula:** the combined botanical product with amounts, standardisation, maximum
   daily totals, safety notes and references.

## Layout

```
data/ingredients/   one JSON per active ingredient (reused across medicines)
data/medicines/     one JSON per medicine + its natural formula
docs/               human-readable reports
```

## Scaling to 10,000 medicines

10,000 products share only about 1,500 to 2,000 distinct active ingredients. So the work is
done **per ingredient**, and each medicine is assembled from its ingredients. Planned sources:
EMA/EOF product registers and WHO ATC/DDD for medicines; EMA/HMPC and ESCOP monographs,
PubMed, COCONUT/LOTUS natural-product databases for botanicals.

## Pilot

- [NM-0001 Panadol Extra (paracetamol 500 mg + caffeine 65 mg)](docs/pilot-panadol-extra.md)

> Research use only. This is not medical advice. Natural formulas are not bioequivalent to the
> original medicines unless the mapping type is `identical_compound`.
