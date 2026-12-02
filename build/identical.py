"""Substances whose molecule (or direct precursor) occurs in a plant or other natural source.

key = lowercase substring matched against the WHO ATC substance name.
kind:
  identical   - same molecule occurs naturally
  precursor   - plant gives a molecule converted to (or chemically modified into) the drug
  is_botanical- the medicine IS a herbal preparation
feasibility:
  recommended          - natural source can deliver the exact dose safely
  with_care            - possible, but with specific cautions
  pharmaceutical_only  - natural origin, but must be used as the pharmaceutical (narrow
                         margin, potency variation, or the condition is serious)
  forbidden_toxic      - the plant itself is dangerously toxic; never use the plant
  controlled           - plant source is a controlled substance
"""

I = {}


def idc(key, kind, source, feasibility, botanical=None, marker=None, fraction=None, note=""):
    I[key] = dict(kind=kind, source=source, feasibility=feasibility, botanical=botanical,
                  marker=marker, marker_fraction=fraction, note=note)


# exact-dose natural sources (marker_fraction = mass fraction of the drug in the botanical preparation)
idc("caffeine", "identical", "Paullinia cupana (guarana) seed extract 22% caffeine", "recommended",
    "guarana", "caffeine", 0.22)
idc("ascorbic acid", "identical", "Malpighia emarginata (acerola) powder 17% vitamin C", "recommended",
    "acerola", "ascorbic acid", 0.17)
idc("colecalciferol", "identical", "Lichen (Cladonia spp.) vitamin D3", "recommended", "lichen_d3",
    "cholecalciferol", None, "Vegan D3; dose 1:1 in IU/µg.")
idc("ergocalciferol", "identical", "UV-exposed mushrooms (Agaricus bisporus) vitamin D2", "recommended",
    None, "ergocalciferol", None, "Dose 1:1 in IU/µg.")
idc("betacarotene", "identical", "Dunaliella salina microalgae / carrot (Daucus carota)", "recommended",
    None, "beta-carotene", None, "Smokers: avoid high-dose beta-carotene supplements (lung cancer risk).")
idc("retinol", "precursor", "Beta-carotene from carrot, sweet potato, Dunaliella algae (converted to retinol)",
    "with_care", None, "beta-carotene", None, "Plants contain no retinol; conversion varies. Pregnancy: limit vitamin A.")
idc("tocopherol", "identical", "Natural d-alpha-tocopherol from sunflower/soybean oil", "recommended",
    None, "d-alpha-tocopherol", None)
idc("phytomenadione", "identical", "Vitamin K1 occurs in green leafy vegetables (kale, spinach)", "pharmaceutical_only",
    None, "phylloquinone", None, "Medical uses (warfarin reversal, newborn prophylaxis) require the pharmaceutical.")
idc("calcium carbonate", "identical", "Lithothamnion red-algae calcium (~31% Ca)", "recommended",
    "lithothamnion", "calcium carbonate", 0.78, "Algal powder is ~78% calcium carbonate.")
idc("calcium acetate and magnesium", "identical", "—", "pharmaceutical_only", None, None, None, "Phosphate binder in kidney failure.")
idc("omega-3", "identical", "Microalgal oil (Schizochytrium) EPA+DHA", "recommended", "algal_omega3",
    "EPA+DHA", 0.55, "Calculation treats the full capsule mass as omega-3; prescription 1 g capsules contain "
    "~840–1000 mg EPA/DHA esters, so the algal amount may be ~15% lower.")
idc("alginic acid", "identical", "Brown seaweed (Laminaria, Ascophyllum) alginate", "recommended",
    "sea_algae_alginate", "alginate", None)
idc("pectin", "identical", "Apple / citrus pectin", "recommended", "pectin_fibre", "pectin", None)
idc("guar gum", "identical", "Cyamopsis tetragonoloba seed gum", "recommended", None, "guar galactomannan", None,
    "Take with plenty of water; separate from other medicines.")
idc("ispaghula", "is_botanical", "Plantago ovata husk", "recommended", "psyllium")
idc("sterculia", "is_botanical", "Sterculia urens gum (karaya)", "recommended", None)
idc("linseed", "is_botanical", "Linum usitatissimum seed", "recommended", "linseed")
idc("senna glycosides", "is_botanical", "Senna alexandrina leaf/pod", "recommended", "senna")
idc("cascara", "is_botanical", "Rhamnus purshiana bark", "with_care", None, None, None,
    "Restricted in some markets (hydroxyanthracene safety).")
idc("castor oil", "identical", "Ricinus communis seed oil (cold-pressed, ricin-free)", "with_care", None, None, None,
    "Strong stimulant laxative; never in pregnancy (can induce labour).")
idc("medicinal charcoal", "identical", "Activated charcoal from coconut shell/wood", "recommended", "charcoal")
idc("methylcellulose", "precursor", "Wood/cotton cellulose (semi-synthetic derivative)", "recommended", "psyllium",
    note="Psyllium is the closest natural bulk laxative.")
