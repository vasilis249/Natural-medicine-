"""ATC class → natural-mapping rules (longest matching prefix wins).

status (from most to least substitutable):
  identical              natural source delivers the same molecule (set by identical.py)
  is_botanical           the medicine itself is a herbal preparation (set by identical.py)
  functional             botanical options with evidence for the same self-care indication
  supervised_alternative botanicals may suit MILD cases, only with a doctor; never stop the drug yourself
  adjunct_only           botanicals may support alongside the medicine; they never replace it
  no_equivalent          no reliable botanical; the condition needs the medicine
  do_not_substitute      critical medicine: replacing it can cause serious harm or death
  not_applicable         diagnostics, contrast media, vaccines, IV fluids, radiopharmaceuticals
"""

R = {}

# herbs to avoid with whole drug classes (interaction lists)
AV_BLEED = ["ginkgo", "garlic (supplement doses)", "ginger (>2 g/day)", "turmeric/curcumin", "willow bark / meadowsweet",
            "high-dose fish/algal oil", "St John's wort (lowers warfarin/DOAC levels)", "vitamin K2/natto and green-vegetable "
            "binges (warfarin)", "cranberry (warfarin)", "dong quai", "feverfew"]
AV_SJW = ["St John's wort (CYP3A4/P-gp induction lowers drug levels)"]
AV_SEDATE = ["valerian, passionflower, kava, hops, lemon balm (additive sedation)"]
AV_SEROTONIN = ["St John's wort (serotonin syndrome)", "saffron, rhodiola (additive - monitor)"]
AV_STIM = ["guarana, ephedra, bitter orange (synephrine), high-dose caffeine"]
AV_K = ["liquorice root (hypokalaemia, raises blood pressure)", "senna/cascara long-term (hypokalaemia)"]
AV_IMMUNO = ["St John's wort (transplant rejection via low ciclosporin/tacrolimus)", "echinacea (immune stimulation)",
             "ashwagandha", "berberine (raises ciclosporin)", "grapefruit"]
AV_CHELATE = ["calcium/algal calcium, iron, magnesium, charcoal, psyllium: separate by 2–4 h"]


def rule(prefix, status, rationale, components=(), avoid=(), note=""):
    R[prefix] = dict(status=status, rationale=rationale,
                     components=[{"botanical": c[0], "use": c[1], **({"dose": c[2]} if len(c) > 2 else {})}
                                 for c in components],
                     avoid=list(avoid), note=note)


DNS = "do_not_substitute"
NA = "not_applicable"
FN = "functional"
SUP = "supervised_alternative"
ADJ = "adjunct_only"
NOEQ = "no_equivalent"

# ===================================================================== A  alimentary tract & metabolism
rule("A01", FN, "Mouth and teeth: botanicals for minor inflammation and temporary toothache.",
     [("clove_oil", "toothache until dental visit"), ("sage", "mouth/throat inflammation gargle"),
      ("chamomile", "mouth rinse for minor inflammation")])
rule("A01AA", NOEQ, "Fluoride caries prophylaxis has no botanical equivalent.")
rule("A02A", FN, "Antacids: mild heartburn and dyspepsia.",
     [("sea_algae_alginate", "heartburn raft barrier"), ("liquorice_dgl", "mucosal protection"),
      ("mastic", "mild dyspepsia")], ["peppermint oil (relaxes oesophageal sphincter - worsens reflux)"])
rule("A02B", SUP, "PPIs/H2 blockers: botanicals only for mild, uncomplicated dyspepsia/reflux. Ulcers, bleeding, "
     "Barrett's oesophagus and NSAID protection need the medicine.",
     [("sea_algae_alginate", "reflux"), ("mastic", "functional dyspepsia"), ("liquorice_dgl", "mucosal protection"),
      ("artichoke", "fullness/bloating")], ["peppermint oil (worsens reflux)"],
     "Alarm symptoms (weight loss, vomiting blood, black stools, difficulty swallowing, age >55 new symptoms) need a doctor.")
rule("A02BB", DNS, "Prostaglandins (misoprostol): NSAID-ulcer prevention and obstetric use; causes miscarriage - "
     "never self-substitute or self-medicate.")
rule("A02BX", FN, "Other reflux/ulcer agents (alginates, sucralfate, bismuth): alginate is itself a seaweed product.",
     [("sea_algae_alginate", "reflux raft"), ("mastic", "functional dyspepsia"), ("liquorice_dgl", "mucosal protection")],
     ["peppermint oil (worsens reflux)"], "Confirmed peptic ulcer needs medical treatment.")
rule("A02BD", DNS, "H. pylori eradication requires antibiotics; untreated infection causes ulcers and gastric cancer.",
     [("mastic", "adjunct only (some in-vitro/clinical H. pylori activity)")])
rule("A03A", FN, "Antispasmodics for IBS and functional bowel spasm.",
     [("peppermint_oil_oral", "IBS pain/bloating (grade A)"), ("fennel_caraway", "bloating, flatulence"),
      ("chamomile", "mild spasms"), ("lemon_balm", "mild GI spasms")])
