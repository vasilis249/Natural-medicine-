"""Botanical monograph library.

Each entry is a botanical preparation with a defined dose. Doses come from
EMA/HMPC community monographs (WEU = well-established use, TU = traditional use),
ESCOP, German Commission E, or the dose used in the cited clinical trials.

Evidence grade:
  A  systematic review / meta-analysis supports the use
  B  at least one good randomised controlled trial
  C  traditional use / monograph only, or mixed trial results
  D  negative or insufficient evidence (listed so users know)

Every dose is per ADULT administration unless stated. Values marked "verify"
should be checked against the current monograph before product use.
"""

B = {}


def bot(id, latin, common, part, prep, dose, max_day, route, uses, grade, source,
        contra=(), inter=(), notes=""):
    B[id] = dict(id=id, latin=latin, common=common, part=part, preparation=prep,
                 dose=dose, max_per_day=max_day, route=route, uses=uses,
                 evidence_grade=grade, source=source, contraindications=list(contra),
                 interactions=list(inter), notes=notes)


ANTICOAG = "anticoagulants/antiplatelets (warfarin, DOACs, clopidogrel, aspirin): additive bleeding risk"
PREG = "pregnancy and breast-feeding (insufficient safety data)"
CHILD12 = "children under 12"
CHILD18 = "under 18 years"

# ---------------------------------------------------------------- analgesic / anti-inflammatory
bot("willow_bark", "Salix alba / S. purpurea / S. fragilis", "Willow bark", "bark",
    "dry extract standardised to 15% total salicin", "800 mg (=120 mg salicin)", "1600 mg (=240 mg salicin)",
    "oral", "low back pain, minor joint pain, fever with common cold (TU)", "B",
    "EMA/HMPC monograph Salicis cortex; Chrubasik 2000 doi:10.1016/s0002-9343(00)00442-3; Schmid 2001 doi:10.1007/s002280100325",
    [CHILD18 + " (salicylates: Reye's syndrome)", "salicylate/aspirin allergy or aspirin-induced asthma",
     "active peptic ulcer", "severe renal or hepatic impairment", PREG],
    [ANTICOAG, "NSAIDs, methotrexate"],
    "Salicin is a prodrug of salicylic acid; onset slower than synthetic analgesics.")
bot("meadowsweet", "Filipendula ulmaria", "Meadowsweet", "flowering herb",
    "herbal tea (infusion)", "2–3 g dried herb in 150 mL boiling water", "3 cups",
    "oral", "adjuvant in common cold fever, minor joint pain (TU)", "C",
    "EMA/HMPC monograph Filipendulae ulmariae herba (TU) - verify",
    [CHILD18 + " (salicylate content)", "salicylate allergy"], [ANTICOAG])
bot("devils_claw", "Harpagophytum procumbens", "Devil's claw", "secondary root",
    "dry extract providing 50–100 mg harpagoside/day", "extract equal to 50 mg harpagoside", "100 mg harpagoside",
    "oral", "low back pain, minor joint pain", "B",
    "EMA/HMPC monograph Harpagophyti radix (TU); Chrubasik RCTs (1999, 2003)",
    ["gastric or duodenal ulcer", "gallstones", PREG, CHILD18], [ANTICOAG, "antiarrhythmics (theoretical)"])
bot("boswellia", "Boswellia serrata", "Indian frankincense", "gum resin",
    "standardised extract (≥20–30% AKBA-enriched, e.g. 5-Loxin/Aflapin)", "100–125 mg", "250 mg",
    "oral", "knee osteoarthritis pain and function", "B",
    "RCTs Sengupta 2008 (5-Loxin), 2010 (Aflapin)", [PREG], [ANTICOAG + " (theoretical)"])
bot("turmeric", "Curcuma longa", "Turmeric (curcuminoids)", "rhizome",
    "extract standardised to 95% curcuminoids (bioavailability-enhanced form preferred)", "500 mg", "1500 mg",
    "oral", "knee osteoarthritis pain (comparable to ibuprofen in trials)", "B",
    "Kuptniratsaikul 2014 (C. domestica 1500 mg/day vs ibuprofen 1200 mg/day); meta-analyses of OA trials",
    ["gallstones / bile duct obstruction", PREG],
    [ANTICOAG, "antidiabetics (additive)", "rare hepatotoxicity with piperine-enhanced products"])
bot("ginger", "Zingiber officinale", "Ginger", "rhizome",
    "dried rhizome powder", "250 mg (migraine attack) / 500 mg (nausea)", "2000 mg",
    "oral", "acute migraine (similar to sumatriptan in RCT), nausea, motion sickness", "B",
    "Maghbooli 2014 doi:10.1002/ptr.4996; EMA/HMPC monograph Zingiberis rhizoma (WEU, motion sickness)",
    ["gallstones"], [ANTICOAG + " (high doses)"])
bot("peppermint_oil_topical", "Mentha x piperita", "Peppermint oil 10% (cutaneous)", "essential oil",
    "10% w/w peppermint oil in 90% ethanol", "apply thinly to forehead and temples, repeat after 15 and 30 min", "4 applications",
    "topical", "tension-type headache (no significant difference vs paracetamol 1000 mg)", "B",
    "Göbel 1996 doi:10.1007/s001150050040; EMA/HMPC monograph Menthae piperitae aetheroleum (WEU, cutaneous)",
    ["children under 2 years: never on face/chest (menthol can cause laryngospasm)", "broken skin, eyes"], [])
bot("peppermint_oil_oral", "Mentha x piperita", "Peppermint oil (enteric-coated)", "essential oil",
    "gastro-resistant capsule 0.2 mL (≈182 mg) oil", "1 capsule 3 times daily before meals", "3 capsules",
    "oral", "irritable bowel syndrome: abdominal pain, bloating", "A",
    "EMA/HMPC monograph Menthae piperitae aetheroleum (WEU); IBS meta-analyses (Ford 2008 BMJ; Alammar 2019)",
    ["gastro-oesophageal reflux (worsens heartburn)", "achlorhydria", CHILD12, "gallstones/cholangitis"],
    ["antacids/PPIs (dissolve enteric coating early)"])
