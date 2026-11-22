#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 22 question banks (McMurry/OpenStax Organic
Chemistry 10e) -- Carbonyl Alpha-Substitution Reactions.

Question data only; packaging lives in qtipack.py.

    python3 build_ch22.py

Bank 1 (tautomerization / enolates) draws on 22.20, 22.26, 22.27, 22.37,
22.39, 22.40, 22.41, 22.50, 22.51, 22.52, 22.59.
Bank 2 (halogenation / alkylation) draws on 22.21, 22.22, 22.23, 22.25,
22.42, 22.43, 22.45, 22.47, 22.54, 22.58.
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch22")


# --------------------------------------------------------------------------
# Question data
# --------------------------------------------------------------------------

BANKS = [
    {
        "id": "bank_enols_tautomers",
        "zip_name": "CHEM8C_U26_Ch22_1_EnolsTautomers.zip",
        "title": "CHEM 8C U26 - Tautomerization and Enolates (Ch. 22)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "22.20, 22.26, 22.27, 22.37, 22.39, 22.40, 22.41, 22.50, 22.51, "
                       "22.52, 22.59.",
        "questions": [
            {
                "title": "Enol to keto tautomerization",
                "source": "McMurry 10e, Problem 22.20(a)",
                "stem": ("<p>The enol shown is placed in water containing a trace of acid.</p>"
                         "<p>What is the keto tautomer?</p>"),
                "scheme": [mol("CC=C(O)C"), arrow(["H_3O^+ (cat.)", "H_2O"]), QMARK],
                "scheme_alt": ("An enol, 2-buten-2-ol, in water with catalytic acid, giving its "
                               "keto tautomer."),
                "choices": [
                    "2-Butanone",
                    "Butanal",
                    "2-Butanol",
                    "2-Methylpropanal",
                ],
                "choice_mols": [
                    ([mol("CCC(C)=O")], "2-Butanone"),
                    ([mol("CCCC=O")], "Butanal"),
                    ([mol("CCC(C)O")], "2-Butanol"),
                    ([mol("CC(C)C=O")], "2-Methylpropanal"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>2-Butanone.</strong></p>"
                    "<p>Tautomerization is not a rearrangement of the carbon skeleton &mdash; it "
                    "moves one hydrogen and shifts one double bond. Water protonates the "
                    "electron-rich enol double bond at its terminal carbon, giving a "
                    "resonance-stabilized cation; loss of the O&ndash;H proton then delivers the "
                    "C=O.</p>"
                    "<p>The carbon that bore the &ndash;OH becomes the carbonyl carbon. Since the "
                    "OH sat on C2, the product is the C2 ketone. Note that keto and enol are "
                    "<em>constitutional isomers in equilibrium</em>, not resonance forms &mdash; "
                    "the atoms actually move. For simple ketones the keto form dominates by "
                    "roughly 10<sup>6</sup>:1.</p>"
                ),
            },
            {
                "title": "Which enol can form",
                "source": "McMurry 10e, Problem 22.20(b)",
                "stem": ("<p>3,3-Dimethyl-2-butanone is treated with a catalytic amount of "
                         "hydroxide in water.</p><p>What is the enol tautomer?</p>"),
                "scheme": [mol("CC(=O)C(C)(C)C"), arrow(["‾OH (cat.)", "H_2O"]), QMARK],
                "scheme_alt": ("3,3-Dimethyl-2-butanone with catalytic hydroxide in water, "
                               "giving its enol tautomer."),
                "choices": [
                    "3,3-Dimethyl-1-buten-2-ol",
                    "3,3-Dimethyl-2-butanol",
                    "3,3-Dimethylbutanal",
                    "No enol can form",
                ],
                "choice_mols": [
                    ([mol("C=C(O)C(C)(C)C")], "3,3-Dimethyl-1-buten-2-ol"),
                    ([mol("CC(O)C(C)(C)C")], "3,3-Dimethyl-2-butanol"),
                    ([mol("O=CCC(C)(C)C")], "3,3-Dimethylbutanal"),
                    ([mol("CC(=O)C(C)(C)C")], "3,3-Dimethyl-2-butanone, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Only one enol is possible.</strong></p>"
                    "<p>Enolization requires a hydrogen on a carbon <em>alpha</em> to the "
                    "carbonyl. This ketone has two alpha carbons, but they are not equivalent: "
                    "one is a methyl group (three hydrogens), the other is the quaternary carbon "
                    "of the <em>tert</em>-butyl group, which has <strong>no</strong> hydrogens at "
                    "all.</p>"
                    "<p>Hydroxide can therefore only remove a proton from the methyl side, and "
                    "the double bond of the enol must point that way. Choice B is the alcohol you "
                    "would get from reducing the ketone, and choice C is a constitutional isomer "
                    "with a different skeleton &mdash; neither is a tautomer of the "
                    "starting material.</p>"
                ),
            },
            {
                "title": "Conjugation drives an alkene into conjugation",
                "source": "McMurry 10e, Problem 22.26",
                "stem": ("<p>3-Cyclohexenone (a &beta;,&gamma;-unsaturated ketone) is stirred "
                         "with aqueous acid.</p>"
                         "<p>Which compound predominates at equilibrium?</p>"),
                "scheme": [mol("O=C1CC=CCC1"), arrow(["H_3O^+"]), QMARK],
                "scheme_alt": ("3-Cyclohexenone treated with aqueous acid, giving an equilibrium "
                               "mixture."),
                "choices": [
                    "2-Cyclohexenone",
                    "3-Cyclohexenone (no change)",
                    "Cyclohexanone",
                    "Phenol",
                ],
                "choice_mols": [
                    ([mol("O=C1C=CCCC1")], "2-Cyclohexenone"),
                    ([mol("O=C1CC=CCC1")], "3-Cyclohexenone"),
                    ([mol("O=C1CCCCC1")], "Cyclohexanone"),
                    ([mol("Oc1ccccc1")], "Phenol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The conjugated isomer, 2-cyclohexenone.</strong></p>"
                    "<p>Acid protonates the carbonyl oxygen; loss of a proton from the "
                    "&gamma; position gives a dienol, in which the two double bonds and the "
                    "oxygen lone pairs are all conjugated. Reprotonation at the &alpha; carbon "
                    "then delivers the &alpha;,&beta;-unsaturated ketone.</p>"
                    "<p>The driving force is purely thermodynamic: in the "
                    "&alpha;,&beta;-isomer the C=C and C=O are conjugated, which is worth roughly "
                    "17&nbsp;kJ/mol of extra stabilization. Nothing is oxidized or reduced here, "
                    "so cyclohexanone and phenol are not accessible &mdash; only the position of "
                    "the existing double bond changes.</p>"
                ),
            },
            {
                "title": "Base-catalyzed isomerization of a cyclopentenone",
                "source": "McMurry 10e, Problem 22.27",
                "stem": ("<p>2-Methyl-2-cyclopentenone is treated with aqueous NaOH.</p>"
                         "<p>Which isomer can it be converted into?</p>"),
                "scheme": [mol("O=C1C(C)=CCC1"), arrow(["‾OH", "H_2O"]), QMARK],
                "scheme_alt": ("2-Methyl-2-cyclopentenone treated with aqueous hydroxide, giving "
                               "an isomer."),
                "choices": [
                    "5-Methyl-2-cyclopentenone",
                    "3-Methyl-2-cyclopentenone",
                    "2-Methylcyclopentanone",
                    "2-Methyl-2-cyclopentenol",
                ],
                "choice_mols": [
                    ([mol("O=C1C=CCC1C")], "5-Methyl-2-cyclopentenone"),
                    ([mol("O=C1C=C(C)CC1")], "3-Methyl-2-cyclopentenone"),
                    ([mol("O=C1CCCC1C")], "2-Methylcyclopentanone"),
                    ([mol("OC1C(C)=CCC1")], "2-Methyl-2-cyclopentenol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The 5-substituted isomer.</strong></p>"
                    "<p>Hydroxide removes a proton from the &gamma; carbon (C5, which is allylic "
                    "and alpha-adjacent through the conjugated system). The resulting anion is an "
                    "<strong>extended enolate</strong> whose negative charge is delocalized over "
                    "the oxygen and both ends of the carbon framework.</p>"
                    "<p>Reprotonation can then occur at either terminus, so the methyl group "
                    "effectively migrates between the C2 and C5 positions while the C=C stays "
                    "conjugated to the C=O. Because the double bond never leaves conjugation, no "
                    "oxidation state changes &mdash; the saturated ketone and the alcohol are not "
                    "reachable this way.</p>"
                ),
            },
            {
                "title": "The most acidic hydrogens in a 1,3-diketone",
                "source": "McMurry 10e, Problems 22.37(b), 22.39(a)",
                "stem": ("<p>Consider 1,3-cyclopentanedione.</p>"
                         "<p>Which hydrogens are the most acidic, and why?</p>"),
                "scheme": [mol("O=C1CC(=O)CC1")],
                "scheme_alt": "1,3-Cyclopentanedione.",
                "choices": [
                    "The two hydrogens on the carbon <em>between</em> the two carbonyls, because "
                    "the resulting anion is delocalized onto <em>both</em> oxygens",

                    "The hydrogens on the two carbons adjacent to only one carbonyl, because "
                    "those carbons are less hindered",

                    "The hydrogens on the carbon <em>between</em> the two carbonyls, because that "
                    "carbon bears a partial positive charge",

                    "All the ring hydrogens are equally acidic, because the anion is aromatic",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The C2 hydrogens, flanked by both carbonyls.</strong></p>"
                    "<p>Every alpha hydrogen in this molecule is acidic, but the two at C2 are in "
                    "a special position: removing one gives a carbanion that can delocalize into "
                    "<em>two</em> carbonyl groups rather than one. Three resonance structures "
                    "contribute &mdash; one with the charge on carbon, and two with the charge on "
                    "an electronegative oxygen, which are the important ones.</p>"
                    "<p>The effect is dramatic. A simple ketone alpha hydrogen has "
                    "pK<sub>a</sub> &asymp; 19&ndash;20; a &beta;-diketone's central hydrogens "
                    "come in near pK<sub>a</sub> 9 &mdash; roughly ten orders of magnitude more "
                    "acidic, and acidic enough that ordinary alkoxide bases deprotonate them "
                    "completely. This is exactly why acetoacetic and malonic ester syntheses "
                    "work with NaOEt instead of requiring LDA.</p>"
                ),
            },
            {
                "title": "Why gamma hydrogens are acidic",
                "source": "McMurry 10e, Problem 22.40",
                "stem": ("<p>Treating the &alpha;,&beta;-unsaturated ketone shown with base "
                         "removes a proton from the <strong>&gamma;</strong> carbon &mdash; the "
                         "methyl group at the far end &mdash; rather than from a carbon next to "
                         "the C=O.</p><p>Why are those &gamma; hydrogens acidic?</p>"),
                "scheme": [mol("O=C(c1ccccc1)C=CC"), arrow(["base"]), QMARK],
                "scheme_alt": ("1-Phenyl-2-buten-1-one treated with base, deprotonated at the "
                               "gamma carbon."),
                "choices": [
                    "The resulting anion is an extended enolate: the charge is delocalized "
                    "through the C=C onto the carbonyl oxygen",

                    "The &gamma; carbon is attached to the electron-withdrawing phenyl ring",

                    "The &gamma; hydrogens are vinylic and therefore held by sp<sup>2</sup> "
                    "carbon",

                    "The resulting anion is aromatic",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Extended (vinylogous) enolate stabilization.</strong></p>"
                    "<p>Acidity is about the stability of the <em>anion left behind</em>, not "
                    "about proximity to the carbonyl. Deprotonating the &gamma; carbon gives a "
                    "carbanion whose lone pair is conjugated with the C=C, which is in turn "
                    "conjugated with the C=O. The negative charge is therefore spread over a "
                    "five-atom &pi; system and ends up substantially on the electronegative "
                    "oxygen.</p>"
                    "<p>This is the same stabilization an ordinary enolate enjoys, just relayed "
                    "one double bond further &mdash; which is why the &gamma; position of an "
                    "&alpha;,&beta;-unsaturated carbonyl behaves like an alpha position. The "
                    "phenyl group helps a little, but conjugation to the carbonyl is the "
                    "controlling factor.</p>"
                ),
            },
            {
                "title": "A carbonyl compound that will not enolize",
                "source": "McMurry 10e, Problem 22.41",
                "stem": ("<p>1-Phenyl-2-propenone does <strong>not</strong> give an enolate when "
                         "treated with a strong base such as LDA, even though it has a hydrogen "
                         "on the carbon next to the carbonyl group.</p><p>Why not?</p>"),
                "scheme": [mol("O=C(c1ccccc1)C=C")],
                "scheme_alt": "1-Phenyl-2-propenone, phenyl vinyl ketone.",
                "choices": [
                    "Its &alpha; hydrogen is vinylic &mdash; on an sp<sup>2</sup> carbon of the "
                    "C=C &mdash; and the resulting anion cannot overlap with the carbonyl "
                    "&pi; system",

                    "LDA is too sterically hindered to reach the &alpha; hydrogen",

                    "The molecule has no &alpha; carbon at all",

                    "The phenyl ring deactivates the carbonyl group toward deprotonation",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The &alpha; hydrogen is vinylic.</strong></p>"
                    "<p>Enolate formation requires that the carbanion's lone pair sit in a "
                    "p orbital that is parallel to, and can overlap with, the carbonyl &pi; "
                    "system. In this compound the only hydrogen on the &alpha; carbon lies in the "
                    "plane of the C=C double bond, so removing it would leave the electron pair "
                    "in an sp<sup>2</sup> orbital pointing <em>sideways</em>, perpendicular to "
                    "the &pi; system.</p>"
                    "<p>No overlap means no delocalization onto oxygen, and no resonance "
                    "stabilization. Vinylic hydrogens have pK<sub>a</sub> &asymp; 44 &mdash; even "
                    "LDA cannot touch them. Compare an ordinary alpha C&ndash;H at "
                    "pK<sub>a</sub> &asymp; 20.</p>"
                ),
            },
            {
                "title": "Counting acidic hydrogens by deuterium exchange",
                "source": "McMurry 10e, Problem 22.50",
                "stem": ("<p>Cyclohexanone (MW = 98) is treated with NaOD in D<sub>2</sub>O. The "
                         "product is isolated and found by mass spectrometry to have "
                         "MW = 102.</p>"
                         "<p>How many acidic hydrogens does cyclohexanone have?</p>"),
                "scheme": [mol("O=C1CCCCC1"), arrow(["NaOD", "D_2O"]), txt("MW = 102", 15)],
                "scheme_alt": ("Cyclohexanone treated with sodium deuteroxide in heavy water, "
                               "giving a product of molecular weight 102."),
                "choices": [
                    "Four",
                    "Two",
                    "Six",
                    "Ten",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Four.</strong></p>"
                    "<p>Each acidic hydrogen is removed by base and replaced by deuterium from "
                    "the solvent. Deuterium weighs 2 and hydrogen weighs 1, so <em>every "
                    "exchange raises the molecular weight by exactly one unit</em>. "
                    "102 &minus; 98 = 4, so four hydrogens exchanged.</p>"
                    "<p>That matches the structure: cyclohexanone has two &alpha; carbons, each "
                    "carrying two hydrogens. The remaining six ring hydrogens are ordinary "
                    "unactivated C&ndash;H bonds (pK<sub>a</sub> &asymp; 60) and never come off. "
                    "Note that exchange happens repeatedly and reversibly &mdash; enolate "
                    "formation is fast, so given time all four positions equilibrate with the "
                    "solvent pool.</p>"
                ),
            },
            {
                "title": "Which ketone racemizes in base",
                "source": "McMurry 10e, Problems 22.51, 22.52",
                "stem": ("<p>Optically active (<em>R</em>)-2-methylcyclohexanone is racemized by "
                         "aqueous NaOH, but (<em>S</em>)-3-methylcyclohexanone is recovered with "
                         "its optical activity intact.</p><p>What accounts for the "
                         "difference?</p>"),
                "scheme": [mol("C[C@@H]1CCCCC1=O"), txt("and", 15),
                           mol("C[C@H]1CCCC(=O)C1")],
                "scheme_alt": ("(R)-2-methylcyclohexanone and (S)-3-methylcyclohexanone shown "
                               "side by side."),
                "choices": [
                    "In the 2-methyl isomer the chirality center <em>is</em> the &alpha; carbon, "
                    "so it becomes planar and sp<sup>2</sup> in the enol/enolate; in the "
                    "3-methyl isomer it is not",

                    "The 3-methyl isomer has no &alpha; hydrogens, so it cannot enolize at all",

                    "The 3-methyl isomer is achiral",

                    "Hydroxide is not basic enough to deprotonate the 3-methyl isomer",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>It depends on whether the stereocenter is the carbon that "
                    "enolizes.</strong></p>"
                    "<p>Both ketones enolize readily &mdash; both have &alpha; hydrogens. The "
                    "difference is <em>where</em> the stereocenter sits.</p>"
                    "<p>In 2-methylcyclohexanone, C2 carries the methyl group <em>and</em> is "
                    "alpha to the carbonyl. Removing its hydrogen flattens it to "
                    "sp<sup>2</sup> in the enolate, destroying the stereochemical information. "
                    "Reprotonation then occurs from either face with equal probability, so a "
                    "50:50 mixture of enantiomers accumulates.</p>"
                    "<p>In 3-methylcyclohexanone the stereocenter is at C3, one carbon removed "
                    "from the action. Enolization happens at C2 and C6, and C3 keeps its four "
                    "different groups and its configuration throughout. The molecule is still "
                    "chiral &mdash; it simply never loses its stereochemistry.</p>"
                ),
            },
            {
                "title": "A bulky Grignard reagent acting as a base",
                "source": "McMurry 10e, Problem 22.59",
                "stem": ("<p>Cyclohexanone plus <em>tert</em>-butylmagnesium bromide gives only "
                         "about 1% of the expected addition product; 99% of the cyclohexanone is "
                         "recovered. But if D<sub>3</sub>O<sup>+</sup> is added to the mixture "
                         "afterward, the “unreacted” cyclohexanone is found to contain "
                         "one deuterium.</p><p>What explains this?</p>"),
                "scheme": [mol("O=C1CCCCC1"), PLUS, txt("(CH_3)_3CMgBr"),
                           arrow(["then D_3O^+"]), mol("[2H]C1CCCCC1=O")],
                "scheme_alt": ("Cyclohexanone with tert-butylmagnesium bromide, then deuterated "
                               "acid workup, giving alpha-deuterated cyclohexanone."),
                "choices": [
                    "The bulky Grignard reagent acts as a <em>base</em>, removing an &alpha; "
                    "proton to give the magnesium enolate, which is then deuterated on workup",

                    "The Grignard reagent adds to the carbonyl and then eliminates again",

                    "Cyclohexanone exchanges its &alpha; hydrogens spontaneously with the ether "
                    "solvent",

                    "<em>tert</em>-Butylmagnesium bromide reduces the ketone to an alkoxide",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The Grignard reagent is behaving as a base, not a "
                    "nucleophile.</strong></p>"
                    "<p>Grignard reagents are both strongly nucleophilic and strongly basic. "
                    "Nucleophilic addition to the carbonyl requires the reagent's carbon to reach "
                    "the carbonyl carbon head-on, and a <em>tert</em>-butyl group is far too "
                    "bulky to do that efficiently &mdash; hence only 1% addition.</p>"
                    "<p>Proton abstraction, by contrast, only requires reaching a small hydrogen "
                    "on the periphery of the molecule, which even a hindered base manages easily. "
                    "So the dominant reaction is acid&ndash;base: the reagent takes an &alpha; "
                    "proton, releasing isobutane and forming the magnesium enolate.</p>"
                    "<p>That enolate is invisible until you quench it. Adding "
                    "D<sub>3</sub>O<sup>+</sup> protonates &mdash; strictly, deuterates &mdash; "
                    "the enolate at its &alpha; carbon, so the recovered ketone carries exactly "
                    "one deuterium. The starting material was never truly unreacted.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_halogenation_alkylation",
        "zip_name": "CHEM8C_U26_Ch22_2_HalogenationAlkylation.zip",
        "title": "CHEM 8C U26 - Halogenation and Alkylation (Ch. 22)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "22.21, 22.22, 22.23, 22.25, 22.42, 22.43, 22.45, 22.47, 22.54, 22.58.",
        "questions": [
            {
                "title": "Acid-catalyzed alpha bromination",
                "source": "McMurry 10e, Problem 22.21(a)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CCCC=O"), arrow(["Br_2", "CH_3CO_2H"]), QMARK],
                "scheme_alt": ("Butanal treated with bromine in acetic acid, giving an unknown "
                               "product."),
                "choices": [
                    "2-Bromobutanal",
                    "4-Bromobutanal",
                    "2,2-Dibromobutanal",
                    "Butanoic acid",
                ],
                "choice_mols": [
                    ([mol("CCC(Br)C=O")], "2-Bromobutanal"),
                    ([mol("BrCCCC=O")], "4-Bromobutanal"),
                    ([mol("CCC(Br)(Br)C=O")], "2,2-Dibromobutanal"),
                    ([mol("CCCC(=O)O")], "Butanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Bromination occurs at the &alpha; carbon.</strong></p>"
                    "<p>Acetic acid catalyzes formation of a small equilibrium concentration of "
                    "the enol. The enol's C=C is electron-rich &mdash; the oxygen lone pair is "
                    "donated into it &mdash; so it attacks Br<sub>2</sub> the way any nucleophilic "
                    "alkene would. Loss of the O&ndash;H proton restores the carbonyl, leaving "
                    "bromine on the carbon that was the enol's terminus: the &alpha; carbon.</p>"
                    "<p>Only positions that can enolize are halogenated, which rules out C4. And "
                    "under <em>acidic</em> conditions the reaction reliably stops at "
                    "monobromination, because the electron-withdrawing bromine makes the second "
                    "enolization harder, not easier.</p>"
                ),
            },
            {
                "title": "LDA-mediated ester alkylation",
                "source": "McMurry 10e, Problem 22.22(a)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CCC(=O)OC"),
                           arrow(["1. LDA", "2. CH_3CH_2Br"]), QMARK],
                "scheme_alt": ("Methyl propanoate treated with LDA, then ethyl bromide, giving "
                               "an unknown product."),
                "choices": [
                    "Methyl 2-methylbutanoate",
                    "Methyl pentanoate",
                    "Ethyl propanoate",
                    "Methyl 2,2-dimethylpropanoate",
                ],
                "choice_mols": [
                    ([mol("CCC(C)C(=O)OC")], "Methyl 2-methylbutanoate"),
                    ([mol("CCCCC(=O)OC")], "Methyl pentanoate"),
                    ([mol("CCC(=O)OCC")], "Ethyl propanoate"),
                    ([mol("CC(C)(C)C(=O)OC")], "Methyl 2,2-dimethylpropanoate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The new ethyl group goes on the &alpha; carbon.</strong></p>"
                    "<p>LDA is a strong, very bulky base. It removes the &alpha; proton "
                    "irreversibly and completely, converting the ester to its enolate without "
                    "adding to the carbonyl (its bulk prevents that). The enolate carbon is then "
                    "a good nucleophile and does an S<sub>N</sub>2 displacement on ethyl "
                    "bromide.</p>"
                    "<p>So the ethyl group ends up bonded to the carbon alpha to the ester "
                    "carbonyl, giving a branch there. Choice C would require the alkyl group to "
                    "attack the ester <em>oxygen</em> &mdash; a transesterification, not an "
                    "alkylation &mdash; and choice B puts the new carbons at the end of the chain "
                    "instead of at the branch point.</p>"
                ),
            },
            {
                "title": "Stereochemistry of beta-keto acid decarboxylation",
                "source": "McMurry 10e, Problem 22.23(a)",
                "stem": ("<p>The optically active &beta;-keto acid shown is decarboxylated by "
                         "heating in aqueous acid, the conditions used at the end of an "
                         "acetoacetic ester synthesis.</p>"
                         "<p>Is the ketone product optically active?</p>"),
                "scheme": [mol("CC(=O)C(C)(CC)C(=O)O"), arrow(["H_3O^+", "heat"]), QMARK],
                "scheme_alt": ("An optically active beta-keto acid heated in aqueous acid, "
                               "losing carbon dioxide."),
                "choices": [
                    "No &mdash; the product is racemic, because the chirality center becomes part "
                    "of an achiral enol intermediate",

                    "Yes &mdash; the configuration is retained, because CO<sub>2</sub> leaves "
                    "from a different carbon",

                    "Yes &mdash; the configuration is inverted, because CO<sub>2</sub> leaves "
                    "with backside attack",

                    "No &mdash; the product has no chirality center at all",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Racemic.</strong></p>"
                    "<p>Decarboxylation of a &beta;-keto acid goes through a cyclic six-membered "
                    "transition state: the carboxyl O&ndash;H hydrogen bonds to the ketone "
                    "oxygen, electrons flow around the ring, and CO<sub>2</sub> departs. The "
                    "immediate product is not the ketone but its <strong>enol</strong>.</p>"
                    "<p>That enol is the key. The carbon that was the stereocenter is now "
                    "sp<sup>2</sup> and trigonal planar, so its three-dimensional information is "
                    "gone. When the enol tautomerizes, the proton can add to either face with "
                    "equal probability, producing both enantiomers in equal amounts.</p>"
                    "<p>Contrast part (b) of this problem, where the stereocenter is one carbon "
                    "further away and never becomes part of the enol &mdash; there the product "
                    "<em>is</em> optically active. The rule is the same one that governs "
                    "racemization of 2- versus 3-methylcyclohexanone.</p>"
                ),
            },
            {
                "title": "Why monohalogenation needs acid, not base",
                "source": "McMurry 10e, Problem 22.25",
                "stem": ("<p>A ketone treated with one equivalent of Br<sub>2</sub> under "
                         "<em>acidic</em> conditions gives the &alpha;-monobromo product in high "
                         "yield. Under <em>basic</em> conditions the monobromo product is very "
                         "hard to isolate.</p><p>Why?</p>"),
                "choices": [
                    "In base, the electron-withdrawing &alpha; bromine makes the remaining "
                    "&alpha; hydrogens <em>more</em> acidic, so the second halogenation is faster "
                    "than the first",

                    "In base, bromine is a much stronger electrophile than it is in acid",

                    "In base, the ketone is protonated and therefore more reactive",

                    "In base, Br<sub>2</sub> is destroyed before it can react with the ketone",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The first bromine speeds up the second one &mdash; but only under "
                    "basic conditions.</strong></p>"
                    "<p><em>Basic conditions.</em> The rate-limiting step is enolate formation. "
                    "Once one bromine is installed, its inductive electron withdrawal stabilizes "
                    "the negative charge of the next enolate, so the remaining &alpha; hydrogens "
                    "are <em>more</em> acidic than those of the starting ketone. Each successive "
                    "halogenation is therefore faster than the last, and the reaction runs away "
                    "to the polyhalogenated product &mdash; which is exactly what makes the "
                    "haloform reaction possible.</p>"
                    "<p><em>Acidic conditions.</em> Here the rate-limiting step is protonation of "
                    "the carbonyl oxygen to form the enol. The same inductive withdrawal now "
                    "works in the opposite direction: it pulls electron density away from the "
                    "carbonyl oxygen, making the brominated ketone <em>harder</em> to protonate "
                    "and slower to enolize. The reaction therefore stalls after one "
                    "substitution, which is what you want for a clean monohalogenation.</p>"
                ),
            },
            {
                "title": "Alkylation of a 1,3-diketone",
                "source": "McMurry 10e, Problem 22.42(b)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("O=C1CC(=O)CC1"),
                           arrow(["1. Na^+ ‾OEt", "2. CH_3I"]), QMARK],
                "scheme_alt": ("1,3-Cyclopentanedione treated with sodium ethoxide, then methyl "
                               "iodide."),
                "choices": [
                    "2-Methyl-1,3-cyclopentanedione",
                    "4-Methyl-1,3-cyclopentanedione",
                    "2,2-Dimethyl-1,3-cyclopentanedione",
                    "No reaction",
                ],
                "choice_mols": [
                    ([mol("O=C1C(C)C(=O)CC1")], "2-Methyl-1,3-cyclopentanedione"),
                    ([mol("O=C1CC(=O)C(C)C1")], "4-Methyl-1,3-cyclopentanedione"),
                    ([mol("O=C1C(C)(C)C(=O)CC1")], "2,2-Dimethyl-1,3-cyclopentanedione"),
                    ([mol("O=C1CC(=O)CC1")], "1,3-Cyclopentanedione, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Methylation at C2, between the two carbonyls.</strong></p>"
                    "<p>Ethoxide (pK<sub>a</sub> of EtOH &asymp; 16) is strong enough to fully "
                    "deprotonate the C2 position (pK<sub>a</sub> &asymp; 5&ndash;9) but not the "
                    "ordinary alpha positions (pK<sub>a</sub> &asymp; 20). The doubly stabilized "
                    "enolate forms cleanly and selectively, then does an S<sub>N</sub>2 "
                    "displacement on CH<sub>3</sub>I.</p>"
                    "<p>Only <strong>one</strong> methyl is installed here because only one "
                    "equivalent of base and halide were used. Adding a second equivalent of each "
                    "would give the 2,2-dimethyl product, since C2 still has a second acidic "
                    "hydrogen &mdash; a point worth watching in malonic and acetoacetic ester "
                    "syntheses, where you must count equivalents deliberately.</p>"
                ),
            },
            {
                "title": "Which compound gives a positive haloform test",
                "source": "McMurry 10e, Problems 22.42(d), 22.47",
                "stem": ("<p>Which of these compounds undergoes the <strong>haloform "
                         "reaction</strong> when treated with I<sub>2</sub> and aqueous "
                         "NaOH?</p>"),
                "choices": [
                    "Acetophenone",
                    "Propanal",
                    "Acetic acid",
                    "Acetonitrile",
                ],
                "choice_mols": [
                    ([mol("CC(=O)c1ccccc1")], "Acetophenone, a methyl ketone"),
                    ([mol("CCC=O")], "Propanal"),
                    ([mol("CC(=O)O")], "Acetic acid"),
                    ([mol("CC#N")], "Acetonitrile"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Acetophenone &mdash; it is a methyl ketone.</strong></p>"
                    "<p>The haloform reaction is a specific test for the CH<sub>3</sub>C=O "
                    "group. Under basic conditions all three hydrogens of that methyl are "
                    "replaced by halogen (each substitution accelerating the next). The "
                    "resulting &ndash;CI<sub>3</sub> group is then displaced by hydroxide in a "
                    "nucleophilic acyl substitution, giving a carboxylate plus CHI<sub>3</sub> "
                    "&mdash; iodoform, a yellow precipitate.</p>"
                    "<p>The other three fail for distinct reasons: propanal's alpha carbon is a "
                    "CH<sub>2</sub>, not a methyl <em>on the carbonyl</em>; acetic acid is "
                    "deprotonated to its unreactive carboxylate by the base; and acetonitrile has "
                    "no carbonyl group at all. This same chemistry is why halogenation in base "
                    "cannot be stopped at one substitution.</p>"
                ),
            },
            {
                "title": "Limits of the malonic ester synthesis",
                "source": "McMurry 10e, Problem 22.43(d)",
                "stem": ("<p>Which of these esters <strong>cannot</strong> be prepared by a "
                         "malonic ester synthesis?</p>"),
                "choices": [
                    "Ethyl 2,2-dimethylpropanoate",
                    "Ethyl pentanoate",
                    "Ethyl 3-methylbutanoate",
                    "Ethyl 2-methylbutanoate",
                ],
                "choice_mols": [
                    ([mol("CC(C)(C)C(=O)OCC")], "Ethyl 2,2-dimethylpropanoate"),
                    ([mol("CCCCC(=O)OCC")], "Ethyl pentanoate"),
                    ([mol("CC(C)CC(=O)OCC")], "Ethyl 3-methylbutanoate"),
                    ([mol("CCC(C)C(=O)OCC")], "Ethyl 2-methylbutanoate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Ethyl 2,2-dimethylpropanoate &mdash; its &alpha; carbon is "
                    "trisubstituted.</strong></p>"
                    "<p>Count what the method can deliver. Diethyl malonate starts with "
                    "<em>two</em> acidic hydrogens on its central carbon, so at most two alkyl "
                    "groups can be installed there. After hydrolysis and decarboxylation, that "
                    "carbon ends up bearing: the two alkyl groups you added, one hydrogen, and "
                    "the CO<sub>2</sub>H. The &alpha; carbon of the product can therefore be "
                    "<em>disubstituted</em> at most.</p>"
                    "<p>2,2-Dimethylpropanoate needs three methyl groups on the &alpha; carbon "
                    "and no hydrogen &mdash; one alkylation too many. The other three are all "
                    "reachable: pentanoate from 1-bromopropane, 3-methylbutanoate from "
                    "2-bromopropane, and 2-methylbutanoate from two successive alkylations with "
                    "bromoethane and bromomethane.</p>"
                ),
            },
            {
                "title": "Planning an acetoacetic ester synthesis",
                "source": "McMurry 10e, Problem 22.45(a)",
                "stem": ("<p>Which sequence prepares 3-ethyl-2-pentanone from ethyl "
                         "acetoacetate?</p>"),
                "scheme": [mol("CC(=O)CC(=O)OCC"), arrow(["?"]), mol("CCC(CC)C(C)=O")],
                "scheme_alt": ("Ethyl acetoacetate converted to 3-ethyl-2-pentanone by unknown "
                               "reagents."),
                "choices": [
                    "1. 2 Na<sup>+</sup> <sup>&minus;</sup>OEt &nbsp;&rarr;&nbsp; "
                    "2. 2 CH<sub>3</sub>CH<sub>2</sub>Br &nbsp;&rarr;&nbsp; "
                    "3. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. Na<sup>+</sup> <sup>&minus;</sup>OEt &nbsp;&rarr;&nbsp; "
                    "2. CH<sub>3</sub>CH<sub>2</sub>Br &nbsp;&rarr;&nbsp; "
                    "3. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. Na<sup>+</sup> <sup>&minus;</sup>OEt &nbsp;&rarr;&nbsp; "
                    "2. CH<sub>3</sub>CH<sub>2</sub>CH<sub>2</sub>Br &nbsp;&rarr;&nbsp; "
                    "3. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. 2 Na<sup>+</sup> <sup>&minus;</sup>OEt &nbsp;&rarr;&nbsp; "
                    "2. 2 CH<sub>3</sub>Br &nbsp;&rarr;&nbsp; "
                    "3. H<sub>3</sub>O<sup>+</sup>, heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two alkylations, both with bromoethane.</strong></p>"
                    "<p>Work backwards from the target. An acetoacetic ester synthesis always "
                    "delivers a <strong>methyl ketone</strong>, CH<sub>3</sub>CO&ndash;, with any "
                    "new groups attached at the carbon alpha to it. In 3-ethyl-2-pentanone that "
                    "&alpha; carbon (C3) carries two ethyl groups.</p>"
                    "<p>Two alkyl groups means two full alkylation cycles: deprotonate with "
                    "ethoxide, alkylate with CH<sub>3</sub>CH<sub>2</sub>Br, then repeat. The "
                    "final H<sub>3</sub>O<sup>+</sup>/heat step hydrolyzes the ester and "
                    "decarboxylates the resulting &beta;-keto acid, releasing CO<sub>2</sub> and "
                    "unveiling the ketone.</p>"
                    "<p>One cycle (choice B) leaves an ethyl group short; propyl bromide "
                    "(choice C) puts the wrong carbon count in one branch; and two methylations "
                    "(choice D) would give 3-methyl-2-butanone.</p>"
                ),
            },
            {
                "title": "Making the second alkylation go where you want",
                "source": "McMurry 10e, Problem 22.54(c)",
                "stem": ("<p>Which reagents convert 2-methylcyclohexanone into "
                         "<strong>2,6</strong>-dimethylcyclohexanone rather than the 2,2-isomer?"
                         "</p>"),
                "scheme": [mol("CC1CCCCC1=O"), arrow(["?"]), mol("CC1CCCC(C)C1=O")],
                "scheme_alt": ("2-Methylcyclohexanone converted to 2,6-dimethylcyclohexanone by "
                               "unknown reagents."),
                "choices": [
                    "1. LDA &nbsp;&rarr;&nbsp; 2. CH<sub>3</sub>I",
                    "1. Na<sup>+</sup> <sup>&minus;</sup>OEt &nbsp;&rarr;&nbsp; "
                    "2. CH<sub>3</sub>I",
                    "1. CH<sub>3</sub>MgBr &nbsp;&rarr;&nbsp; 2. H<sub>3</sub>O<sup>+</sup>",
                    "1. Br<sub>2</sub>, CH<sub>3</sub>CO<sub>2</sub>H &nbsp;&rarr;&nbsp; "
                    "2. CH<sub>3</sub>I",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>LDA, then CH<sub>3</sub>I.</strong></p>"
                    "<p>2-Methylcyclohexanone has two different &alpha; carbons, and the choice "
                    "of base decides which enolate forms:</p>"
                    "<ul>"
                    "<li><strong>LDA</strong> is very bulky and very strong. It removes a proton "
                    "essentially irreversibly, and its bulk steers it to the <em>less hindered</em> "
                    "&alpha; carbon (C6, the CH<sub>2</sub>). This is the <strong>kinetic "
                    "enolate</strong>, and alkylating it puts the new methyl at C6 &mdash; giving "
                    "the 2,6-product.</li>"
                    "<li><strong>Ethoxide</strong> deprotonates reversibly, so the two enolates "
                    "equilibrate and the more stable, more substituted one wins. That is the "
                    "<strong>thermodynamic enolate</strong> at C2, which would give the "
                    "2,2-product.</li>"
                    "</ul>"
                    "<p>Be aware this selectivity is good but not perfect &mdash; some "
                    "2,2-dimethylcyclohexanone is typically formed alongside the desired "
                    "product.</p>"
                ),
            },
            {
                "title": "A malonic ester synthesis that cannot work",
                "source": "McMurry 10e, Problem 22.58(b)",
                "stem": ("<p>The synthesis shown does not work.</p>"
                         "<p>What is wrong with it?</p>"),
                "scheme": [mol("CCOC(=O)CC(=O)OCC"), PLUS, mol("Brc1ccccc1"),
                           arrow(["Na^+ ‾OEt"]), txt("fails", 16)],
                "scheme_alt": ("Diethyl malonate and bromobenzene with sodium ethoxide, a "
                               "reaction that fails."),
                "choices": [
                    "Aryl halides do not undergo S<sub>N</sub>2 reactions",
                    "Diethyl malonate has no acidic hydrogens",
                    "Sodium ethoxide is not basic enough to deprotonate diethyl malonate",
                    "Bromobenzene reacts with ethoxide before the malonate can attack it",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The alkylation step is an S<sub>N</sub>2 reaction, and "
                    "bromobenzene cannot do S<sub>N</sub>2.</strong></p>"
                    "<p>Everything before the alkylation is fine: diethyl malonate's central "
                    "hydrogens have pK<sub>a</sub> &asymp; 13, so ethoxide deprotonates it "
                    "readily to give a well-behaved stabilized enolate.</p>"
                    "<p>The problem is the electrophile. S<sub>N</sub>2 requires backside attack "
                    "on the carbon bearing the leaving group, but in bromobenzene that carbon is "
                    "sp<sup>2</sup> and its backside is blocked by the benzene ring itself. The "
                    "C&ndash;Br bond also has partial double-bond character from ring "
                    "conjugation, making it stronger than an ordinary C&ndash;Br bond.</p>"
                    "<p>The same restriction applies to vinylic halides, and it is why malonic "
                    "and acetoacetic ester syntheses are limited to primary (and to a lesser "
                    "extent secondary) alkyl halides &mdash; tertiary halides fail too, but by "
                    "elimination rather than by being unreactive.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch22.md",
              preview_name="PREVIEW_U26_Ch22.html",
              heading="CHEM 8C U26 — Chapter 22 question banks")