rule("A03B", FN, "Belladonna alkaloids for spasm: the source plants are toxic; use peppermint/caraway for functional spasm.",
     [("peppermint_oil_oral", "abdominal cramps / IBS"), ("fennel_caraway", "mild spasms")],
     note="Never use belladonna, datura or henbane plants.")
rule("A03F", FN, "Prokinetics for nausea and dyspepsia.",
     [("ginger", "nausea", "500 mg–1 g dried powder (motion sickness: 1 g 30–60 min before travel)"), ("artichoke", "functional dyspepsia, fullness")])
rule("A04", ADJ, "Antiemetics for chemotherapy/postoperative nausea: ginger may help as an add-on.",
     [("ginger", "adjunct for chemotherapy-induced nausea", "0.5–1 g dried powder per day in divided doses")])
rule("A04AD", FN, "Motion sickness: ginger is an evidence-based alternative.", [("ginger", "motion sickness", "500 mg–1 g dried powder (motion sickness: 1 g 30–60 min before travel)")])
rule("A05A", DNS, "Bile acids (ursodeoxycholic/obeticholic acid) treat PBC, PSC and gallstones; no botanical replaces them.",
     [("artichoke", "adjunct for dyspepsia only")])
rule("A05B", FN, "Liver 'protectives': evidence for botanicals is limited.", [("milk_thistle", "dyspepsia, liver support (TU)"),
     ("artichoke", "dyspepsia")])
rule("A05", ADJ, "Bile/liver therapy.", [("artichoke", "dyspepsia")])
rule("A06AB", FN, "Stimulant laxatives: senna is itself the botanical drug.", [("senna", "occasional constipation"),
     ("psyllium", "first-line bulk alternative")], AV_K)
rule("A06AB58", NOEQ, "Sodium picosulfate + magnesium citrate: bowel cleansing before colonoscopy/surgery - "
     "only the prescribed product gives an adequate preparation.")
rule("A06AC", FN, "Bulk-forming laxatives are botanical fibres.", [("psyllium", "constipation"), ("linseed", "constipation")])
rule("A06AD", FN, "Osmotic laxatives: fibre is the natural first-line alternative for chronic constipation.",
     [("psyllium", "chronic constipation"), ("linseed", "chronic constipation")],
     note="Bowel preparation before colonoscopy must use the prescribed product.")
rule("A06AG", NOEQ, "Enemas for bowel preparation or impaction.")
rule("A06AH", ADJ, "Opioid-induced constipation antagonists.", [("senna", "adjunct"), ("psyllium", "adjunct with fluids")])
rule("A06AX", FN, "Other laxatives (prucalopride, linaclotide, lubiprostone).",
     [("psyllium", "chronic constipation / IBS-C"), ("linseed", "IBS-C")])
rule("A07A", DNS, "Intestinal anti-infectives (e.g. vancomycin for C. difficile, rifaximin).")
rule("A07B", FN, "Intestinal adsorbents.", [("charcoal", "acute diarrhoea adjunct"), ("bilberry_dried", "acute diarrhoea (TU)")])
rule("A07C", DNS, "Oral rehydration salts save lives in diarrhoea; nothing replaces correct electrolyte replacement.",
     note="Rice-based ORS is a WHO-accepted food-based variant, but it still needs the correct salt content.")
rule("A07D", FN, "Antipropulsives (loperamide) for acute non-specific diarrhoea.",
     [("bilberry_dried", "acute diarrhoea (TU)"), ("charcoal", "adjunct"), ("psyllium", "stool normalisation")],
     note="Bloody diarrhoea, fever, or >3 days: see a doctor.")
rule("A07E", DNS, "IBD therapy (mesalazine, budesonide): relapse risk if replaced.",
     [("turmeric", "adjunct to mesalazine in ulcerative colitis (Hanai 2006 RCT)"),
      ("psyllium", "adjunct in UC remission maintenance")])
rule("A07F", NOEQ, "Probiotic microorganisms: microbial, not botanical.")
rule("A07X", ADJ, "Other antidiarrhoeals.", [("bilberry_dried", "acute diarrhoea (TU)")])
rule("A08", ADJ, "Anti-obesity drugs: no botanical gives clinically meaningful weight loss.",
     [("psyllium", "satiety, small effect")],
     ["green tea extract capsules (hepatotoxicity)", "Garcinia cambogia (hepatotoxicity)", "ephedra (banned)",
      "'herbal slimming' products (often adulterated with sibutramine)"])
rule("A09", ADJ, "Digestive enzymes: pancreatic insufficiency needs pancreatin; botanicals only for mild dyspepsia.",
     [("artichoke", "mild dyspepsia"), ("fennel_caraway", "bloating")])
rule("A10A", DNS, "INSULIN: stopping or replacing it causes diabetic ketoacidosis and death.",
     avoid=["berberine, cinnamon, fenugreek, bitter melon (unpredictable hypoglycaemia with insulin)"])
rule("A10B", SUP, "Oral antidiabetics: berberine has evidence in early type 2 diabetes; only with doctor and glucose monitoring.",
     [("berberine", "glucose lowering (HbA1c −0.5 to −0.7%)"), ("psyllium", "post-meal glucose and LDL"),
      ("cinnamon", "small fasting glucose effect"), ("fenugreek", "adjunct")],
     ["combining berberine with sulfonylureas/insulin (hypoglycaemia)"],
     "GLP-1/SGLT2 drugs also protect heart and kidneys - botanicals do not.")