bot("capsaicin_topical", "Capsicum annuum / C. frutescens", "Capsicum (capsaicin cream)", "fruit",
    "cream 0.025–0.075% capsaicin", "apply thinly 3–4 times daily", "4 applications",
    "topical", "osteoarthritis pain, muscle pain, neuropathic pain", "A",
    "Cochrane (Derry 2012, 2017) for neuropathic pain; OA guidelines (OARSI)",
    ["broken or irritated skin", "eyes and mucosa"], [], "Burning on first use is expected.")
bot("arnica_topical", "Arnica montana", "Arnica", "flower",
    "gel/ointment 10–25% tincture or 50 g/100 g extract (verify per product)", "apply 2–4 times daily", "4 applications",
    "topical", "bruises, sprains, hand osteoarthritis (non-inferior to ibuprofen gel in one RCT)", "B",
    "EMA/HMPC monograph Arnicae flos (TU); Widrig 2007 (hand OA vs ibuprofen gel)",
    ["Asteraceae allergy", "broken skin", "oral use (toxic)"], [])
bot("comfrey_topical", "Symphytum officinale", "Comfrey root (PA-free)", "root",
    "cream with PA-free root extract (e.g. 35% extract)", "apply 2–4 times daily", "4 applications",
    "topical", "ankle sprain, back pain, knee osteoarthritis", "B",
    "Predel 2005 (ankle sprain vs diclofenac gel); Giannetti 2010 (back pain)",
    ["broken skin", "oral use (pyrrolizidine alkaloids - hepatotoxic)", PREG], [])
bot("feverfew", "Tanacetum parthenium", "Feverfew", "leaf",
    "powdered leaf (≥0.2% parthenolide)", "100 mg once daily", "100 mg",
    "oral", "migraine prevention (not acute treatment)", "C",
    "EMA/HMPC monograph Tanaceti parthenii herba (TU); Cochrane Wider 2015 (mixed)",
    [PREG, "Asteraceae allergy", CHILD18], [ANTICOAG])
bot("butterbur", "Petasites hybridus", "Butterbur (PA-free extract)", "root / leaf",
    "certified pyrrolizidine-alkaloid-free extract (root: Petadolex; leaf: Ze 339)",
    "root 75 mg twice daily (migraine) / leaf Ze 339 8 mg petasines (rhinitis)", "150 mg root extract",
    "oral", "migraine prevention; seasonal allergic rhinitis (Ze 339 comparable to cetirizine)", "B",
    "Lipton 2004 Neurology (migraine); Schapowal 2002 BMJ (Ze 339 vs cetirizine)",
    ["liver disease", "only PA-free certified products", PREG, CHILD12],
    ["hepatotoxic drugs"], "Root product withdrawn in several EU countries over liver safety.")

# ---------------------------------------------------------------- cardiovascular / metabolic
bot("hawthorn", "Crataegus monogyna / C. laevigata", "Hawthorn", "leaf and flower",
    "dry extract (e.g. WS 1442, 18.75% oligomeric procyanidins)", "450 mg twice daily", "900 mg",
    "oral", "adjunct in mild chronic heart failure (NYHA I–II), cardiac complaints (TU)", "B",
    "EMA/HMPC monograph Crataegi folium cum flore (TU); Cochrane Pittler 2008 (adjunct in CHF)",
    [CHILD12, PREG], ["digoxin (additive)", "nitrates, beta-blockers, PDE-5 inhibitors (additive hypotension)"],
    "Adjunct only; never replaces prescribed heart-failure therapy.")
bot("garlic", "Allium sativum", "Garlic (aged garlic extract)", "bulb",
    "aged garlic extract (standardised S-allylcysteine)", "600 mg twice daily", "1200 mg",
    "oral", "mild hypertension (systolic −8 to −10 mmHg in meta-analyses), mild hyperlipidaemia", "A",
    "Ried 2016 meta-analysis (BP); EMA/HMPC monograph Allii sativi bulbus (TU)",
    ["stop 7 days before surgery"], [ANTICOAG, "saquinavir and other HIV protease inhibitors (lower levels)"])
bot("hibiscus", "Hibiscus sabdariffa", "Hibiscus (roselle)", "calyx",
    "herbal tea", "1.25–2.5 g calyces per cup, 3 cups daily", "3 cups",
    "oral", "mild hypertension", "B", "RCTs (McKay 2010 J Nutr) and meta-analyses",
    [PREG], ["hydrochlorothiazide, losartan (additive)", "may alter paracetamol/diclofenac kinetics"])
bot("olive_leaf", "Olea europaea", "Olive leaf extract", "leaf",
    "standardised extract (e.g. EFLA 943, ~20% oleuropein)", "500 mg twice daily", "1000 mg",
    "oral", "stage-1 hypertension (similar to captopril 25 mg bid in one RCT)", "B",
    "Susalit 2011 Phytomedicine; EMA/HMPC monograph Oleae folium (TU, diuresis)", [PREG],
    ["antihypertensives, antidiabetics (additive)"])
bot("red_yeast_rice", "Monascus purpureus (fermented on Oryza sativa)", "Red yeast rice", "fermented rice",
    "standardised to monacolin K (= lovastatin)", "capped at <3 mg monacolins/day (EU 2022)", "3 mg monacolins",
    "oral", "mild hypercholesterolaemia", "A",
    "EU Regulation 2022/860 (limit <3 mg/day monacolins); meta-analyses (LDL −15 to −25% at 10 mg)",
    [PREG, "liver disease", "myopathy history", "patients already on a statin"],
    ["statins, fibrates", "strong CYP3A4 inhibitors (clarithromycin, itraconazole, grapefruit)"],
    "Monacolin K is chemically identical to lovastatin; must be citrinin-free.")
