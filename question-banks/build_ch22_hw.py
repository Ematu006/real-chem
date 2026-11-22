#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 22 -- alpha-substitution HOMEWORK banks.

Two banks, one Canvas multiple-choice question per assigned textbook problem:

  Tautomerization and Enolates HW   22.20, 22.26, 22.27, 22.37, 22.39, 22.40,
                                    22.41, 22.50, 22.51, 22.52, 22.53, 22.59
  Halogenation and Alkylation HW    22.21, 22.22, 22.23, 22.25, 22.42, 22.43,
                                    22.44, 22.45, 22.46, 22.47, 22.54, 22.58,
                                    22.60

Each item asks what the textbook problem itself asks, using that problem's own
substrates, reagents and drawn structures. Where a problem has several parts,
the item is built on the part carrying its central idea and the feedback walks
through the remaining parts.

Several of these problems are "explain" or "propose a mechanism" problems with
no product to draw. Those become items about the reasoning step the problem is
really testing -- which intermediate, which orbital, which carbon -- rather
than being reworded into product-prediction questions they are not.

Question data only; packaging lives in qtipack.py.

    python3 build_ch22_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch22_HW")

PAIR = (165, 140)
WIDE = (210, 150)

# --- tautomers / enolates --------------------------------------------------
PINACOLONE = "CC(=O)C(C)(C)C"              # 3,3-dimethyl-2-butanone
PINACOLONE_ENOL = "C=C(O)C(C)(C)C"
BUTEN2OL = "CC(O)=CC"                      # 2-buten-2-ol, the enol of 22.20(a)
BUTANONE = "CCC(C)=O"
CYCLOHEX3ENONE = "O=C1CC=CCC1"             # beta,gamma
CYCLOHEX2ENONE = "O=C1C=CCCC1"             # alpha,beta
ME2_CYCLOPENTENONE = "CC1=CCCC1=O"         # 2-methyl-2-cyclopentenone
ME5_CYCLOPENTENONE = "CC1CC=CC1=O"         # 5-methyl-2-cyclopentenone
HYDROXY_YNONE = "OCCC(=O)C#CC"             # 22.37(c)
ACAC = "CC(=O)CC(C)=O"                     # pentane-2,4-dione
PHENYL_BUTENONE = "O=C(/C=C/C)c1ccccc1"    # 22.40 substrate
PHENYL_PROPENONE = "O=C(C=C)c1ccccc1"      # 22.41 substrate
CYCLOHEXANONE = "O=C1CCCCC1"
R_2ME_CYCLOHEXANONE = "C[C@H]1CCCCC1=O"
ME3_CYCLOHEXANONE = "CC1CCCC(=O)C1"
PHENYLPROPANOIC = "CC(c1ccccc1)C(=O)O"
BR_PHENYLPROPANOIC = "CC(Br)(c1ccccc1)C(=O)O"

# --- halogenation / alkylation (Ch. 22 HW bank 2) --------------------------
BUTANAL = "CCCC=O"
BROMOBUTANAL = "CCC(Br)C=O"
METHYL_PROPANOATE_ = "CCC(=O)OC"
METHYL_2ME_BUTANOATE = "CCC(C)C(=O)OC"
ACETOPHENONE = "CC(=O)c1ccccc1"
BENZOIC_ = "OC(=O)c1ccccc1"
DIETHYL_MALONATE = "CCOC(=O)CC(=O)OCC"
DIMETHYLPENTANONE = "CC(=O)CC(C)(C)C"
ETHYLPENTANONE = "CCC(CC)C(C)=O"
CYCLOBUTANE_ACID = "OC(=O)C1CCC1"
KETOESTER = "COC(=O)C1CCCCC1=O"
ME2_CYCLOHEXANONE = "CC1CCCCC1=O"
DIME_CYCLOHEXANONE = "CC1CCCC(C)C1=O"
DIETHYL_ME_MALONATE = "CCOC(=O)C(C)C(=O)OCC"
PHENYLPROPANOIC_ = "CC(c1ccccc1)C(=O)O"
CYCLOHEXANONE_ = "O=C1CCCCC1"
SELENO_KETONE = "O=C1CCCCC1[Se]c1ccccc1"