rule("A10BB", ADJ, "Sulfonylureas: high hypoglycaemia risk when combined with glucose-lowering herbs.",
     [("psyllium", "adjunct (diet)")], ["berberine, fenugreek, cinnamon (hypoglycaemia)"])
rule("A10BJ", ADJ, "GLP-1 agonists also reduce cardiovascular events; no botanical equivalent.", [("psyllium", "adjunct")])
rule("A10BK", ADJ, "SGLT2 inhibitors also protect heart and kidneys; no botanical equivalent.", [("psyllium", "adjunct")])
rule("A10X", DNS, "Other diabetes drugs (aldose reductase inhibitors etc.).")
rule("A11", FN, "Vitamins: many have identical natural sources (fruit, algae, lichen, fermentation). Deficiency "
     "states and malabsorption need the medicinal dose.")
rule("A12", NOEQ, "Mineral supplements are minerals, not botanicals; diet supplies them. Natural mineral sources are "
     "listed where identical (algal calcium).")
rule("A12A", FN, "Calcium: algal calcium carbonate is identical.", [("lithothamnion", "calcium carbonate source")])
rule("A12B", DNS, "Potassium supplements correct dangerous hypokalaemia; dose must be exact.")
rule("A14", DNS, "Anabolic steroids.")
rule("A16", DNS, "Rare metabolic diseases (enzyme replacement, chaperones): life-sustaining.")

# ===================================================================== B  blood
rule("B01", DNS, "ANTITHROMBOTICS: stopping or replacing them can cause stroke, heart attack or pulmonary embolism.",
     avoid=AV_BLEED)
rule("B02", DNS, "Antihaemorrhagics (vitamin K, tranexamic acid, clotting factors) are emergency/critical medicines.")
rule("B03A", ADJ, "Iron deficiency needs medicinal iron; plants supply only non-haem iron.",
     [("acerola", "vitamin C improves non-haem iron absorption")], ["tea, coffee, calcium with iron doses"])
rule("B03B", ADJ, "B12/folate: B12 has no reliable plant source (vegans need supplements); pernicious anaemia needs injections.",
     note="Vitamin B12 supplements are made by bacterial fermentation (natural, identical).")
rule("B03X", DNS, "Erythropoiesis stimulants (EPO, HIF inhibitors).")
rule("B05", NA, "IV solutions, blood substitutes and perfusion fluids.")
rule("B06", DNS, "Other haematological agents (C1-inhibitor, hereditary angioedema, etc.).")

# ===================================================================== C  cardiovascular
rule("C01A", DNS, "Cardiac glycosides: foxglove is lethally toxic; narrow therapeutic window.",
     avoid=AV_K + AV_SJW + ["hawthorn (additive)", "Siberian ginseng (assay interference)"])
rule("C01B", DNS, "ANTIARRHYTHMICS: life-threatening arrhythmias if replaced.", avoid=AV_K + AV_STIM + AV_SJW)
rule("C01C", DNS, "Cardiac stimulants (adrenaline, dobutamine): emergency medicines.")
rule("C01D", DNS, "Nitrates/vasodilators for angina: chest pain needs medical treatment.",
     avoid=["hawthorn (additive hypotension)", "PDE-5 inhibitor-adulterated 'herbal' sexual products (fatal hypotension)"])
rule("C01E", ADJ, "Other cardiac preparations.", [("hawthorn", "adjunct in mild heart failure")])
rule("C02A", DNS, "Centrally acting antihypertensives: abrupt stop of clonidine causes rebound hypertensive crisis.",
     avoid=AV_K + AV_STIM)
rule("C02", SUP, "Antihypertensives: botanicals lower BP modestly (5–10 mmHg); only for stage-1 hypertension without "
     "organ damage, with a doctor and home BP monitoring.",
     [("garlic", "aged garlic extract (−8 to −10 mmHg systolic)"), ("hibiscus", "tea, 3 cups/day"),
      ("olive_leaf", "stage-1 hypertension")], AV_K + AV_STIM)
rule("C02K", DNS, "Pulmonary arterial hypertension drugs (bosentan, ambrisentan, riociguat).", avoid=AV_SJW)
rule("C03A", SUP, "Thiazide diuretics (hypertension): botanicals only for mild cases with monitoring.",
     [("garlic", "blood pressure"), ("hibiscus", "blood pressure, mild diuretic"), ("olive_leaf", "blood pressure")], AV_K)
rule("C03B", SUP, "Thiazide-like diuretics (indapamide, chlortalidone).",
     [("garlic", "blood pressure"), ("hibiscus", "blood pressure")], AV_K)
rule("C03C", DNS, "Loop diuretics treat heart failure and fluid overload; replacing them can cause pulmonary oedema.", avoid=AV_K)
rule("C03D", DNS, "Aldosterone antagonists/K-sparing diuretics (heart failure, hyperaldosteronism).",
     avoid=["potassium-rich 'herbal' salts", "liquorice root"])