bot("psyllium", "Plantago ovata", "Psyllium (ispaghula) husk", "seed husk",
    "husk powder with ≥200 mL water", "3.5–5 g", "10–15 g (in 2–3 doses)",
    "oral", "constipation, IBS, adjunct to lower LDL cholesterol (−6 to −10%)", "A",
    "EMA/HMPC monograph Plantaginis ovatae seminis tegumentum (WEU); FDA health claim (7 g/day soluble fibre)",
    ["bowel obstruction", "swallowing difficulty", "take with enough water"],
    ["take other medicines 0.5–1 h before or 2 h after (reduced absorption)", "insulin (may need dose adjustment)"])
bot("plant_sterols", "Plant sterols/stanols (from soy, pine, rapeseed)", "Phytosterols", "seed oils / tall oil",
    "sterol or stanol esters in food or capsules", "0.8–1 g with a meal", "2–3 g",
    "oral", "LDL-cholesterol reduction ~7–10%", "A",
    "EFSA authorised claim (1.5–3 g/day); meta-analyses", ["sitosterolaemia", PREG + " (no need)", "children under 5"],
    ["may lower beta-carotene absorption"])
bot("berberine", "Berberis aristata / Coptis chinensis", "Berberine", "root / bark",
    "berberine HCl ≥97%", "500 mg 2–3 times daily with meals", "1500 mg",
    "oral", "type 2 diabetes (HbA1c −0.5 to −0.7%), dyslipidaemia", "B",
    "Meta-analyses of RCTs (Dong 2012; Lan 2015)",
    [PREG + " and newborns (kernicterus risk)", CHILD18],
    ["metformin/insulin/sulfonylureas (hypoglycaemia)", "ciclosporin (raises levels)",
     "CYP2D6/3A4/2C9 substrates (inhibition)"])
bot("cinnamon", "Cinnamomum verum (Ceylon; low coumarin)", "Ceylon cinnamon", "bark",
    "powdered bark or aqueous extract", "500 mg twice daily", "2000 mg",
    "oral", "small fasting glucose reduction in type 2 diabetes", "C",
    "Meta-analyses (mixed; Allen 2013)", ["use Ceylon not cassia (coumarin hepatotoxicity)", PREG],
    ["antidiabetics (additive)"])
bot("fenugreek", "Trigonella foenum-graecum", "Fenugreek", "seed",
    "de-bittered seed powder", "5 g twice daily with meals", "25 g",
    "oral", "adjunct glucose lowering in type 2 diabetes", "C", "Meta-analyses (Neelakantan 2014)",
    [PREG + " (uterotonic)", "peanut/chickpea allergy (cross-reactivity)"], ["antidiabetics", ANTICOAG])
bot("algal_omega3", "Schizochytrium sp. / Ulkenia sp. (microalgae)", "Algal oil (EPA + DHA)", "algal biomass oil",
    "triglyceride oil, e.g. 50–60% EPA+DHA", "1 g EPA+DHA", "4 g EPA+DHA",
    "oral", "hypertriglyceridaemia (2–4 g/day lowers TG 20–30%)", "A",
    "AHA science advisory 2019 (omega-3 for hypertriglyceridaemia)", [], [ANTICOAG + " (doses >3 g/day)"],
    "Same fatty acids as fish-oil drugs (vegan source).")
bot("bergamot", "Citrus bergamia", "Bergamot polyphenol fraction", "fruit juice",
    "polyphenolic fraction (BPF)", "500 mg once or twice daily", "1000 mg",
    "oral", "mild dyslipidaemia", "C", "Small RCTs (Mollace 2011); low certainty", [PREG], ["statins (additive)"])
bot("red_vine_leaf", "Vitis vinifera", "Red vine leaf", "leaf",
    "dry extract AS 195", "360–720 mg once daily", "720 mg",
    "oral", "chronic venous insufficiency: leg heaviness, swelling", "B",
    "EMA/HMPC monograph Vitis viniferae folium (WEU); Kiesewetter 2000", [CHILD18, PREG], [ANTICOAG])
bot("horse_chestnut", "Aesculus hippocastanum", "Horse chestnut seed", "seed",
    "dry extract standardised to 16–20% triterpene glycosides (aescin)", "extract equal to 50 mg aescin, twice daily", "100–150 mg aescin",
    "oral", "chronic venous insufficiency (comparable to compression stockings)", "A",
    "Cochrane Pittler 2012; EMA/HMPC monograph Hippocastani semen (WEU)",
    [CHILD18, PREG, "renal impairment"], [ANTICOAG])
bot("butchers_broom", "Ruscus aculeatus", "Butcher's broom", "rhizome",
    "dry extract (ruscogenins), often with hesperidin + vitamin C", "7–11 mg total ruscogenins", "11 mg ruscogenins",
    "oral", "venous insufficiency, haemorrhoid discomfort (TU)", "C",
    "EMA/HMPC monograph Rusci rhizoma (TU)", [CHILD18, PREG], [])

# ---------------------------------------------------------------- nervous system / mood / sleep
bot("st_johns_wort", "Hypericum perforatum", "St John's wort", "flowering top",
    "dry extract (e.g. WS 5570 / LI 160, 0.1–0.3% hypericin)", "300 mg three times daily", "900 mg",
    "oral", "mild to moderate depression (Cochrane: similar to standard antidepressants)", "A",
    "Cochrane Linde 2008; EMA/HMPC monograph Hyperici herba (WEU)",
    [CHILD18, PREG, "bipolar disorder", "photosensitivity"],
    ["STRONG CYP3A4/P-gp INDUCER: oral contraceptives, ciclosporin, tacrolimus, warfarin, DOACs, HIV drugs, "
     "digoxin, many cancer drugs, statins - lowers their levels",
     "SSRIs/SNRIs/triptans/tramadol: serotonin syndrome"],
    "One of the most interaction-prone herbs: never combine with prescription medicines without a pharmacist check.")
