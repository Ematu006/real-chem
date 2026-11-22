#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 21 -- Nucleophilic Acyl Substitution HOMEWORK bank.

One Canvas multiple-choice question per assigned textbook problem:

  Acyl Substitution HW   21.31, 21.33, 21.34, 21.35, 21.39, 21.44, 21.48,
                         21.49, 21.50, 21.51, 21.53, 21.54, 21.55, 21.58

Each item asks what the textbook problem itself asks, using that problem's own
substrates, reagents and drawn structures. Where a problem has several parts,
the item is built on the part carrying its central idea and the feedback walks
through the remaining parts.

Problems 21.48, 21.49 and 21.50 run the same seven reagents past an acid
chloride, an ester and an amide in turn, so those three items are deliberately
built to be read together as a reactivity series.

Question data only; packaging lives in qtipack.py.

    python3 build_ch21_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch21_HW")

PAIR = (165, 140)
WIDE = (210, 150)
BIG = (240, 175)

# --- 21.31 / 21.48-21.50: the propanoyl series -----------------------------
ETHYL_PROPANOATE = "CCC(=O)OCC"
PROPYLAMINE = "CCCN"
N_PROPYLPROPANAMIDE = "CCC(=O)NCCC"
PROPANOIC = "CCC(=O)O"
DIPROPYLAMINE = "CCCNCCC"
DIPROPYLPROPANAMIDE = "CCC(=O)N(CCC)CCC"
PROPANOYL_CL = "CCC(=O)Cl"
PROPIOPHENONE = "CCC(=O)c1ccccc1"
PHENYLPROPANOL = "CCC(O)c1ccccc1"
DIPHENYLPROPANOL = "CCC(O)(c1ccccc1)c1ccccc1"
METHYL_PROPANOATE = "CCC(=O)OC"
PROPANAMIDE = "CCC(N)=O"
PROPANOL = "CCCO"

# --- 21.33 / 21.34: the 3-methylbutanoate pair -----------------------------
ETHYL_3ME_BUTANOATE = "CC(C)CC(=O)OCC"
ME3_BUTANOIC = "CC(C)CC(=O)O"
ME3_BUTANOL = "CC(C)CCO"
ME3_BUTANAL = "CC(C)CC=O"
ME3_DIPHENYL_BUTANOL = "CC(C)CC(O)(c1ccccc1)c1ccccc1"
ME3_PHENYL_KETONE = "CC(C)CC(=O)c1ccccc1"

# --- 21.39 -----------------------------------------------------------------
SUCCINIC_ANHYDRIDE = "O=C1CCC(=O)O1"
SUCCINIMIDE = "O=C1CCC(=O)N1"
SUCCINAMIC = "NC(=O)CCC(=O)O"
SUCCINAMIDE = "NC(=O)CCC(N)=O"
SUCCINIC_ACID = "OC(=O)CCC(=O)O"

# --- 21.44 -----------------------------------------------------------------
TRIIODOACETONE = "CC(=O)C(I)(I)I"

# --- 21.51 -----------------------------------------------------------------
DIMETHYL_CARBONATE = "COC(=O)OC"
TRIPHENYLMETHANOL = "OC(c1ccccc1)(c1ccccc1)c1ccccc1"
BENZOPHENONE = "O=C(c1ccccc1)c1ccccc1"
METHYL_BENZOATE = "COC(=O)c1ccccc1"
ETHYL_BENZOATE = "CCOC(=O)c1ccccc1"
BENZOIC = "OC(=O)c1ccccc1"

# --- 21.53 -----------------------------------------------------------------
METHYL_4ME_PENTANOATE = "CC(C)CCC(=O)OC"
ME4_PENTANAL = "CC(C)CCC=O"
ME4_PENTANOL = "CC(C)CCCO"
ME4_PENTANOIC = "CC(C)CCC(=O)O"

# --- 21.55 -----------------------------------------------------------------
TRIMETHYLBENZOIC = "Cc1cc(C)c(C(=O)O)c(C)c1"
METHYL_TRIMETHYLBENZOATE = "COC(=O)c1c(C)cc(C)cc1C"