rule("C03", SUP, "Diuretic combinations.", [("garlic", "blood pressure")], AV_K)
rule("C04", ADJ, "Peripheral vasodilators (claudication).", [("ginkgo", "intermittent claudication (small effect)")], AV_BLEED)
rule("C05A", FN, "Haemorrhoid topical preparations.", [("witch_hazel", "itching and burning"),
     ("butchers_broom", "oral, venous haemorrhoid discomfort"), ("psyllium", "soft stools")])
rule("C05B", ADJ, "Antivaricose therapy (sclerosants, topical heparinoids).", [("horse_chestnut", "chronic venous insufficiency")])
rule("C05C", FN, "Capillary-stabilising agents for chronic venous insufficiency.",
     [("horse_chestnut", "CVI (grade A)"), ("red_vine_leaf", "CVI, leg swelling"), ("butchers_broom", "venous complaints")])
rule("C07", DNS, "BETA-BLOCKERS: used after heart attack, in heart failure and arrhythmia; abrupt stop causes rebound "
     "tachycardia/angina. For uncomplicated hypertension a doctor may consider other options.",
     [("garlic", "adjunct for blood pressure"), ("hibiscus", "adjunct")], AV_STIM)
rule("C08C", SUP, "Dihydropyridine calcium-channel blockers (amlodipine etc.) for hypertension.",
     [("garlic", "blood pressure"), ("hibiscus", "blood pressure"), ("olive_leaf", "blood pressure")],
     AV_SJW + ["grapefruit (raises felodipine/nifedipine levels)"])
rule("C08D", DNS, "Verapamil/diltiazem: also antiarrhythmic and anti-anginal.", avoid=AV_SJW)
rule("C08", SUP, "Calcium-channel blockers.", [("garlic", "blood pressure")], AV_SJW)
rule("C09", SUP, "ACE inhibitors/ARBs: also protect kidneys and heart (heart failure, diabetes, after heart attack) - there "
     "botanicals cannot replace them. For uncomplicated stage-1 hypertension only, with a doctor.",
     [("garlic", "blood pressure"), ("hibiscus", "blood pressure"), ("olive_leaf", "blood pressure")],
     AV_K + ["potassium-rich salt substitutes (hyperkalaemia)"])
rule("C09X", DNS, "Renin inhibitors/sacubitril combinations (heart failure).")
rule("C10AA", SUP, "STATINS: after a heart attack/stroke or with diabetes they reduce death; never replace there. "
     "For low-risk primary prevention a doctor may consider natural options.",
     [("red_yeast_rice", "monacolin K = lovastatin (EU cap <3 mg/day)"), ("plant_sterols", "LDL −7–10%"),
      ("psyllium", "LDL −6–10%"), ("bergamot", "weak evidence")],
     ["red yeast rice together with a statin (double dose)", "berberine (CYP interactions)", "grapefruit (simvastatin, atorvastatin)"])
rule("C10AB", SUP, "Fibrates (triglycerides).", [("algal_omega3", "triglycerides −20 to −30% at 2–4 g")], AV_BLEED[:1])
rule("C10AC", SUP, "Bile acid sequestrants.", [("psyllium", "LDL lowering by bile-acid binding")])
rule("C10AD", SUP, "Nicotinic acid.", [("plant_sterols", "LDL"), ("algal_omega3", "triglycerides")])
rule("C10AX", SUP, "Other lipid agents (ezetimibe blocks cholesterol absorption - plant sterols act similarly).",
     [("plant_sterols", "cholesterol absorption (similar mechanism to ezetimibe)"), ("psyllium", "LDL")])
rule("C10B", SUP, "Lipid-modifying combinations.", [("plant_sterols", "LDL"), ("psyllium", "LDL")])

# ===================================================================== D  dermatologicals
rule("D01A", FN, "Topical antifungals for athlete's foot and fungal skin infections.",
     [("tea_tree", "tinea pedis 25–50% solution")], note="Nail fungus responds poorly to all topicals.")
rule("D01B", DNS, "Systemic antifungals (terbinafine, griseofulvin).")
rule("D02", FN, "Emollients and skin protectants.", [("colloidal_oat", "dry skin, eczema itch"), ("calendula", "minor irritation")])
rule("D03", FN, "Wound and ulcer preparations.", [("medical_honey", "minor wounds and burns"), ("calendula", "small wounds"),
     ("aloe_gel", "minor burns"), ("birch_bark", "partial-thickness wounds"), ("centella", "wound healing")],
     note="Deep, infected or diabetic foot wounds need medical care.")
rule("D04", FN, "Antipruritics.", [("colloidal_oat", "itch"), ("witch_hazel", "minor skin inflammation"),
     ("peppermint_oil_topical", "cooling relief (adults)")])
rule("D05A", FN, "Topical antipsoriatics (mild psoriasis).", [("mahonia", "mild plaque psoriasis"), ("aloe_gel", "mild psoriasis")])
rule("D05B", DNS, "Systemic antipsoriatics (acitretin, methoxsalen).")
rule("D06A", ADJ, "Topical antibiotics: minor infected wounds.", [("medical_honey", "minor wounds"), ("tea_tree", "minor skin infections")],
     note="Impetigo, cellulitis or spreading redness need antibiotics.")