bot("saffron", "Crocus sativus", "Saffron", "stigma",
    "standardised stigma extract (e.g. affron, 3.5% lepticrosalides)", "15 mg twice daily", "30 mg",
    "oral", "mild to moderate depression; anxiety", "A",
    "Meta-analyses of RCTs (Hausenblas 2013; Tóth 2019)", [PREG + " (uterotonic at high doses)", "bipolar disorder"],
    ["antidepressants (additive serotonergic effect - monitor)"])
bot("lavender_oil", "Lavandula angustifolia", "Lavender oil (Silexan)", "essential oil",
    "Silexan oral capsule", "80 mg once daily", "160 mg",
    "oral", "generalised / subthreshold anxiety (comparable to lorazepam and paroxetine in RCTs)", "A",
    "Kasper 2014; Kasper 2010 (vs paroxetine); Woelk 2010 (vs lorazepam); meta-analysis Yap 2019",
    [CHILD18, PREG], ["sedatives (minor)"], "Mild burping of lavender taste.")
bot("valerian", "Valeriana officinalis", "Valerian root", "root",
    "dry extract (DER 3–7.4:1, ethanol 40–70%)", "400–600 mg 30–60 min before bedtime", "1200 mg",
    "oral", "mild nervous tension and sleep disorders", "C",
    "EMA/HMPC monograph Valerianae radix (WEU); meta-analyses (mixed)", [CHILD12, PREG],
    ["alcohol, benzodiazepines, other sedatives (additive)"])
bot("valerian_hops", "Valeriana officinalis + Humulus lupulus", "Valerian + hops", "root + strobile",
    "combined dry extracts (e.g. Ze 91019)", "500 mg valerian + 120 mg hops extract before bedtime", "2 doses",
    "oral", "difficulty falling asleep", "B", "Koetter 2007 RCT; EMA monographs (TU)", [CHILD12, PREG],
    ["sedatives, alcohol"])
bot("passionflower", "Passiflora incarnata", "Passionflower", "aerial parts",
    "dry extract or herbal tea", "tea 1–2 g up to 4 times daily / extract per monograph", "8 g herb",
    "oral", "mild mental stress, sleep aid (TU)", "C", "EMA/HMPC monograph Passiflorae herba (TU)",
    [CHILD12, PREG], ["sedatives, alcohol"])
bot("lemon_balm", "Melissa officinalis", "Lemon balm", "leaf",
    "herbal tea or dry extract", "1.5–4.5 g leaf as tea up to 3 times daily", "13.5 g leaf",
    "oral", "mild stress, sleep aid, mild GI spasms (TU)", "C", "EMA/HMPC monograph Melissae folium (TU)",
    [CHILD12], ["sedatives", "thyroid hormones (theoretical)"])
bot("chamomile", "Matricaria chamomilla", "German chamomile", "flower",
    "dry extract (1.2% apigenin) or tea", "500 mg extract 3 times daily / tea 1.5–4 g", "1500 mg extract",
    "oral", "generalised anxiety (RCT), minor GI spasms, colds (TU)", "B",
    "Mao 2016 Phytomedicine (GAD); EMA/HMPC monograph Matricariae flos", ["Asteraceae allergy"],
    [ANTICOAG + " (case reports with warfarin)"])
bot("rhodiola", "Rhodiola rosea", "Rhodiola (golden root)", "root and rhizome",
    "dry extract (e.g. WS 1375 / SHR-5)", "200 mg twice daily", "600 mg",
    "oral", "temporary relief of stress symptoms such as fatigue (TU)", "C",
    "EMA/HMPC monograph Rhodiolae roseae rhizoma et radix (TU)", [CHILD18, PREG], [])
bot("ashwagandha", "Withania somnifera", "Ashwagandha", "root",
    "root extract (e.g. KSM-66, ≥5% withanolides)", "300 mg twice daily", "600 mg",
    "oral", "stress, anxiety, sleep quality", "B", "RCTs (Chandrasekhar 2012; Salve 2019)",
    [PREG, "hyperthyroidism", "liver disease (rare hepatotoxicity)", "autoimmune disease"],
    ["thyroid hormones", "immunosuppressants", "sedatives"], "Restricted/banned in Denmark (2023).")
bot("ginkgo", "Ginkgo biloba", "Ginkgo leaf extract", "leaf",
    "standardised extract EGb 761 (24% flavone glycosides, 6% terpene lactones, <5 ppm ginkgolic acids)",
    "120 mg twice daily", "240 mg",
    "oral", "mild dementia symptoms, age-related cognitive decline, tinnitus/vertigo (adjunct)", "B",
    "EMA/HMPC monograph Ginkgo folium (WEU); meta-analyses of EGb 761 (Tan 2015)",
    [CHILD18, PREG, "stop 3–4 days before surgery"], [ANTICOAG, "efavirenz (lower levels)", "antiepileptics (seizure reports)"])
bot("mucuna", "Mucuna pruriens", "Velvet bean", "seed",
    "seed powder or extract standardised to L-DOPA (3–6% in seeds)", "only under neurologist supervision", "—",
    "oral", "contains levodopa itself (Parkinson's disease)", "C", "Cilia 2017 Neurology (crossover RCT)",
    ["do NOT self-substitute for prescribed levodopa", "MAO inhibitors", "melanoma history"],
    ["levodopa/carbidopa (additive)", "antipsychotics"],
    "Contains no decarboxylase inhibitor; potency varies by batch.")

