#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 20 question banks (McMurry/OpenStax Organic
Chemistry 10e) -- Carboxylic Acids and Nitriles.

Question data only; packaging lives in qtipack.py. Run this file to rebuild
the zips, the review sheet, and the preview page.

    python3 build_qti.py

Add questions by appending to BANKS below and re-running.
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch20")


# --------------------------------------------------------------------------
# Question data
# --------------------------------------------------------------------------

BANKS = [
    {
        "id": "bank_carboxylic_acids",
        "zip_name": "CHEM8C_U26_Ch20_1_CarboxylicAcids.zip",
        "title": "CHEM 8C U26 - Carboxylic Acids (Ch. 20)",
        "description": "Multiple-choice items derived from McMurry 10e assigned "
                       "problems 20.21, 20.43, 20.46, 20.47, 20.49.",
        "questions": [
            {
                "title": "Grignard carboxylation of a secondary alkyl halide",
                "source": "McMurry 10e, Problem 20.21(b)",
                "stem": "<p>What is the major organic product of the reaction shown?</p>",
                "scheme": [mol("CCC(C)Br"),
                           arrow(["1. Mg, ether", "2. CO_2", "3. H_3O^+"]),
                           QMARK],
                "scheme_alt": ("2-Bromobutane reacting with magnesium in ether, then carbon "
                               "dioxide, then aqueous acid, to give an unknown product."),
                "choices": [
                    "2-Methylbutanoic acid",
                    "Pentanoic acid",
                    "Butanoic acid",
                    "2-Butanol",
                ],
                "choice_mols": [
                    ([mol("CCC(C)C(=O)O")], "2-Methylbutanoic acid"),
                    ([mol("CCCCC(=O)O")], "Pentanoic acid"),
                    ([mol("CCCC(=O)O")], "Butanoic acid"),
                    ([mol("CCC(C)O")], "2-Butanol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>2-Methylbutanoic acid.</strong></p>"
                    "<p>Mg inserts into the C&ndash;Br bond to give <em>sec</em>-butylmagnesium "
                    "bromide, in which C2 is strongly nucleophilic (carbanion-like). That carbon "
                    "attacks the electrophilic carbon of CO<sub>2</sub> to give a magnesium "
                    "carboxylate, which is protonated on aqueous acid workup.</p>"
                    "<p>The new CO<sub>2</sub>H carbon is attached to the carbon that originally "
                    "bore the halogen, so the product has one more carbon than the halide and the "
                    "branch point becomes C2. Pentanoic acid would require a <em>primary</em> "
                    "halide (1-bromobutane).</p>"
                ),
            },
            {
                "title": "Chain extension: butanoic acid to pentanoic acid",
                "source": "McMurry 10e, Problem 20.43(a)-(c)",
                "stem": "<p>Which sequence of reagents carries out the transformation shown?</p>",
                "scheme": [mol("CCCC(=O)O"), arrow(["?"]), mol("CCCCC(=O)O")],
                "scheme_alt": "Butanoic acid converted to pentanoic acid by unknown reagents.",
                "choices": [
                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 3. NaCN &nbsp;&rarr;&nbsp; "
                    "4. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. NaCN &nbsp;&rarr;&nbsp; 2. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. Mg, ether &nbsp;&rarr;&nbsp; "
                    "3. CO<sub>2</sub> &nbsp;&rarr;&nbsp; 4. H<sub>3</sub>O<sup>+</sup>",

                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. CH<sub>3</sub>MgBr, ether &nbsp;&rarr;&nbsp; 3. H<sub>3</sub>O<sup>+</sup>",
                ],
                "correct": 0,
                "feedback": (
                    "<p>A carboxylic acid cannot be lengthened directly &mdash; the CO<sub>2</sub>H "
                    "carbon is not electrophilic toward cyanide, and the acidic O&ndash;H "
                    "destroys organometallic reagents. The chain must first be converted to an "
                    "<strong>alkyl halide</strong>:</p>"
                    "<ol>"
                    "<li>LiAlH<sub>4</sub> (then H<sub>3</sub>O<sup>+</sup>) reduces butanoic acid "
                    "to 1-butanol.</li>"
                    "<li>PBr<sub>3</sub> converts the alcohol to 1-bromobutane.</li>"
                    "<li>NaCN displaces bromide (S<sub>N</sub>2) to give pentanenitrile &mdash; "
                    "this is the carbon that becomes the new CO<sub>2</sub>H.</li>"
                    "<li>Hot aqueous acid hydrolyzes the nitrile to pentanoic acid.</li>"
                    "</ol>"
                    "<p>Grignard carboxylation (Mg, then CO<sub>2</sub>, then "
                    "H<sub>3</sub>O<sup>+</sup>) on the 1-bromobutane from step 2 is an equally "
                    "good alternative. Note that PBr<sub>3</sub> applied to the <em>acid</em> gives "
                    "an acyl bromide, not an alkyl bromide, so that route fails.</p>"
                ),
            },
            {
                "title": "Directing effects in a substituted benzoic acid synthesis",
                "source": "McMurry 10e, Problem 20.46(a)",
                "stem": "<p>Which sequence prepares the product shown, starting from benzene?</p>",
                "scheme": [mol("c1ccccc1"), arrow(["?"]), mol("OC(=O)c1cccc(Cl)c1")],
                "scheme_alt": "Benzene converted to meta-chlorobenzoic acid by unknown reagents.",
                "choices": [
                    "1. CH<sub>3</sub>Cl, AlCl<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "2. KMnO<sub>4</sub>, H<sub>2</sub>O &nbsp;&rarr;&nbsp; "
                    "3. Cl<sub>2</sub>, FeCl<sub>3</sub>",

                    "1. CH<sub>3</sub>Cl, AlCl<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "2. Cl<sub>2</sub>, FeCl<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "3. KMnO<sub>4</sub>, H<sub>2</sub>O",

                    "1. Cl<sub>2</sub>, FeCl<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "2. CH<sub>3</sub>Cl, AlCl<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "3. KMnO<sub>4</sub>, H<sub>2</sub>O",

                    "1. KMnO<sub>4</sub>, H<sub>2</sub>O &nbsp;&rarr;&nbsp; "
                    "2. Cl<sub>2</sub>, FeCl<sub>3</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p>The order of the electrophilic aromatic substitutions sets the "
                    "substitution pattern.</p>"
                    "<p>Friedel&ndash;Crafts alkylation installs CH<sub>3</sub>; KMnO<sub>4</sub> "
                    "then oxidizes the benzylic methyl group all the way to CO<sub>2</sub>H. "
                    "Because &ndash;CO<sub>2</sub>H is a deactivating <strong>meta</strong> "
                    "director, the subsequent chlorination lands at the meta position.</p>"
                    "<p>Chlorinating while the ring still bears &ndash;CH<sub>3</sub> (an "
                    "<em>ortho, para</em> director) gives <em>p</em>-chlorobenzoic acid instead. "
                    "Benzene itself is not oxidized by KMnO<sub>4</sub>, and Friedel&ndash;Crafts "
                    "alkylation cannot be run on a ring already deactivated by CO<sub>2</sub>H.</p>"
                ),
            },
            {
                "title": "Carboxylic acid plus a Grignard reagent",
                "source": "McMurry 10e, Problem 20.47(c)",
                "stem": "<p>What is the outcome of the reaction shown?</p>",
                "scheme": [mol("Cc1ccc(cc1)C(=O)O"), PLUS, txt("CH_3MgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("para-Methylbenzoic acid plus methylmagnesium bromide in ether, "
                               "then aqueous acid, giving an unknown outcome."),
                "choices": [
                    "The starting acid is recovered unchanged; methane gas is evolved",
                    "4&prime;-Methylacetophenone (a ketone)",
                    "2-(4-Methylphenyl)-2-propanol (a tertiary alcohol)",
                    "<em>p</em>-Methylbenzyl alcohol",
                ],
                "choice_mols": [
                    ([mol("Cc1ccc(cc1)C(=O)O"), PLUS, txt("CH_4")],
                     "para-Methylbenzoic acid recovered unchanged, plus methane"),
                    ([mol("CC(=O)c1ccc(C)cc1")], "4-prime-methylacetophenone, a ketone"),
                    ([mol("CC(C)(O)c1ccc(C)cc1")],
                     "2-(4-methylphenyl)-2-propanol, a tertiary alcohol"),
                    ([mol("OCc1ccc(C)cc1")], "para-Methylbenzyl alcohol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>No net reaction.</strong></p>"
                    "<p>Grignard reagents are extremely strong bases. The carboxylic acid "
                    "O&ndash;H (pK<sub>a</sub> &asymp; 5) is far more acidic than methane "
                    "(pK<sub>a</sub> &asymp; 60), so the first thing CH<sub>3</sub>MgBr does is "
                    "deprotonate the acid, liberating CH<sub>4</sub> and forming a magnesium "
                    "carboxylate.</p>"
                    "<p>The resulting carboxylate is negatively charged and resonance-stabilized, "
                    "so it resists further nucleophilic attack; aqueous workup just returns the "
                    "starting acid. This is why acidic protons must always be considered before "
                    "planning any organometallic addition. (Contrast with LiAlH<sub>4</sub>, which "
                    "reduces the acid to <em>p</em>-methylbenzyl alcohol.)</p>"
                ),
            },
            {
                "title": "Choosing between nitrile hydrolysis and Grignard carboxylation",
                "source": "McMurry 10e, Problems 20.49(b), 20.50",
                "stem": "<p>Consider the transformation shown. Which statement is correct?</p>",
                "scheme": [mol("CC1(Br)CCCCC1"), arrow(["?"]), mol("CC1(CCCCC1)C(=O)O")],
                "scheme_alt": ("1-Bromo-1-methylcyclohexane converted to "
                               "1-methylcyclohexanecarboxylic acid."),
                "choices": [
                    "Only Grignard carboxylation works, because <sup>&minus;</sup>CN would promote "
                    "E2 elimination on this tertiary halide",

                    "Only nitrile hydrolysis works, because S<sub>N</sub>2 displacement by "
                    "<sup>&minus;</sup>CN is fastest at tertiary carbons",

                    "Both routes work equally well, since each adds exactly one carbon",

                    "Neither route works; tertiary alkyl halides cannot be converted into "
                    "carboxylic acids",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Grignard carboxylation only.</strong></p>"
                    "<p>Nitrile synthesis relies on an S<sub>N</sub>2 displacement, which is "
                    "hopelessly slow at a tertiary carbon because of steric shielding of the "
                    "backside. Cyanide is also a reasonable base, so with a tertiary halide it "
                    "gives E2 elimination (methylenecyclohexane / 1-methylcyclohexene) instead of "
                    "the nitrile.</p>"
                    "<p>Forming the Grignard reagent is not a substitution &mdash; Mg inserts into "
                    "the C&ndash;Br bond regardless of substitution class &mdash; and the "
                    "resulting tertiary carbanion adds cleanly to CO<sub>2</sub>. Reagents: "
                    "(1) Mg, ether; (2) CO<sub>2</sub>; (3) H<sub>3</sub>O<sup>+</sup>.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_nitriles",
        "zip_name": "CHEM8C_U26_Ch20_2_Nitriles.zip",
        "title": "CHEM 8C U26 - Nitriles (Ch. 20)",
        "description": "Multiple-choice items derived from McMurry 10e assigned "
                       "problems 20.22, 20.24, 20.25, 20.30, 20.45.",
        "questions": [
            {
                "title": "Dehydration of a primary amide",
                "source": "McMurry 10e, Problem 20.22(a)",
                "stem": "<p>What is the major product of the reaction shown?</p>",
                "scheme": [mol("NC(=O)C1CCCC1"), arrow(["SOCl_2"]), QMARK],
                "scheme_alt": ("Cyclopentanecarboxamide treated with thionyl chloride to give an "
                               "unknown product."),
                "choices": [
                    "Cyclopentanecarbonitrile",
                    "Cyclopentanecarbonyl chloride",
                    "Cyclopentanecarboxylic acid",
                    "(Aminomethyl)cyclopentane",
                ],
                "choice_mols": [
                    ([mol("N#CC1CCCC1")], "Cyclopentanecarbonitrile"),
                    ([mol("ClC(=O)C1CCCC1")], "Cyclopentanecarbonyl chloride"),
                    ([mol("OC(=O)C1CCCC1")], "Cyclopentanecarboxylic acid"),
                    ([mol("NCC1CCCC1")], "Aminomethylcyclopentane"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Cyclopentanecarbonitrile.</strong> SOCl<sub>2</sub> "
                    "<em>dehydrates</em> primary amides (RCONH<sub>2</sub> &rarr; "
                    "RC&equiv;N).</p>"
                    "<p>Mechanism: the amide oxygen attacks sulfur, converting the C=O oxygen into "
                    "an excellent leaving group (&ndash;OSOCl). Loss of one N&ndash;H proton and "
                    "expulsion of that leaving group, followed by removal of the second N&ndash;H "
                    "proton by base, generates the C&equiv;N triple bond.</p>"
                    "<p>SOCl<sub>2</sub> makes an acid <em>chloride</em> only when the substrate "
                    "is a carboxylic <em>acid</em>; here the nitrogen is already in place, so "
                    "dehydration wins. This is the standard route to nitriles that cannot be made "
                    "by S<sub>N</sub>2 with cyanide.</p>"
                ),
            },
            {
                "title": "Nitrile plus Grignard reagent",
                "source": "McMurry 10e, Problem 20.24(b)",
                "stem": "<p>What is the major organic product of the reaction shown?</p>",
                "scheme": [mol("N#CC1CC1"), PLUS, txt("C_6H_5MgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Cyclopropanecarbonitrile plus phenylmagnesium bromide in ether, "
                               "then aqueous acid, giving an unknown product."),
                "choices": [
                    "Cyclopropyl phenyl ketone",
                    "Cyclopropyl(phenyl)methanol (a secondary alcohol)",
                    "1-Cyclopropyl-1-phenylmethanamine (a primary amine)",
                    "Cyclopropanecarboxylic acid",
                ],
                "choice_mols": [
                    ([mol("O=C(C1CC1)c1ccccc1")], "Cyclopropyl phenyl ketone"),
                    ([mol("OC(C1CC1)c1ccccc1")],
                     "Cyclopropyl(phenyl)methanol, a secondary alcohol"),
                    ([mol("NC(C1CC1)c1ccccc1")],
                     "1-Cyclopropyl-1-phenylmethanamine, a primary amine"),
                    ([mol("OC(=O)C1CC1")], "Cyclopropanecarboxylic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A ketone.</strong></p>"
                    "<p>The Grignard carbon adds to the electrophilic nitrile carbon, giving a "
                    "magnesium <strong>imine anion</strong> salt. That intermediate is an anion "
                    "and is therefore <em>not</em> electrophilic enough to accept a second "
                    "equivalent of Grignard &mdash; this is why the reaction stops cleanly at the "
                    "ketone oxidation level, unlike the addition of Grignards to esters.</p>"
                    "<p>Aqueous acid workup protonates the nitrogen and hydrolyzes the resulting "
                    "imine (addition of water, then loss of NH<sub>4</sub><sup>+</sup>) to give "
                    "cyclopropyl phenyl ketone. An alcohol product would require reducing or "
                    "adding twice to the carbonyl, which does not happen here.</p>"
                ),
            },
            {
                "title": "First step of acid-catalyzed nitrile hydrolysis",
                "source": "McMurry 10e, Problem 20.25(b)",
                "stem": ("<p>The hydrolysis shown converts a nitrile into a carboxylic acid.</p>"
                         "<p>What is the <strong>first</strong> mechanistic step?</p>"),
                "scheme": [mol("Cc1ccc(cc1)C#N"), arrow(["HCl", "H_2O"]),
                           mol("Cc1ccc(cc1)C(=O)O"), PLUS, txt("NH_4^+")],
                "scheme_alt": ("para-Methylbenzonitrile heated in aqueous hydrochloric acid to "
                               "give para-methylbenzoic acid and ammonium ion."),
                "choices": [
                    "Protonation of the nitrile nitrogen",
                    "Nucleophilic addition of water to the nitrile carbon",
                    "Protonation of the nitrile carbon",
                    "Addition of hydroxide to the nitrile carbon",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Protonation of nitrogen.</strong></p>"
                    "<p>Under acidic conditions there is no strong nucleophile available &mdash; "
                    "only water &mdash; so the substrate must be <em>activated</em> first. The "
                    "nitrogen lone pair is protonated to give a nitrilium-type cation, which makes "
                    "the nitrile carbon far more electrophilic. Water then adds to that carbon.</p>"
                    "<p>Loss of a proton gives an imino alcohol, which tautomerizes to the primary "
                    "amide; a second round of water addition and expulsion of ammonia yields the "
                    "carboxylic acid. Adding hydroxide directly to the nitrile carbon is the "
                    "<em>base</em>-catalyzed pathway (NaOH/H<sub>2</sub>O), which gives the "
                    "carboxylate salt plus NH<sub>3</sub>.</p>"
                ),
            },
            {
                "title": "The Ritter reaction",
                "source": "McMurry 10e, Problem 20.30",
                "stem": ("<p>In the Ritter reaction, an alkene reacts with a nitrile in the "
                         "presence of strong aqueous sulfuric acid.</p>"
                         "<p>What is the major product of the reaction shown?</p>"),
                "scheme": [mol("CC1=CCCCC1"), PLUS, txt("CH_3C≡N"),
                           arrow(["H_2SO_4", "H_2O"]), QMARK],
                "scheme_alt": ("1-Methylcyclohexene plus acetonitrile in aqueous sulfuric acid, "
                               "giving an unknown product."),
                "choices": [
                    "<em>N</em>-(1-Methylcyclohexyl)acetamide",
                    "<em>N</em>-(2-Methylcyclohexyl)acetamide",
                    "1-Methylcyclohexanol",
                    "1-Methylcyclohexanecarboxylic acid",
                ],
                "choice_mols": [
                    ([mol("CC(=O)NC1(C)CCCCC1")], "N-(1-methylcyclohexyl)acetamide"),
                    ([mol("CC(=O)NC1CCCCC1C")], "N-(2-methylcyclohexyl)acetamide"),
                    ([mol("CC1(O)CCCCC1")], "1-Methylcyclohexanol"),
                    ([mol("CC1(CCCCC1)C(=O)O")], "1-Methylcyclohexanecarboxylic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p>The five steps are:</p>"
                    "<ol>"
                    "<li>Protonation of the alkene, following Markovnikov's rule, to give the more "
                    "stable <strong>tertiary</strong> carbocation at the methyl-bearing carbon.</li>"
                    "<li>Attack of the nitrile nitrogen lone pair on that carbocation, giving a "
                    "nitrilium ion.</li>"
                    "<li>Attack of water on the nitrile carbon.</li>"
                    "<li>Deprotonation.</li>"
                    "<li>Tautomerization of the imino alcohol to the amide carbonyl.</li>"
                    "</ol>"
                    "<p>Nitrogen therefore ends up on the tertiary carbon. The 2-methyl isomer "
                    "would require anti-Markovnikov addition through a secondary cation.</p>"
                ),
            },
            {
                "title": "Converting butanenitrile into a ketone",
                "source": "McMurry 10e, Problem 20.45(c)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CCCC#N"), PLUS, txt("(CH_3)_2CHMgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Butanenitrile plus isopropylmagnesium bromide in ether, then "
                               "aqueous acid, giving an unknown product."),
                "choices": [
                    "2-Methyl-3-hexanone",
                    "2-Methyl-3-hexanol",
                    "Butanoic acid",
                    "1-Butanamine",
                ],
                "choice_mols": [
                    ([mol("CCCC(=O)C(C)C")], "2-Methyl-3-hexanone"),
                    ([mol("CCCC(O)C(C)C")], "2-Methyl-3-hexanol"),
                    ([mol("CCCC(=O)O")], "Butanoic acid"),
                    ([mol("CCCCN")], "1-Butanamine"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>2-Methyl-3-hexanone.</strong></p>"
                    "<p>The isopropyl group adds to the nitrile carbon; hydrolysis of the "
                    "resulting imine on acidic workup unmasks a ketone. The nitrile carbon becomes "
                    "the carbonyl carbon, joining the original propyl chain to the new isopropyl "
                    "group.</p>"
                    "<p>Numbering the six-carbon chain from the branched end puts the methyl branch "
                    "at C2 and the carbonyl at C3. Compare the other reactions of this same "
                    "nitrile: NaOH/H<sub>2</sub>O then LiAlH<sub>4</sub> gives 1-butanol, while "
                    "LiAlH<sub>4</sub> directly gives 1-butanamine.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch20.md",
              preview_name="PREVIEW_U26_Ch20.html",
              heading="CHEM 8C U26 \u2014 Chapter 20 question banks")