rule("D06BB", FN, "Topical antivirals for cold sores.", [("melissa_cream", "recurrent herpes labialis")])
rule("D06B", ADJ, "Topical chemotherapeutics.", [("tea_tree", "minor skin infections")])
rule("D06", ADJ, "Topical anti-infectives.", [("medical_honey", "minor wounds")])
rule("D07", FN, "Topical corticosteroids: for MILD eczema/dermatitis botanicals may help; moderate–severe eczema needs steroids.",
     [("colloidal_oat", "eczema itch and dryness"), ("chamomile", "mild dermatitis (cream)"), ("witch_hazel", "mild inflammation"),
      ("calendula", "minor inflammation")])
rule("D08", FN, "Antiseptics.", [("tea_tree", "minor cuts"), ("medical_honey", "minor wounds")])
rule("D09", FN, "Medicated dressings.", [("medical_honey", "honey dressings"), ("birch_bark", "wound gel")])
rule("D10A", FN, "Topical acne treatments.", [("tea_tree", "5% gel - mild/moderate acne")])
rule("D10B", DNS, "Systemic isotretinoin (severe acne; strictly teratogenic - pregnancy prevention programme).")
rule("D11AX", FN, "Other dermatologicals (minoxidil for hair loss, etc.).", [("rosemary_oil", "androgenetic alopecia")])
rule("D11AH", DNS, "Systemic/biologic agents for atopic dermatitis (dupilumab etc.).")
rule("D11", ADJ, "Other dermatological preparations.", [("colloidal_oat", "skin barrier")])

# ===================================================================== G  genito-urinary & sex hormones
rule("G01", NOEQ, "Gynaecological anti-infectives (candidiasis, bacterial vaginosis, trichomonas): no reliable botanical.",
     note="Never insert essential oils vaginally.")
rule("G02A", DNS, "Uterotonics (oxytocin, ergometrine, prostaglandins): obstetric emergencies.")
rule("G02B", DNS, "Intravaginal/IUD contraceptives: no herbal contraceptive exists.", avoid=AV_SJW)
rule("G02C", ADJ, "Other gynaecologicals.", [("chasteberry", "PMS, cyclic mastalgia"), ("black_cohosh", "menopausal hot flushes")])
rule("G02CB", DNS, "Prolactin inhibitors (cabergoline, bromocriptine): pituitary tumours.", [], ["chasteberry (dopaminergic)"])
rule("G03A", DNS, "HORMONAL CONTRACEPTIVES: no botanical prevents pregnancy.",
     avoid=AV_SJW + ["rosemary/ginkgo/garlic do not matter; St John's wort DOES cause contraceptive failure"])
rule("G03C", SUP, "Oestrogens (HRT): for hot flushes botanicals may help; HRT also prevents osteoporosis.",
     [("black_cohosh", "hot flushes (40 mg/day)"), ("sage", "hot flushes (TU)")], AV_SJW)
rule("G03F", SUP, "Oestrogen–progestogen HRT combinations.", [("black_cohosh", "hot flushes"), ("sage", "hot flushes")], AV_SJW)
rule("G03D", NOEQ, "Progestogens (endometrial protection, bleeding disorders, pregnancy support).")
rule("G03B", DNS, "Androgens (testosterone replacement).")
rule("G03G", DNS, "Gonadotropins and ovulation stimulants (fertility treatment).")
rule("G03H", DNS, "Antiandrogens (cyproterone).")
rule("G03X", DNS, "Other sex-hormone modulators (SERMs, ulipristal, mifepristone).")
rule("G03", DNS, "Sex hormones.")
rule("G04BD", FN, "Urinary antispasmodics (overactive bladder).", [("pumpkin_seed", "overactive bladder (TU)")])
rule("G04BE", NOEQ, "Erectile dysfunction drugs: no botanical with comparable evidence.",
     avoid=["'herbal' erection supplements - frequently adulterated with undeclared sildenafil/tadalafil"])
rule("G04B", ADJ, "Other urologicals.", [("cranberry", "UTI prevention"), ("uva_ursi", "mild cystitis symptoms (TU)")])
rule("G04C", SUP, "BPH drugs: rule out prostate cancer (PSA, exam) first; botanicals only for mild symptoms.",
     [("pumpkin_seed", "LUTS (TU, GRANU RCT)"), ("nettle_root", "LUTS (TU)"), ("pygeum", "LUTS (modest)"),
      ("saw_palmetto", "Cochrane: little/no benefit - listed for completeness")],
     note="Urinary retention, blood in urine or kidney problems need a urologist.")

# ===================================================================== H  systemic hormones
rule("H01", DNS, "Pituitary and hypothalamic hormones.")
rule("H02", DNS, "SYSTEMIC CORTICOSTEROIDS: abrupt stop after >3 weeks can cause adrenal crisis.",
     avoid=["liquorice root (potentiates corticosteroid effects, hypokalaemia)"] + AV_SJW)
rule("H03A", DNS, "THYROID HORMONE replacement: no botanical replaces levothyroxine.",
     avoid=["soy, calcium, iron, coffee within 4 h of dose", "ashwagandha (alters thyroid levels)", "kelp/iodine supplements"])