# ---------------------------------------------------------------- respiratory / ENT / immune
bot("pelargonium", "Pelargonium sidoides", "Pelargonium (umckaloabo)", "root",
    "liquid extract EPs 7630", "30 drops (1.5 mL) 3 times daily; tablets 20 mg 3 times daily", "60 mg",
    "oral", "acute bronchitis, common cold symptoms", "A",
    "EMA/HMPC monograph Pelargonii radix (TU); Cochrane Timmer 2013",
    [CHILD12 + " (below age 6 never)", "severe liver disease", PREG], [ANTICOAG + " (theoretical, coumarins)"])
bot("ivy_leaf", "Hedera helix", "Ivy leaf", "leaf",
    "dry extract (DER 4–8:1, ethanol 30%) e.g. EA 575", "35 mg twice daily (adults)", "105 mg",
    "oral", "productive cough (expectorant)", "B", "EMA/HMPC monograph Hederae helicis folium (WEU)",
    ["children under 2 years"], [])
bot("thyme", "Thymus vulgaris / T. zygis", "Thyme", "herb",
    "liquid extract or tea (often with ivy or primula root)", "1–2 g herb as tea 3 times daily", "10 g herb",
    "oral", "productive cough with colds (TU); thyme+ivy shown effective in RCT", "B",
    "EMA/HMPC monograph Thymi herba (TU); Kemmerich 2006 (thyme+ivy RCT)", ["Lamiaceae allergy"], [])
bot("marshmallow", "Althaea officinalis", "Marshmallow root", "root",
    "macerate / syrup", "0.5–1 g root as cold macerate up to 4 times daily", "4 g",
    "oral", "dry irritating cough, mouth/throat irritation (TU)", "C",
    "EMA/HMPC monograph Althaeae radix (TU)", ["diabetes (syrups contain sugar)"],
    ["take other medicines 30–60 min apart (mucilage)"])
bot("sideritis", "Sideritis scardica / S. clandestina / S. raeseri", "Greek mountain tea", "herb",
    "herbal tea", "2–4 g in 150 mL boiling water, 3 times daily", "12 g",
    "oral", "cough with common cold, mild GI discomfort (TU)", "C",
    "EMA/HMPC monograph Sideritis herba (TU)", [CHILD12], [])
bot("cineole", "Eucalyptus globulus (1,8-cineole)", "1,8-Cineole (eucalyptol)", "leaf oil",
    "enteric-coated capsules of purified 1,8-cineole", "200 mg 3 times daily", "600 mg",
    "oral", "acute bronchitis, rhinosinusitis, COPD adjunct", "B",
    "Kehrl 2004 (sinusitis); Fischer 2013 (bronchitis); Worth 2009 (COPD)",
    ["children under 12", "inflammatory GI/biliary disease"], ["CYP inducer (theoretical)"])
bot("echinacea", "Echinacea purpurea", "Echinacea", "herb (pressed juice) / root",
    "pressed juice of fresh herb or root extract", "2–3 mL juice 3 times daily for ≤10 days", "8–9 mL",
    "oral", "short-term prevention/treatment of common cold", "C",
    "EMA/HMPC monograph Echinaceae purpureae herba (WEU); Cochrane Karsch-Völk 2014 (small effect)",
    ["children under 12", "Asteraceae allergy", "autoimmune disease, HIV, TB"], ["immunosuppressants"])
bot("elderberry", "Sambucus nigra", "Elderberry", "fruit",
    "standardised berry extract (cooked; raw berries are toxic)", "600–900 mg/day for 3–5 days", "900 mg",
    "oral", "influenza-like symptoms (small RCTs)", "C", "Meta-analysis Hawkins 2019 (low certainty)",
    [PREG], ["immunosuppressants (theoretical)"])
bot("andrographis", "Andrographis paniculata", "Andrographis", "herb",
    "extract standardised to andrographolides (e.g. Kan Jang)", "extract equal to 30–60 mg andrographolides/day", "60 mg andrographolides",
    "oral", "uncomplicated upper respiratory tract infection symptoms", "B",
    "Meta-analysis Hu 2017; Cochrane-style reviews", [PREG + " (abortifacient in animals)"],
    ["antihypertensives, anticoagulants (theoretical)"])
bot("nettle_root", "Urtica dioica", "Nettle root", "root",
    "dry extract", "300–600 mg/day (often with saw palmetto)", "600 mg",
    "oral", "lower urinary tract symptoms of benign prostatic hyperplasia (TU)", "C",
    "EMA/HMPC monograph Urticae radix (TU)", ["diagnose BPH first (exclude cancer)"], [])
bot("pumpkin_seed", "Cucurbita pepo", "Pumpkin seed", "seed",
    "whole/ground seed or soft extract", "10 g seed daily", "10 g",
    "oral", "LUTS in BPH, overactive bladder (TU)", "C",
    "EMA/HMPC monograph Cucurbitae semen (TU); Vahlensieck 2015 RCT (GRANU)", ["diagnose BPH first"], [])
bot("saw_palmetto", "Serenoa repens", "Saw palmetto", "fruit",
    "hexane extract", "320 mg once daily", "320 mg",
    "oral", "BPH urinary symptoms (Cochrane 2023: little or no benefit vs placebo)", "D",
    "Cochrane Franco 2023; EMA/HMPC monograph Sabalis serrulatae fructus (WEU hexane extract)",
    ["diagnose BPH first", PREG], [ANTICOAG + " (theoretical)"])
bot("cranberry", "Vaccinium macrocarpon", "Cranberry", "fruit",
    "juice or extract (≥36 mg proanthocyanidins/day, DMAC method)", "extract equal to 36 mg PAC once daily", "72 mg PAC",
    "oral", "PREVENTION of recurrent urinary tract infection (not treatment)", "A",
    "Cochrane Williams 2023 (26–30% risk reduction in women, children, post-intervention)",
    ["kidney stones (oxalate) history"], ["warfarin (case reports; monitor INR)"])