idc("menthae piperitae", "is_botanical", "Mentha x piperita oil", "recommended", "peppermint_oil_oral")
idc("silymarin", "is_botanical", "Silybum marianum fruit", "recommended", "milk_thistle")
idc("glycyrrhizic acid", "identical", "Glycyrrhiza glabra root", "with_care", "liquorice_dgl", None, None,
    "Raises blood pressure and lowers potassium at >100 mg glycyrrhizin/day.")
idc("crataegus", "is_botanical", "Crataegus leaf and flower", "recommended", "hawthorn")
idc("ubidecarenone", "identical", "Coenzyme Q10 by yeast fermentation", "recommended", None, "ubiquinone", None)
idc("rutoside", "identical", "Sophora japonica flower bud / buckwheat (Fagopyrum esculentum)", "recommended",
    None, "rutin", None)
idc("diosmin", "precursor", "Citrus hesperidin (semi-synthetic conversion)", "with_care", None, "hesperidin", None)
idc("troxerutin", "precursor", "Rutin from Sophora japonica (semi-synthetic)", "with_care", None, "rutin", None)
idc("hippocastani", "is_botanical", "Aesculus hippocastanum seed", "recommended", "horse_chestnut")
idc("betulae cortex", "is_botanical", "Betula bark extract", "recommended", "birch_bark")
idc("centella", "is_botanical", "Centella asiatica herb", "recommended", "centella")
idc("bromelain", "identical", "Ananas comosus (pineapple) stem enzyme", "with_care", None, "bromelain", None,
    "Bleeding risk with anticoagulants; pineapple allergy.")
idc("agni casti", "is_botanical", "Vitex agnus-castus fruit", "recommended", "chasteberry")
idc("cimicifugae", "is_botanical", "Actaea racemosa rhizome", "recommended", "black_cohosh")
idc("prunus africanae", "is_botanical", "Prunus africana bark", "recommended", "pygeum")
idc("sabalis serrulatae", "is_botanical", "Serenoa repens fruit", "recommended", "saw_palmetto")
idc("avocado and soyabean", "is_botanical", "Avocado + soybean unsaponifiables", "recommended", "asu")
idc("capsaicin", "identical", "Capsicum fruit (capsaicin)", "recommended", "capsaicin_topical", "capsaicin", None,
    "High-strength 8% patch (N01BX04/M02AB01) is a clinic-applied medicine; OTC creams are 0.025–0.075%.")
idc("lavandulae", "is_botanical", "Lavandula angustifolia oil", "recommended", "lavender_oil")
idc("valerianae", "is_botanical", "Valeriana officinalis root", "recommended", "valerian")
idc("hyperici", "is_botanical", "Hypericum perforatum herb", "with_care", "st_johns_wort", note="Major interactions.")
idc("ginkgo", "is_botanical", "Ginkgo biloba leaf", "recommended", "ginkgo")
idc("altheae", "is_botanical", "Althaea officinalis root", "recommended", "marshmallow")
idc("hederae", "is_botanical", "Hedera helix leaf", "recommended", "ivy_leaf")
idc("cineole", "identical", "Eucalyptus globulus leaf oil", "recommended", "cineole", "1,8-cineole", None)
idc("camphora", "identical", "Cinnamomum camphora (natural D-camphor)", "with_care", None, None, None,
    "Topical only; oral camphor is toxic (seizures), never near children's noses.")
idc("glucosamine", "identical", "Fermentation of corn glucose (Aspergillus) - vegan; or shellfish chitin", "recommended",
    None, "glucosamine", None)
idc("glucose", "identical", "Glucose from corn/wheat starch; honey, fruit juice", "recommended", None, "glucose", None,
    "Hypoglycaemia: 15–20 g fast sugar (e.g. 150–200 mL fruit juice), recheck in 15 min.")
idc("fructose", "identical", "Fruit sugar", "recommended", None, "fructose", None)
idc("nicotinamide", "identical", "Food sources (yeast, legumes); supplements are identical molecule", "recommended", None)
idc("nicotinic acid", "identical", "Food sources; lipid-lowering doses (1–2 g) only as medicine", "pharmaceutical_only", None)