rule("H03B", DNS, "Antithyroid drugs (Graves' disease).", avoid=["kelp, bladderwrack, iodine supplements"])
rule("H03C", NOEQ, "Iodine therapy.")
rule("H04", DNS, "Glucagon (severe hypoglycaemia rescue).")
rule("H05", DNS, "Calcium homeostasis (PTH analogues, calcitonin, calcimimetics).")

# ===================================================================== J  anti-infectives
rule("J01", DNS, "ANTIBACTERIALS: bacterial infections can progress to sepsis; no herb is a proven antibiotic substitute.",
     [("cranberry", "PREVENTION of recurrent UTI only")], AV_CHELATE,
     "Uncomplicated cystitis may be managed with a doctor; never self-treat fever, flank pain, pneumonia or wound infections.")
rule("J02", DNS, "Systemic antifungals: invasive fungal infections are life-threatening.", avoid=AV_SJW + ["berberine"])
rule("J04", DNS, "Anti-tuberculosis and antimycobacterial drugs: incomplete treatment causes drug-resistant TB.", avoid=AV_SJW)
rule("J05", DNS, "ANTIVIRALS (HIV, hepatitis, herpes, influenza, COVID-19).",
     avoid=AV_SJW + ["garlic supplements (saquinavir)", "echinacea (HIV)"],
     note="For healthy adults with mild influenza-like illness, symptomatic botanicals exist (pelargonium, elderberry) "
          "but they are not antivirals.")
rule("J06", NA, "Immune sera and immunoglobulins.")
rule("J07", NA, "VACCINES: no herbal product provides immunity.")

# ===================================================================== L  cancer & immunity
rule("L01", DNS, "ANTINEOPLASTICS: several originate from plants, but only the pharmaceutical is safe and effective.",
     avoid=AV_SJW + ["high-dose antioxidant supplements during chemo/radiotherapy", "turmeric (interacts with some agents)",
                     "grapefruit", "echinacea", "any herb without oncologist approval"])
rule("L02", DNS, "Cancer hormone therapy (tamoxifen, aromatase inhibitors, GnRH analogues, antiandrogens).",
     avoid=AV_SJW + ["high-dose phytoestrogens (red clover, soy isoflavone extracts)", "black cohosh (consult)"])
rule("L03", DNS, "Immunostimulants (interferons, G-CSF).", avoid=["echinacea"])
rule("L04", DNS, "IMMUNOSUPPRESSANTS: transplant rejection and autoimmune flares if replaced.", avoid=AV_IMMUNO)

# ===================================================================== M  musculoskeletal
rule("M01A", FN, "NSAIDs: botanical anti-inflammatories for musculoskeletal pain and osteoarthritis.",
     [("willow_bark", "back pain, joint pain"), ("devils_claw", "back pain, minor joint pain"),
      ("boswellia", "knee osteoarthritis"), ("turmeric", "knee osteoarthritis"),
      ("capsaicin_topical", "topical OA pain"), ("arnica_topical", "topical, sprains/OA")],
     ["willow bark together with NSAIDs (stomach bleeding)"],
     "Inflammatory arthritis (RA, gout attacks, ankylosing spondylitis) needs medical treatment.")
rule("M01AX", FN, "Other anti-inflammatory agents (glucosamine, diacerein, etc.).",
     [("asu", "hip/knee OA"), ("turmeric", "knee OA"), ("boswellia", "knee OA")])
rule("M01B", FN, "NSAID + corticosteroid combinations.", [("devils_claw", "joint pain"), ("turmeric", "OA")])
rule("M01C", DNS, "Specific antirheumatic agents (gold, penicillamine) - disease-modifying.")
rule("M02", FN, "Topical products for joint and muscle pain.",
     [("capsaicin_topical", "OA and muscle pain"), ("arnica_topical", "bruises, sprains, hand OA"),
      ("comfrey_topical", "ankle sprain, back pain")])
rule("M03A", NA, "Peripheral muscle relaxants (neuromuscular blockers, botulinum toxin): hospital/specialist use.")
rule("M03B", ADJ, "Central muscle relaxants: baclofen/tizanidine must not be stopped abruptly (withdrawal seizures).",
     [("devils_claw", "acute low back pain"), ("comfrey_topical", "back pain"), ("capsaicin_topical", "muscle pain")], AV_SEDATE)
rule("M03C", DNS, "Directly acting muscle relaxants (dantrolene: malignant hyperthermia).")
rule("M04AA", NOEQ, "Urate-lowering therapy (allopurinol, febuxostat) prevents gout attacks and kidney damage; no botanical equivalent.",
     note="Cherries, low-fructose diet and weight loss help as adjuncts.")
rule("M04", NOEQ, "Antigout preparations.")
rule("M05", DNS, "Bone disease drugs (bisphosphonates, denosumab): stopping raises fracture risk.",
     [("lithothamnion", "calcium adjunct"), ("lichen_d3", "vitamin D adjunct")], AV_CHELATE)
rule("M09", DNS, "Other musculoskeletal drugs (nusinersen, etc.).")

