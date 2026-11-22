#!/usr/bin/env python3
"""
CHEM 8C Chapter 30 -- PRACTICE banks (pericyclic reactions).

Ten items per bank, parallel to but not identical with the homework banks
(build_ch30_hw.py). Same skills, different substrates and framings, so a
student who worked the homework should do well:

  Electrocyclizations Practice   -- counting pi electrons, thermal vs
     photochemical, con- vs disrotatory, stereochemical outcome, ring opening,
     and planning conditions to reach a target isomer.  (cf. HW 30.19/22/23)

  Cope & Claisen Practice        -- [3,3] classification, Cope products,
     aliphatic and aryl Claisen, tautomerization, para-Claisen, allyl
     inversion, propargyl Claisen.  (cf. HW 30.33/45)

As in the homework banks, rotational mode and cis/trans outcomes are asked in
words: a flat skeletal drawing cannot depict conrotatory vs disrotatory motion.

Question data only; packaging lives in qtipack.py.

    python3 build_ch30_practice.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "Ch30_Practice")

CHAIN = (430, 190)

# --- polyenes (E/Z markers verified against RDKit) --------------------------
OCTATRIENE_EZE = r"C/C=C/C=C\C=C\C"            # (2E,4Z,6E)-octa-2,4,6-triene
HEXADIENE_EE = "C/C=C/C=C/C"                   # (2E,4E)-hexa-2,4-diene
HEXADIENE_EZ = r"C/C=C/C=C\C"                  # (2E,4Z)-hexa-2,4-diene
HEXADIENE_ZZ = r"C/C=C\C=C/C"                  # (2Z,4Z)-hexa-2,4-diene
DECATETRAENE = r"C/C=C/C=C\C=C/C=C/C"          # (2E,4Z,6Z,8E)-deca-2,4,6,8-tetraene

# --- sigmatropic substrates ------------------------------------------------
METHYLHEXADIENE = "C=CC(C)CC=C"                # 3-methylhexa-1,5-diene
HEPTADIENE_15 = "C=CCC/C=C/C"                  # hepta-1,5-diene
HEPTADIENE_16 = "C=CCCCC=C"                    # hepta-1,6-diene
METHYLHEXADIENE_2 = "C=C(C)CCC=C"              # 2-methylhexa-1,5-diene

ALLYL_VINYL_ETHER = "C=COCC=C"
PENTENAL = "O=CCCC=C"
PENTENONE = "CC(=O)CC=C"
PENTANAL = "O=CCCCC"

PROPARGYL_VINYL_ETHER = "C=COCC#C"
PENTADIENAL = "O=CCC=C=C"                      # penta-3,4-dienal (an allene)

ALLYL_PHENYL_ETHER = "C=CCOc1ccccc1"
O_ALLYLPHENOL = "C=CCc1ccccc1O"
P_ALLYLPHENOL = "C=CCc1ccc(O)cc1"

CROTYL_PHENYL_ETHER = "C/C=C/COc1ccccc1"
BRANCHED_PHENOL = "C=CC(C)c1ccccc1O"           # 2-(but-3-en-2-yl)phenol
LINEAR_PHENOL = "C/C=C/Cc1ccccc1O"             # 2-(but-2-en-1-yl)phenol

BLOCKED_ETHER = "C=CCOc1c(C)cccc1C"            # allyl 2,6-dimethylphenyl ether
PARA_PRODUCT = "C=CCc1cc(C)c(O)c(C)c1"         # 4-allyl-2,6-dimethylphenol


MODE_CHOICES = [
    "Disrotatory; the two methyl groups end up <strong>cis</strong>",
    "Conrotatory; the two methyl groups end up <strong>trans</strong>",
    "Disrotatory; the two methyl groups end up <strong>trans</strong>",
    "Conrotatory; the two methyl groups end up <strong>cis</strong>",
]


BANKS = [
    {
        "id": "bank_electrocyclic_practice",
        "zip_name": "CHEM8C_Ch30_1_Electrocyclizations_Practice.zip",
        "title": "CHEM 8C Practice - Electrocyclizations (Ch. 30)",
        "description": "Ten practice items on electrocyclic reactions: electron counting, "
                       "thermal vs photochemical conditions, conrotatory vs disrotatory motion, "
                       "and stereochemical outcomes.",
        "questions": [
            {
                "title": "Practice - 6 pi thermal ring closure",
                "source": "Practice, cf. Problem 30.23",
                "stem": ("<p>(2<em>E</em>,4<em>Z</em>,6<em>E</em>)-Octa-2,4,6-triene is heated, "
                         "closing to a 5,6-dimethyl-1,3-cyclohexadiene.</p>"
                         "<p>What is the rotational mode, and how are the two methyl groups "
                         "related in the product?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(OCTATRIENE_EZE), arrow(["heat"]), QMARK],
                "scheme_alt": "(2E,4Z,6E)-Octa-2,4,6-triene heated to close a six-membered ring.",
                "choices": MODE_CHOICES,
                "correct": 0,
                "feedback": (
                    "<p><strong>Disrotatory, and the methyls end up <em>cis</em>.</strong></p>"
                    "<p><strong>Count:</strong> three conjugated double bonds = "
                    "<strong>6&pi;</strong>, three electron pairs.</p>"
                    "<p><strong>Apply the rule:</strong> a 4<em>n</em>+2 system under "
                    "<strong>thermal</strong> conditions is <strong>disrotatory</strong>. The "
                    "ground-state HOMO of a hexatriene has terminal lobes of the same sign on the "
                    "same face, so the two ends must rotate in <em>opposite</em> senses to "
                    "overlap constructively.</p>"
                    "<p><strong>Read the stereochemistry:</strong> disrotatory motion carries the "
                    "two terminal methyl groups onto the same face of the new ring &mdash; "
                    "<em>cis</em>.</p>"
                    "<p>This is the archetypal 6&pi; closure. The same logic governs the "
                    "cyclononatriene of Problem 30.23, where the two ring-junction hydrogens end "
                    "up cis for exactly this reason.</p>"
                ),
            },
            {
                "title": "Practice - Same triene, photochemical conditions",
                "source": "Practice, cf. Problem 30.22",
                "stem": ("<p>(2<em>E</em>,4<em>Z</em>,6<em>E</em>)-Octa-2,4,6-triene is now "
                         "irradiated instead of heated.</p>"
                         "<p>What is the rotational mode, and how are the methyl groups related "
                         "in the product?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(OCTATRIENE_EZE), arrow(["hv"]), QMARK],
                "scheme_alt": "(2E,4Z,6E)-Octa-2,4,6-triene irradiated with light.",
                "choices": [
                    "Conrotatory; the two methyl groups end up <strong>trans</strong>",
                    "Disrotatory; the two methyl groups end up <strong>cis</strong>",
                    "Conrotatory; the two methyl groups end up <strong>cis</strong>",
                    "Disrotatory; the two methyl groups end up <strong>trans</strong>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Conrotatory, giving <em>trans</em> methyls &mdash; the exact "
                    "opposite of the thermal reaction.</strong></p>"
                    "<p>Same substrate, same 6&pi; count. What changes is which orbital is "
                    "frontier. Absorbing a photon promotes one electron, so the relevant HOMO "
                    "becomes the <em>excited-state</em> HOMO &mdash; one orbital higher, with one "
                    "more node. Its terminal lobes now have <em>opposite</em> signs on the same "
                    "face, so constructive overlap now requires both ends to rotate in the "
                    "<strong>same</strong> direction.</p>"
                    "<p>Conrotatory motion places the methyls on opposite faces of the new ring: "
                    "<em>trans</em>.</p>"
                    "<p>This pairing is the single most useful thing to memorize about "
                    "electrocyclic reactions &mdash; <strong>light reverses every thermal "
                    "selection rule</strong>, so it also reverses the stereochemistry.</p>"
                ),
            },
            {
                "title": "Practice - 4 pi thermal closure of an (E,E) diene",
                "source": "Practice, cf. Problem 30.22",
                "stem": ("<p>(2<em>E</em>,4<em>E</em>)-Hexa-2,4-diene is heated, closing to a "
                         "3,4-dimethylcyclobutene.</p>"
                         "<p>What is the rotational mode, and how are the methyls related in the "
                         "product?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(HEXADIENE_EE), arrow(["heat"]), QMARK],
                "scheme_alt": "(2E,4E)-Hexa-2,4-diene heated to close a four-membered ring.",
                "choices": [
                    "Conrotatory; the two methyl groups end up <strong>trans</strong>",
                    "Disrotatory; the two methyl groups end up <strong>cis</strong>",
                    "Conrotatory; the two methyl groups end up <strong>cis</strong>",
                    "Disrotatory; the two methyl groups end up <strong>trans</strong>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Conrotatory, giving the <em>trans</em> product.</strong></p>"
                    "<p><strong>Count:</strong> two conjugated double bonds = "
                    "<strong>4&pi;</strong>, two electron pairs.</p>"
                    "<p><strong>Apply the rule:</strong> a 4<em>n</em> system under "
                    "<strong>thermal</strong> conditions is <strong>conrotatory</strong>. Note "
                    "this is the opposite of the 6&pi; thermal case &mdash; the two counts have "
                    "opposite selection rules under the same conditions, which is why counting "
                    "electrons must always come first.</p>"
                    "<p><strong>Read the stereochemistry:</strong> both methyls start pointing "
                    "&ldquo;outward&rdquo; in the (<em>E,E</em>) diene. Rotating both termini the "
                    "same way sends one methyl up and the other down, so they end up "
                    "<strong>trans</strong> on the cyclobutene ring.</p>"
                ),
            },
            {
                "title": "Practice - 4 pi thermal closure of an (E,Z) diene",
                "source": "Practice, cf. Problem 30.22",
                "stem": ("<p>(2<em>E</em>,4<em>Z</em>)-Hexa-2,4-diene is heated.</p>"
                         "<p>What is the rotational mode, and how are the methyls related in the "
                         "cyclobutene product?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(HEXADIENE_EZ), arrow(["heat"]), QMARK],
                "scheme_alt": "(2E,4Z)-Hexa-2,4-diene heated to close a four-membered ring.",
                "choices": [
                    "Conrotatory; the two methyl groups end up <strong>cis</strong>",
                    "Conrotatory; the two methyl groups end up <strong>trans</strong>",
                    "Disrotatory; the two methyl groups end up <strong>cis</strong>",
                    "Disrotatory; the two methyl groups end up <strong>trans</strong>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Still conrotatory &mdash; but now the product is "
                    "<em>cis</em>.</strong></p>"
                    "<p>The <em>mode</em> is fixed by the electron count and the conditions: "
                    "4&pi;, thermal, therefore conrotatory. Changing the diene's geometry does "
                    "not change the rule.</p>"
                    "<p>What changes is the <em>starting arrangement</em>. In the (<em>E,Z</em>) "
                    "diene one methyl points inward while the other points outward. Rotating both "
                    "ends in the same direction now delivers them to the same face, giving the "
                    "<strong>cis</strong> cyclobutene &mdash; the opposite outcome from the "
                    "(<em>E,E</em>) diene in the previous question.</p>"
                    "<p>The general lesson: the selection rule fixes the <em>motion</em>; the "
                    "substrate's geometry then determines what that motion produces. You need "
                    "both to predict a product.</p>"
                ),
            },
            {
                "title": "Practice - Electrocyclic ring opening",
                "source": "Practice, cf. Problem 30.19",
                "stem": ("<p><em>trans</em>-3,4-Dimethylcyclobutene is heated, opening to a "
                         "hexa-2,4-diene.</p><p>Which diene is formed?</p>"),
                "choice_mol_size": CHAIN,
                "choices": [
                    "(2<em>E</em>,4<em>E</em>)-Hexa-2,4-diene",
                    "(2<em>E</em>,4<em>Z</em>)-Hexa-2,4-diene",
                    "(2<em>Z</em>,4<em>Z</em>)-Hexa-2,4-diene",
                    "3-Methylhexa-1,5-diene",
                ],
                "choice_mols": [
                    ([mol(HEXADIENE_EE)], "(2E,4E)-hexa-2,4-diene"),
                    ([mol(HEXADIENE_EZ)], "(2E,4Z)-hexa-2,4-diene"),
                    ([mol(HEXADIENE_ZZ)], "(2Z,4Z)-hexa-2,4-diene"),
                    ([mol(METHYLHEXADIENE)], "3-methylhexa-1,5-diene"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The (<em>E,E</em>) diene.</strong></p>"
                    "<p>Electrocyclic reactions are reversible, and by the principle of "
                    "<strong>microscopic reversibility</strong> the forward and reverse reactions "
                    "follow the same pathway. Ring opening of a cyclobutene is therefore governed "
                    "by the same rule as its closure: 4&pi;, thermal, "
                    "<strong>conrotatory</strong>.</p>"
                    "<p>Run the previous question backwards. Conrotatory closure of the "
                    "(<em>E,E</em>) diene gave the <em>trans</em> cyclobutene, so conrotatory "
                    "opening of the <em>trans</em> cyclobutene must return the (<em>E,E</em>) "
                    "diene.</p>"
                    "<p>Two practical notes. Ring opening is favored thermodynamically here "
                    "because it relieves the cyclobutene's ring strain and produces a conjugated "
                    "diene. And choice D is not a stereoisomer at all &mdash; it has a different "
                    "connectivity, which no pericyclic reaction of this type can produce.</p>"
                ),
            },
            {
                "title": "Practice - An 8 pi thermal closure",
                "source": "Practice, cf. Problem 30.23",
                "stem": ("<p>(2<em>E</em>,4<em>Z</em>,6<em>Z</em>,8<em>E</em>)-Deca-2,4,6,8-"
                         "tetraene cyclizes on heating to a 7,8-dimethylcycloocta-1,3,5-"
                         "triene.</p><p>What is the rotational mode, and why?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(DECATETRAENE), arrow(["heat"]), QMARK],
                "scheme_alt": "A conjugated decatetraene heated to close an eight-membered ring.",
                "choices": [
                    "Conrotatory &mdash; 8&pi; is a 4<em>n</em> system, and 4<em>n</em> systems "
                    "are conrotatory under thermal conditions",

                    "Disrotatory &mdash; 8&pi; is a 4<em>n</em>+2 system, and 4<em>n</em>+2 "
                    "systems are disrotatory under thermal conditions",

                    "Disrotatory &mdash; all thermal electrocyclic reactions are disrotatory",

                    "Conrotatory &mdash; all ring closures forming rings larger than six "
                    "members are conrotatory",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Conrotatory, because 8&pi; is a 4<em>n</em> system.</strong></p>"
                    "<p>Four conjugated double bonds means <strong>eight</strong> &pi; electrons. "
                    "With <em>n</em> = 2, 4<em>n</em> = 8, so this belongs to the same class as "
                    "the 4&pi; (butadiene) case, not the 6&pi; one.</p>"
                    "<p>The full thermal table:</p>"
                    "<ul>"
                    "<li><strong>4<em>n</em> &pi;</strong> (4, 8, 12&hellip;) &mdash; "
                    "<strong>conrotatory</strong></li>"
                    "<li><strong>4<em>n</em>+2 &pi;</strong> (2, 6, 10&hellip;) &mdash; "
                    "<strong>disrotatory</strong></li>"
                    "</ul>"
                    "<p>Photochemical conditions reverse both rows. Note that ring size is "
                    "irrelevant to the selection rule (ruling out choice D) &mdash; only the "
                    "number of electrons in the pericyclic array matters. Conrotatory motion here "
                    "gives the <em>trans</em>-7,8-dimethyl product, as a pair of "
                    "enantiomers.</p>"
                ),
            },
            {
                "title": "Practice - Which orbital controls the outcome",
                "source": "Practice, cf. Problem 30.22",
                "stem": ("<p>Frontier orbital theory explains the stereochemistry of electrocyclic "
                         "reactions.</p>"
                         "<p>For a <strong>thermal</strong> ring closure, which orbital's symmetry "
                         "determines whether the reaction is con- or disrotatory?</p>"),
                "choices": [
                    "The <strong>ground-state HOMO</strong> of the open-chain polyene",
                    "The <strong>excited-state HOMO</strong> of the open-chain polyene",
                    "The <strong>LUMO</strong> of the open-chain polyene",
                    "The &sigma; bond of the ring that forms",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The ground-state HOMO.</strong></p>"
                    "<p>In an electrocyclic reaction the new &sigma; bond forms between the two "
                    "<em>termini</em> of the same &pi; system, so it is a single molecule's own "
                    "electrons that must reorganize. The highest-energy electrons &mdash; those "
                    "in the HOMO &mdash; are the ones that matter, and the sign of that orbital's "
                    "terminal lobes dictates which way the ends must rotate to overlap "
                    "constructively.</p>"
                    "<p>Under <strong>thermal</strong> conditions the molecule is in its ground "
                    "state, so the ground-state HOMO controls. Under "
                    "<strong>photochemical</strong> conditions a photon promotes one electron and "
                    "the <em>excited-state</em> HOMO (choice B) takes over &mdash; one orbital "
                    "higher, one more node, terminal lobes of opposite relative sign. That single "
                    "change is the entire origin of the reversed selection rules.</p>"
                    "<p>The LUMO is the frontier orbital that matters for <em>bimolecular</em> "
                    "reactions, where one partner donates and the other accepts &mdash; a "
                    "cycloaddition, for instance. Here there is only one reactant.</p>"
                ),
            },
            {
                "title": "Practice - Selection rule lookup",
                "source": "Practice, cf. Problem 30.22",
                "stem": ("<p>A conjugated <strong>diene</strong> is irradiated and closes to a "
                         "cyclobutene.</p><p>What is the rotational mode?</p>"),
                "choices": [
                    "Disrotatory &mdash; 4&pi; under photochemical conditions",
                    "Conrotatory &mdash; 4&pi; under photochemical conditions",
                    "Disrotatory &mdash; 6&pi; under photochemical conditions",
                    "The mode cannot be predicted without knowing the substituents",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Disrotatory.</strong></p>"
                    "<p>Two facts settle it. A diene closing to a cyclobutene is a "
                    "<strong>4&pi;</strong> system (two double bonds, two electron pairs) &mdash; "
                    "not 6&pi;, which would require three. And the conditions are "
                    "<strong>photochemical</strong>.</p>"
                    "<p>The thermal rule for 4&pi; is conrotatory; light reverses it, so the "
                    "photochemical reaction is <strong>disrotatory</strong>.</p>"
                    "<p>Choice D is worth thinking about: substituents determine <em>what "
                    "product</em> the motion produces (cis or trans), but they never change the "
                    "<em>mode</em>. The mode depends only on the electron count and the "
                    "conditions &mdash; which is what makes these reactions so reliably "
                    "predictable.</p>"
                ),
            },
            {
                "title": "Practice - Choosing conditions for a target isomer",
                "source": "Practice, cf. Problem 30.22",
                "stem": ("<p>You need to convert (2<em>E</em>,4<em>E</em>)-hexa-2,4-diene into "
                         "<strong><em>cis</em></strong>-3,4-dimethylcyclobutene.</p>"
                         "<p>What conditions should you use, and why?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(HEXADIENE_EE), arrow(["?"]), QMARK],
                "scheme_alt": ("(2E,4E)-Hexa-2,4-diene to be converted to the cis-dimethyl "
                               "cyclobutene."),
                "choices": [
                    "Photochemical (<em>hv</em>) &mdash; 4&pi; photochemical is disrotatory, and "
                    "disrotatory closure of the (<em>E,E</em>) diene gives the <em>cis</em> "
                    "product",

                    "Thermal (heat) &mdash; 4&pi; thermal is disrotatory, which gives the "
                    "<em>cis</em> product",

                    "Photochemical (<em>hv</em>) &mdash; 4&pi; photochemical is conrotatory, "
                    "which gives the <em>cis</em> product",

                    "Either one &mdash; both conditions give the same cyclobutene",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Use light.</strong></p>"
                    "<p>Work backwards from the target. Earlier you saw that <em>thermal</em> "
                    "(conrotatory) closure of this (<em>E,E</em>) diene gives the "
                    "<em>trans</em> cyclobutene. Since you want the <em>cis</em> isomer from the "
                    "same starting material, you need the opposite motion &mdash; "
                    "<strong>disrotatory</strong>.</p>"
                    "<p>For a 4&pi; system, disrotatory motion is the <em>photochemical</em> "
                    "pathway. So irradiate rather than heat.</p>"
                    "<p>This is what makes pericyclic selection rules genuinely useful "
                    "synthetically: with a fixed starting material you can choose which "
                    "diastereomer to make simply by choosing heat or light. Choice B misstates "
                    "the thermal rule and choice C misstates the photochemical one &mdash; each "
                    "reaches the right conclusion for the wrong reason, or vice versa.</p>"
                ),
            },
            {
                "title": "Practice - 8 pi photochemical closure",
                "source": "Practice, cf. Problem 30.23",
                "stem": ("<p>The same (2<em>E</em>,4<em>Z</em>,6<em>Z</em>,8<em>E</em>)-deca-"
                         "2,4,6,8-tetraene is now <strong>irradiated</strong>.</p>"
                         "<p>What is the rotational mode, and how does the product differ from "
                         "the thermal one?</p>"),
                "scheme_mol_size": CHAIN,
                "scheme": [mol(DECATETRAENE), arrow(["hv"]), QMARK],
                "scheme_alt": "A conjugated decatetraene irradiated with light.",
                "choices": [
                    "Disrotatory, giving the <em>cis</em>-7,8-dimethyl product &mdash; the "
                    "opposite diastereomer from the thermal reaction",

                    "Conrotatory, giving the <em>trans</em> product &mdash; the same as the "
                    "thermal reaction",

                    "Disrotatory, giving the <em>trans</em> product",

                    "Conrotatory, giving the <em>cis</em> product",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Disrotatory, giving the <em>cis</em> diastereomer.</strong></p>"
                    "<p>The thermal reaction was conrotatory (8&pi; = 4<em>n</em>) and gave the "
                    "<em>trans</em> product. Light promotes an electron, the excited-state HOMO "
                    "takes over, and the selection rule inverts to "
                    "<strong>disrotatory</strong> &mdash; which delivers the two methyl groups to "
                    "the same face, giving <em>cis</em>-7,8-dimethylcycloocta-1,3,5-triene.</p>"
                    "<p>Notice the pattern across this whole bank: the electron count sets the "
                    "thermal rule, and the conditions either follow it or invert it. Two "
                    "questions &mdash; how many electrons, and heat or light &mdash; determine "
                    "the mode every time, and the substrate geometry then converts that mode into "
                    "a specific diastereomer.</p>"
                    "<p>One practical note: the thermal reaction produces a pair of enantiomers "
                    "(conrotatory motion can go either way), while the disrotatory photochemical "
                    "reaction gives the achiral <em>cis</em> compound.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_cope_claisen_practice",
        "zip_name": "CHEM8C_Ch30_2_CopeClaisen_Practice.zip",
        "title": "CHEM 8C Practice - Cope and Claisen Rearrangements (Ch. 30)",
        "description": "Ten practice items on [3,3] sigmatropic rearrangements: Cope and "
                       "Claisen products, aryl versus aliphatic Claisen, tautomerization, "
                       "allyl inversion, and the para-Claisen.",
        "questions": [
            {
                "title": "Practice - Classifying a sigmatropic shift",
                "source": "Practice, cf. Problem 30.33",
                "stem": ("<p>3-Methylhexa-1,5-diene rearranges to hepta-1,5-diene on "
                         "heating.</p><p>What kind of reaction is this?</p>"),
                "scheme": [mol(METHYLHEXADIENE), arrow(["heat"]), mol(HEPTADIENE_15)],
                "scheme_alt": "3-Methylhexa-1,5-diene rearranging to hepta-1,5-diene on heating.",
                "choices": [
                    "A [3,3] sigmatropic rearrangement &mdash; a <strong>Cope</strong>",
                    "A [3,3] sigmatropic rearrangement &mdash; a <strong>Claisen</strong>",
                    "A [1,5] sigmatropic hydrogen shift",
                    "A 6&pi; electrocyclic ring closure",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A Cope rearrangement.</strong></p>"
                    "<p>To classify a sigmatropic shift, number outward from the &sigma; bond "
                    "that breaks &mdash; here the C3&ndash;C4 bond &mdash; going one, two, three "
                    "along each branch. The new bond forms between C1 and C6, three atoms out on "
                    "each side, so this is a <strong>[3,3]</strong> shift.</p>"
                    "<p>It is a <strong>Cope</strong> rather than a Claisen because the "
                    "six-membered array is <em>all carbon</em>. A Claisen has an oxygen in that "
                    "array. Both are [3,3] shifts with six electrons cycling through a "
                    "chair-like, six-membered transition state.</p>"
                    "<p>Check the formula: C<sub>7</sub>H<sub>12</sub> &rarr; "
                    "C<sub>7</sub>H<sub>12</sub>. A sigmatropic rearrangement is always an "
                    "isomerization &mdash; nothing added, nothing lost.</p>"
                ),
            },
            {
                "title": "Practice - Predicting a Cope product",
                "source": "Practice, cf. Problem 30.33",
                "stem": ("<p>What is the product of the Cope rearrangement shown?</p>"),
                "scheme": [mol(METHYLHEXADIENE), arrow(["heat"]), QMARK],
                "scheme_alt": "3-Methylhexa-1,5-diene heated.",
                "choices": [
                    "Hepta-1,5-diene",
                    "Hepta-1,6-diene",
                    "2-Methylhexa-1,5-diene",
                    "3-Methylhexa-1,5-diene (no reaction)",
                ],
                "choice_mols": [
                    ([mol(HEPTADIENE_15)], "Hepta-1,5-diene"),
                    ([mol(HEPTADIENE_16)], "Hepta-1,6-diene"),
                    ([mol(METHYLHEXADIENE_2)], "2-Methylhexa-1,5-diene"),
                    ([mol(METHYLHEXADIENE)], "3-Methylhexa-1,5-diene, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Hepta-1,5-diene.</strong></p>"
                    "<p>Draw the six-atom array and move everything at once. Label the "
                    "1,5-diene C1=C2&ndash;C3&ndash;C4&ndash;C5=C6, with the methyl on C3. "
                    "In the transition state:</p>"
                    "<ul>"
                    "<li>The C3&ndash;C4 &sigma; bond <strong>breaks</strong>.</li>"
                    "<li>A new C1&ndash;C6 &sigma; bond <strong>forms</strong>.</li>"
                    "<li>Both &pi; bonds shift inward, to C2=C3 and C4=C5.</li>"
                    "</ul>"
                    "<p>The methyl that was on C3 is now attached to an sp<sup>2</sup> carbon of "
                    "a new double bond, which extends the main chain by one carbon and gives "
                    "hepta-1,5-diene.</p>"
                    "<p>Note that both starting material and product are 1,5-dienes &mdash; the "
                    "Cope is degenerate in the parent case (hexa-1,5-diene gives itself). It only "
                    "goes to completion when substitution makes one side thermodynamically "
                    "better, as the internal disubstituted alkene does here.</p>"
                ),
            },
            {
                "title": "Practice - Cope versus Claisen",
                "source": "Practice, cf. Problem 30.33",
                "stem": ("<p>Both the Cope and the Claisen are [3,3] sigmatropic "
                         "rearrangements.</p><p>What distinguishes them?</p>"),
                "choices": [
                    "A Claisen has an <strong>oxygen</strong> within the six-atom array; a Cope "
                    "array is entirely carbon",

                    "A Claisen is a [3,3] shift while a Cope is a [1,5] shift",

                    "A Claisen is concerted while a Cope proceeds through a diradical",

                    "A Claisen requires acid catalysis while a Cope is purely thermal",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The presence of oxygen in the reacting array.</strong></p>"
                    "<p>Both reactions are mechanistically identical: six electrons cycling "
                    "through a six-membered, chair-like transition state, one &sigma; bond "
                    "breaking as another forms three atoms away on each side. Both are concerted, "
                    "both are thermal, both are [3,3].</p>"
                    "<p>The only structural difference is what occupies the array. A "
                    "<strong>Cope</strong> runs over a 1,5-diene &mdash; six carbons. A "
                    "<strong>Claisen</strong> runs over an allyl vinyl ether, where an "
                    "<strong>oxygen</strong> takes one position.</p>"
                    "<p>That substitution has a consequence worth noting: the Claisen converts a "
                    "C&ndash;O &sigma; bond into a C&ndash;C &sigma; bond and produces a "
                    "carbonyl. Since C=O is considerably stronger than C=C, the Claisen is "
                    "strongly exothermic and essentially irreversible, whereas a Cope can sit at "
                    "equilibrium.</p>"
                ),
            },
            {
                "title": "Practice - Aliphatic Claisen rearrangement",
                "source": "Practice, cf. Problem 30.45",
                "stem": ("<p>Allyl vinyl ether is heated.</p><p>What is the product?</p>"),
                "scheme": [mol(ALLYL_VINYL_ETHER), arrow(["heat"]), QMARK],
                "scheme_alt": "Allyl vinyl ether heated.",
                "choices": [
                    "Pent-4-enal",
                    "Pent-4-en-2-one",
                    "Pentanal",
                    "Allyl vinyl ether (no reaction)",
                ],
                "choice_mols": [
                    ([mol(PENTENAL)], "Pent-4-enal"),
                    ([mol(PENTENONE)], "Pent-4-en-2-one"),
                    ([mol(PENTANAL)], "Pentanal"),
                    ([mol(ALLYL_VINYL_ETHER)], "Allyl vinyl ether, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Pent-4-enal &mdash; a &gamma;,&delta;-unsaturated "
                    "aldehyde.</strong></p>"
                    "<p>Number the six-atom array starting from the C&ndash;O bond that breaks: "
                    "O(1)&ndash;C(2)=C(3) along the vinyl side, and C(1&prime;)&ndash;C(2&prime;)"
                    "=C(3&prime;) along the allyl side. The new bond forms between C3 and "
                    "C3&prime;.</p>"
                    "<p>The oxygen, freed from its C&ndash;O &sigma; bond, becomes a "
                    "<strong>carbonyl</strong>, and the remaining alkene ends up three carbons "
                    "away &mdash; hence the &gamma;,&delta;-unsaturated pattern that is the "
                    "signature of every aliphatic Claisen.</p>"
                    "<p>Formula check: C<sub>5</sub>H<sub>8</sub>O &rarr; "
                    "C<sub>5</sub>H<sub>8</sub>O. Choice C would require a reduction, and the "
                    "carbonyl lands at the end of the chain (an aldehyde), not in the middle "
                    "(choice B).</p>"
                ),
            },
            {
                "title": "Practice - Aryl Claisen rearrangement",
                "source": "Practice, cf. Problem 30.45",
                "stem": ("<p>Allyl phenyl ether is heated.</p><p>What is the final "
                         "product?</p>"),
                "scheme": [mol(ALLYL_PHENYL_ETHER), arrow(["heat"]), QMARK],
                "scheme_alt": "Allyl phenyl ether heated.",
                "choices": [
                    "2-Allylphenol (the <em>ortho</em> product)",
                    "4-Allylphenol (the <em>para</em> product)",
                    "Phenol plus propene",
                    "Allyl phenyl ether (no reaction)",
                ],
                "choice_mols": [
                    ([mol(O_ALLYLPHENOL)], "2-Allylphenol"),
                    ([mol(P_ALLYLPHENOL)], "4-Allylphenol"),
                    ([mol("Oc1ccccc1")], "Phenol"),
                    ([mol(ALLYL_PHENYL_ETHER)], "Allyl phenyl ether, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The <em>ortho</em>-substituted phenol.</strong></p>"
                    "<p>The [3,3] shift forms the new C&ndash;C bond at the ring carbon "
                    "<em>ortho</em> to oxygen &mdash; that is simply where the six-membered "
                    "transition state can reach. The immediate product is a cyclohexadienone, "
                    "which has lost its aromaticity.</p>"
                    "<p>That intermediate tautomerizes immediately: a proton moves from the "
                    "sp<sup>3</sup> ring carbon to oxygen, and the aromatic ring is restored. "
                    "The isolated product is the phenol.</p>"
                    "<p>Formula check: C<sub>9</sub>H<sub>10</sub>O throughout &mdash; nothing is "
                    "lost, which rules out choice C. The <em>para</em> product does exist but "
                    "requires both <em>ortho</em> positions to be blocked, and it takes "
                    "<em>two</em> successive [3,3] shifts.</p>"
                ),
            },
            {
                "title": "Practice - Why the aryl Claisen product tautomerizes",
                "source": "Practice, cf. Problem 30.45",
                "stem": ("<p>The immediate product of an aryl Claisen rearrangement is a "
                         "cyclohexadienone, but what you isolate is a phenol.</p>"
                         "<p>Why does the tautomerization happen so readily?</p>"),
                "choices": [
                    "Tautomerizing restores the ring's <strong>aromaticity</strong>, a large "
                    "thermodynamic gain",

                    "The cyclohexadienone is sterically strained by the new substituent",

                    "The tautomerization is required to complete the [3,3] shift",

                    "Phenols are always more stable than ketones, regardless of ring",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Aromaticity.</strong></p>"
                    "<p>The [3,3] step dearomatizes the ring: the new C&ndash;C bond forms at an "
                    "<em>ortho</em> carbon, which becomes sp<sup>3</sup> and breaks the cyclic "
                    "conjugation. That intermediate is a cyclohexadienone, and it is uphill.</p>"
                    "<p>Moving one proton from that sp<sup>3</sup> carbon to the oxygen restores "
                    "the fully conjugated six-&pi;-electron ring, recovering roughly "
                    "150&nbsp;kJ/mol of aromatic stabilization. That is an enormous driving "
                    "force, and it makes the whole sequence effectively irreversible.</p>"
                    "<p>Choice D overstates the case: for ordinary ketones the keto form is far "
                    "more stable than the enol. It is <em>only</em> when enolizing produces an "
                    "aromatic ring that the enol wins &mdash; which is exactly the situation "
                    "here, and the same reason phenol itself does not exist as a "
                    "cyclohexadienone.</p>"
                ),
            },
            {
                "title": "Practice - The para-Claisen rearrangement",
                "source": "Practice, cf. Problem 30.45",
                "stem": ("<p>Allyl 2,6-dimethylphenyl ether has <strong>both</strong> "
                         "<em>ortho</em> positions blocked by methyl groups. On heating it still "
                         "rearranges.</p><p>What is the product, and how does it form?</p>"),
                "scheme": [mol(BLOCKED_ETHER), arrow(["heat"]), QMARK],
                "scheme_alt": "Allyl 2,6-dimethylphenyl ether heated.",
                "choices": [
                    "4-Allyl-2,6-dimethylphenol, by <strong>two</strong> successive [3,3] "
                    "shifts",

                    "4-Allyl-2,6-dimethylphenol, by a single [3,3] shift directly to the "
                    "<em>para</em> position",

                    "2-Allyl-6-methylphenol, after one methyl group migrates away",

                    "No reaction &mdash; blocking both <em>ortho</em> positions prevents the "
                    "rearrangement",
                ],
                "choice_mols": [
                    ([mol(PARA_PRODUCT)], "4-Allyl-2,6-dimethylphenol, via two [3,3] shifts"),
                    ([mol(PARA_PRODUCT)], "4-Allyl-2,6-dimethylphenol, via one [3,3] shift"),
                    ([mol("C=CCc1cccc(C)c1O")], "2-Allyl-6-methylphenol"),
                    ([mol(BLOCKED_ETHER)], "Allyl 2,6-dimethylphenyl ether, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The <em>para</em> product &mdash; but it takes two [3,3] shifts, "
                    "not one.</strong></p>"
                    "<p>A [3,3] shift can only reach three atoms away, which from the ether "
                    "oxygen means the <em>ortho</em> carbon. It cannot reach <em>para</em> "
                    "directly, so choice B is wrong even though it names the right product.</p>"
                    "<p>What happens instead:</p>"
                    "<ol>"
                    "<li>A normal Claisen [3,3] delivers the allyl group to a blocked "
                    "<em>ortho</em> carbon, giving a cyclohexadienone. Because that carbon "
                    "already bears a methyl, it now has <em>no hydrogen</em> to lose &mdash; "
                    "tautomerization is impossible, so the dienone cannot aromatize.</li>"
                    "<li>Trapped, the dienone undergoes a second [3,3] shift &mdash; a "
                    "<strong>Cope</strong> rearrangement, since that array is all carbon &mdash; "
                    "moving the allyl group on to the <em>para</em> carbon.</li>"
                    "<li>That carbon <em>does</em> have a hydrogen, so it tautomerizes and the "
                    "ring aromatizes.</li>"
                    "</ol>"
                    "<p>The blocked positions do not prevent the reaction; they simply reroute "
                    "it. This is a nice demonstration that the intermediate dienone is real, not "
                    "a bookkeeping device.</p>"
                ),
            },
            {
                "title": "Practice - Allyl inversion in a Claisen",
                "source": "Practice, cf. Problem 30.45",
                "stem": ("<p>(<em>E</em>)-Crotyl phenyl ether "
                         "(CH<sub>3</sub>CH=CH&ndash;CH<sub>2</sub>&ndash;O&ndash;Ph) is "
                         "heated.</p><p>What is the product?</p>"),
                "scheme": [mol(CROTYL_PHENYL_ETHER), arrow(["heat"]), QMARK],
                "scheme_alt": "(E)-Crotyl phenyl ether heated.",
                "choices": [
                    "2-(But-3-en-2-yl)phenol &mdash; the <strong>branched</strong> product, with "
                    "a terminal alkene",

                    "2-(But-2-en-1-yl)phenol &mdash; the <strong>linear</strong> product, with "
                    "an internal alkene",

                    "2-Allylphenol",
                    "4-(But-2-en-1-yl)phenol",
                ],
                "choice_mols": [
                    ([mol(BRANCHED_PHENOL)], "2-(But-3-en-2-yl)phenol, the branched product"),
                    ([mol(LINEAR_PHENOL)], "2-(But-2-en-1-yl)phenol, the linear product"),
                    ([mol(O_ALLYLPHENOL)], "2-Allylphenol"),
                    ([mol("C/C=C/Cc1ccc(O)cc1")], "4-(But-2-en-1-yl)phenol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The branched product &mdash; the allyl unit is "
                    "inverted.</strong></p>"
                    "<p>This is the cleanest experimental evidence that the Claisen is a genuine "
                    "concerted [3,3] shift rather than a dissociation into ions or radicals.</p>"
                    "<p>Follow the atoms. The carbon bonded to oxygen is C1&prime; of the crotyl "
                    "group; the CH<sub>3</sub>&ndash;CH= carbon at the far end is C3&prime;. A "
                    "[3,3] shift forms the new bond at <strong>C3&prime;</strong>, not "
                    "C1&prime; &mdash; so the carbon that attaches to the ring is the one bearing "
                    "the methyl, and the double bond moves to where C1&prime; was, becoming "
                    "terminal.</p>"
                    "<p>Result: a branched side chain with a terminal alkene. If the mechanism "
                    "involved a free allyl cation or radical, both ends would be equivalent and "
                    "you would get a mixture &mdash; you do not. Choice B is what you would "
                    "wrongly predict by simply moving the intact crotyl group to the ring.</p>"
                ),
            },
            {
                "title": "Practice - Propargyl Claisen rearrangement",
                "source": "Practice, cf. Problem 30.33",
                "stem": ("<p>Propargyl vinyl ether (HC&equiv;C&ndash;CH<sub>2</sub>&ndash;O&ndash;"
                         "CH=CH<sub>2</sub>) is heated.</p><p>What is the product?</p>"),
                "scheme": [mol(PROPARGYL_VINYL_ETHER), arrow(["heat"]), QMARK],
                "scheme_alt": "Propargyl vinyl ether heated.",
                "choices": [
                    "Penta-3,4-dienal &mdash; an <strong>allenic</strong> aldehyde",
                    "Pent-4-ynal &mdash; the alkyne is retained",
                    "Pent-4-enal",
                    "Cyclopent-2-enone",
                ],
                "choice_mols": [
                    ([mol(PENTADIENAL)], "Penta-3,4-dienal, an allene"),
                    ([mol("O=CCCC#C")], "Pent-4-ynal"),
                    ([mol(PENTENAL)], "Pent-4-enal"),
                    ([mol("O=C1CCC=C1")], "Cyclopent-2-enone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An allene.</strong></p>"
                    "<p>The [3,3] shift proceeds exactly as in an ordinary Claisen: the "
                    "C&ndash;O bond breaks, a new C&ndash;C bond forms three atoms out on each "
                    "side, and the oxygen becomes a carbonyl.</p>"
                    "<p>The difference is on the other branch. Where an allyl group offers a "
                    "C=C, a <strong>propargyl</strong> group offers a C&equiv;C. Consuming one "
                    "&pi; bond of the alkyne leaves the central carbon with two remaining double "
                    "bonds to <em>different</em> neighbours &mdash; that is an "
                    "<strong>allene</strong>, C=C=C.</p>"
                    "<p>Formula check: C<sub>5</sub>H<sub>6</sub>O &rarr; "
                    "C<sub>5</sub>H<sub>6</sub>O, as an isomerization requires. Choice B would "
                    "mean no rearrangement of the &pi; system at all.</p>"
                    "<p>As in Problem 30.33, acid can subsequently isomerize the allene into "
                    "conjugation with the carbonyl, giving a conjugated enal or dienone.</p>"
                ),
            },
            {
                "title": "Practice - Electron count and transition state",
                "source": "Practice, cf. Problems 30.33, 30.45",
                "stem": ("<p>Consider the transition state of a [3,3] sigmatropic "
                         "rearrangement.</p>"
                         "<p>How many electrons are involved, and what is its geometry?</p>"),
                "choices": [
                    "Six electrons (three pairs) in a six-membered, chair-like ring",
                    "Four electrons (two pairs) in a four-membered ring",
                    "Six electrons (three pairs) in a planar, aromatic ring that is retained in "
                    "the product",
                    "Two electrons (one pair), transferred stepwise through an ion pair",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Six electrons, six atoms, chair-like.</strong></p>"
                    "<p>Count what moves: one &sigma; bond breaking (2 electrons) and two &pi; "
                    "bonds shifting (2 electrons each) &mdash; <strong>six electrons</strong>, "
                    "three pairs, cycling around a ring of <strong>six atoms</strong>.</p>"
                    "<p>Because it is a 4<em>n</em>+2 system, the transition state is "
                    "aromatic-like and the reaction is thermally allowed &mdash; which is why "
                    "Cope and Claisen rearrangements need only heat, no catalyst.</p>"
                    "<p>The geometry matters practically. The six atoms adopt a "
                    "<strong>chair-like</strong> arrangement, just as cyclohexane does, and "
                    "substituents prefer pseudo-equatorial positions. That preference is what "
                    "makes these rearrangements highly stereoselective and so useful for setting "
                    "stereocenters in synthesis.</p>"
                    "<p>Choice C errs on the last point: the aromatic character belongs to the "
                    "<em>transition state</em> only &mdash; it is not a real intermediate, and "
                    "nothing aromatic survives in the product.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_Ch30_Practice.md",
              preview_name="PREVIEW_Ch30_Practice.html",
              heading="CHEM 8C — Chapter 30 practice banks")