bot("uva_ursi", "Arctostaphylos uva-ursi", "Bearberry leaf", "leaf",
    "dry extract or tea providing 400–840 mg hydroquinone derivatives (arbutin)/day", "in 2–4 divided doses", "840 mg arbutin derivatives",
    "oral", "mild recurrent lower UTI symptoms in women, after a doctor excludes complications (TU)", "C",
    "EMA/HMPC monograph Uvae ursi folium (TU); max 1 week, ≤5 times/year",
    [CHILD18, PREG, "kidney disease", "men (needs doctor)"], ["urine-acidifying agents"])
bot("black_cohosh", "Actaea racemosa (Cimicifuga)", "Black cohosh", "rhizome",
    "isopropanolic or ethanolic extract", "extract equal to 40 mg herb once daily (e.g. Remifemin 20 mg twice daily)", "40 mg herb equivalent",
    "oral", "menopausal hot flushes and sweating", "B",
    "EMA/HMPC monograph Cimicifugae rhizoma (WEU); Cochrane 2012 (inconclusive)",
    ["liver disease (rare hepatotoxicity)", "oestrogen-dependent tumours (consult)", PREG],
    ["hepatotoxic drugs"])
bot("chasteberry", "Vitex agnus-castus", "Chasteberry", "fruit",
    "dry extract Ze 440 (or BNO 1095)", "20 mg once daily", "20 mg",
    "oral", "premenstrual syndrome, cyclic mastalgia", "A",
    "EMA/HMPC monograph Agni casti fructus (WEU); Schellenberg 2001 BMJ; meta-analyses",
    [PREG, "hormone-sensitive tumours", "pituitary disorders"],
    ["dopamine agonists/antagonists", "oral contraceptives (theoretical)"])

# ---------------------------------------------------------------- digestive
bot("artichoke", "Cynara cardunculus (scolymus)", "Artichoke leaf", "leaf",
    "dry extract (DER 4–6:1, aqueous)", "320–640 mg 3 times daily", "1920 mg",
    "oral", "functional dyspepsia, fullness, flatulence", "B",
    "EMA/HMPC monograph Cynarae folium (TU); Holtmann 2003 RCT",
    ["bile duct obstruction, gallstones", "Asteraceae allergy", CHILD12], [])
bot("mastic", "Pistacia lentiscus var. chia", "Chios mastic gum", "resin",
    "powdered resin", "350 mg 3 times daily (verify)", "1050 mg",
    "oral / topical", "mild dyspepsia (TU), minor skin inflammation and wounds (TU)", "C",
    "EMA/HMPC monograph Pistacia lentiscus resin (TU); Dabos 2010 (functional dyspepsia RCT)",
    [CHILD12, "Anacardiaceae allergy"], [])
bot("liquorice_dgl", "Glycyrrhiza glabra (deglycyrrhizinated)", "DGL liquorice", "root",
    "deglycyrrhizinated extract (glycyrrhizin <3%)", "380–760 mg chewed 20 min before meals", "2280 mg",
    "oral", "dyspepsia, gastric mucosal protection adjunct", "C", "EMA/HMPC monograph Liquiritiae radix (TU, non-DGL max 4 weeks)",
    [PREG], ["non-DGL liquorice: hypokalaemia with diuretics/corticosteroids/digoxin; raises BP"])
bot("fennel_caraway", "Foeniculum vulgare / Carum carvi", "Fennel / caraway", "fruit",
    "herbal tea (crushed fruits)", "1.5–2.5 g as tea 3 times daily", "7.5 g",
    "oral", "bloating, flatulence, mild spasms (TU)", "C",
    "EMA/HMPC monographs Foeniculi amari fructus, Carvi fructus (TU)",
    ["children under 4 (fennel: estragole)", PREG], [])
bot("senna", "Senna alexandrina", "Senna", "leaf / pod",
    "standardised preparation", "15–30 mg hydroxyanthracene glycosides (sennosides) at bedtime", "30 mg sennosides",
    "oral", "occasional constipation (max 1–2 weeks)", "A",
    "EMA/HMPC monograph Sennae folium/fructus (WEU)",
    [CHILD12, PREG, "intestinal obstruction, IBD, appendicitis, abdominal pain of unknown cause"],
    ["diuretics, corticosteroids, digoxin, antiarrhythmics (hypokalaemia with long use)"])
bot("linseed", "Linum usitatissimum", "Linseed (flaxseed)", "seed",
    "whole or cracked seed with ≥150 mL water per 5 g", "10 g 2–3 times daily", "45 g",
    "oral", "chronic constipation, IBS-C", "C", "EMA/HMPC monograph Lini semen (TU)",
    ["bowel obstruction", "drink enough water"], ["separate from other medicines by 0.5–1 h"])
bot("charcoal", "Activated charcoal (coconut shell / wood)", "Medicinal charcoal", "carbonised plant material",
    "activated charcoal powder or tablets", "1–2 g 3 times daily (diarrhoea); 50 g (poisoning, hospital)", "6 g (non-emergency)",
    "oral", "acute diarrhoea adjunct; poisoning (hospital use)", "C",
    "WHO EML (poisoning); ATC A07BA01", ["bowel obstruction"], ["binds ALL oral medicines - separate by 2–3 h"])
bot("bilberry_dried", "Vaccinium myrtillus", "Dried bilberry fruit", "dried fruit",
    "decoction of dried fruit (tannins)", "per EMA monograph (verify)", "—",
    "oral", "acute non-specific diarrhoea (TU)", "C", "EMA/HMPC monograph Myrtilli fructus siccus (TU)",
    ["diarrhoea >3 days, blood or fever: see doctor"], [])