# natural origin but pharmaceutical only / toxic plant
for k, src in [("atropine", "Atropa belladonna / Datura (deadly nightshade)"),
               ("hyoscyamine", "Hyoscyamus niger / Atropa belladonna"),
               ("scopolamine", "Duboisia / Datura spp."),
               ("homatropine", "semi-synthetic from tropane alkaloids"),
               ("methylatropine", "semi-synthetic from atropine"),
               ("digoxin", "Digitalis lanata (woolly foxglove)"),
               ("digitoxin", "Digitalis purpurea (foxglove)"),
               ("colchicine", "Colchicum autumnale / Gloriosa superba"),
               ("tubocurarine", "Chondrodendron tomentosum (curare)"),
               ("physostigmine", "Physostigma venenosum (Calabar bean)"),
               ("emetine", "Carapichea ipecacuanha"),
               ("ergot", "Claviceps purpurea (ergot fungus on rye)"),
               ("ergotamine", "Claviceps purpurea"),
               ("dihydroergotamine", "semi-synthetic from ergot"),
               ("cytisin", "Laburnum anagyroides / Cytisus (golden rain tree - seeds are toxic)")]:
    idc(k, "identical", src, "forbidden_toxic",
        note="The natural source is dangerously toxic; only the pharmaceutical with exact dosing is acceptable.")
for k, src in [("morphine", "Papaver somniferum (opium poppy)"), ("codeine", "Papaver somniferum"),
               ("papaver", "Papaver somniferum"), ("opium", "Papaver somniferum"),
               ("noscapine", "Papaver somniferum"), ("ethylmorphine", "semi-synthetic from morphine"),
               ("dihydrocodeine", "semi-synthetic from codeine"), ("diamorphine", "semi-synthetic from morphine"),
               ("nicomorphine", "semi-synthetic from morphine"),
               ("cocaine", "Erythroxylum coca"), ("ephedrine", "Ephedra sinica (ma huang)"),
               ("pseudoephedrine", "Ephedra sinica"), ("cannabi", "Cannabis sativa")]:
    idc(k, "identical", src, "controlled",
        note="Plant source is a controlled or banned substance (ephedra supplements banned in US/EU); use only the licensed medicine.")
for k, src in [("reserpine", "Rauvolfia serpentina"), ("rescinnamine", "Rauvolfia serpentina"),
               ("quinine", "Cinchona bark"), ("hydroquinine", "Cinchona bark"),
               ("artemisinin", "Artemisia annua (WHO advises AGAINST Artemisia tea/leaf for malaria)"),
               ("artemether", "semi-synthetic from artemisinin (Artemisia annua)"),
               ("artemotil", "semi-synthetic from artemisinin"),
               ("galantamine", "Galanthus woronowii / Narcissus bulbs (toxic)"),
               ("pilocarpine", "Pilocarpus jaborandi"), ("theophylline", "Camellia sinensis / Theobroma (trace amounts)"),
               ("theophyllin", "semi-synthetic theophylline salt"),
               ("levodopa", "Mucuna pruriens seed (3–6% L-DOPA)"), ("melevodopa", "levodopa ester"),
               ("apomorphine", "semi-synthetic from morphine"),
               ("nicotine", "Nicotiana tabacum - use only licensed replacement products, never tobacco"),
               ("vincristine", "Catharanthus roseus (Madagascar periwinkle)"),
               ("vinblastine", "Catharanthus roseus"),
               ("paclitaxel", "Taxus brevifolia (Pacific yew - plant is lethally toxic)"),
               ("docetaxel", "semi-synthetic from Taxus baccata needles"),
               ("etoposide", "semi-synthetic from Podophyllum podophyllotoxin"),
               ("podophyllotoxin", "Podophyllum hexandrum / P. peltatum"),
               ("thiocolchicoside", "semi-synthetic from Gloriosa superba colchicoside"),
               ("butylscopolamine", "semi-synthetic from Duboisia scopolamine"),
               ("methylscopolamine", "semi-synthetic from scopolamine"),
               ("acetylsalicylic acid", "Salix bark salicin / Filipendula (precursor; aspirin itself is synthetic)"),
               ("salicyl", "Salix bark salicin / wintergreen (Gaultheria) methyl salicylate"),
               ("salicylic acid", "Salix bark / Gaultheria procumbens")]:
    kind = "precursor" if ("semi" in src or "precursor" in src or k in ("salicyl", "salicylic acid", "levodopa")) else "identical"
    idc(k, kind, src, "pharmaceutical_only")

# aspirin as analgesic: willow bark is the classic functional/precursor route
I["acetylsalicylic acid"].update(botanical="willow_bark",
                                 note="Willow salicin → salicylic acid; analgesic use only. Low-dose cardio-aspirin must NOT be replaced.")
I["levodopa"]["botanical"] = "mucuna"

# synthetic look-alikes that would otherwise match a key above
for k in ("aminosalicyl", "salicylanilide", "fludeoxyglucose", "zucapsaicin", "phenyl salicylate",
          "sodium salicylate and methenamine", "carbocisteine"):
    idc(k, "synthetic", "fully synthetic - no natural source", "pharmaceutical_only")


def lookup(name):
    """Return the most specific identical-map entry for an ATC substance name."""
    n = name.lower()
    best = None
    for k, v in I.items():
        if k in n and (best is None or len(k) > len(best[0])):
            best = (k, v)
    return best