# ===================================================================== N  nervous system
rule("N01", NA, "General and local anaesthetics: procedural medicines.")
rule("N02A", DNS, "OPIOIDS: severe pain and dependence; stopping abruptly causes withdrawal; poppy/kratom are dangerous.",
     avoid=AV_SEDATE + ["kratom (opioid-like, addictive)", "St John's wort (alters oxycodone/fentanyl levels)"])
rule("N02B", FN, "Non-opioid analgesics/antipyretics: botanical options for headache and musculoskeletal pain.",
     [("peppermint_oil_topical", "tension headache (vs paracetamol 1000 mg RCT)"), ("willow_bark", "general pain"),
      ("ginger", "migraine-type headache", "250 mg dried powder at headache onset"), ("devils_claw", "back pain")],
     note="FEVER: no botanical matches paracetamol/ibuprofen as an antipyretic.")
rule("N02BG", DNS, "Other analgesics (ziconotide, cannabinoids - specialist use).")
rule("N02C", FN, "Antimigraine preparations.",
     [("ginger", "acute migraine (similar to sumatriptan, RCT)", "250 mg dried powder at migraine onset"),
      ("peppermint_oil_topical", "headache"),
      ("feverfew", "migraine prevention"),
      ("butterbur", "migraine prevention (PA-free only)", "PA-free root extract 75 mg twice daily")],
     ["St John's wort with triptans (serotonin syndrome)"])
rule("N02CA", DNS, "Ergot alkaloids: ergot is toxic (ergotism).", [("ginger", "acute migraine alternative to discuss")])
rule("N03", DNS, "ANTIEPILEPTICS: stopping causes seizures and status epilepticus (can be fatal).",
     avoid=AV_SJW + ["ginkgo (seizure reports, lowers valproate/phenytoin)", "high-dose sage, rosemary, eucalyptus oil (thujone/camphor)",
                     "evening primrose oil (seizure threshold - weak)", "unlicensed CBD products"])
rule("N04", DNS, "ANTI-PARKINSON drugs: abrupt stop risks a life-threatening hyperthermia syndrome.",
     avoid=["Mucuna pruriens self-medication (uncontrolled levodopa dose)", "kava", "St John's wort with MAO-B inhibitors"])
rule("N05A", DNS, "ANTIPSYCHOTICS: relapse of psychosis; no botanical equivalent.", avoid=AV_SJW + AV_STIM)
rule("N05AN", DNS, "Lithium: narrow therapeutic window.",
     avoid=["herbal diuretics (dandelion, parsley, juniper) and caffeine changes alter lithium levels"])
rule("N05B", SUP, "Anxiolytics: lavender oil (Silexan) has RCT evidence comparable to lorazepam/paroxetine for GAD. "
     "Benzodiazepines must be tapered by a doctor (abrupt stop can cause seizures).",
     [("lavender_oil", "generalised anxiety (grade A)"), ("chamomile", "GAD (RCT)"), ("passionflower", "mild stress"),
      ("lemon_balm", "mild stress")], AV_SEDATE)
rule("N05C", SUP, "Hypnotics/sedatives: botanicals for mild insomnia; long-term z-drugs/benzodiazepines need a supervised taper.",
     [("valerian_hops", "difficulty falling asleep"), ("valerian", "mild sleep disorders"),
      ("passionflower", "sleep aid (TU)"), ("lemon_balm", "sleep aid (TU)")], AV_SEDATE)
rule("N06A", SUP, "ANTIDEPRESSANTS: for MILD–MODERATE depression St John's wort and saffron have evidence comparable "
     "to SSRIs. Severe depression, suicidal thoughts, bipolar disorder: doctor only. Switching needs a supervised taper.",
     [("st_johns_wort", "mild–moderate depression (grade A; major interactions)"), ("saffron", "mild–moderate depression (grade A)"),
      ("lavender_oil", "anxiety component")],
     ["St John's wort or saffron TOGETHER with an antidepressant (serotonin syndrome)"])
rule("N06B", NOEQ, "Psychostimulants and nootropics (ADHD, narcolepsy): no botanical equivalent.", avoid=AV_STIM)
rule("N06C", SUP, "Antidepressant–psycholeptic combinations.", [("st_johns_wort", "mild depression")], AV_SEROTONIN)
rule("N06D", ADJ, "Anti-dementia drugs: ginkgo EGb 761 has modest evidence; it may be used alongside, not instead.",
     [("ginkgo", "mild dementia symptoms (EGb 761 240 mg/day)"), ("saffron", "adjunct (small trials)")], AV_BLEED[:1])
rule("N07A", DNS, "Parasympathomimetics (myasthenia gravis: pyridostigmine).")
rule("N07BA", ADJ, "Nicotine replacement: nicotine comes from tobacco, but only licensed replacement products are safe.")
rule("N07BB", DNS, "Alcohol dependence (disulfiram, naltrexone, acamprosate).", avoid=["kudzu self-treatment"])
rule("N07BC", DNS, "Opioid dependence (methadone, buprenorphine): stopping raises overdose death risk.",
     avoid=["kratom", "St John's wort (lowers methadone)"])
rule("N07C", FN, "Antivertigo preparations.", [("ginger", "motion sickness, nausea", "500 mg–1 g dried powder (motion sickness: 1 g 30–60 min before travel)"),
     ("ginkgo", "vertigo (adjunct)")])