# ---------------------------------------------------------------- skin / topical
bot("tea_tree", "Melaleuca alternifolia", "Tea tree oil", "leaf essential oil",
    "5% gel (acne); 25–50% solution (athlete's foot); 100% (nails)", "apply once or twice daily", "2 applications",
    "topical", "mild–moderate acne (comparable to 5% benzoyl peroxide, slower), tinea pedis", "B",
    "Bassett 1990 (acne vs benzoyl peroxide); Satchell 2002 (tinea pedis); EMA/HMPC monograph (TU)",
    ["oral use (toxic)", "oxidised oil (allergen)", "children under 12"], [])
bot("calendula", "Calendula officinalis", "Calendula (marigold)", "flower",
    "ointment / cream (2–10% extract)", "apply 2–4 times daily", "4 applications",
    "topical", "minor skin inflammation, small wounds (TU)", "C",
    "EMA/HMPC monograph Calendulae flos (TU)", ["Asteraceae allergy"], [])
bot("witch_hazel", "Hamamelis virginiana", "Witch hazel", "leaf / bark",
    "distillate or ointment", "apply several times daily", "6 applications",
    "topical", "minor skin inflammation, haemorrhoid itching and burning (TU)", "C",
    "EMA/HMPC monograph Hamamelidis folium et cortex (TU)", [], [])
bot("aloe_gel", "Aloe barbadensis", "Aloe vera gel (inner leaf, not latex)", "leaf gel",
    "≥70% inner-leaf gel", "apply 2–3 times daily", "3 applications",
    "topical", "minor burns, sunburn, skin irritation", "B",
    "Meta-analysis Maenthaisong 2007 (burn healing)", ["oral aloe latex (EU-restricted hydroxyanthracenes)"], [])
bot("colloidal_oat", "Avena sativa", "Colloidal oatmeal", "grain",
    "cream/bath ≥1% colloidal oatmeal", "apply as needed", "as needed",
    "topical", "itch and dryness in eczema; skin protectant", "B",
    "US FDA OTC skin-protectant monograph (colloidal oatmeal); RCTs in atopic dermatitis", ["oat allergy"], [])
bot("mahonia", "Mahonia aquifolium", "Oregon grape", "bark",
    "10% bark extract cream", "apply 2–3 times daily", "3 applications",
    "topical", "mild–moderate plaque psoriasis (small RCTs)", "C", "Bernstein 2006 (RCT)", [], [])
bot("medical_honey", "Leptospermum scoparium (manuka) honey", "Medical-grade honey", "nectar product",
    "sterilised medical-grade honey dressing", "apply under dressing, change daily", "—",
    "topical", "minor wounds and partial-thickness burns", "B", "Cochrane Jull 2015 (burns)", ["bee product allergy"], [],
    "Bee-derived (from plant nectar).")
bot("clove_oil", "Syzygium aromaticum", "Clove oil (eugenol)", "flower bud oil",
    "undiluted oil on cotton pellet, local", "apply to the painful tooth area only", "3 applications",
    "topical (dental)", "temporary toothache relief until dental care", "C",
    "EMA/HMPC monograph Caryophylli floris aetheroleum (TU)", ["children under 12", "large mucosal areas"], [ANTICOAG + " (oral)"])

# ---------------------------------------------------------------- vitamins / identical-compound sources
bot("acerola", "Malpighia emarginata", "Acerola cherry", "fruit",
    "dried fruit powder standardised to 17–25% vitamin C", "dose calculated from target vitamin C", "2000 mg vitamin C",
    "oral", "natural vitamin C (ascorbic acid, identical molecule)", "A", "Ascorbic acid identical to synthetic; EFSA UL guidance",
    ["kidney stones (high doses)"], [])
bot("lichen_d3", "Cladonia spp. (reindeer lichen)", "Lichen vitamin D3", "lichen",
    "cholecalciferol extracted from lichen", "dose calculated from target IU", "4000 IU (adult UL)",
    "oral", "natural vitamin D3 (cholecalciferol, identical molecule)", "A", "EFSA UL 100 µg/day",
    ["hypercalcaemia, sarcoidosis"], ["thiazides (hypercalcaemia)", "digoxin"])
bot("guarana", "Paullinia cupana", "Guarana", "seed",
    "dry extract standardised to 22% caffeine", "dose calculated from target caffeine", "400 mg caffeine (adults)",
    "oral", "natural caffeine (identical molecule)", "A", "Caffeine identical; EFSA 2015 caffeine safety opinion",
    ["arrhythmia", "pregnancy >200 mg/day caffeine", "children"], ["fluvoxamine, ciprofloxacin (raise caffeine)", "stimulants"])
bot("lithothamnion", "Lithothamnion spp. (red algae)", "Calcified red algae calcium", "algal skeleton",
    "powder ~30–32% calcium (as carbonate) + magnesium", "dose calculated from target calcium", "2500 mg calcium (UL)",
    "oral", "natural calcium carbonate (identical compound)", "A", "EFSA UL", ["hypercalcaemia", "kidney stones"],
    ["levothyroxine, quinolones, tetracyclines, bisphosphonates: separate by 2–4 h"])
bot("natto_k2", "Bacillus subtilis natto (fermented soybean)", "Natto vitamin K2 (MK-7)", "fermented soy",
    "menaquinone-7 extract", "90–180 µg once daily", "—",
    "oral", "vitamin K2 (menaquinone-7)", "B", "EFSA", [], ["WARFARIN/acenocoumarol: antagonises effect - avoid"])

# ---------------------------------------------------------------- additions used by class rules
bot("milk_thistle", "Silybum marianum", "Milk thistle", "fruit",
    "dry extract standardised to 70–80% silymarin", "140 mg silymarin 2–3 times daily", "420 mg silymarin",
    "oral", "dyspepsia (TU); liver support (clinical benefit in liver disease unproven)", "C",
    "EMA/HMPC monograph Silybi mariani fructus (TU); Cochrane Rambaldi 2007 (no mortality benefit)",
    ["Asteraceae allergy", PREG], ["CYP2C9 substrates (minor)"])