BANKS = [
    {
        "id": "bank_enols_tautomers_hw",
        "zip_name": "CHEM8C_U26_Ch22_1_EnolsTautomers_HW.zip",
        "title": "CHEM 8C U26 HW - Tautomerization and Enolates (Ch. 22)",
        "description": "Homework bank: one item per assigned problem -- 22.20, 22.26, 22.27, "
                       "22.37, 22.39, 22.40, 22.41, 22.50, 22.51, 22.52, 22.53, 22.59.",
        "questions": [
            # ---------------------------------------------------------- 22.20
            {
                "title": "HW 22.20 - Drawing the enol tautomer",
                "source": "McMurry 10e, Problem 22.20(b)",
                "stem": ("<p>Problem 22.20 asks you to draw the corresponding keto or enol "
                         "tautomer for each molecule shown.</p>"
                         "<p>What is the enol tautomer in part (b)?</p>"),
                "scheme": [mol(PINACOLONE), arrow(["OH^− catalyst"], ["H_2O"]), QMARK],
                "scheme_alt": "3,3-Dimethyl-2-butanone with catalytic hydroxide in water.",
                "choice_mol_size": PAIR,
                "choices": [
                    "3,3-Dimethyl-1-buten-2-ol",
                    "2,3-Dimethyl-2-butene",
                    "3,3-Dimethyl-2-butanol",
                    "2,3-Dimethyl-2-butanol",
                ],
                "choice_mols": [
                    ([mol(PINACOLONE_ENOL)],
                     "3,3-Dimethyl-1-buten-2-ol, an enol with the OH on the double bond"),
                    ([mol("CC(C)=C(C)C")], "2,3-Dimethyl-2-butene, an alkene with no oxygen"),
                    ([mol("CC(O)C(C)(C)C")], "3,3-Dimethyl-2-butanol, a saturated alcohol"),
                    ([mol("CC(C)(O)C(C)C")], "2,3-Dimethyl-2-butanol, a tertiary alcohol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The C=C must go between the carbonyl carbon and an "
                    "&alpha; carbon.</strong></p>"
                    "<p>Enolization moves an &alpha; hydrogen to the carbonyl oxygen and puts a "
                    "double bond where that hydrogen came from. So an enol always has "
                    "<strong>&ndash;OH directly attached to a C=C</strong> &mdash; that is what "
                    "the name says: <em>en</em> + <em>ol</em>. Two of the distractors are "
                    "saturated alcohols, which are reduction products, not tautomers; the alkene "
                    "has lost the oxygen altogether.</p>"
                    "<p><strong>Only one direction is available here.</strong> This ketone has "
                    "two groups on the carbonyl: a methyl and a <em>tert</em>-butyl. The "
                    "<em>tert</em>-butyl carbon has <strong>no hydrogens at all</strong>, so it "
                    "cannot become part of a C=C. Every enol of this compound must therefore "
                    "form toward the methyl side, giving the terminal enol "
                    "CH<sub>2</sub>=C(OH)C(CH<sub>3</sub>)<sub>3</sub>.</p>"
                    "<p><strong>Part (a)</strong> runs the other way: you are given the enol "
                    "2-buten-2-ol and asked for the keto form. Move the O&ndash;H hydrogen to "
                    "the far end of the C=C and collapse the double bond onto oxygen, giving "
                    "<strong>2-butanone</strong>.</p>"
                    "<p>Remember that these are <em>tautomers</em> &mdash; constitutional isomers "
                    "differing in the position of a hydrogen and a double bond &mdash; not "
                    "resonance forms. Atoms move, so a double-headed resonance arrow would be "
                    "wrong. At equilibrium the keto form dominates for simple ketones, typically "
                    "by more than 99.9%.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.26
            {
                "title": "HW 22.26 - Acid-catalyzed conjugation of an unsaturated ketone",
                "source": "McMurry 10e, Problem 22.26",
                "stem": ("<p>Problem 22.26: nonconjugated &beta;,&gamma;-unsaturated ketones "
                         "such as 3-cyclohexenone are in an acid-catalyzed equilibrium with "
                         "their conjugated &alpha;,&beta;-unsaturated isomers. You are asked to "
                         "propose a mechanism for the isomerization.</p>"
                         "<p>Which sequence is correct?</p>"),
                "scheme": [mol(CYCLOHEX3ENONE), arrow(["H_3O^+"]), mol(CYCLOHEX2ENONE)],
                "scheme_alt": "3-Cyclohexenone isomerizing to 2-cyclohexenone in aqueous acid.",
                "choices": [
                    "Protonate the carbonyl oxygen, lose the &alpha; hydrogen to give a "
                    "conjugated dienol, then reprotonate at the &gamma; carbon and lose the "
                    "O&ndash;H proton",

                    "Protonate the C=C to give a carbocation, then eliminate a proton from the "
                    "other side of that cation",

                    "Add water across the C=C, then dehydrate in the opposite direction",

                    "Remove the &alpha; hydrogen with water to give an enolate, then reprotonate "
                    "it at oxygen",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>It goes through a dienol.</strong></p>"
                    "<p>Under acid catalysis the substrate is protonated first and the "
                    "intermediate is neutral (an enol), never an anion &mdash; an enolate cannot "
                    "exist in acidic solution, which rules out the last option.</p>"
                    "<ol>"
                    "<li><strong>Protonate the carbonyl oxygen.</strong> This makes the "
                    "&alpha; hydrogens far more acidic.</li>"
                    "<li><strong>Lose that &alpha; hydrogen</strong> to water. The result is a "
                    "<strong>dienol</strong> in which the new C=C and the existing "
                    "&beta;,&gamma; C=C are conjugated with each other. This is the pivotal "
                    "intermediate: it is symmetric in the sense that it can collapse in either "
                    "direction.</li>"
                    "<li><strong>Reprotonate at the &gamma; carbon</strong> rather than back at "
                    "&alpha;, then lose the O&ndash;H proton to restore the C=O.</li>"
                    "</ol>"
                    "<p>The double bond has effectively walked one position, and it did so "
                    "without ever breaking the C&ndash;C skeleton.</p>"
                    "<p><strong>Why the conjugated isomer wins.</strong> Both are enol-accessible "
                    "and the process is fully reversible, so the equilibrium simply settles on "
                    "the more stable compound. In the &alpha;,&beta; isomer the C=C and the C=O "
                    "are conjugated, and that overlap is worth roughly 17&ndash;20 kJ/mol. "
                    "Protonating the alkene directly (the second option) would give a "
                    "<em>carbocation</em> next to an electron-poor carbonyl &mdash; a badly "
                    "destabilized intermediate and not the path taken.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.27
            {
                "title": "HW 22.27 - Base-catalyzed isomerization of a cyclopentenone",
                "source": "McMurry 10e, Problem 22.27",
                "stem": ("<p>Problem 22.27: 2-substituted 2-cyclopentenones can be "
                         "interconverted with 5-substituted 2-cyclopentenones under basic "
                         "conditions. You are asked to propose a mechanism for this "
                         "isomerization.</p>"
                         "<p>What intermediate makes the interconversion possible?</p>"),
                "scheme": [mol(ME2_CYCLOPENTENONE), arrow(["−OH"]), mol(ME5_CYCLOPENTENONE)],
                "scheme_alt": "2-Methyl-2-cyclopentenone equilibrating with "
                              "5-methyl-2-cyclopentenone under base.",
                "choices": [
                    "An extended enolate in which the negative charge is delocalized over the "
                    "&alpha; carbon, the &gamma; carbon, and the oxygen",

                    "A carbocation formed by loss of hydroxide from the ring",

                    "A cyclopropane-containing intermediate formed by intramolecular attack",

                    "A dianion produced by removing hydrogens from both &alpha; positions",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>One delocalized anion, protonated at either end.</strong></p>"
                    "<p>Removing a hydrogen from the carbon <em>next to</em> the C=C of a "
                    "conjugated enone does not give an ordinary enolate. Because that carbon is "
                    "allylic to the C=C, which is itself conjugated to the C=O, the resulting "
                    "anion is delocalized across the whole system: the charge appears at the "
                    "&alpha; carbon, at the &gamma; carbon, and on oxygen. This is an "
                    "<strong>extended (vinylogous) enolate</strong> &mdash; the same species "
                    "Problem 22.40 asks about.</p>"
                    "<p>Once formed, it can be reprotonated at <em>either</em> carbon terminus. "
                    "Protonation at one end returns the 2-substituted isomer; protonation at the "
                    "other gives the 5-substituted one. Because every step is reversible, base "
                    "simply shuttles the two isomers back and forth until they reach "
                    "equilibrium.</p>"
                    "<p><strong>Why the alternatives fail.</strong> Hydroxide is a nucleophile "
                    "and a base, not a leaving group being expelled from a ring, so no "
                    "carbocation forms &mdash; and a cation would be badly destabilized next to "
                    "the carbonyl anyway. Nothing here creates a new C&ndash;C bond, so no "
                    "cyclopropane. And a dianion would require a second deprotonation of an "
                    "already-negative species, which catalytic hydroxide cannot accomplish.</p>"
                    "<p><strong>A companion problem worth noting:</strong> 22.55 asks why the "
                    "analogous isomerization is <em>not</em> seen for 2-substituted "
                    "2-cyclohexenones. In the six-membered case the 2-substituted isomer is "
                    "already the more stable of the two, so the equilibrium never moves "
                    "detectably.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.37
            {
                "title": "HW 22.37 - Identifying the acidic hydrogens",
                "source": "McMurry 10e, Problem 22.37(c)",
                "stem": ("<p>Problem 22.37 asks you to identify all the acidic hydrogens "
                         "(p<em>K</em><sub>a</sub> &lt; 25) in six molecules.</p>"
                         "<p>Which hydrogens in part (c) qualify?</p>"),
                "scheme": [mol(HYDROXY_YNONE)],
                "scheme_alt": "1-Hydroxy-4-hexyn-3-one: a primary alcohol, a CH2 next to a "
                              "ketone, and a methyl on the far side of a triple bond.",
                "choices": [
                    "The O&ndash;H hydrogen and the two hydrogens on the CH<sub>2</sub> next to "
                    "the C=O",

                    "Only the two hydrogens on the CH<sub>2</sub> next to the C=O",

                    "Only the O&ndash;H hydrogen",

                    "The O&ndash;H hydrogen and the three hydrogens of the CH<sub>3</sub> on the "
                    "triple bond",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Both &mdash; and the alcohol is the one people "
                    "forget.</strong></p>"
                    "<p>The cutoff in this problem is p<em>K</em><sub>a</sub> &lt; 25, which is "
                    "deliberately set to catch more than just &alpha; hydrogens:</p>"
                    "<ul>"
                    "<li><strong>The O&ndash;H of the alcohol</strong>, "
                    "p<em>K</em><sub>a</sub> &asymp; 16. Comfortably under 25. It is easy to "
                    "scan a molecule for &alpha; carbons and overlook the hydroxyl "
                    "entirely.</li>"
                    "<li><strong>The CH<sub>2</sub> adjacent to the carbonyl</strong>, "
                    "p<em>K</em><sub>a</sub> &asymp; 20. Deprotonating it gives an enolate whose "
                    "charge is delocalized onto the electronegative carbonyl oxygen, which is "
                    "what makes &alpha; hydrogens acidic at all.</li>"
                    "</ul>"
                    "<p><strong>The methyl group is the trap.</strong> It sits on the far side "
                    "of the C&#8801;C triple bond, so it is <em>propargylic</em>, not "
                    "&alpha; to anything. There is no way to delocalize a negative charge from "
                    "there onto the carbonyl oxygen, and its p<em>K</em><sub>a</sub> stays far "
                    "above 25. Proximity on the page is not the test &mdash; what matters is "
                    "whether the resulting anion can be stabilized by resonance.</p>"
                    "<p><strong>Across the rest of Problem 22.37:</strong> the doubly activated "
                    "CH<sub>2</sub> of the 1,3-diketone in part (b) is the standout at "
                    "p<em>K</em><sub>a</sub> &asymp; 5, since its anion is shared between "
                    "<em>two</em> carbonyls; part (d) turns on the CH<sub>2</sub> next to the "
                    "nitrile, which stabilizes a carbanion much as a carbonyl does.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.39
            {
                "title": "HW 22.39 - Resonance in a 1,3-diketone anion",
                "source": "McMurry 10e, Problem 22.39(a)",
                "stem": ("<p>Problem 22.39 asks you to write resonance structures for five "
                         "anions. Part (a) is the anion obtained by removing the central "
                         "hydrogen from pentane-2,4-dione.</p>"
                         "<p>Which description of that anion is correct?</p>"),
                "scheme": [mol(ACAC), arrow(["base"]), QMARK],
                "scheme_alt": "Pentane-2,4-dione, whose central CH2 lies between two carbonyls.",
                "choices": [
                    "Three resonance forms: the carbanion plus one enolate form for each of the "
                    "two carbonyl oxygens, so the charge is shared over both oxygens and the "
                    "central carbon",

                    "Two resonance forms, with the charge shared between the central carbon and "
                    "one oxygen only",

                    "A single structure with the charge localized on the central carbon, since "
                    "the two carbonyls cancel",

                    "Three resonance forms in which the charge moves onto the two terminal "
                    "methyl carbons",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The charge is shared by both oxygens.</strong></p>"
                    "<p>Push the carbanion lone pair into the C=O on the left and the charge "
                    "lands on the left oxygen; push it into the C=O on the right and it lands on "
                    "the right oxygen. Together with the carbanion form itself, that is "
                    "<strong>three</strong> contributors.</p>"
                    "<p>The two <em>oxygen</em>-centred forms are the major contributors, because "
                    "oxygen is far better able to carry a negative charge than carbon is. This "
                    "is why the doubly activated position is so acidic: pentane-2,4-dione has "
                    "p<em>K</em><sub>a</sub> &asymp; 9, roughly eleven orders of magnitude more "
                    "acidic than acetone at 19, and acidic enough that an alkoxide base "
                    "deprotonates it essentially completely. That is exactly what makes "
                    "&beta;-keto esters and 1,3-diketones so useful in the alkylation chemistry "
                    "of this chapter.</p>"
                    "<p>Both oxygens participate, so the two carbonyls reinforce each other "
                    "rather than cancelling. And resonance moves &pi; electrons and lone pairs "
                    "only &mdash; it can never place charge on a saturated "
                    "CH<sub>3</sub> carbon, which has no p orbital to accept it.</p>"
                    "<p><strong>The other parts of Problem 22.39</strong> make the same point "
                    "with different stabilizing groups: (b) an extended enolate spread over an "
                    "adjacent C=C, (c) an anion shared between an ester and a nitrile, (d) one "
                    "delocalized into a benzene ring as well as the carbonyl, and (e) the "
                    "heavily stabilized anion of an indane-1,3-dione bearing an ester.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.40
            {
                "title": "HW 22.40 - Why gamma hydrogens are acidic",
                "source": "McMurry 10e, Problem 22.40",
                "stem": ("<p>Problem 22.40: base treatment of the "
                         "&alpha;,&beta;-unsaturated ketone shown yields an anion by removal of "
                         "H<sup>+</sup> from the <strong>&gamma;</strong> carbon. You are asked "
                         "why hydrogens on the &gamma; carbon are acidic.</p>"),
                "scheme": [mol(PHENYL_BUTENONE), arrow(["LDA"]), QMARK],
                "scheme_alt": "An aryl ketone with a carbon-carbon double bond between the "
                              "alpha and beta carbons and a methyl group at the gamma position.",
                "choices": [
                    "The C=C relays the charge, so the &gamma; anion is delocalized through the "
                    "&alpha; carbon and onto the carbonyl oxygen",

                    "The &gamma; carbon is closest to the electronegative oxygen through space",

                    "The &gamma; hydrogens are attached to an sp<sup>2</sup> carbon, and "
                    "sp<sup>2</sup> C&ndash;H bonds are always more acidic",

                    "Removing a &gamma; hydrogen produces an aromatic ring",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Conjugation carries the charge all the way to "
                    "oxygen.</strong></p>"
                    "<p>Acidity is always a statement about the <em>anion</em>: a hydrogen is "
                    "acidic when what is left behind is stabilized. Here the &gamma; carbanion "
                    "sits directly beside the C=C, so its lone pair delocalizes into that "
                    "&pi; bond &mdash; and because the C=C is itself conjugated to the C=O, the "
                    "charge keeps going and ends up on the carbonyl oxygen.</p>"
                    "<p>The resulting <strong>extended (vinylogous) enolate</strong> puts "
                    "negative charge at the &gamma; carbon, at the &alpha; carbon, and on "
                    "oxygen. That last contributor is what does the stabilizing work, since "
                    "oxygen accommodates the charge best.</p>"
                    "<p>The general principle &mdash; often called <em>vinylogy</em> &mdash; is "
                    "that an intervening double bond transmits the electronic effect of a group "
                    "without weakening it much. In practice, this means a conjugated enone has "
                    "<strong>two</strong> acidic sites, &alpha; and &gamma;, and reactions of "
                    "these extended enolates can occur at either carbon.</p>"
                    "<p><strong>Why the alternatives fail.</strong> Through-space proximity does "
                    "not create acidity &mdash; and the &gamma; carbon is in fact the "
                    "<em>farther</em> of the two from oxygen. Hybridization matters in the "
                    "opposite direction here: it is the sp<sup>3</sup> &gamma; hydrogens that "
                    "come off, not the vinylic ones (see Problem 22.41). And no aromatic ring is "
                    "produced &mdash; the phenyl group is a spectator that was aromatic all "
                    "along.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.41
            {
                "title": "HW 22.41 - Why a vinylic alpha hydrogen is not acidic",
                "source": "McMurry 10e, Problem 22.41",
                "stem": ("<p>Problem 22.41: treatment of <strong>1-phenyl-2-propenone</strong> "
                         "with a strong base such as LDA does <em>not</em> yield an anion, even "
                         "though the molecule contains a hydrogen on the carbon next to the "
                         "carbonyl group. You are asked to explain.</p>"),
                "scheme": [mol(PHENYL_PROPENONE), arrow(["LDA"]), txt("no anion", 15)],
                "scheme_alt": "1-Phenyl-2-propenone treated with LDA, giving no anion.",
                "choices": [
                    "That hydrogen is vinylic, on an sp<sup>2</sup> carbon; the resulting lone "
                    "pair would sit in an sp<sup>2</sup> orbital in the molecular plane, "
                    "perpendicular to the &pi; system and unable to overlap with it",

                    "The molecule has no hydrogen on any carbon adjacent to the carbonyl group",

                    "LDA is too bulky to reach the &alpha; position",

                    "The phenyl ring donates electron density that neutralizes the carbonyl",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Geometry, not distance.</strong></p>"
                    "<p>This problem is the counterpart to 22.40, and together they make the "
                    "real point: being adjacent to a carbonyl is <em>not</em> sufficient for "
                    "acidity. What matters is whether the resulting lone pair can <strong>overlap "
                    "with the &pi; system</strong>.</p>"
                    "<p>In 1-phenyl-2-propenone the carbon next to the C=O is part of the "
                    "C=C, so it is sp<sup>2</sup> and its hydrogen is <em>vinylic</em>. Remove "
                    "that hydrogen and the electron pair is left in an sp<sup>2</sup> orbital "
                    "lying in the molecular plane &mdash; pointing sideways, "
                    "<strong>perpendicular</strong> to the p orbitals of the C=O and C=C. "
                    "Perpendicular orbitals do not conjugate, so the anion gets no resonance "
                    "stabilization at all. Vinylic C&ndash;H bonds have "
                    "p<em>K</em><sub>a</sub> &asymp; 44, and even LDA will not touch them.</p>"
                    "<p>Contrast this with a normal &alpha; hydrogen on an sp<sup>3</sup> "
                    "carbon: there the C&ndash;H bond can rotate into alignment with the "
                    "carbonyl p orbitals, the developing lone pair occupies a p orbital parallel "
                    "to the &pi; system, and delocalization onto oxygen follows.</p>"
                    "<p><strong>Why the alternatives fail.</strong> There <em>is</em> a hydrogen "
                    "on the adjacent carbon &mdash; that is precisely what makes the problem "
                    "interesting. Steric bulk is not the issue: LDA deprotonates plenty of "
                    "hindered ketones. And an aryl group cannot switch off a carbonyl; the "
                    "molecule is a perfectly ordinary ketone.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.50
            {
                "title": "HW 22.50 - Counting acidic hydrogens by deuterium exchange",
                "source": "McMurry 10e, Problem 22.50",
                "stem": ("<p>Problem 22.50: one way to count the acidic hydrogens in a molecule "
                         "is to treat it with NaOD in D<sub>2</sub>O and measure the molecular "
                         "weight of the product. Cyclohexanone (MW = 98) gives a product with "
                         "<strong>MW = 102</strong>. You are asked to explain how the method "
                         "works.</p>"
                         "<p>What does MW = 102 tell you?</p>"),
                "scheme": [mol(CYCLOHEXANONE), arrow(["NaOD"], ["D_2O"]), QMARK],
                "scheme_alt": "Cyclohexanone treated with sodium deuteroxide in heavy water.",
                "choices": [
                    "Four hydrogens were replaced by deuterium &mdash; the two &alpha; carbons "
                    "carry two hydrogens each",

                    "Two hydrogens were replaced by deuterium, one on each side of the carbonyl",

                    "Four molecules of D<sub>2</sub>O added across the carbonyl",

                    "All ten hydrogens exchanged, and the mass rose by only 4 because deuterium "
                    "is lighter than expected",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Each exchange adds exactly 1 to the mass.</strong></p>"
                    "<p>Deuterium has mass 2 and protium mass 1, so swapping one H for one D "
                    "raises the molecular weight by one unit. Cyclohexanone is 98; the product "
                    "is 102; the difference is 4, so <strong>four</strong> hydrogens "
                    "exchanged.</p>"
                    "<p>That is exactly the count of &alpha; hydrogens. Cyclohexanone has two "
                    "&alpha; carbons flanking the C=O, each bearing two hydrogens. The other six "
                    "hydrogens sit on &beta; and &gamma; carbons, cannot form a "
                    "resonance-stabilized enolate, and are untouched.</p>"
                    "<p><strong>Why exchange happens at all:</strong> deuteroxide removes an "
                    "&alpha; hydrogen to give the enolate, and when that enolate is reprotonated "
                    "it takes a <strong>deuteron</strong> from the D<sub>2</sub>O solvent, which "
                    "is present in vast excess. Every step is reversible, so the cycle repeats "
                    "until all four positions carry deuterium.</p>"
                    "<p>The technique is a genuinely useful diagnostic: the mass shift counts "
                    "enolizable positions directly. It also underlies the racemization results "
                    "in Problems 22.51&ndash;22.53 &mdash; anything that exchanges is a position "
                    "that has passed through a planar enol or enolate.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.51
            {
                "title": "HW 22.51 - Racemization of (R)-2-methylcyclohexanone",
                "source": "McMurry 10e, Problem 22.51",
                "stem": ("<p>Problem 22.51: when optically active "
                         "<strong>(R)-2-methylcyclohexanone</strong> is treated with either "
                         "aqueous base or aqueous acid, racemization occurs. You are asked to "
                         "explain.</p>"),
                "scheme": [mol(R_2ME_CYCLOHEXANONE), arrow(["−OH or H_3O^+"]),
                           txt("racemic", 15)],
                "scheme_alt": "(R)-2-Methylcyclohexanone racemizing on treatment with acid "
                              "or base.",
                "choices": [
                    "The stereocenter is the &alpha; carbon; enolization makes it "
                    "sp<sup>2</sup> and planar, and the enol is reprotonated equally from "
                    "either face",

                    "Acid and base cleave the ring and reclose it randomly",

                    "The methyl group migrates around the ring until both enantiomers are "
                    "present",

                    "The carbonyl group is reduced and reoxidized, scrambling the "
                    "configuration",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The stereocenter is destroyed and then remade.</strong></p>"
                    "<p>In 2-methylcyclohexanone the stereocenter <em>is</em> the &alpha; carbon "
                    "&mdash; the one bearing the methyl, the hydrogen, and the two ring bonds, "
                    "sitting right next to the C=O. When the compound enolizes, that carbon "
                    "loses its hydrogen and becomes part of the C=C: it is now "
                    "<strong>sp<sup>2</sup> and planar</strong>, and the stereochemical "
                    "information is simply gone.</p>"
                    "<p>The enol (in acid) or enolate (in base) is a flat, achiral intermediate. "
                    "Reprotonation can occur on either face with equal probability, so half the "
                    "molecules come back as (R) and half as (S). Run long enough, the sample "
                    "becomes a 50:50 racemic mixture and its optical rotation falls to zero.</p>"
                    "<p>Note that both acid and base do this, by different intermediates but the "
                    "same geometry: what matters is only that the &alpha; carbon passes through "
                    "a planar state. This is the same enolization that drives the deuterium "
                    "exchange of Problem 22.50 &mdash; racemization and D-exchange are two "
                    "measurements of one process.</p>"
                    "<p><strong>Why the alternatives fail.</strong> Nothing here breaks a "
                    "C&ndash;C bond of the ring, alkyl groups do not migrate around rings under "
                    "these conditions, and no reducing or oxidizing agent is present.</p>"
                    "<p><strong>Problem 22.52</strong> is the deliberate follow-up &mdash; move "
                    "the methyl one carbon farther away and see whether the argument still "
                    "holds.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.52
            {
                "title": "HW 22.52 - Would (S)-3-methylcyclohexanone racemize",
                "source": "McMurry 10e, Problem 22.52",
                "stem": ("<p>Problem 22.52: would you expect optically active "
                         "<strong>(S)-3-methylcyclohexanone</strong> to be racemized on acid or "
                         "base treatment in the same way as 2-methylcyclohexanone "
                         "(Problem 22.51)?</p>"),
                "scheme": [mol(ME3_CYCLOHEXANONE), arrow(["−OH or H_3O^+"]), QMARK],
                "scheme_alt": "3-Methylcyclohexanone treated with acid or base.",
                "choices": [
                    "No &mdash; the stereocenter is the &beta; carbon, which never becomes "
                    "planar during enolization, so the compound stays optically active",

                    "Yes &mdash; any stereocenter in a ketone is racemized by acid or base",

                    "Yes &mdash; but only under basic conditions, since enolates are planar and "
                    "enols are not",

                    "No &mdash; 3-methylcyclohexanone has no &alpha; hydrogens, so it cannot "
                    "enolize at all",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>No. The methyl is one carbon too far away.</strong></p>"
                    "<p>3-Methylcyclohexanone enolizes perfectly well &mdash; it has &alpha; "
                    "hydrogens at C2 and C6, and those positions would exchange for deuterium "
                    "just as readily as in any other ketone. But enolization flattens only the "
                    "carbon that <em>loses the hydrogen</em>.</p>"
                    "<p>Here the stereocenter is <strong>C3</strong>, the &beta; carbon. It is "
                    "not adjacent to the carbonyl, it never loses its hydrogen, it stays "
                    "sp<sup>3</sup> throughout, and its configuration is preserved. The sample "
                    "remains optically active indefinitely.</p>"
                    "<p><strong>The rule this pair of problems establishes:</strong> a "
                    "stereocenter is racemized by acid or base only if it is an &alpha; carbon "
                    "bearing a hydrogen. Asking &ldquo;is this stereocenter also an enolizable "
                    "position?&rdquo; answers the question every time.</p>"
                    "<p><strong>Why the alternatives fail.</strong> Racemization is not automatic "
                    "for every stereocenter &mdash; that is exactly what this problem is testing. "
                    "Enols and enolates are <em>both</em> planar at the &alpha; carbon, so acid "
                    "and base behave alike. And the compound certainly does have &alpha; "
                    "hydrogens; they simply are not at the stereocenter.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.53
            {
                "title": "HW 22.53 - Stereochemistry of an HVZ bromination",
                "source": "McMurry 10e, Problem 22.53",
                "stem": ("<p>Problem 22.53: when an optically active carboxylic acid such as "
                         "<strong>(R)-2-phenylpropanoic acid</strong> is brominated under "
                         "Hell&ndash;Volhard&ndash;Zelinskii conditions, is the product optically "
                         "active or racemic?</p>"),
                "scheme": [mol(PHENYLPROPANOIC), arrow(["1. Br_2, PBr_3", "2. H_2O"]),
                           mol(BR_PHENYLPROPANOIC)],
                "scheme_alt": "(R)-2-Phenylpropanoic acid brominated under "
                              "Hell-Volhard-Zelinskii conditions.",
                "choices": [
                    "Racemic &mdash; bromination occurs on a planar enol of the acyl bromide, "
                    "and Br<sub>2</sub> adds to either face equally",

                    "Optically active, with retention &mdash; the C&ndash;H bond at the "
                    "stereocenter is never broken",

                    "Optically active, with inversion &mdash; bromide attacks by "
                    "S<sub>N</sub>2 at the stereocenter",

                    "Racemic &mdash; the phenyl ring migrates during the reaction",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Racemic &mdash; for the same reason as Problem "
                    "22.51.</strong></p>"
                    "<p>The Hell&ndash;Volhard&ndash;Zelinskii reaction brominates the &alpha; "
                    "position of a carboxylic acid, and in this substrate the &alpha; carbon "
                    "<em>is</em> the stereocenter, bearing the methyl, the phenyl, a hydrogen, "
                    "and the carboxyl.</p>"
                    "<p>The mechanism explains everything. PBr<sub>3</sub> first converts the "
                    "acid to an <strong>acyl bromide</strong>, which (unlike the acid itself) "
                    "enolizes readily. That <strong>enol is planar</strong> at the &alpha; "
                    "carbon &mdash; the stereochemistry is lost the moment it forms. "
                    "Br<sub>2</sub> then adds to whichever face it encounters, with no "
                    "preference, and hydrolysis returns the acid. Equal amounts of (R) and (S) "
                    "product result.</p>"
                    "<p>The pattern is completely general: <strong>any &alpha;-substitution "
                    "reaction that proceeds through an enol or enolate destroys stereochemistry "
                    "at the &alpha; carbon</strong>, whether the electrophile is a proton "
                    "(racemization), a deuteron (exchange), or a halogen.</p>"
                    "<p><strong>Why the alternatives fail.</strong> The C&ndash;H bond at the "
                    "stereocenter is exactly what <em>is</em> broken, so retention is not "
                    "available. There is no S<sub>N</sub>2 step &mdash; bromine arrives at a "
                    "nucleophilic enol carbon, it does not displace anything. And no aryl "
                    "migration occurs.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.59
            {
                "title": "HW 22.59 - A Grignard reagent acting as a base",
                "source": "McMurry 10e, Problem 22.59",
                "stem": ("<p>Problem 22.59: attempted Grignard reaction of cyclohexanone with "
                         "<em>tert</em>-butylmagnesium bromide gives only about 1% of the "
                         "expected addition product, along with 99% &ldquo;unreacted&rdquo; "
                         "cyclohexanone. If D<sub>3</sub>O<sup>+</sup> is added after a suitable "
                         "period, however, that recovered cyclohexanone is found to contain one "
                         "deuterium atom. You are asked to explain.</p>"),
                "scheme": [mol(CYCLOHEXANONE), PLUS, txt("(CH_3)_3CMgBr"),
                           arrow(["then D_3O^+"]), QMARK],
                "scheme_alt": "Cyclohexanone treated with tert-butylmagnesium bromide, then "
                              "deuterated acid.",
                "choices": [
                    "The bulky Grignard reagent is too hindered to add, so it acts as a base "
                    "instead, forming the magnesium enolate; D<sub>3</sub>O<sup>+</sup> then "
                    "delivers D to the &alpha; carbon",

                    "The ketone was never consumed at all, and the deuterium exchanges directly "
                    "with an unactivated C&ndash;H bond during workup",

                    "The Grignard reagent adds normally, and the addition product loses "
                    "<em>tert</em>-butane on workup to regenerate deuterated ketone",

                    "Magnesium bromide catalyzes exchange of every hydrogen in the ring, and "
                    "only one deuterium happens to be retained",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The &ldquo;unreacted&rdquo; ketone was not unreacted &mdash; it "
                    "was the enolate.</strong></p>"
                    "<p>Every Grignard reagent is both a strong nucleophile and a strong base "
                    "(the conjugate acid of a carbanion has "
                    "p<em>K</em><sub>a</sub> &asymp; 50). Which role dominates depends on "
                    "sterics. A <em>tert</em>-butyl carbanion is extremely bulky, and adding it "
                    "to a carbonyl carbon means building a crowded quaternary centre. That "
                    "pathway is slow.</p>"
                    "<p>Deprotonation is not slow. Reaching an &alpha; hydrogen on the periphery "
                    "of the molecule requires no such approach, so the reagent removes it "
                    "instead, giving isobutane and the <strong>magnesium enolate</strong> of "
                    "cyclohexanone.</p>"
                    "<p>That enolate is invisible to ordinary workup: quench it with "
                    "H<sub>3</sub>O<sup>+</sup> and it becomes plain cyclohexanone again, which "
                    "is why it looks like starting material. Quench with "
                    "<strong>D<sub>3</sub>O<sup>+</sup></strong> and the enolate carbon picks up "
                    "a <em>deuteron</em>, labelling exactly the position that was deprotonated "
                    "&mdash; one deuterium, on an &alpha; carbon.</p>"
                    "<p><strong>Why only one?</strong> Contrast this with Problem 22.50, where "
                    "catalytic NaOD in excess D<sub>2</sub>O cycles repeatedly and labels all "
                    "four &alpha; positions. Here the deuterium is delivered once, at the "
                    "quench, to a stoichiometric enolate.</p>"
                    "<p>The practical lesson: when a hindered organometallic meets an enolizable "
                    "ketone, expect deprotonation rather than addition. It is the same logic "
                    "that makes LDA &mdash; deliberately bulky, deliberately basic &mdash; the "
                    "reagent of choice for forming enolates cleanly.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_halogenation_alkylation_hw",
        "zip_name": "CHEM8C_U26_Ch22_2_HalogenationAlkylation_HW.zip",
        "title": "CHEM 8C U26 HW - Halogenation and Alkylation (Ch. 22)",
        "description": "Homework bank: one item per assigned problem -- 22.21, 22.22, 22.23, "
                       "22.25, 22.42, 22.43, 22.44, 22.45, 22.46, 22.47, 22.54, 22.58, 22.60.",
        "questions": [
            # ---------------------------------------------------------- 22.21
            {
                "title": "HW 22.21 - Acid-catalyzed alpha bromination",
                "source": "McMurry 10e, Problem 22.21(a)",
                "stem": ("<p>Problem 22.21 asks you to predict the product and show the "
                         "mechanism for each reaction.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(BUTANAL), arrow(["Br_2"], ["CH_3CO_2H"]), QMARK],
                "scheme_alt": "Butanal treated with bromine in acetic acid.",
                "choice_mol_size": PAIR,
                "choices": [
                    "2-Bromobutanal",
                    "4-Bromobutanal",
                    "2,2-Dibromobutanal",
                    "Butanoic acid",
                ],
                "choice_mols": [
                    ([mol(BROMOBUTANAL)], "2-Bromobutanal, brominated next to the carbonyl"),
                    ([mol("BrCCCC=O")], "4-Bromobutanal, brominated at the far end"),
                    ([mol("CCC(Br)(Br)C=O")], "2,2-Dibromobutanal"),
                    ([mol("CCCC(=O)O")], "Butanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>2-Bromobutanal &mdash; substitution at the &alpha; "
                    "carbon.</strong></p>"
                    "<p>The mechanism is &alpha;-substitution through the <strong>enol</strong>, "
                    "and it explains both the position and the stoichiometry:</p>"
                    "<ol>"
                    "<li>Acetic acid protonates the carbonyl oxygen, and loss of an &alpha; "
                    "hydrogen gives the neutral enol.</li>"
                    "<li>The enol C=C is electron-rich, so it attacks Br<sub>2</sub> at the "
                    "&alpha; carbon, expelling bromide.</li>"
                    "<li>Loss of the O&ndash;H proton restores the C=O.</li>"
                    "</ol>"
                    "<p>Only the &alpha; carbon can react, because only the &alpha; carbon "
                    "becomes nucleophilic on enolization. The C4 position is untouched &mdash; "
                    "there is no mechanism to functionalize it.</p>"
                    "<p><strong>Why it stops at one bromine.</strong> The bromine just installed "
                    "is electron-withdrawing, so it makes the carbonyl <em>less</em> basic and "
                    "slows the next enolization. Under acidic conditions each successive "
                    "bromination is therefore slower than the last, and the monobrominated "
                    "product accumulates cleanly. Problem 22.25 asks you to contrast this with "
                    "basic conditions, where the effect runs the other way.</p>"
                    "<p><strong>Part (b)</strong> brominates <strong>3,3-dimethyl-2-butanone</strong>. "
                    "Its <em>tert</em>-butyl group has no hydrogens, so the only enolizable "
                    "position is the methyl, and the product is "
                    "<strong>1-bromo-3,3-dimethyl-2-butanone</strong>.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.22
            {
                "title": "HW 22.22 - Alkylating an ester enolate with LDA",
                "source": "McMurry 10e, Problem 22.22(a)",
                "stem": ("<p>Problem 22.22 asks you to predict the product and show the "
                         "mechanism for each reaction.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(METHYL_PROPANOATE_), arrow(["1. LDA", "2. CH_3CH_2Br"]), QMARK],
                "scheme_alt": "Methyl propanoate treated with LDA, then ethyl bromide.",
                "choice_mol_size": WIDE,
                "choices": [
                    "Methyl 2-methylbutanoate",
                    "Methyl pentanoate",
                    "Ethyl propanoate",
                    "Methyl 2,2-dimethylbutanoate",
                ],
                "choice_mols": [
                    ([mol(METHYL_2ME_BUTANOATE)],
                     "Methyl 2-methylbutanoate, branched at the alpha carbon"),
                    ([mol("CCCCC(=O)OC")], "Methyl pentanoate, a straight chain"),
                    ([mol("CCC(=O)OCC")], "Ethyl propanoate"),
                    ([mol("CCC(C)(C)C(=O)OC")], "Methyl 2,2-dimethylbutanoate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The new ethyl group goes on the &alpha; carbon.</strong></p>"
                    "<ol>"
                    "<li><strong>LDA</strong> removes the &alpha; hydrogen. It is chosen "
                    "deliberately: it is strong enough to deprotonate the ester completely, and "
                    "bulky enough that it will not attack the carbonyl carbon the way an "
                    "alkoxide would.</li>"
                    "<li>The resulting <strong>ester enolate</strong> is the nucleophile; it "
                    "displaces bromide from ethyl bromide in an <strong>S<sub>N</sub>2</strong> "
                    "reaction.</li>"
                    "</ol>"
                    "<p>The &alpha; carbon of methyl propanoate started with a methyl and two "
                    "hydrogens; one hydrogen is replaced by ethyl, giving a carbon bearing "
                    "methyl, ethyl, hydrogen and the ester &mdash; methyl "
                    "2-methylbutanoate.</p>"
                    "<p><strong>Two ways to go wrong here.</strong> Methyl pentanoate would put "
                    "the new carbons on the end of the chain, which no enolate alkylation can "
                    "do. Ethyl propanoate would mean the ethyl group had landed on "
                    "<em>oxygen</em> &mdash; transesterification, not alkylation. And the "
                    "dialkylated product does not form, because LDA is used in a single "
                    "equivalent and the reaction is run at low temperature.</p>"
                    "<p>Because the alkylation step is S<sub>N</sub>2, it works well for methyl "
                    "and primary halides, poorly for secondary ones, and not at all for tertiary "
                    "or aryl halides &mdash; a limitation Problems 22.43, 22.44 and 22.58 return "
                    "to repeatedly.</p>"
                    "<p><strong>Part (b)</strong> does the same to <strong>3-pentanone</strong> "
                    "with benzyl bromide, giving "
                    "<strong>2-methyl-1-phenyl-3-pentanone</strong>.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.23
            {
                "title": "HW 22.23 - Optical activity after decarboxylation",
                "source": "McMurry 10e, Problem 22.23",
                "stem": ("<p>Problem 22.23: two optically active &beta;-keto acids were "
                         "decarboxylated under the conditions typically used for the acetoacetic "
                         "ester synthesis. You are asked whether the ketone products will be "
                         "optically active.</p>"
                         "<p>In part (a) the stereocenter is the carbon bearing the "
                         "&ndash;CO<sub>2</sub>H itself; in part (b) the stereocenter is on the "
                         "far side of the ketone. What are the two answers?</p>"),
                "choices": [
                    "(a) racemic, (b) optically active",
                    "(a) optically active, (b) racemic",
                    "Both racemic",
                    "Both optically active",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Ask whether the stereocenter is the carbon that goes "
                    "planar.</strong></p>"
                    "<p>Decarboxylation of a &beta;-keto acid runs through a cyclic six-membered "
                    "transition state: the carboxyl proton is delivered to the ketone oxygen as "
                    "CO<sub>2</sub> departs, and the immediate product is an "
                    "<strong>enol</strong>, which then tautomerizes to the ketone.</p>"
                    "<p><strong>(a) Racemic.</strong> Here the carbon losing CO<sub>2</sub> "
                    "<em>is</em> the stereocenter. It becomes part of the planar enol C=C, and "
                    "when that enol tautomerizes it is protonated from either face with equal "
                    "probability. A stereocenter still exists in the product &mdash; it now "
                    "carries a hydrogen in place of the carboxyl &mdash; but it is formed as a "
                    "50:50 mixture.</p>"
                    "<p><strong>(b) Optically active.</strong> The carbon that loses "
                    "CO<sub>2</sub> is an unsubstituted CH<sub>2</sub>, and the stereocenter sits "
                    "on the <em>other</em> side of the ketone. No bond to it is broken, it never "
                    "becomes sp<sup>2</sup> during the decarboxylation, and its configuration "
                    "survives.</p>"
                    "<p>This is the same test as Problems 22.51 and 22.52: a stereocenter is "
                    "scrambled only when it is the atom that flattens.</p>"
                    "<p><strong>One honest caveat on (b).</strong> Its stereocenter is itself "
                    "&alpha; to the ketone, so prolonged heating in aqueous acid could "
                    "eventually epimerize it by ordinary enolization. That is a separate, slower "
                    "process from the decarboxylation being asked about, and the answer the "
                    "problem is after is that decarboxylation alone leaves (b) optically "
                    "active.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.25
            {
                "title": "HW 22.25 - Why monohalogenation fails in base",
                "source": "McMurry 10e, Problem 22.25",
                "stem": ("<p>Problem 22.25: when a ketone is treated with a halogen under "
                         "<strong>acidic</strong> conditions, the &alpha;-monohalogenated "
                         "product can be obtained in high yield. Under <strong>basic</strong> "
                         "conditions, however, it is difficult to isolate the monohalogenated "
                         "product. You are asked to explain.</p>"),
                "choices": [
                    "The halogen already installed is electron-withdrawing, so it makes the "
                    "remaining &alpha; hydrogens <em>more</em> acidic; the product enolizes "
                    "faster than the starting ketone and is halogenated again",

                    "Base destroys the halogen before it can react, so several equivalents must "
                    "be used and over-halogenation follows",

                    "The monohalogenated product is insoluble in base and precipitates, dragging "
                    "the equilibrium forward",

                    "Under base the halogen adds to the carbonyl oxygen rather than the "
                    "&alpha; carbon",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The same electronic effect helps in acid and hurts in "
                    "base.</strong></p>"
                    "<p>The two conditions differ in <em>what controls the rate</em>:</p>"
                    "<ul>"
                    "<li><strong>In acid</strong>, the slow step is forming the enol, which "
                    "begins by protonating the carbonyl oxygen. An &alpha; halogen withdraws "
                    "electron density and makes that oxygen <em>less</em> basic, so the "
                    "monohalogenated product enolizes <strong>more slowly</strong> than the "
                    "starting ketone. The reaction naturally stalls after one substitution "
                    "&mdash; exactly the behaviour seen in Problem 22.21.</li>"
                    "<li><strong>In base</strong>, the slow step is removing an &alpha; hydrogen "
                    "to give the enolate. Now the same electron-withdrawing halogen "
                    "<em>stabilizes</em> that developing negative charge, so the product is "
                    "<strong>more</strong> acidic than the starting material and is deprotonated "
                    "and halogenated preferentially. Each halogen makes the next one easier, and "
                    "the substitutions run away.</li>"
                    "</ul>"
                    "<p>So the identical substituent effect is self-limiting under acid and "
                    "self-accelerating under base. Practically: use acid when you want one "
                    "halogen.</p>"
                    "<p>The runaway is not always a nuisance &mdash; it is the basis of the "
                    "<strong>haloform reaction</strong> (Problems 22.42(d) and 22.47), where a "
                    "methyl ketone is deliberately halogenated three times so that "
                    "&minus;CX<sub>3</sub> can leave.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.42
            {
                "title": "HW 22.42 - The haloform reaction of acetophenone",
                "source": "McMurry 10e, Problem 22.42(d)",
                "stem": ("<p>Problem 22.42 asks you to predict the products of four "
                         "reactions.</p><p>What is the organic product of part (d)?</p>"),
                "scheme": [mol(ACETOPHENONE), arrow(["NaOH, H_2O"], ["I_2"]), QMARK],
                "scheme_alt": "Acetophenone treated with iodine in aqueous sodium hydroxide.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Benzoic acid (isolated as benzoate), plus iodoform",
                    "2-Iodo-1-phenylethanone",
                    "1-Phenylethanol",
                    "Benzaldehyde",
                ],
                "choice_mols": [
                    ([mol(BENZOIC_)], "Benzoic acid"),
                    ([mol("O=C(CI)c1ccccc1")], "2-Iodo-1-phenylethanone"),
                    ([mol("CC(O)c1ccccc1")], "1-Phenylethanol"),
                    ([mol("O=Cc1ccccc1")], "Benzaldehyde"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The haloform reaction cleaves the methyl group off "
                    "entirely.</strong></p>"
                    "<p>Acetophenone is a <em>methyl</em> ketone, and in base its three methyl "
                    "hydrogens are replaced by iodine one after another &mdash; each iodine "
                    "making the next deprotonation easier, exactly the runaway described in "
                    "Problem 22.25.</p>"
                    "<p>Once <strong>&ndash;CI<sub>3</sub></strong> is in place, something "
                    "unusual becomes possible: hydroxide adds to the carbonyl, and the "
                    "tetrahedral intermediate expels the triiodomethyl carbanion. Normally a "
                    "carbanion is far too strong a base to leave, but three iodines stabilize it "
                    "inductively (this is the leaving-group question of Problem 21.44). It picks "
                    "up a proton to give <strong>iodoform</strong>, the yellow precipitate that "
                    "makes this a classic qualitative test.</p>"
                    "<p>The organic product is therefore <strong>benzoate</strong>, which gives "
                    "benzoic acid on acidification. Note that the reaction stops at "
                    "monosubstitution nowhere &mdash; the mono-iodo ketone cannot be isolated "
                    "under these conditions.</p>"
                    "<p><strong>The other parts of Problem 22.42:</strong></p>"
                    "<ul>"
                    "<li><strong>(a)</strong> Cyclohexane-1,1-dicarboxylic acid, heated &mdash; "
                    "a malonic (1,1-diacid) decarboxylates through a six-membered transition "
                    "state to give <strong>cyclohexanecarboxylic acid</strong>.</li>"
                    "<li><strong>(b)</strong> 1,3-Cyclopentanedione with NaOEt then "
                    "CH<sub>3</sub>I &mdash; alkylation at the doubly activated C2, giving "
                    "<strong>2-methyl-1,3-cyclopentanedione</strong>.</li>"
                    "<li><strong>(c)</strong> Butanoic acid with Br<sub>2</sub>/PBr<sub>3</sub> "
                    "then water &mdash; the Hell&ndash;Volhard&ndash;Zelinskii reaction, giving "
                    "<strong>2-bromobutanoic acid</strong>.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 22.43
            {
                "title": "HW 22.43 - Limits of the malonic ester synthesis",
                "source": "McMurry 10e, Problem 22.43",
                "stem": ("<p>Problem 22.43 asks which of the following can be prepared by a "
                         "malonic ester synthesis, and what alkyl halide you would use: "
                         "(a) ethyl pentanoate, (b) ethyl 3-methylbutanoate, "
                         "(c) ethyl 2-methylbutanoate, (d) ethyl 2,2-dimethylpropanoate.</p>"
                         "<p>Which one <strong>cannot</strong> be made this way?</p>"),
                "scheme": [mol(DIETHYL_MALONATE)],
                "scheme_alt": "Diethyl malonate, the starting material for a malonic ester "
                              "synthesis.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Ethyl 2,2-dimethylpropanoate",
                    "Ethyl pentanoate",
                    "Ethyl 3-methylbutanoate",
                    "Ethyl 2-methylbutanoate",
                ],
                "choice_mols": [
                    ([mol("CCOC(=O)C(C)(C)C")],
                     "Ethyl 2,2-dimethylpropanoate, with three methyls on the alpha carbon"),
                    ([mol("CCCCC(=O)OCC")], "Ethyl pentanoate"),
                    ([mol("CC(C)CC(=O)OCC")], "Ethyl 3-methylbutanoate"),
                    ([mol("CCC(C)C(=O)OCC")], "Ethyl 2-methylbutanoate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Count the substituents the &alpha; carbon can carry.</strong></p>"
                    "<p>A malonic ester synthesis builds a substituted acetic acid. The "
                    "&alpha; carbon of diethyl malonate starts with two hydrogens, and each "
                    "alkylation replaces one. After hydrolysis and decarboxylation the "
                    "&alpha; carbon ends up bearing <strong>at most two</strong> new alkyl "
                    "groups plus a hydrogen &mdash; the position vacated by the departing "
                    "carboxyl is filled by that hydrogen, not by another alkyl group.</p>"
                    "<p><strong>Ethyl 2,2-dimethylpropanoate</strong> needs "
                    "<em>three</em> methyls on the &alpha; carbon. There is no third position to "
                    "alkylate, so it is out of reach.</p>"
                    "<p><strong>The three that work:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) Ethyl pentanoate</strong> &mdash; one alkylation with "
                    "<strong>1-bromopropane</strong>.</li>"
                    "<li><strong>(b) Ethyl 3-methylbutanoate</strong> &mdash; one alkylation "
                    "with <strong>2-bromopropane</strong>. A secondary halide makes for a "
                    "sluggish S<sub>N</sub>2, so the yield suffers, but it does work.</li>"
                    "<li><strong>(c) Ethyl 2-methylbutanoate</strong> &mdash; two alkylations, "
                    "with <strong>CH<sub>3</sub>I</strong> and "
                    "<strong>CH<sub>3</sub>CH<sub>2</sub>Br</strong>, added one at a time with a "
                    "fresh equivalent of base between them.</li>"
                    "</ul>"
                    "<p>Note that a route using <em>tert</em>-butyl bromide would fail for a "
                    "second, independent reason: the alkylation step is S<sub>N</sub>2, and a "
                    "tertiary halide gives E2 elimination instead. Problem 22.44 turns on "
                    "exactly that point.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.44
            {
                "title": "HW 22.44 - Limits of the acetoacetic ester synthesis",
                "source": "McMurry 10e, Problem 22.44(c)",
                "stem": ("<p>Problem 22.44 asks which compounds can be prepared by an "
                         "acetoacetic ester synthesis, and to explain. One of the three is "
                         "<strong>4,4-dimethyl-2-pentanone</strong>.</p>"
                         "<p>Why can this ketone <em>not</em> be made that way?</p>"),
                "scheme": [mol(DIMETHYLPENTANONE)],
                "scheme_alt": "4,4-Dimethyl-2-pentanone, a methyl ketone bearing a tert-butyl "
                              "group.",
                "choices": [
                    "It would require alkylating the enolate with a tertiary halide, and "
                    "S<sub>N</sub>2 fails at a tertiary carbon &mdash; E2 elimination occurs "
                    "instead",

                    "It is not a methyl ketone, and the acetoacetic ester synthesis only makes "
                    "methyl ketones",

                    "The product has too many carbons for the acetoacetic ester route",

                    "The tert-butyl group would be removed during the decarboxylation step",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The alkylation step is an S<sub>N</sub>2, and "
                    "<em>tert</em>-butyl halides do not do S<sub>N</sub>2.</strong></p>"
                    "<p>Work backwards. An acetoacetic ester synthesis delivers "
                    "CH<sub>3</sub>COCH<sub>2</sub>&ndash;R, so for 4,4-dimethyl-2-pentanone the "
                    "R group would have to be <em>tert</em>-butyl, and the required halide is "
                    "<strong>2-bromo-2-methylpropane</strong>.</p>"
                    "<p>A tertiary carbon is too hindered for backside attack, and the "
                    "acetoacetic ester enolate is a strong base as well as a nucleophile. The "
                    "result is <strong>E2 elimination</strong>: the enolate takes a "
                    "&beta; hydrogen, isobutylene forms, and the ester is simply protonated back "
                    "to starting material.</p>"
                    "<p>It <em>is</em> a methyl ketone &mdash; that part of the requirement is "
                    "satisfied &mdash; and the carbon count is fine. The failure is entirely "
                    "about the halide.</p>"
                    "<p><strong>The other two parts both succeed:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) 1-(3-Bromophenyl)-2-propanone</strong> &mdash; alkylate "
                    "with <strong>3-bromobenzyl bromide</strong>. The benzylic C&ndash;Br is "
                    "reactive toward S<sub>N</sub>2; the aryl C&ndash;Br is inert and simply "
                    "rides along into the product.</li>"
                    "<li><strong>(b) 1-Cyclohexylethanone</strong> &mdash; less obvious, but it "
                    "works by <strong>double</strong> alkylation with a single molecule of "
                    "<strong>1,5-dibromopentane</strong>: the enolate displaces one bromide, is "
                    "deprotonated again, and closes the ring onto the other end, building the "
                    "cyclohexane ring onto the &alpha; carbon.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 22.45
            {
                "title": "HW 22.45 - Planning an acetoacetic ester synthesis",
                "source": "McMurry 10e, Problem 22.45(a)",
                "stem": ("<p>Problem 22.45 asks how you would prepare two ketones using an "
                         "acetoacetic ester synthesis.</p>"
                         "<p>Which sequence gives <strong>3-ethyl-2-pentanone</strong>, "
                         "part (a)?</p>"),
                "scheme": [mol(ETHYLPENTANONE)],
                "scheme_alt": "3-Ethyl-2-pentanone, a methyl ketone with two ethyl groups on "
                              "the alpha carbon.",
                "choices": [
                    "Ethyl acetoacetate, then: 1. Na<sup>+</sup> &minus;OEt; 2. "
                    "CH<sub>3</sub>CH<sub>2</sub>Br; 3. Na<sup>+</sup> &minus;OEt; "
                    "4. CH<sub>3</sub>CH<sub>2</sub>Br; 5. H<sub>3</sub>O<sup>+</sup>, heat",

                    "Ethyl acetoacetate, then: 1. Na<sup>+</sup> &minus;OEt; "
                    "2. CH<sub>3</sub>CH<sub>2</sub>Br; 3. H<sub>3</sub>O<sup>+</sup>, heat",

                    "Diethyl malonate, then: 1. Na<sup>+</sup> &minus;OEt; 2. "
                    "CH<sub>3</sub>CH<sub>2</sub>Br (twice); 3. H<sub>3</sub>O<sup>+</sup>, heat",

                    "Ethyl acetoacetate, then: 1. Na<sup>+</sup> &minus;OEt; "
                    "2. CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Br; "
                    "3. H<sub>3</sub>O<sup>+</sup>, heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two separate alkylations, each with its own equivalent of "
                    "base.</strong></p>"
                    "<p>Read the target backwards. 3-Ethyl-2-pentanone is "
                    "CH<sub>3</sub>CO&ndash;CH(CH<sub>2</sub>CH<sub>3</sub>)<sub>2</sub>: a "
                    "methyl ketone whose &alpha; carbon carries <strong>two ethyl groups</strong> "
                    "and one hydrogen.</p>"
                    "<ul>"
                    "<li>The CH<sub>3</sub>CO&ndash; comes from ethyl acetoacetate itself "
                    "&mdash; that is what makes this an acetoacetic rather than a malonic ester "
                    "synthesis, and why the malonic option is wrong: it would deliver a "
                    "carboxylic acid, not a methyl ketone.</li>"
                    "<li>Both ethyl groups must be installed by alkylation. Alkoxide removes the "
                    "doubly activated hydrogen, ethyl bromide alkylates, and then the "
                    "<strong>sequence is repeated</strong> &mdash; the mono-alkylated ester "
                    "still has one acidic hydrogen at that carbon, so a second equivalent of "
                    "base regenerates the enolate for the second alkylation.</li>"
                    "<li><strong>H<sub>3</sub>O<sup>+</sup>, heat</strong> hydrolyzes the ester "
                    "to a &beta;-keto acid, which decarboxylates through a six-membered "
                    "transition state. The carboxyl is replaced by the hydrogen the "
                    "&alpha; carbon needs.</li>"
                    "</ul>"
                    "<p>A single alkylation would leave a CH<sub>2</sub> and give "
                    "2-pentanone; propyl bromide would attach the wrong group entirely.</p>"
                    "<p><strong>Part (b), 3-methyl-2-hexanone</strong>, uses the same double "
                    "alkylation with two <em>different</em> halides &mdash; "
                    "CH<sub>3</sub>I and 1-bromopropane &mdash; added one at a time.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.46
            {
                "title": "HW 22.46 - Building a ring by double alkylation",
                "source": "McMurry 10e, Problem 22.46(c)",
                "stem": ("<p>Problem 22.46 asks how you would prepare four compounds using "
                         "either an acetoacetic ester synthesis or a malonic ester "
                         "synthesis.</p>"
                         "<p>How would you make <strong>cyclobutanecarboxylic acid</strong>, "
                         "part (c)?</p>"),
                "scheme": [mol(CYCLOBUTANE_ACID)],
                "scheme_alt": "Cyclobutanecarboxylic acid.",
                "choices": [
                    "Diethyl malonate + 1,3-dibromopropane (two alkylations, closing the ring), "
                    "then H<sub>3</sub>O<sup>+</sup> and heat",

                    "Ethyl acetoacetate + 1,3-dibromopropane, then H<sub>3</sub>O<sup>+</sup> "
                    "and heat",

                    "Diethyl malonate + 1,4-dibromobutane, then H<sub>3</sub>O<sup>+</sup> and "
                    "heat",

                    "Diethyl malonate + cyclobutyl bromide, then H<sub>3</sub>O<sup>+</sup> and "
                    "heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A malonic ester and a dihalide, alkylating twice into the same "
                    "carbon.</strong></p>"
                    "<p>Two decisions here:</p>"
                    "<p><strong>Which ester?</strong> The target is a carboxylic "
                    "<em>acid</em>, so it must be a <strong>malonic</strong> ester synthesis. "
                    "Acetoacetic ester would deliver a methyl ketone instead.</p>"
                    "<p><strong>Which halide?</strong> The malonate &alpha; carbon becomes the "
                    "ring carbon bearing &ndash;CO<sub>2</sub>H, so it supplies "
                    "<em>one</em> of the four ring atoms. The dihalide must supply the other "
                    "<strong>three</strong>, which means a three-carbon chain with a bromine at "
                    "each end: <strong>1,3-dibromopropane</strong>. The enolate displaces one "
                    "bromide, base regenerates the enolate at the same carbon, and it closes the "
                    "ring onto the second bromide. Hydrolysis and decarboxylation then remove "
                    "one of the two carboxyls.</p>"
                    "<p>1,4-Dibromobutane would give a five-membered ring "
                    "(cyclopentanecarboxylic acid), and cyclobutyl bromide is a secondary halide "
                    "on a strained ring &mdash; it would attach an intact cyclobutane rather "
                    "than build one, and it would react poorly besides.</p>"
                    "<p><strong>The other parts:</strong> (a) diethyl dimethylmalonate, from two "
                    "methylations of malonic ester; (b) 1-cycloheptylethanone, from acetoacetic "
                    "ester and <strong>1,6-dibromohexane</strong> &mdash; the same ring-building "
                    "trick, one carbon larger; (d) 5-hexen-2-one, from acetoacetic ester and "
                    "<strong>allyl bromide</strong>.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.47
            {
                "title": "HW 22.47 - Which substrates give the haloform reaction",
                "source": "McMurry 10e, Problem 22.47",
                "stem": ("<p>Problem 22.47 asks which of the following substances would undergo "
                         "the haloform reaction: (a) CH<sub>3</sub>COCH<sub>3</sub>, "
                         "(b) acetophenone, (c) CH<sub>3</sub>CH<sub>2</sub>CHO, "
                         "(d) CH<sub>3</sub>CO<sub>2</sub>H, "
                         "(e) CH<sub>3</sub>C&#8801;N.</p>"),
                "choices": [
                    "(a) and (b) only",
                    "(a), (b) and (c)",
                    "(a), (b), (d) and (e)",
                    "All five",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The requirement is a methyl group bonded directly to a ketone "
                    "carbonyl.</strong></p>"
                    "<p>The haloform reaction has two stages, and a substrate must survive both. "
                    "First the CH<sub>3</sub> is halogenated three times; then hydroxide adds to "
                    "the carbonyl and expels &minus;CX<sub>3</sub>. That second step is the "
                    "selective one.</p>"
                    "<ul>"
                    "<li><strong>(a) Acetone ✓</strong> and <strong>(b) acetophenone ✓</strong> "
                    "&mdash; both are methyl ketones. Acetone gives acetate; acetophenone gives "
                    "benzoate.</li>"
                    "<li><strong>(c) Propanal ✗</strong> &mdash; the trap. Its &alpha; carbon is "
                    "a CH<sub>2</sub>, not a CH<sub>3</sub>, so it can never reach "
                    "&ndash;CX<sub>3</sub>. It will halogenate at the &alpha; position, but the "
                    "cleavage step is unavailable.</li>"
                    "<li><strong>(d) Acetic acid ✗</strong> &mdash; in base it is deprotonated to "
                    "<strong>acetate</strong>. That negatively charged carboxylate is neither "
                    "enolizable enough to halogenate nor electrophilic enough for hydroxide to "
                    "attack.</li>"
                    "<li><strong>(e) Acetonitrile ✗</strong> &mdash; a nitrile has no carbonyl "
                    "for hydroxide to add to, so there is no tetrahedral intermediate from which "
                    "&minus;CX<sub>3</sub> could be expelled.</li>"
                    "</ul>"
                    "<p>Only (a) and (b) qualify. Note that methyl <em>carbinols</em> "
                    "(CH<sub>3</sub>CH(OH)R) also give a positive iodoform test, because the "
                    "hypohalite oxidizes them to methyl ketones first &mdash; which is what "
                    "makes the test useful for identifying both classes.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.54
            {
                "title": "HW 22.54 - Filling in a beta-keto ester alkylation scheme",
                "source": "McMurry 10e, Problem 22.54",
                "stem": ("<p>Problem 22.54 asks you to fill in the missing reagents "
                         "<strong>a</strong>&ndash;<strong>c</strong> in a scheme that runs:</p>"
                         "<p>methyl 2-oxocyclohexanecarboxylate &rarr; <strong>a</strong> &rarr; "
                         "the same ester with a methyl added at that carbon &rarr; "
                         "<strong>b</strong> &rarr; 2-methylcyclohexanone &rarr; "
                         "<strong>c</strong> &rarr; 2,6-dimethylcyclohexanone</p>"),
                "scheme": [mol(KETOESTER), arrow(["a"]), QMARK, arrow(["b"]),
                           mol(ME2_CYCLOHEXANONE), arrow(["c"]), mol(DIME_CYCLOHEXANONE)],
                "scheme_alt": "A beta-keto ester alkylated, then decarboxylated, then "
                              "alkylated again.",
                "choices": [
                    "a = Na<sup>+</sup> &minus;OEt, then CH<sub>3</sub>I; "
                    "b = H<sub>3</sub>O<sup>+</sup>, heat; "
                    "c = LDA, then CH<sub>3</sub>I",

                    "a = H<sub>3</sub>O<sup>+</sup>, heat; "
                    "b = Na<sup>+</sup> &minus;OEt, then CH<sub>3</sub>I; "
                    "c = LiAlH<sub>4</sub>",

                    "a = CH<sub>3</sub>MgBr; b = PCC; c = CH<sub>3</sub>I",

                    "a = Na<sup>+</sup> &minus;OEt, then CH<sub>3</sub>I; "
                    "b = LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup>; "
                    "c = Na<sup>+</sup> &minus;OEt, then CH<sub>3</sub>I",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Alkylate, decarboxylate, then alkylate again.</strong></p>"
                    "<p>Compare each pair of structures and ask what changed:</p>"
                    "<ul>"
                    "<li><strong>a &mdash; a methyl appears on the carbon between the two "
                    "carbonyls.</strong> That is a standard &beta;-keto ester alkylation: "
                    "sodium ethoxide removes the doubly activated hydrogen "
                    "(p<em>K</em><sub>a</sub> &asymp; 11, so an alkoxide is entirely strong "
                    "enough), and CH<sub>3</sub>I alkylates the enolate.</li>"
                    "<li><strong>b &mdash; the ester group disappears.</strong> Aqueous acid and "
                    "heat hydrolyze the methyl ester to a &beta;-keto acid, which "
                    "decarboxylates through the usual cyclic transition state, leaving "
                    "2-methylcyclohexanone.</li>"
                    "<li><strong>c &mdash; a second methyl appears, at the far side of the "
                    "carbonyl.</strong> Now there is no ester to acidify the position, so a much "
                    "stronger base is needed: <strong>LDA</strong> forms the ketone enolate "
                    "quantitatively, and CH<sub>3</sub>I alkylates it.</li>"
                    "</ul>"
                    "<p>The scheme is a compact tour of the chapter: the &beta;-keto ester "
                    "serves as a temporary <em>activating group</em> that makes the first "
                    "alkylation easy, then is removed once its job is done &mdash; and the "
                    "contrast between step a and step c shows exactly why that help was "
                    "worth having.</p>"
                    "<p>Hydride reagents appear in two of the distractors; either would reduce a "
                    "carbonyl and derail the sequence.</p>"
                ),
            },
            # ---------------------------------------------------------- 22.58
            {
                "title": "HW 22.58 - Finding the flaw in a synthetic route",
                "source": "McMurry 10e, Problem 22.58(b)",
                "stem": ("<p>Problem 22.58 shows three synthetic routes that are incorrect and "
                         "asks what is wrong with each. Part (b) proposes:</p>"
                         "<p>diethyl methylmalonate &rarr; 1. Na<sup>+</sup> &minus;OEt; "
                         "2. PhBr; 3. H<sub>3</sub>O<sup>+</sup>, heat &rarr; "
                         "2-phenylpropanoic acid</p>"
                         "<p>What is wrong with it?</p>"),
                "scheme": [mol(DIETHYL_ME_MALONATE),
                           arrow(["1. Na^+ −OEt", "2. PhBr", "3. H_3O^+, heat"]),
                           mol(PHENYLPROPANOIC_)],
                "scheme_alt": "Diethyl methylmalonate alkylated with bromobenzene, then "
                              "hydrolyzed and decarboxylated.",
                "choices": [
                    "Bromobenzene is an aryl halide and cannot undergo S<sub>N</sub>2, so the "
                    "enolate never alkylates",

                    "Sodium ethoxide is not a strong enough base to deprotonate a malonic ester",

                    "The decarboxylation step would remove both ester groups, not one",

                    "The methyl group already present blocks the alpha carbon from reacting "
                    "again",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aryl halide cannot do S<sub>N</sub>2.</strong></p>"
                    "<p>Malonic ester alkylation depends on the enolate performing a backside "
                    "attack on the halide. Bromobenzene offers no such opportunity: its "
                    "C&ndash;Br carbon is sp<sup>2</sup> and part of the ring, the backside of "
                    "that bond points into the &pi; system, and the C&ndash;Br bond is "
                    "strengthened by conjugation. Aryl halides are inert to S<sub>N</sub>2 under "
                    "any conditions. (Attaching an aryl group to an enolate carbon needs "
                    "different chemistry altogether &mdash; a palladium-catalyzed coupling, or a "
                    "benzylic halide if a CH<sub>2</sub> spacer is acceptable.)</p>"
                    "<p>Everything else in the route is sound: ethoxide handles a malonic ester "
                    "easily (p<em>K</em><sub>a</sub> &asymp; 13), and hydrolysis with heat "
                    "removes exactly one carboxyl, since only a &beta;-keto or malonic acid "
                    "decarboxylates.</p>"
                    "<p><strong>The other two routes fail for their own reasons:</strong></p>"
                    "<ul>"
                    "<li><strong>(a)</strong> proposes brominating an <em>ester</em> with "
                    "Br<sub>2</sub> in acetic acid, then eliminating. Acid-catalyzed "
                    "&alpha;-halogenation works on aldehydes and ketones, which enolize readily; "
                    "esters do not enolize appreciably under those conditions. An acid would "
                    "need the Hell&ndash;Volhard&ndash;Zelinskii reaction, and an ester would "
                    "need LDA followed by Br<sub>2</sub>.</li>"
                    "<li><strong>(c)</strong> alkylates ethyl acetoacetate with allyl bromide "
                    "and then draws a <em>carboxylic acid</em> as the product. An acetoacetic "
                    "ester synthesis always yields a <strong>methyl ketone</strong>: the real "
                    "product is 5-hexen-2-one. To get the acid, start from malonic ester "
                    "instead.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 22.60
            {
                "title": "HW 22.60 - Acid-catalyzed alpha-phenylselenenylation",
                "source": "McMurry 10e, Problem 22.60",
                "stem": ("<p>Problem 22.60: ketones react slowly with benzeneselenenyl chloride "
                         "(PhSeCl) in the presence of HCl to yield "
                         "&alpha;-phenylseleno ketones. You are asked to propose a mechanism for "
                         "this acid-catalyzed &alpha;-substitution reaction.</p>"
                         "<p>Which sequence is correct?</p>"),
                "scheme": [mol(CYCLOHEXANONE_), PLUS, txt("PhSeCl"),
                           arrow(["HCl"]), mol(SELENO_KETONE)],
                "scheme_alt": "Cyclohexanone reacting with benzeneselenenyl chloride and HCl "
                              "to give an alpha-phenylseleno ketone.",
                "choices": [
                    "HCl catalyzes formation of the enol; the nucleophilic enol carbon attacks "
                    "the selenium of PhSeCl, displacing chloride; loss of the O&ndash;H proton "
                    "restores the C=O",

                    "HCl deprotonates the ketone to an enolate, which attacks the phenyl ring of "
                    "PhSeCl",

                    "PhSeCl adds across the C=O to give a tetrahedral intermediate that then "
                    "eliminates",

                    "Chloride removes an &alpha; hydrogen, and the resulting carbanion attacks "
                    "selenium",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The same enol mechanism as acid-catalyzed halogenation, with "
                    "PhSeCl in place of Br<sub>2</sub>.</strong></p>"
                    "<p>The phrase &ldquo;acid-catalyzed &alpha;-substitution&rdquo; in the "
                    "problem statement is the whole hint. Every reaction of that class runs "
                    "through the <strong>enol</strong>:</p>"
                    "<ol>"
                    "<li><strong>HCl protonates the carbonyl oxygen</strong>, and loss of an "
                    "&alpha; hydrogen gives the enol.</li>"
                    "<li><strong>The enol attacks the electrophile.</strong> Its C=C is "
                    "electron-rich, and PhSeCl carries a partial positive charge on selenium "
                    "(chlorine is the more electronegative). So the &alpha; carbon attacks "
                    "<strong>selenium</strong>, displacing chloride &mdash; forming a new "
                    "C&ndash;Se bond exactly where a C&ndash;Br bond would form in a "
                    "bromination.</li>"
                    "<li><strong>Loss of the O&ndash;H proton</strong> regenerates the ketone and "
                    "returns the catalyst.</li>"
                    "</ol>"
                    "<p><strong>Why the alternatives fail.</strong> HCl is an acid, so it cannot "
                    "produce an enolate &mdash; and chloride is far too weak a base to remove an "
                    "&alpha; hydrogen and generate a free carbanion. The phenyl ring is not the "
                    "electrophilic site; selenium is. And addition across the C=O would be "
                    "carbonyl addition, not &alpha;-substitution &mdash; it would put the new "
                    "group on the wrong carbon entirely.</p>"
                    "<p>The reaction earns its place in this chapter because the product is a "
                    "gateway: mild oxidation of an &alpha;-phenylseleno ketone triggers a "
                    "<em>syn</em> elimination that installs a C=C, converting a ketone into its "
                    "&alpha;,&beta;-unsaturated counterpart.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch22_HW.md",
              preview_name="PREVIEW_U26_Ch22_HW.html",
              heading="CHEM 8C U26 — Chapter 22 HW banks")