BANKS = [
    {
        "id": "bank_acyl_substitution_hw",
        "zip_name": "CHEM8C_U26_Ch21_1_AcylSubstitution_HW.zip",
        "title": "CHEM 8C U26 HW - Nucleophilic Acyl Substitution (Ch. 21)",
        "description": "Homework bank: one item per assigned problem -- 21.31, 21.33, 21.34, "
                       "21.35, 21.39, 21.44, 21.48, 21.49, 21.50, 21.51, 21.53, 21.54, "
                       "21.55, 21.58.",
        "questions": [
            # ---------------------------------------------------------- 21.31
            {
                "title": "HW 21.31 - Ester plus a primary amine",
                "source": "McMurry 10e, Problem 21.31(a)",
                "stem": ("<p>Problem 21.31 asks you to predict the product and write the "
                         "mechanism.</p><p>What is the product of part (a)?</p>"),
                "scheme": [mol(ETHYL_PROPANOATE), PLUS, mol(PROPYLAMINE),
                           arrow([], ["pyridine"]), QMARK],
                "scheme_alt": "Ethyl propanoate and propylamine in pyridine.",
                "choice_mol_size": WIDE,
                "choices": [
                    "N-Propylpropanamide",
                    "Propanoic acid",
                    "Dipropylamine",
                    "N,N-Dipropylpropanamide",
                ],
                "choice_mols": [
                    ([mol(N_PROPYLPROPANAMIDE)], "N-Propylpropanamide"),
                    ([mol(PROPANOIC)], "Propanoic acid"),
                    ([mol(DIPROPYLAMINE)], "Dipropylamine, a secondary amine"),
                    ([mol(DIPROPYLPROPANAMIDE)], "N,N-Dipropylpropanamide, a tertiary amide"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>N-Propylpropanamide &mdash; aminolysis of an ester.</strong></p>"
                    "<p>The mechanism is the standard two-stage nucleophilic acyl substitution: "
                    "<em>addition</em>, then <em>elimination</em>.</p>"
                    "<ol>"
                    "<li>The amine nitrogen adds to the ester carbonyl carbon, giving a "
                    "tetrahedral intermediate with a negative oxygen and a positive "
                    "nitrogen.</li>"
                    "<li>Proton transfer neutralizes the nitrogen &mdash; this is what the "
                    "pyridine is for.</li>"
                    "<li>The carbonyl re-forms as the tetrahedral intermediate expels "
                    "<strong>ethoxide</strong> (which picks up a proton to leave as "
                    "ethanol).</li>"
                    "</ol>"
                    "<p><strong>Why it goes this direction.</strong> Compare the two possible "
                    "leaving groups from the tetrahedral intermediate: &ndash;OEt "
                    "(conjugate acid pK<sub>a</sub> &asymp; 16) and &ndash;NHR (conjugate acid "
                    "pK<sub>a</sub> &asymp; 35). The weaker base leaves, so alkoxide goes and "
                    "the amide is formed. An amide is the <em>least</em> reactive acyl "
                    "derivative, so the reaction is effectively irreversible &mdash; esters give "
                    "amides readily, but amides do not give esters.</p>"
                    "<p><strong>Part (b)</strong> treats <strong>succinic anhydride</strong> with "
                    "sodium methoxide. Methoxide adds to one of the two equivalent carbonyls "
                    "and the ring opens, expelling the other as a <strong>carboxylate</strong>: "
                    "the product is the mono-methyl ester of succinic acid, as its sodium salt. "
                    "The ring opens rather than substituting twice, because the leaving group "
                    "stays tethered to the molecule.</p>"
                    "<p><strong>The distractors.</strong> Propanoic acid would require water "
                    "as the nucleophile rather than the amine. Dipropylamine would mean the "
                    "amine had been <em>alkylated</em> rather than acylated, which is not what a "
                    "carbonyl electrophile does. And the tertiary amide would require the "
                    "product amide to be acylated a second time &mdash; but an amide nitrogen is "
                    "a poor nucleophile, and there is only one acyl group on offer.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.33
            {
                "title": "HW 21.33 - Acid-catalyzed ester hydrolysis",
                "source": "McMurry 10e, Problem 21.33(a)",
                "stem": ("<p>Problem 21.33 asks you to predict the product and write the "
                         "mechanism for each reaction.</p>"
                         "<p>What is the organic product of part (a)?</p>"),
                "scheme": [mol(ETHYL_3ME_BUTANOATE),
                           arrow(["HCl catalyst"], ["H_2O"]), QMARK],
                "scheme_alt": "Ethyl 3-methylbutanoate heated with water and catalytic "
                              "hydrochloric acid.",
                "choice_mol_size": WIDE,
                "choices": [
                    "3-Methylbutanoic acid (plus ethanol)",
                    "3-Methylbutan-1-ol",
                    "3-Methylbutanal",
                    "3-Methylbutanamide",
                ],
                "choice_mols": [
                    ([mol(ME3_BUTANOIC)], "3-Methylbutanoic acid"),
                    ([mol(ME3_BUTANOL)], "3-Methylbutan-1-ol"),
                    ([mol(ME3_BUTANAL)], "3-Methylbutanal"),
                    ([mol("CC(C)CC(N)=O")], "3-Methylbutanamide"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>3-Methylbutanoic acid, plus ethanol.</strong></p>"
                    "<p>This is Fischer esterification run <em>backwards</em>. Every step is an "
                    "equilibrium, and water &mdash; present in large excess as the solvent "
                    "&mdash; pulls the whole sequence toward hydrolysis:</p>"
                    "<ol>"
                    "<li>Protonation of the carbonyl oxygen activates the ester.</li>"
                    "<li>Water adds to the carbonyl carbon, giving a tetrahedral "
                    "intermediate.</li>"
                    "<li>Proton transfer converts &ndash;OEt into &ndash;<sup>+</sup>OHEt, a "
                    "good leaving group.</li>"
                    "<li>The carbonyl re-forms as ethanol leaves; loss of a proton gives the "
                    "carboxylic acid.</li>"
                    "</ol>"
                    "<p>Because the acid is a <strong>catalyst</strong>, it is regenerated, and "
                    "the position of the equilibrium is set entirely by concentrations. Contrast "
                    "this with saponification (aqueous NaOH), which is <em>not</em> an "
                    "equilibrium: the carboxylic acid produced there is immediately deprotonated "
                    "to a carboxylate, and that irreversible step drives the reaction to "
                    "completion &mdash; which is also why saponification needs a full "
                    "equivalent of base rather than a catalytic amount.</p>"
                    "<p>Reduction products such as the alcohol and the aldehyde are not "
                    "available here: no hydride source is present, and hydrolysis does not "
                    "change the oxidation level of the carbonyl carbon.</p>"
                    "<p><strong>Part (b)</strong> is the forward direction: "
                    "<strong>2-butenoic acid</strong> with methanol and catalytic HCl gives "
                    "<strong>methyl 2-butenoate</strong>, with methanol as the excess reagent "
                    "driving it. Same mechanism, run the other way.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.34
            {
                "title": "HW 21.34 - Ester plus two equivalents of Grignard reagent",
                "source": "McMurry 10e, Problem 21.34(a)",
                "stem": ("<p>Problem 21.34 asks you to predict the product and write the "
                         "mechanism.</p><p>What is the product of part (a)?</p>"),
                "scheme": [mol(ETHYL_3ME_BUTANOATE), PLUS, txt("2 PhMgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": "Ethyl 3-methylbutanoate with two equivalents of "
                              "phenylmagnesium bromide, then aqueous acid.",
                "choice_mol_size": BIG,
                "choices": [
                    "3-Methyl-1,1-diphenylbutan-1-ol (a tertiary alcohol)",
                    "3-Methyl-1-phenylbutan-1-one (a ketone)",
                    "3-Methylbutan-1-ol",
                    "3-Methylbutanoic acid",
                ],
                "choice_mols": [
                    ([mol(ME3_DIPHENYL_BUTANOL)],
                     "3-Methyl-1,1-diphenylbutan-1-ol, a tertiary alcohol bearing two phenyls"),
                    ([mol(ME3_PHENYL_KETONE)], "3-Methyl-1-phenylbutan-1-one, a ketone"),
                    ([mol(ME3_BUTANOL)], "3-Methylbutan-1-ol"),
                    ([mol(ME3_BUTANOIC)], "3-Methylbutanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A tertiary alcohol carrying two phenyl groups.</strong></p>"
                    "<p>Esters react with Grignard reagents <strong>twice</strong>, and the "
                    "reason is worth contrasting with the nitrile case:</p>"
                    "<ol>"
                    "<li>Phenyl adds to the ester carbonyl, giving a tetrahedral "
                    "intermediate.</li>"
                    "<li>That intermediate collapses, expelling ethoxide and producing a "
                    "<strong>ketone</strong> &mdash; and a ketone is <em>more</em> electrophilic "
                    "than the ester it came from.</li>"
                    "<li>The second equivalent of PhMgBr adds to that ketone immediately. Now "
                    "there is no leaving group, so the alkoxide simply survives until "
                    "workup.</li>"
                    "<li>H<sub>3</sub>O<sup>+</sup> protonates it to the tertiary alcohol.</li>"
                    "</ol>"
                    "<p><strong>The ketone cannot be isolated</strong> &mdash; that is the whole "
                    "point of the problem. It is consumed as fast as it forms, which is why the "
                    "stoichiometry is written as 2 PhMgBr. The two phenyl groups on the carbinol "
                    "carbon are therefore <em>identical</em>, both delivered by the same "
                    "reagent. To stop at a ketone you would need a much less reactive "
                    "organometallic, such as a Gilman reagent on an acid chloride.</p>"
                    "<p><strong>Part (b)</strong> uses the same idea on a cyclic ester: "
                    "<strong>&beta;-propiolactone</strong> with two equivalents of "
                    "CH<sub>3</sub>CH<sub>2</sub>MgBr. Both ethyl groups end up on the former "
                    "carbonyl carbon, and because the alkoxide leaving group is <em>part of the "
                    "ring</em>, expelling it opens the ring rather than releasing a separate "
                    "molecule. The product is the diol <strong>3-ethylpentane-1,3-diol</strong>: "
                    "a tertiary alcohol at the old carbonyl and a primary alcohol at the end of "
                    "the opened chain.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.35
            {
                "title": "HW 21.35 - Regioselectivity of a pivalic mixed anhydride",
                "source": "McMurry 10e, Problem 21.35",
                "stem": ("<p>Problem 21.35: pivalic mixed anhydrides are used to form amide "
                         "bonds between amino acids. Unlike a symmetrical anhydride, the "
                         "reaction is highly regioselective &mdash; the incoming amine adds "
                         "<strong>only</strong> to the amino-acid carbonyl, never to the pivaloyl "
                         "carbonyl. You are asked for the mechanism and an explanation of the "
                         "regioselectivity.</p>"
                         "<p>What accounts for the regioselectivity?</p>"),
                "choices": [
                    "The pivaloyl carbonyl is flanked by a tert-butyl group, so it is far too "
                    "sterically hindered for the amine to reach",

                    "The pivaloyl carbonyl is much less electrophilic because the tert-butyl "
                    "group donates electron density by resonance",

                    "The amino-acid carbonyl is activated by the Boc protecting group on its "
                    "nitrogen",

                    "The pivalate is a better leaving group, so it departs before the amine ever "
                    "adds",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Sterics &mdash; the tert-butyl group shields its own "
                    "carbonyl.</strong></p>"
                    "<p>A mixed anhydride offers the nucleophile two carbonyls. In a "
                    "<em>symmetrical</em> anhydride they are identical, so the choice does not "
                    "matter. Here they are not: one bears the amino-acid side chain, the other "
                    "bears the bulky <em>tert</em>-butyl group of the pivaloyl unit.</p>"
                    "<p>Nucleophilic acyl substitution requires the nucleophile to reach the "
                    "carbonyl carbon and convert it from trigonal planar to "
                    "<strong>tetrahedral</strong>. That rehybridization pulls the three "
                    "substituents closer together, so any pre-existing crowding is made worse in "
                    "the transition state. Three methyl groups immediately adjacent to the "
                    "carbonyl make that prohibitive at the pivaloyl end, and the amine attacks "
                    "the accessible amino-acid carbonyl instead.</p>"
                    "<p><strong>The mechanism</strong> is otherwise routine: the amine nitrogen "
                    "adds to the amino-acid carbonyl; the tetrahedral intermediate collapses, "
                    "expelling <strong>pivalate</strong> as the leaving group; proton transfer "
                    "gives the neutral dipeptide and pivalic acid.</p>"
                    "<p><strong>Why the alternatives are wrong.</strong> An alkyl group has no "
                    "lone pair or &pi; system, so it cannot donate by resonance &mdash; only "
                    "weakly by induction, which would not produce selectivity this clean. The "
                    "Boc group is a <em>protecting</em> group on nitrogen; it keeps that nitrogen "
                    "from competing as a nucleophile and does not activate the carbonyl. And "
                    "leaving groups depart from a tetrahedral intermediate, so nothing can leave "
                    "before the nucleophile has added.</p>"
                    "<p>This is the same steric argument that governs Problems 21.54 and "
                    "21.55.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.39
            {
                "title": "HW 21.39 - Why succinimide formation needs 200 degrees C",
                "source": "McMurry 10e, Problem 21.39",
                "stem": ("<p>Problem 21.39: succinic anhydride yields the cyclic imide "
                         "<strong>succinimide</strong> when heated with ammonium chloride at "
                         "200 &deg;C. You are asked for a mechanism, and for why such a high "
                         "temperature is required.</p>"
                         "<p>Which explanation is correct?</p>"),
                "scheme": [mol(SUCCINIC_ANHYDRIDE), PLUS, txt("NH_4Cl"),
                           arrow(["200 °C"]), mol(SUCCINIMIDE)],
                "scheme_alt": "Succinic anhydride heated with ammonium chloride at 200 degrees "
                              "Celsius to give succinimide.",
                "choices": [
                    "Ring opening by ammonia is easy, but closing the ring requires an amide "
                    "nitrogen to attack a carboxylic acid and expel &minus;OH, a poor "
                    "electrophile and a poor leaving group",

                    "Ammonium chloride must first be thermally cracked into ammonia and "
                    "hydrogen chloride, which happens only above 200 &deg;C",

                    "The anhydride is aromatic and must be dearomatized before any nucleophile "
                    "can add",

                    "The five-membered imide ring is highly strained, so a large activation "
                    "energy is needed to force it closed",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The second acylation is the hard one.</strong></p>"
                    "<p>The reaction has two quite different halves:</p>"
                    "<ol>"
                    "<li><strong>Ring opening (easy).</strong> Ammonia adds to one of the two "
                    "equivalent anhydride carbonyls, and the tetrahedral intermediate expels the "
                    "other as a carboxylate. An anhydride is a highly reactive acyl derivative "
                    "and carboxylate is a good leaving group, so this happens readily. The "
                    "product is <strong>succinamic acid</strong> &mdash; an amide at one end, a "
                    "carboxylic acid at the other.</li>"
                    "<li><strong>Ring closing (hard).</strong> Now the amide nitrogen must "
                    "attack the <em>carboxylic acid</em> carbonyl and expel "
                    "<strong>&minus;OH</strong> (as water). Both halves of that step are "
                    "unfavorable: a carboxylic acid is among the poorest electrophiles of the "
                    "acyl derivatives, hydroxide is a poor leaving group, and the attacking "
                    "nitrogen is an amide nitrogen whose lone pair is already delocalized into "
                    "its own carbonyl, making it a weak nucleophile.</li>"
                    "</ol>"
                    "<p>Forcing conditions are what get past that second step. The high "
                    "temperature also drives off water, pushing the equilibrium toward the "
                    "imide. Being intramolecular helps &mdash; a favorable five-membered ring "
                    "closure &mdash; but not enough on its own.</p>"
                    "<p><strong>Why the alternatives fail.</strong> Ammonium chloride supplies "
                    "ammonia through an ordinary acid&ndash;base equilibrium at far lower "
                    "temperatures. Succinic anhydride is not aromatic. And a five-membered ring "
                    "is essentially strain-free &mdash; if strain were the obstacle, the ring "
                    "would not form at all.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.44
            {
                "title": "HW 21.44 - Leaving group in the iodoform reaction",
                "source": "McMurry 10e, Problem 21.44",
                "stem": ("<p>Problem 21.44: in the iodoform reaction, a triiodomethyl ketone "
                         "reacts with aqueous NaOH to yield a carboxylate ion and iodoform "
                         "(triiodomethane). You are asked to propose a mechanism.</p>"
                         "<p>The mechanism is an ordinary nucleophilic acyl substitution, which "
                         "is surprising because the leaving group is a carbanion. What makes "
                         "<strong>&minus;CI<sub>3</sub></strong> an acceptable leaving "
                         "group?</p>"),
                "scheme": [mol(TRIIODOACETONE), arrow(["NaOH"], ["H_2O"]), QMARK],
                "scheme_alt": "A triiodomethyl ketone treated with aqueous sodium hydroxide.",
                "choices": [
                    "Three iodines withdraw electron density inductively, stabilizing the "
                    "carbanion and making it a weak enough base to leave",

                    "The C&ndash;I bonds are so weak that iodine leaves first, generating a "
                    "carbene",

                    "Iodine's lone pairs donate into the carbanion by resonance, delocalizing "
                    "the negative charge",

                    "The carbanion is aromatic once it forms, which stabilizes it",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Inductive stabilization by three iodines.</strong></p>"
                    "<p>Whether a group can leave from a tetrahedral intermediate is a question "
                    "about <em>basicity</em>: weak bases leave, strong bases do not. An ordinary "
                    "alkyl carbanion is an extremely strong base (the conjugate acid of "
                    "&ndash;CH<sub>3</sub> is methane, pK<sub>a</sub> &asymp; 50), which is why "
                    "ketones do not normally undergo nucleophilic acyl substitution &mdash; they "
                    "have no group that can leave.</p>"
                    "<p>Three electronegative iodines change that. They pull electron density "
                    "away from the carbanion through the &sigma; bonds, and iodoform is "
                    "correspondingly far more acidic (pK<sub>a</sub> &asymp; 14) than methane. "
                    "&minus;CI<sub>3</sub> is therefore a weak enough base to be expelled.</p>"
                    "<p><strong>The mechanism</strong> is then completely standard:</p>"
                    "<ol>"
                    "<li>Hydroxide adds to the ketone carbonyl, giving a tetrahedral "
                    "alkoxide.</li>"
                    "<li>The carbonyl re-forms as &minus;CI<sub>3</sub> is expelled.</li>"
                    "<li>The carbanion immediately takes a proton from the carboxylic acid "
                    "&mdash; giving <strong>iodoform</strong> and the "
                    "<strong>carboxylate</strong>. That final proton transfer is strongly "
                    "downhill and makes the whole process irreversible.</li>"
                    "</ol>"
                    "<p><strong>Why the alternatives fail.</strong> Nothing here generates a "
                    "carbene: all three C&ndash;I bonds stay intact in the iodoform product. "
                    "Resonance donation from iodine would <em>destabilize</em> a carbanion by "
                    "adding electron density, which is the opposite of what is needed. And "
                    "&minus;CI<sub>3</sub> is a single sp<sup>3</sup> carbon, so aromaticity is "
                    "not available to it.</p>"
                    "<p>This is also the basis of the classic iodoform test: the yellow "
                    "precipitate signals a methyl ketone.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.48
            {
                "title": "HW 21.48 - Acid chloride plus a Gilman reagent",
                "source": "McMurry 10e, Problem 21.48(a)",
                "stem": ("<p>Problem 21.48 asks you to predict the product, if any, of the "
                         "reaction between <strong>propanoyl chloride</strong> and seven "
                         "reagents.</p>"
                         "<p>What is the product with <strong>Li(Ph)<sub>2</sub>Cu in "
                         "ether</strong>, part (a)?</p>"),
                "scheme": [mol(PROPANOYL_CL), PLUS, txt("Li(Ph)_2Cu"),
                           arrow([], ["ether"]), QMARK],
                "scheme_alt": "Propanoyl chloride treated with lithium diphenylcopper in ether.",
                "choice_mol_size": WIDE,
                "choices": [
                    "Propiophenone (1-phenylpropan-1-one)",
                    "1-Phenylpropan-1-ol",
                    "1,1-Diphenylpropan-1-ol",
                    "No reaction",
                ],
                "choice_mols": [
                    ([mol(PROPIOPHENONE)], "Propiophenone, a ketone"),
                    ([mol(PHENYLPROPANOL)], "1-Phenylpropan-1-ol, a secondary alcohol"),
                    ([mol(DIPHENYLPROPANOL)], "1,1-Diphenylpropan-1-ol, a tertiary alcohol"),
                    ([mol(PROPANOYL_CL)], "Propanoyl chloride, recovered unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Propiophenone &mdash; the reaction stops cleanly at the "
                    "ketone.</strong></p>"
                    "<p>A <strong>Gilman reagent</strong> (a lithium diorganocopper) is "
                    "deliberately much less reactive than a Grignard or organolithium reagent. "
                    "It is reactive enough to substitute the chloride of an acid chloride "
                    "&mdash; the most reactive acyl derivative &mdash; but <em>not</em> reactive "
                    "enough to add to the ketone that results. That mismatch is the entire point "
                    "of using it, because it makes acid chloride &rarr; ketone a practical "
                    "transformation.</p>"
                    "<p>Contrast this with PhMgBr, which would not stop: it would attack the "
                    "ketone as fast as it appeared and deliver the tertiary alcohol "
                    "1,1-diphenylpropan-1-ol &mdash; the same over-addition seen with esters in "
                    "Problem 21.34.</p>"
                    "<p><strong>The rest of Problem 21.48</strong>, all on propanoyl chloride. "
                    "Every one of them works, because an acid chloride reacts with essentially "
                    "any nucleophile:</p>"
                    "<ul>"
                    "<li><strong>(b) LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup></strong> "
                    "&mdash; reduction to 1-propanol.</li>"
                    "<li><strong>(c) CH<sub>3</sub>MgBr, then H<sub>3</sub>O<sup>+</sup></strong> "
                    "&mdash; double addition to the tertiary alcohol "
                    "2-methylbutan-2-ol.</li>"
                    "<li><strong>(d) H<sub>3</sub>O<sup>+</sup></strong> &mdash; hydrolysis to "
                    "propanoic acid.</li>"
                    "<li><strong>(e) Cyclohexanol</strong> &mdash; cyclohexyl propanoate, an "
                    "ester.</li>"
                    "<li><strong>(f) Aniline</strong> &mdash; N-phenylpropanamide, an amide.</li>"
                    "<li><strong>(g) CH<sub>3</sub>CO<sub>2</sub><sup>&minus;</sup> "
                    "Na<sup>+</sup></strong> &mdash; a carboxylate displaces chloride to give "
                    "the mixed anhydride, acetic propanoic anhydride.</li>"
                    "</ul>"
                    "<p>Compare with Problems 21.49 and 21.50, where the same seven reagents "
                    "meet an ester and an amide.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.49
            {
                "title": "HW 21.49 - Which reagent leaves an ester untouched",
                "source": "McMurry 10e, Problem 21.49",
                "stem": ("<p>Problem 21.49 asks you to answer Problem 21.48 again, this time for "
                         "<strong>methyl propanoate</strong> &mdash; predicting the product, if "
                         "any, with each of the same seven reagents.</p>"
                         "<p>Which reagent gives essentially <strong>no reaction</strong> with "
                         "an ester?</p>"),
                "scheme": [mol(METHYL_PROPANOATE)],
                "scheme_alt": "Methyl propanoate.",
                "choices": [
                    "Li(Ph)<sub>2</sub>Cu in ether",
                    "LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup>",
                    "CH<sub>3</sub>MgBr, then H<sub>3</sub>O<sup>+</sup>",
                    "H<sub>3</sub>O<sup>+</sup>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The Gilman reagent.</strong></p>"
                    "<p>This is the payoff of comparing 21.48 and 21.49. A lithium "
                    "diorganocopper is tuned to be just reactive enough for an "
                    "<strong>acid chloride</strong>. An ester sits well below an acid chloride in "
                    "reactivity &mdash; its leaving group, methoxide, is a much stronger base "
                    "than chloride, and the oxygen lone pair donates into the carbonyl, making "
                    "it less electrophilic &mdash; so the Gilman reagent simply does not touch "
                    "it.</p>"
                    "<p><strong>What the other six reagents do to methyl propanoate:</strong></p>"
                    "<ul>"
                    "<li><strong>(b) LiAlH<sub>4</sub></strong> &mdash; reduces it to "
                    "<strong>1-propanol</strong> (plus methanol). LiAlH<sub>4</sub> is powerful "
                    "enough for any acyl derivative.</li>"
                    "<li><strong>(c) CH<sub>3</sub>MgBr</strong> &mdash; adds twice, giving the "
                    "tertiary alcohol <strong>2-methylbutan-2-ol</strong>.</li>"
                    "<li><strong>(d) H<sub>3</sub>O<sup>+</sup></strong> &mdash; hydrolysis to "
                    "<strong>propanoic acid</strong> and methanol, the reaction of Problem "
                    "21.33(a).</li>"
                    "<li><strong>(e) Cyclohexanol</strong> &mdash; transesterification to "
                    "cyclohexyl propanoate, but only with an acid or alkoxide catalyst and only "
                    "as an equilibrium.</li>"
                    "<li><strong>(f) Aniline</strong> &mdash; slow aminolysis to "
                    "N-phenylpropanamide. It works because the amide product is more stable than "
                    "the ester, but aniline is a weak nucleophile and it needs heat.</li>"
                    "<li><strong>(g) Acetate</strong> &mdash; no reaction. A carboxylate is too "
                    "weak a nucleophile for an ester, and it would be trading a stronger base "
                    "for a weaker one in the wrong direction.</li>"
                    "</ul>"
                    "<p>The pattern worth carrying forward: the reactivity order is acid "
                    "chloride &gt; anhydride &gt; ester &gt; amide, and a nucleophile can "
                    "generally convert a derivative into any one <em>below</em> it, but not "
                    "above.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.50
            {
                "title": "HW 21.50 - Reducing an amide",
                "source": "McMurry 10e, Problem 21.50(b)",
                "stem": ("<p>Problem 21.50 asks you to answer Problem 21.48 once more, this time "
                         "for <strong>propanamide</strong>.</p>"
                         "<p>What is the product with <strong>LiAlH<sub>4</sub>, then "
                         "H<sub>3</sub>O<sup>+</sup></strong>?</p>"),
                "scheme": [mol(PROPANAMIDE), arrow(["1. LiAlH_4", "2. H_3O^+"]), QMARK],
                "scheme_alt": "Propanamide treated with lithium aluminum hydride, then "
                              "aqueous acid.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Propylamine",
                    "1-Propanol",
                    "Propanoic acid",
                    "Propanal",
                ],
                "choice_mols": [
                    ([mol(PROPYLAMINE)], "Propylamine, a primary amine"),
                    ([mol(PROPANOL)], "1-Propanol"),
                    ([mol(PROPANOIC)], "Propanoic acid"),
                    ([mol("CCC=O")], "Propanal"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Propylamine &mdash; an amine, not an alcohol.</strong></p>"
                    "<p>This is the one reduction that breaks the pattern, and it is worth "
                    "knowing why. With every other acyl derivative, LiAlH<sub>4</sub> gives an "
                    "alcohol: hydride adds, the tetrahedral intermediate expels the leaving "
                    "group as an <em>anion</em>, and the resulting aldehyde is reduced "
                    "again.</p>"
                    "<p>An amide cannot do that, because expelling &minus;NH<sub>2</sub> would "
                    "mean losing an extremely strong base. Instead, after hydride adds, the "
                    "aluminum coordinates the alkoxide oxygen and it is the <strong>oxygen "
                    "that leaves</strong>, giving an iminium ion. A second hydride adds to that "
                    "iminium, and the nitrogen stays put. The C&ndash;N bond survives the whole "
                    "sequence and the carbonyl carbon ends up as a CH<sub>2</sub>.</p>"
                    "<p>So LiAlH<sub>4</sub> reduces RCONH<sub>2</sub> to "
                    "RCH<sub>2</sub>NH<sub>2</sub> &mdash; a standard way to make amines, and "
                    "exactly the transformation used on nitriles in Problem 20.45(b).</p>"
                    "<p><strong>The other reagents against propanamide</strong>, the least "
                    "reactive acyl derivative of them all:</p>"
                    "<ul>"
                    "<li><strong>(a) Li(Ph)<sub>2</sub>Cu</strong>, <strong>(e) "
                    "cyclohexanol</strong>, <strong>(f) aniline</strong>, "
                    "<strong>(g) acetate</strong> &mdash; no reaction. None is reactive enough, "
                    "and each would have to displace &minus;NH<sub>2</sub>, running "
                    "<em>up</em> the reactivity series.</li>"
                    "<li><strong>(c) CH<sub>3</sub>MgBr</strong> &mdash; no useful reaction: the "
                    "Grignard reagent is quenched as a base by the amide N&ndash;H protons, "
                    "giving methane.</li>"
                    "<li><strong>(d) H<sub>3</sub>O<sup>+</sup></strong> &mdash; hydrolysis to "
                    "propanoic acid and NH<sub>4</sub><sup>+</sup>, but it takes prolonged "
                    "heating in strong acid. Amides are the most stable acyl derivative, which "
                    "is precisely why proteins survive in water.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 21.51
            {
                "title": "HW 21.51 - Excess Grignard reagent with dimethyl carbonate",
                "source": "McMurry 10e, Problem 21.51",
                "stem": ("<p>Problem 21.51 asks what product you would expect from the Grignard "
                         "reaction of an <strong>excess</strong> of phenylmagnesium bromide with "
                         "<strong>dimethyl carbonate</strong>, "
                         "CH<sub>3</sub>OCO<sub>2</sub>CH<sub>3</sub>.</p>"),
                "scheme": [mol(DIMETHYL_CARBONATE), PLUS, txt("excess PhMgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": "Dimethyl carbonate with excess phenylmagnesium bromide, then "
                              "aqueous acid.",
                "choice_mol_size": BIG,
                "choices": [
                    "Triphenylmethanol",
                    "Benzophenone",
                    "Methyl benzoate",
                    "Benzoic acid",
                ],
                "choice_mols": [
                    ([mol(TRIPHENYLMETHANOL)], "Triphenylmethanol"),
                    ([mol(BENZOPHENONE)], "Benzophenone"),
                    ([mol(METHYL_BENZOATE)], "Methyl benzoate"),
                    ([mol(BENZOIC)], "Benzoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Triphenylmethanol &mdash; three phenyl groups add.</strong></p>"
                    "<p>Dimethyl carbonate is unusual in having <strong>two</strong> leaving "
                    "groups on the same carbonyl carbon, so the substitution step can happen "
                    "twice before the addition step ends the sequence:</p>"
                    "<ol>"
                    "<li>Phenyl adds; the tetrahedral intermediate expels methoxide, giving "
                    "<strong>methyl benzoate</strong> &mdash; an ester.</li>"
                    "<li>Phenyl adds again; that intermediate expels the second methoxide, "
                    "giving <strong>benzophenone</strong> &mdash; a ketone.</li>"
                    "<li>Phenyl adds a third time. Now there is no leaving group left, so the "
                    "alkoxide persists and H<sub>3</sub>O<sup>+</sup> protonates it to "
                    "<strong>triphenylmethanol</strong>.</li>"
                    "</ol>"
                    "<p>Methyl benzoate and benzophenone are both real intermediates, and both "
                    "are listed among the choices for that reason &mdash; but each is "
                    "<em>more</em> electrophilic than the compound it came from, so neither "
                    "survives while Grignard reagent remains. That is what the word "
                    "<strong>excess</strong> in the problem is signalling.</p>"
                    "<p>The same logic explains why an ester takes two additions (Problem 21.34) "
                    "while a ketone takes only one: count the leaving groups on the carbonyl "
                    "carbon, add one final addition, and that is the number of R groups you "
                    "end up with. It also makes this a genuinely useful preparation of "
                    "symmetrical triaryl and trialkyl carbinols.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.53
            {
                "title": "HW 21.53 - Partial reduction of an ester with DIBAH",
                "source": "McMurry 10e, Problem 21.53(b)",
                "stem": ("<p>Problem 21.53 asks you to predict the products of eight "
                         "reactions.</p><p>What is the product of part (b)?</p>"),
                "scheme": [mol(METHYL_4ME_PENTANOATE),
                           arrow(["1. DIBAH", "2. H_3O^+"]), QMARK],
                "scheme_alt": "Methyl 4-methylpentanoate treated with DIBAH, then aqueous acid.",
                "choice_mol_size": WIDE,
                "choices": [
                    "4-Methylpentanal",
                    "4-Methylpentan-1-ol",
                    "4-Methylpentanoic acid",
                    "2-Methylpentan-2-ol",
                ],
                "choice_mols": [
                    ([mol(ME4_PENTANAL)], "4-Methylpentanal, an aldehyde"),
                    ([mol(ME4_PENTANOL)], "4-Methylpentan-1-ol, a primary alcohol"),
                    ([mol(ME4_PENTANOIC)], "4-Methylpentanoic acid"),
                    ([mol("CCCC(C)(C)O")], "2-Methylpentan-2-ol, a tertiary alcohol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>4-Methylpentanal &mdash; DIBAH stops at the aldehyde.</strong></p>"
                    "<p>DIBAH (diisobutylaluminum hydride) delivers a single hydride, and when "
                    "used at low temperature (typically &minus;78 &deg;C) the tetrahedral "
                    "intermediate is stable enough to survive until workup. Only then does it "
                    "collapse and expel methoxide &mdash; at which point no reducing agent "
                    "remains to touch the aldehyde. LiAlH<sub>4</sub>, by contrast, would push "
                    "straight through to the primary alcohol.</p>"
                    "<p>This is the standard way to get an aldehyde from an ester, and it is the "
                    "same trick as using a Gilman reagent to stop at a ketone (Problem "
                    "21.48): choose a reagent that cannot attack the product.</p>"
                    "<p><strong>The other parts of Problem 21.53:</strong></p>"
                    "<ul>"
                    "<li><strong>(a)</strong> Ethyl cyclohexanecarboxylate + "
                    "CH<sub>3</sub>CH<sub>2</sub>MgBr, then H<sub>3</sub>O<sup>+</sup> &mdash; "
                    "two additions give the tertiary alcohol 3-cyclohexylpentan-3-ol.</li>"
                    "<li><strong>(c)</strong> Cyclopentanecarbonyl chloride + "
                    "CH<sub>3</sub>NH<sub>2</sub> &mdash; "
                    "N-methylcyclopentanecarboxamide.</li>"
                    "<li><strong>(d)</strong> 2-Methylcyclohexanecarboxylic acid + "
                    "CH<sub>3</sub>OH/H<sub>2</sub>SO<sub>4</sub> &mdash; Fischer esterification "
                    "to the methyl ester. No bond to the stereocenters is broken, so the "
                    "stereochemistry shown is retained.</li>"
                    "<li><strong>(e)</strong> Methyl 3-methylpent-4-enoate + "
                    "LiAlH<sub>4</sub> &mdash; the primary alcohol; the C=C is untouched, since "
                    "hydride reagents do not reduce isolated alkenes.</li>"
                    "<li><strong>(f)</strong> Cyclohexanol + acetic anhydride/pyridine &mdash; "
                    "cyclohexyl acetate.</li>"
                    "<li><strong>(g)</strong> 2-Methylbenzamide + LiAlH<sub>4</sub> &mdash; the "
                    "<em>amine</em> (2-methylphenyl)methanamine, for the reason set out in "
                    "Problem 21.50.</li>"
                    "<li><strong>(h)</strong> (2-Bromophenyl)acetic acid + SOCl<sub>2</sub> "
                    "&mdash; the acid chloride. The aryl C&ndash;Br bond is inert to "
                    "SOCl<sub>2</sub>.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 21.54
            {
                "title": "HW 21.54 - Saponification rates of alkyl acetates",
                "source": "McMurry 10e, Problem 21.54",
                "stem": ("<p>Problem 21.54: the following reactivity order is found for the "
                         "saponification of alkyl acetates by aqueous NaOH, and you are asked to "
                         "explain it.</p>"
                         "<p style='text-align:center'>CH<sub>3</sub>CO<sub>2</sub>CH<sub>3</sub> "
                         "&gt; CH<sub>3</sub>CO<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub> &gt; "
                         "CH<sub>3</sub>CO<sub>2</sub>CH(CH<sub>3</sub>)<sub>2</sub> &gt; "
                         "CH<sub>3</sub>CO<sub>2</sub>C(CH<sub>3</sub>)<sub>3</sub></p>"
                         "<p>What explains the trend?</p>"),
                "choices": [
                    "The alkyl group grows bulkier along the series, crowding hydroxide's "
                    "approach to the carbonyl and destabilizing the tetrahedral intermediate",

                    "The alkoxide leaving groups become progressively stronger bases, so they "
                    "are expelled more slowly",

                    "The alkyl groups donate electron density inductively, making the carbonyl "
                    "carbon progressively less electrophilic",

                    "The larger esters are less soluble in water, so less of the ester is "
                    "available to react",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Steric hindrance at the carbonyl.</strong></p>"
                    "<p>The acyl half of every one of these esters is identical &mdash; all four "
                    "are acetates. Only the alkoxy group changes, from methyl to ethyl to "
                    "isopropyl to <em>tert</em>-butyl, and it grows bulkier at every step.</p>"
                    "<p>The rate-determining step is hydroxide's addition to the carbonyl "
                    "carbon, which converts it from <strong>trigonal planar (sp<sup>2</sup>) to "
                    "tetrahedral (sp<sup>3</sup>)</strong>. That rehybridization brings the "
                    "substituents closer together, so a bulky neighbour raises the energy of the "
                    "transition state and of the intermediate itself. The bulkier the group, the "
                    "slower the addition &mdash; exactly the order observed.</p>"
                    "<p><strong>Why the alternatives fail.</strong> The alkoxides are all "
                    "comparably basic; those small differences run the wrong way and are far too "
                    "minor to span this range. Inductive donation from an alkyl group is real "
                    "but weak, and it would be transmitted through an intervening oxygen, "
                    "damping it further. And solubility governs how much dissolves, not the "
                    "intrinsic rate of the dissolved material.</p>"
                    "<p>This is the same steric argument as the pivalic mixed anhydride in "
                    "Problem 21.35 and the failed Fischer esterification in Problem 21.55 "
                    "&mdash; three different observations, one underlying cause. It is also why "
                    "<em>tert</em>-butyl esters make useful protecting groups: they resist the "
                    "basic hydrolysis that removes a methyl ester.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.55
            {
                "title": "HW 21.55 - Why 2,4,6-trimethylbenzoic acid resists esterification",
                "source": "McMurry 10e, Problem 21.55",
                "stem": ("<p>Problem 21.55: attempted Fischer esterification of "
                         "<strong>2,4,6-trimethylbenzoic acid</strong> with methanol and HCl is "
                         "unsuccessful &mdash; no ester is obtained and the acid is recovered "
                         "unchanged. You are asked to explain, and to suggest an alternative "
                         "method of esterification.</p>"
                         "<p>Which explanation and remedy are correct?</p>"),
                "scheme": [mol(TRIMETHYLBENZOIC), arrow(["CH_3OH", "HCl"]),
                           txt("no reaction", 15)],
                "scheme_alt": "2,4,6-Trimethylbenzoic acid with methanol and hydrogen chloride, "
                              "giving no reaction.",
                "choices": [
                    "The two ortho methyls block methanol from adding to the carbonyl; convert "
                    "the acid to its acid chloride with SOCl<sub>2</sub> first, then add "
                    "methanol",

                    "The methyl groups make the ring too electron-rich to protonate; use a "
                    "stronger acid such as H<sub>2</sub>SO<sub>4</sub>",

                    "The acid exists entirely as a hydrogen-bonded dimer; run the reaction more "
                    "dilute to break the dimer up",

                    "The carboxyl group is twisted out of the ring plane and loses conjugation; "
                    "heat the reaction to restore it",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The ortho methyls block the approach &mdash; go through the acid "
                    "chloride instead.</strong></p>"
                    "<p>Fischer esterification proceeds by addition of methanol to the "
                    "protonated carbonyl, forming a <strong>tetrahedral intermediate</strong>. "
                    "That intermediate is the problem. Building it means putting four groups "
                    "around a carbon that sits directly between two <em>ortho</em> methyl "
                    "groups, and there is simply not room. Every step of Fischer esterification "
                    "is an equilibrium, so a blocked step means the starting acid is recovered "
                    "unchanged rather than converted to something else.</p>"
                    "<p>Note that the methyl at C4 is irrelevant &mdash; it is the two flanking "
                    "the carboxyl that matter.</p>"
                    "<p><strong>The remedy</strong> is to make the acyl carbon reactive enough "
                    "that a poor approach still succeeds: treat the acid with "
                    "SOCl<sub>2</sub> to give <strong>2,4,6-trimethylbenzoyl chloride</strong>, "
                    "then add methanol. An acid chloride is far more electrophilic, and its "
                    "chloride is a far better leaving group, so the substitution goes even in a "
                    "crowded setting. (Diazomethane, CH<sub>2</sub>N<sub>2</sub>, is another "
                    "answer: it methylates the carboxylate oxygen directly by "
                    "S<sub>N</sub>2, so the hindered carbonyl carbon is never attacked at "
                    "all.)</p>"
                    "<p><strong>Why the alternatives fail.</strong> Protonation of the carbonyl "
                    "is not the difficulty &mdash; if anything, electron-donating methyls make "
                    "the carbonyl oxygen <em>more</em> basic. All carboxylic acids dimerize in "
                    "nonpolar media, and it does not stop the vast majority of them from being "
                    "esterified. And loss of conjugation would, if anything, make the carbonyl "
                    "<em>more</em> reactive, not less.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.58
            {
                "title": "HW 21.58 - Transesterification of ethyl benzoate",
                "source": "McMurry 10e, Problem 21.58",
                "stem": ("<p>Problem 21.58: when <strong>ethyl benzoate</strong> is heated in "
                         "<strong>methanol</strong> containing a small amount of HCl, "
                         "<strong>methyl benzoate</strong> is formed. You are asked to propose a "
                         "mechanism.</p>"
                         "<p>Which statement about this reaction is correct?</p>"),
                "scheme": [mol(ETHYL_BENZOATE), arrow(["CH_3OH", "HCl catalyst"]),
                           mol(METHYL_BENZOATE)],
                "scheme_alt": "Ethyl benzoate heated in methanol with catalytic hydrogen "
                              "chloride to give methyl benzoate.",
                "choices": [
                    "Methanol adds to the protonated carbonyl and ethanol is expelled from the "
                    "tetrahedral intermediate; the reaction is an equilibrium driven by using "
                    "methanol as the solvent",

                    "Methanol attacks the ethyl group in an S<sub>N</sub>2 reaction, displacing "
                    "the benzoate ion",

                    "The ester is first hydrolyzed to benzoic acid by trace water, which is then "
                    "re-esterified",

                    "HCl converts the ester to benzoyl chloride, which methanol then attacks",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Nucleophilic acyl substitution, driven by mass "
                    "action.</strong></p>"
                    "<p>Transesterification is the same mechanism as acid-catalyzed ester "
                    "hydrolysis (Problem 21.33), with methanol in the role that water plays "
                    "there:</p>"
                    "<ol>"
                    "<li>HCl protonates the carbonyl oxygen, activating the carbonyl "
                    "carbon.</li>"
                    "<li>Methanol adds to it, giving a tetrahedral intermediate.</li>"
                    "<li>Proton transfer converts the ethoxy group into "
                    "&ndash;<sup>+</sup>OHEt, a good leaving group.</li>"
                    "<li>The carbonyl re-forms as ethanol departs; loss of a proton regenerates "
                    "the catalyst and gives methyl benzoate.</li>"
                    "</ol>"
                    "<p><strong>What drives it.</strong> Ethyl benzoate and methyl benzoate are "
                    "of very similar stability, so the equilibrium constant is close to 1 and "
                    "nothing about the products themselves favors the outcome. The reaction is "
                    "pushed entirely by <strong>Le Ch&acirc;telier's principle</strong>: "
                    "methanol is the solvent and therefore present in enormous excess. Running "
                    "the same reaction in ethanol would convert methyl benzoate back to ethyl "
                    "benzoate just as readily.</p>"
                    "<p><strong>Why the alternatives fail.</strong> S<sub>N</sub>2 attack at the "
                    "ethyl carbon does happen for some esters under forcing conditions, but it "
                    "is not the pathway here and it would give an ether plus a carboxylate, not "
                    "a new ester. A hydrolysis&ndash;re-esterification detour is unnecessary and "
                    "cannot be the main route when the reaction is run in dry methanol. And HCl "
                    "does not convert esters to acid chlorides &mdash; that would run backwards "
                    "up the reactivity series.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch21_HW.md",
              preview_name="PREVIEW_U26_Ch21_HW.html",
              heading="CHEM 8C U26 — Chapter 21 HW bank")