bot("rosemary_oil", "Salvia rosmarinus", "Rosemary oil", "leaf essential oil",
    "rosemary oil lotion", "apply to scalp twice daily", "2 applications",
    "topical", "androgenetic alopecia (similar to minoxidil 2% at 6 months in one RCT)", "C",
    "Panahi 2015 SKINmed (RCT vs minoxidil 2%)", ["epilepsy (camphor content)", PREG], [])
bot("melissa_cream", "Melissa officinalis", "Lemon balm cream", "leaf",
    "cream with 1% dried aqueous extract (70:1)", "apply 2–4 times daily from first tingle", "4 applications",
    "topical", "recurrent herpes labialis (cold sores)", "B", "Koytchev 1999 Phytomedicine (RCT)", [], [])
bot("centella", "Centella asiatica", "Gotu kola", "herb",
    "cream/ointment with titrated extract (1%)", "apply 1–2 times daily", "2 applications",
    "topical", "wound healing, scars (TU/small RCTs)", "C", "ATC D03AX14; EMA/HMPC assessment", ["broken skin infection"], [])
bot("birch_bark", "Betula pendula / B. pubescens", "Birch bark extract (betulin)", "bark",
    "oleogel with 10% dry extract (betulin-rich triterpenes)", "apply at each dressing change", "—",
    "topical", "partial-thickness wounds; epidermolysis bullosa wounds (authorised medicine)", "A",
    "EMA authorisation (Filsuvez/Episalvan); ATC D03AX13", [], [])
bot("pygeum", "Prunus africana", "Pygeum (African cherry)", "bark",
    "lipophilic bark extract", "100 mg once daily", "200 mg",
    "oral", "BPH urinary symptoms (modest benefit in older trials)", "C",
    "Cochrane Wilt 2002 (moderate effect, older trials); ATC G04CX01", ["diagnose BPH first"], [],
    "Endangered species (CITES Appendix II) - source sustainably.")
bot("asu", "Persea americana + Glycine max", "Avocado–soybean unsaponifiables", "fruit + seed oils",
    "ASU 1:2 (e.g. Piascledine 300)", "300 mg once daily", "300 mg",
    "oral", "hip/knee osteoarthritis symptoms (slow-acting, 2–3 months)", "B",
    "ATC M01AX26; meta-analysis Christensen 2008", [PREG], ["warfarin (case reports)"])
bot("sage", "Salvia officinalis", "Sage", "leaf",
    "dry extract or tea; gargle", "tea 1–3 g up to 3 times daily / gargle", "4 cups",
    "oral / oromucosal", "menopausal hot flushes (TU), sore throat and mouth inflammation (TU)", "C",
    "EMA/HMPC monograph Salviae officinalis folium (TU)", [PREG, "epilepsy (thujone)", CHILD18], [])
bot("honey_oral", "Honey (multifloral)", "Honey", "nectar product",
    "plain honey", "2.5–10 mL before bedtime", "3 doses",
    "oral", "night-time cough with colds in children ≥1 year and adults", "B",
    "Cochrane Oduwole 2018 (better than no treatment, similar to dextromethorphan)",
    ["infants under 1 year (botulism)"], [], "Bee-derived (from plant nectar).")
bot("sea_algae_alginate", "Laminaria / Ascophyllum spp. (brown seaweed)", "Seaweed alginate", "thallus",
    "sodium alginate from brown algae (raft-forming)", "500–1000 mg after meals and at bedtime", "4 doses",
    "oral", "heartburn and reflux (raft barrier, same compound as alginate antacids)", "A",
    "Alginic acid ATC A02BX13; meta-analysis Leiman 2017", ["low-sodium diets (sodium alginate)"], [])
bot("pectin_fibre", "Citrus / Malus (apple) pectin", "Pectin", "fruit",
    "pectin powder", "per product (identical compound)", "—", "oral", "pectin (identical compound)", "C",
    "ATC A07BC01", [], [])

# ---------------------------------------------------------------- DOIs verified against PubMed (2026-12-02)
VERIFIED_DOIS = {
    "willow_bark": ["10.1016/s0002-9343(00)00442-3", "10.1007/s002280100325"],
    "peppermint_oil_topical": ["10.1007/s001150050040"],
    "ginger": ["10.1002/ptr.4996"],
    "guarana": ["10.1002/14651858.CD009281.pub3"],
    "st_johns_wort": ["10.1002/14651858.CD000448.pub3"],
    "lavender_oil": ["10.1080/15622975.2017.1331046"],
    "cranberry": ["10.1002/14651858.CD001321.pub6"],
    "horse_chestnut": ["10.1002/14651858.CD003230.pub3"],
    "butterbur": ["10.1136/bmj.324.7330.144", "10.1212/01.wnl.0000147290.68260.11"],
    "chasteberry": ["10.1136/bmj.322.7279.134"],
    "saw_palmetto": ["10.1002/14651858.CD001423.pub4"],
    "pelargonium": ["10.1002/14651858.CD006323.pub2"],
    "garlic": ["10.3945/jn.114.202192"],
    "turmeric": ["10.2147/CIA.S58535"],
    "honey_oral": ["10.1002/14651858.CD007094.pub5"],
    "chamomile": ["10.1016/j.phymed.2016.10.012"],
    "berberine": ["10.1155/2012/591654"],
    "peppermint_oil_oral": ["10.1186/s12906-018-2409-0"],
    "tea_tree": ["10.5694/j.1326-5377.1990.tb126150.x"],
}
B["horse_chestnut"]["source"] = B["horse_chestnut"]["source"].replace("Pittler 2012", "Pittler 2006")
B["garlic"]["source"] = B["garlic"]["source"].replace("Ried 2016 meta-analysis (BP)", "Ried 2016 J Nutr (BP review)")
for _k, _v in VERIFIED_DOIS.items():
    B[_k]["verified_dois"] = _v
for _b in B.values():
    _b.setdefault("verified_dois", [])