rule("N07X", DNS, "Other nervous-system drugs (riluzole, tafamidis, multiple sclerosis agents).")

# ===================================================================== P  antiparasitic
rule("P01A", DNS, "Agents against amoebiasis and other protozoa (metronidazole, tinidazole).")
rule("P01B", DNS, "ANTIMALARIALS: malaria kills; WHO advises against Artemisia tea or cinchona bark.",
     note="Hydroxychloroquine (lupus, RA) is also in this group.")
rule("P01C", DNS, "Agents against leishmaniasis and trypanosomiasis.")
rule("P02", NOEQ, "Anthelmintics: pumpkin seed and garlic are traditional vermifuges without reliable efficacy.")
rule("P03", NOEQ, "Scabies and lice treatments.",
     [("tea_tree", "head lice adjunct (tea tree + lavender product; limited evidence)")])

# ===================================================================== R  respiratory
rule("R01A", FN, "Nasal decongestants and nasal steroids/antiallergics.",
     [("cineole", "rhinosinusitis (200 mg 3×/day)"),
      ("butterbur", "allergic rhinitis (Ze 339)", "Ze 339 leaf extract: 1 tablet (8 mg petasines) 3 times daily")],
     note="Decongestant sprays should not be used >7 days.")
rule("R01B", FN, "Systemic nasal decongestants (pseudoephedrine): ephedra is banned; cineole for sinusitis.",
     [("cineole", "rhinosinusitis")], AV_STIM)
rule("R02", FN, "Throat preparations.", [("sage", "sore throat gargle"), ("marshmallow", "throat irritation"),
     ("sideritis", "throat/cough (TU)")], note="Severe sore throat with fever/no cough may be streptococcal - see a doctor.")
rule("R03", DNS, "ASTHMA/COPD inhalers and tablets: asthma attacks can be fatal; no herb replaces controller or reliever inhalers.",
     [("cineole", "COPD adjunct (Worth 2009)")], ["echinacea/chamomile in Asteraceae-allergic asthmatics"])
rule("R05C", FN, "Expectorants and mucolytics (ambroxol, bromhexine, acetylcysteine, guaifenesin).",
     [("ivy_leaf", "productive cough (WEU)"), ("thyme", "productive cough"), ("pelargonium", "acute bronchitis"),
      ("cineole", "bronchitis")])
rule("R05D", FN, "Cough suppressants (dextromethorphan, codeine).",
     [("honey_oral", "night cough (≥1 year)"), ("marshmallow", "dry cough"), ("sideritis", "cough with colds (TU)")],
     note="Cough >3 weeks, blood, breathlessness or high fever: see a doctor.")
rule("R05F", FN, "Cough suppressant + expectorant combinations.", [("ivy_leaf", "cough"), ("thyme", "cough"),
     ("honey_oral", "night cough")])
rule("R05X", FN, "Other cold preparations.", [("pelargonium", "cold symptoms"), ("echinacea", "common cold"),
     ("andrographis", "URTI symptoms"), ("elderberry", "flu-like symptoms")])
rule("R05", FN, "Cough and cold preparations.", [("ivy_leaf", "cough"), ("pelargonium", "bronchitis")])
rule("R06", FN, "Antihistamines: for allergic rhinitis butterbur Ze 339 matched cetirizine in an RCT. "
     "Never for anaphylaxis (needs adrenaline).",
     [("butterbur", "seasonal allergic rhinitis (Ze 339 leaf extract)",
       "Ze 339 leaf extract: 1 tablet (8 mg petasines) 3 times daily")])
rule("R07", DNS, "Other respiratory products (surfactants, CFTR modulators, respiratory stimulants).")

# ===================================================================== S  sensory organs
rule("S01", NOEQ, "Ophthalmological medicines: never put herbal preparations in the eye (contamination, injury).")
rule("S01E", DNS, "GLAUCOMA drugs: untreated glaucoma causes irreversible blindness.")
rule("S01L", DNS, "Ocular vascular disorder agents (anti-VEGF injections).")
rule("S01X", NOEQ, "Other ophthalmologicals (artificial tears are acceptable as they are).")
rule("S02", NOEQ, "Otologicals: ear infections and perforated drums need medical assessment.")
rule("S03", NOEQ, "Ophthalmological and otological preparations.")

# ===================================================================== V  various
rule("V01", NA, "Allergen extracts (immunotherapy/diagnosis).")
rule("V03AB", DNS, "ANTIDOTES: poisoning emergencies.")
rule("V03", DNS, "Other therapeutic products (antidotes, iron chelators, phosphate/potassium binders, detoxifiers).")
rule("V04", NA, "Diagnostic agents.")
rule("V06", NA, "General nutrients (medical nutrition).")
rule("V07", NA, "Non-therapeutic auxiliary products.")
rule("V08", NA, "Contrast media.")
rule("V09", NA, "Diagnostic radiopharmaceuticals.")
rule("V10", NA, "Therapeutic radiopharmaceuticals.")


def match(code):
    for n in range(len(code), 0, -1):
        if code[:n] in R:
            return code[:n], R[code[:n]]
    return None, None
