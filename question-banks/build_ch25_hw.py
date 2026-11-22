#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 25 -- HOMEWORK bank.

One Canvas multiple-choice question per assigned General Problem:
25.36, 25.37, 25.38, 25.39, 25.43, 25.44, 25.45, 25.46, 25.47, 25.48,
25.50, 25.51, 25.54, 25.55, 25.61, 25.62, 25.63, 25.64.

RENDERING NOTE. RDKit draws skeletal structures, not Fischer or Haworth
projections, and it cannot draw a chair conformation at all. Pyranose rings
render as flat hexagons with wedge/hash stereobonds, which is faithful enough
to *classify* a single structure (ring size, D/L, alpha/beta) -- so 25.44 and
25.45 show the actual sugar and ask students to read it. But two anomers differ
by only a few dozen pixels, so no item asks students to pick between
near-identical drawings. For the problems that ask students to *draw* a
projection (25.46, 25.47, 25.48, 25.51), the Canvas item tests the same
underlying reasoning in words -- ring-opening, which hydroxyl attacks which
carbon, axial/equatorial counting, and why reduction gives two alditols.

"HW" appears in the bank title, in every question title, and at the end of the
zip filename.

Question data only; packaging lives in qtipack.py.

    python3 build_ch25_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch25_HW")

SUGAR = (260, 225)

# Pyranose ring order in these SMILES: C5, O5, C1, C2, C3, C4.
B_D_GLUCO = "OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O"
B_D_ALLO = "OC[C@H]1O[C@@H](O)[C@H](O)[C@H](O)[C@@H]1O"      # C3 inverted
B_D_ALTRO = "OC[C@H]1O[C@@H](O)[C@@H](O)[C@H](O)[C@@H]1O"    # C2, C3 inverted
B_L_GULO = "OC[C@@H]1O[C@H](O)[C@@H](O)[C@@H](O)[C@@H]1O"    # enantiomer of b-D-gulo


BANKS = [
    {
        "id": "bank_carbohydrates_hw",
        "zip_name": "CHEM8C_U26_Ch25_1_Carbohydrates_HW.zip",
        "title": "CHEM 8C U26 HW - Carbohydrates: General Problems (Ch. 25)",
        "description": "Homework bank: one item per assigned problem -- 25.36 through 25.64.",
        "questions": [
            {
                "title": "HW 25.36 - Classifying a monosaccharide",
                "source": "McMurry 10e, Problem 25.36(c)",
                "stem": ("<p>Problem 25.36 asks you to classify each sugar the way glucose is "
                         "classified as an aldohexose.</p>"
                         "<p>Classify the monosaccharide shown.</p>"),
                "scheme": [mol("O=C[C@@H](O)[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO")],
                "scheme_alt": "An open-chain sugar with an aldehyde group and seven carbons.",
                "choices": ["An aldoheptose", "A ketoheptose", "An aldohexose", "A ketohexose"],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aldoheptose.</strong></p>"
                    "<p>Read the two halves of the name independently. The chain ends in "
                    "<strong>CHO</strong>, so it is an <em>aldo</em>se (a ketose would have its "
                    "C=O at an interior carbon, usually C2). Counting every carbon &mdash; "
                    "including the carbonyl carbon and the terminal CH<sub>2</sub>OH &mdash; "
                    "gives seven, hence <em>heptose</em>.</p>"
                    "<p><strong>The other parts of Problem 25.36:</strong> (a) is a "
                    "<strong>ketotriose</strong> (dihydroxyacetone &mdash; three carbons, C=O in "
                    "the middle) and (b) is a <strong>ketopentose</strong> (five carbons, C=O at "
                    "C2).</p>"
                    "<p>Note that the classification says nothing about stereochemistry: every D "
                    "and L aldoheptose shares this same class name.</p>"
                ),
            },
            {
                "title": "HW 25.37 - Open-chain structures by class",
                "source": "McMurry 10e, Problem 25.37(c)",
                "stem": ("<p>Problem 25.37 asks you to write open-chain structures for a "
                         "ketotetrose, a ketopentose, a deoxyaldohexose, and a five-carbon amino "
                         "sugar.</p>"
                         "<p>Which structure is a <strong>deoxyaldohexose</strong>?</p>"),
                "choices": [
                    "Six carbons, an aldehyde, and one CH<sub>2</sub> where a CHOH would normally "
                    "be",
                    "Six carbons, an aldehyde, and a hydroxyl on every non-carbonyl carbon",
                    "Five carbons, an aldehyde, and one CH<sub>2</sub> in the chain",
                    "Six carbons with a ketone at C2",
                ],
                "choice_mols": [
                    ([mol("O=CC[C@@H](O)[C@H](O)[C@H](O)CO")],
                     "A 2-deoxyaldohexose, six carbons, five oxygens"),
                    ([mol("O=C[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO")],
                     "An ordinary aldohexose, six carbons, six oxygens"),
                    ([mol("O=CC[C@H](O)[C@H](O)CO")], "A deoxyaldopentose, five carbons"),
                    ([mol("OCC(=O)[C@@H](O)[C@H](O)[C@H](O)CO")], "A ketohexose"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Six carbons, an aldehyde, and one missing hydroxyl.</strong></p>"
                    "<p>The prefix <strong>deoxy</strong> means exactly one &ndash;OH has been "
                    "replaced by &ndash;H. So a deoxyaldohexose keeps the aldehyde and all six "
                    "carbons but has only five oxygens "
                    "(C<sub>6</sub>H<sub>12</sub>O<sub>5</sub>) rather than the usual six "
                    "(C<sub>6</sub>H<sub>12</sub>O<sub>6</sub>) &mdash; counting oxygens is the "
                    "quickest way to spot one. The best-known example is "
                    "2-deoxyribose, the sugar of DNA.</p>"
                    "<p><strong>The other parts of Problem 25.37:</strong> (a) a "
                    "<strong>ketotetrose</strong> is HOCH<sub>2</sub>&ndash;CO&ndash;CHOH&ndash;"
                    "CH<sub>2</sub>OH; (b) a <strong>ketopentose</strong> adds one more CHOH; "
                    "(d) a <strong>five-carbon amino sugar</strong> replaces one hydroxyl with "
                    "&ndash;NH<sub>2</sub>, typically at C2.</p>"
                ),
            },
            {
                "title": "HW 25.38 - D-ribose and L-xylose",
                "source": "McMurry 10e, Problem 25.38",
                "stem": ("<p>What is the stereochemical relationship between "
                         "<strong>D-ribose</strong> and <strong>L-xylose</strong>, and what does "
                         "it imply about melting point, solubility, specific rotation, and "
                         "density?</p>"),
                "choices": [
                    "Diastereomers &mdash; they differ in all four properties",
                    "Enantiomers &mdash; all properties identical except that the rotations are "
                    "equal and opposite",
                    "Anomers &mdash; they interconvert in water and share one equilibrium "
                    "rotation",
                    "The same compound drawn two different ways",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Diastereomers.</strong></p>"
                    "<p>Ribose and xylose are <em>different sugars</em> &mdash; different names "
                    "mean a different arrangement of hydroxyls, not merely a different D/L label. "
                    "Two stereoisomers that are not mirror images are diastereomers, and "
                    "diastereomers are genuinely different compounds: different melting points, "
                    "solubilities, densities, and specific rotations.</p>"
                    "<p>Enantiomers would require the <em>same</em> sugar name with every "
                    "configuration inverted &mdash; D-ribose and L-<strong>ribose</strong>. Those "
                    "share all scalar properties and differ only in the sign of "
                    "[&alpha;]<sub>D</sub>.</p>"
                    "<p>If D-ribose and L-xylose happened to match in some measured property, that "
                    "would be coincidence, not a consequence of their relationship.</p>"
                ),
            },
            {
                "title": "HW 25.39 - D or L configuration of ascorbic acid",
                "source": "McMurry 10e, Problem 25.39",
                "stem": ("<p>Does ascorbic acid (vitamin C) have a D or an L configuration, and "
                         "on what basis?</p>"),
                "scheme": [mol("OC[C@@H](O)[C@H]1OC(=O)C(O)=C1O")],
                "scheme_alt": "Ascorbic acid, vitamin C.",
                "choices": [
                    "L &mdash; the &ndash;OH at the chirality center farthest from the carbonyl "
                    "points to the left in the Fischer projection",
                    "D &mdash; that same &ndash;OH points to the right",
                    "D &mdash; because it occurs naturally, and natural sugars are D",
                    "Neither &mdash; ascorbic acid has no chirality centers",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>L-ascorbic acid.</strong></p>"
                    "<p>The D/L label is decided by a single reference center: the chirality "
                    "center <em>farthest</em> from the carbonyl group, which sits at the bottom "
                    "of a Fischer projection. &ndash;OH to the right means D; to the left means "
                    "L. In ascorbic acid it points left.</p>"
                    "<p>Note that this convention says nothing about which way the compound "
                    "rotates plane-polarized light, and nothing about the R/S descriptors of the "
                    "other centers. Choice C states a common rule of thumb &mdash; most natural "
                    "sugars are D &mdash; but vitamin C is exactly the counterexample.</p>"
                ),
            },
            {
                "title": "HW 25.43 - Aldoheptoses from a chain extension",
                "source": "McMurry 10e, Problem 25.43",
                "stem": ("<p>Consider the D aldoheptoses whose configurations at C3, C4, C5, and "
                         "C6 match those of D-glucose at C2, C3, C4, and C5.</p>"
                         "<p>How many such aldoheptoses are there?</p>"),
                "choices": ["Two", "One", "Four", "Eight"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two.</strong></p>"
                    "<p>Picture adding one carbon to the top of D-glucose's Fischer projection. "
                    "Glucose's four stereocenters all shift down by one number "
                    "(C2&rarr;C3, C3&rarr;C4, C4&rarr;C5, C5&rarr;C6) and their configurations "
                    "are fixed by the problem.</p>"
                    "<p>The new C2 is the only free stereocenter, and its &ndash;OH can point "
                    "right or left. One new stereocenter means 2<sup>1</sup> = "
                    "<strong>two</strong> possibilities, which are C2 epimers of one another.</p>"
                    "<p>This is precisely what a Kiliani&ndash;Fischer chain extension does: it "
                    "lengthens an aldose by one carbon and always delivers a pair of C2 "
                    "epimers.</p>"
                ),
            },
            {
                "title": "HW 25.44 - Classifying a cyclic sugar",
                "source": "McMurry 10e, Problem 25.44",
                "stem": ("<p>The cyclic structure shown is that of allose.</p>"
                         "<p>Is it a furanose or a pyranose? An &alpha; or a &beta; anomer? "
                         "A D or an L sugar?</p>"),
                "scheme_mol_size": SUGAR,
                "scheme": [mol(B_D_ALLO)],
                "scheme_alt": "A cyclic form of allose drawn as a six-membered ring.",
                "choices": [
                    "Pyranose, &beta; anomer, D sugar",
                    "Furanose, &beta; anomer, D sugar",
                    "Pyranose, &alpha; anomer, D sugar",
                    "Pyranose, &beta; anomer, L sugar",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&beta;-D-Allopyranose.</strong> Take the three questions one at a "
                    "time.</p>"
                    "<p><strong>Ring size.</strong> Count the atoms in the ring: five carbons plus "
                    "one oxygen makes six, so this is a <em>pyranose</em> (named after pyran). A "
                    "furanose would be a five-membered ring &mdash; four carbons and an "
                    "oxygen.</p>"
                    "<p><strong>Anomeric configuration.</strong> Compare the &ndash;OH on the "
                    "anomeric carbon (C1, the one bonded to two oxygens) with the "
                    "&ndash;CH<sub>2</sub>OH on C5. When they are <em>cis</em> &mdash; on the same "
                    "side &mdash; the anomer is <strong>&beta;</strong>; <em>trans</em> is "
                    "&alpha;.</p>"
                    "<p><strong>D or L.</strong> This is set entirely by C5, the carbon bearing "
                    "the &ndash;CH<sub>2</sub>OH. Mentally uncoil the ring into a Fischer "
                    "projection: if the ring oxygen at C5 points right, the sugar is D. "
                    "Equivalently, C5 with the R configuration means D.</p>"
                    "<p>Allose itself is the C3 epimer of glucose &mdash; the aldohexose with "
                    "every hydroxyl on the right in its Fischer projection.</p>"
                ),
            },
            {
                "title": "HW 25.45 - Naming a cyclic sugar completely",
                "source": "McMurry 10e, Problem 25.45",
                "stem": "<p>What is the complete name of the sugar shown?</p>",
                "scheme_mol_size": SUGAR,
                "scheme": [mol(B_L_GULO)],
                "scheme_alt": "A pyranose form of gulose.",
                "choices": [
                    "&beta;-L-Gulopyranose",
                    "&beta;-D-Gulopyranose",
                    "&alpha;-L-Gulopyranose",
                    "&beta;-L-Glucopyranose",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&beta;-L-Gulopyranose.</strong></p>"
                    "<p>A complete carbohydrate name has four pieces, and you can read each one "
                    "off the drawing:</p>"
                    "<ul>"
                    "<li><strong>&beta;</strong> &mdash; the anomeric &ndash;OH at C1 is "
                    "<em>cis</em> to the &ndash;CH<sub>2</sub>OH at C5.</li>"
                    "<li><strong>L</strong> &mdash; decided at C5. Uncoiling the ring puts the C5 "
                    "oxygen on the <em>left</em>, which is L. Equivalently, C5 here has the "
                    "<strong>S</strong> configuration; R would mean D.</li>"
                    "<li><strong>gulo</strong> &mdash; the identity of the sugar, fixed by the "
                    "pattern of hydroxyls at C2, C3, and C4.</li>"
                    "<li><strong>pyranose</strong> &mdash; a six-membered ring.</li>"
                    "</ul>"
                    "<p>Most naturally occurring sugars are D, so an L sugar is worth a second "
                    "look &mdash; checking C5 first is the fastest way to catch it.</p>"
                ),
            },
            {
                "title": "HW 25.46 - Opening a cyclic sugar to its open-chain form",
                "source": "McMurry 10e, Problem 25.46(a)",
                "stem": ("<p>Problem 25.46 asks you to write cyclic sugars in their open-chain "
                         "forms. The sugar shown is &beta;-D-altropyranose.</p>"
                         "<p>When the ring opens, what appears at C1?</p>"),
                "scheme_mol_size": SUGAR,
                "scheme": [mol(B_D_ALTRO)],
                "scheme_alt": "beta-D-altropyranose.",
                "choices": [
                    "An aldehyde, &ndash;CHO",
                    "A ketone at C2",
                    "A carboxylic acid, &ndash;CO<sub>2</sub>H",
                    "An alcohol, &ndash;CH<sub>2</sub>OH",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aldehyde.</strong></p>"
                    "<p>C1 of a cyclic aldose is a <strong>hemiacetal</strong> carbon: it carries "
                    "an &ndash;OH <em>and</em> an &ndash;OR (the ring oxygen). Hemiacetals are in "
                    "equilibrium with the open-chain carbonyl, so breaking the C1&ndash;O ring "
                    "bond and moving a proton regenerates the aldehyde the sugar was formed "
                    "from.</p>"
                    "<p>To write the open-chain structure: break the ring at the anomeric carbon, "
                    "put &ndash;CHO at C1, and keep every other center exactly as it was. The "
                    "&alpha;/&beta; distinction disappears entirely &mdash; that stereocenter no "
                    "longer exists once the ring is open, which is exactly why anomers "
                    "interconvert (mutarotation) in solution.</p>"
                    "<p>The sugar here is <strong>D-altrose</strong>, the C2 epimer of D-allose. "
                    "A <em>ketose</em> such as fructose would instead reveal a ketone at C2 "
                    "(choice B), because its anomeric carbon is C2 rather than C1.</p>"
                ),
            },
            {
                "title": "HW 25.47 - Forming a five-membered hemiacetal",
                "source": "McMurry 10e, Problem 25.47",
                "stem": ("<p>Problem 25.47 asks you to draw D-ribulose, a 2-ketopentose, in its "
                         "five-membered cyclic &beta;-hemiacetal form.</p>"
                         "<p>Which hydroxyl attacks which carbon?</p>"),
                "scheme": [mol("OCC(=O)[C@H](O)[C@H](O)CO")],
                "scheme_alt": "D-Ribulose, an open-chain 2-ketopentose.",
                "choices": [
                    "The C5 hydroxyl adds to the C2 carbonyl carbon",
                    "The C4 hydroxyl adds to the C2 carbonyl carbon",
                    "The C5 hydroxyl adds to C1",
                    "The C1 hydroxyl adds to C5",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>C5&ndash;OH onto the C2 ketone.</strong></p>"
                    "<p>Two constraints decide this. First, the nucleophile must attack a "
                    "<strong>carbonyl</strong> carbon &mdash; in a 2-ketose that is C2, not C1 or "
                    "C5, which are ordinary CH<sub>2</sub>OH groups. That rules out choices C and "
                    "D immediately.</p>"
                    "<p>Second, count the ring you would form. Bonding O5 to C2 encloses "
                    "O, C2, C3, C4, C5 &mdash; a <strong>five-membered</strong> furanose, which is "
                    "what the problem asks for. The C4 hydroxyl (choice B) would give a strained "
                    "four-membered ring.</p>"
                    "<p>C2 becomes the new anomeric center, and the &beta; designation refers to "
                    "the orientation of the resulting &ndash;OH there. Because ribulose is a "
                    "ketose, its hemiacetal carbon bears a hydroxyl, an alkoxy, <em>and</em> two "
                    "carbon substituents.</p>"
                ),
            },
            {
                "title": "HW 25.48 - Axial and equatorial substituents",
                "source": "McMurry 10e, Problem 25.48",
                "stem": ("<p>Problem 25.48 asks you to draw &beta;-D-talopyranose in its pyranose "
                         "form and identify the ring substituents as axial or equatorial.</p>"
                         "<p>&beta;-D-Glucopyranose is the reference case, with <em>all</em> ring "
                         "substituents equatorial. D-Talose differs from D-glucose at both C2 and "
                         "C4.</p>"
                         "<p>In the more stable chair of &beta;-D-talopyranose, how many ring "
                         "substituents are <strong>axial</strong>?</p>"),
                "choices": ["Two", "None", "One", "Four"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two &mdash; the C2 and C4 hydroxyls.</strong></p>"
                    "<p>Use glucose as the benchmark. &beta;-D-Glucopyranose is famously the only "
                    "aldohexose that can place every substituent equatorial "
                    "(C1&ndash;OH, C2&ndash;OH, C3&ndash;OH, C4&ndash;OH, and the C5 "
                    "&ndash;CH<sub>2</sub>OH), which is a large part of why glucose is the most "
                    "abundant sugar in nature &mdash; it is simply the most stable.</p>"
                    "<p>Inverting a stereocenter on a ring swaps that substituent between "
                    "equatorial and axial. Talose differs from glucose at exactly two positions, "
                    "C2 and C4, so those two hydroxyls flip to <strong>axial</strong> while "
                    "C1, C3, and the C6 &ndash;CH<sub>2</sub>OH stay equatorial.</p>"
                    "<p>The general shortcut: count how many centers a sugar differs from glucose "
                    "at, and that is how many axial substituents its &beta;-pyranose form has. "
                    "Galactose (differs at C4 only) has one; mannose (differs at C2 only) has "
                    "one.</p>"
                ),
            },
            {
                "title": "HW 25.50 - Counting the D-2-ketohexoses",
                "source": "McMurry 10e, Problem 25.50",
                "stem": "<p>How many <strong>D-2-ketohexoses</strong> are possible?</p>",
                "choices": ["Four", "Eight", "Two", "Sixteen"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Four.</strong></p>"
                    "<p>Find the stereocenters first. A 2-ketohexose is "
                    "CH<sub>2</sub>OH&ndash;CO&ndash;CHOH&ndash;CHOH&ndash;CHOH&ndash;"
                    "CH<sub>2</sub>OH. C1 and C6 are CH<sub>2</sub>OH groups and C2 is the "
                    "carbonyl, so none of those qualify &mdash; only C3, C4, and C5.</p>"
                    "<p>The <strong>D</strong> prefix then fixes C5, the center farthest from the "
                    "carbonyl, leaving C3 and C4 free: 2<sup>2</sup> = <strong>four</strong>. They "
                    "are D-psicose, D-fructose, D-sorbose, and D-tagatose.</p>"
                    "<p>Compare the aldohexoses, which have four stereocenters (C2&ndash;C5); "
                    "fixing C5 leaves three free, giving 2<sup>3</sup> = eight D aldohexoses. "
                    "Moving the carbonyl from C1 to C2 destroys one stereocenter and halves the "
                    "count.</p>"
                ),
            },
            {
                "title": "HW 25.51 - Why reduction gives two alditols",
                "source": "McMurry 10e, Problem 25.51",
                "stem": ("<p>Sorbose is one of the D-2-ketohexoses. On treatment with "
                         "NaBH<sub>4</sub> it yields a <strong>mixture</strong> of two alditols, "
                         "gulitol and iditol.</p>"
                         "<p>Why does a single pure ketose give two different alditols?</p>"),
                "choices": [
                    "Reducing the C2 ketone creates a <em>new</em> stereocenter, and hydride adds "
                    "to either face of the planar carbonyl",

                    "Sorbose is a mixture of two anomers, and each gives a different alditol",

                    "NaBH<sub>4</sub> also epimerizes C3, giving two products",

                    "One alditol comes from the open-chain form and the other from the cyclic "
                    "form",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A new stereocenter is born at C2.</strong></p>"
                    "<p>In sorbose, C2 is a trigonal planar carbonyl carbon and therefore not a "
                    "stereocenter at all. Reduction converts it to "
                    "CH(OH), which <em>is</em> one &mdash; it now carries four different groups. "
                    "Hydride can be delivered to either face of the flat C=O with roughly equal "
                    "probability, so both configurations form.</p>"
                    "<p>The two products are therefore C2 epimers and differ <em>only</em> at that "
                    "carbon: gulitol and iditol. This is exactly what lets you work backwards to "
                    "the structure of sorbose &mdash; whatever configurations gulitol and iditol "
                    "share at C3, C4, and C5 must be sorbose's, and the position where they "
                    "differ marks the old carbonyl carbon.</p>"
                    "<p>Note that anomers (choice B) cannot explain it: the anomeric center is "
                    "destroyed when the ring opens, and the open-chain ketone is a single "
                    "compound.</p>"
                ),
            },
            {
                "title": "HW 25.54 - Locating a glycosidic link by methylation",
                "source": "McMurry 10e, Problem 25.54",
                "stem": ("<p>Gentiobiose is a <strong>reducing</strong> disaccharide that gives "
                         "only D-glucose on hydrolysis. Methylation with CH<sub>3</sub>I/"
                         "Ag<sub>2</sub>O followed by hydrolysis gives one equivalent of "
                         "2,3,4,6-tetra-<em>O</em>-methyl-D-glucopyranose and one equivalent of "
                         "2,3,4-tri-<em>O</em>-methyl-D-glucopyranose.</p>"
                         "<p>Gentiobiose contains a &beta;-glycoside link. What is its "
                         "linkage?</p>"),
                "choices": ["&beta;(1&rarr;6)", "&beta;(1&rarr;4)", "&beta;(1&rarr;3)",
                            "&beta;(1&rarr;2)"],
                "correct": 0,
                "feedback": (
                    "<p><strong>&beta;(1&rarr;6).</strong></p>"
                    "<p>Methylation caps every <em>free</em> hydroxyl. After the glycosidic bond "
                    "is hydrolyzed, the positions that come back <strong>un</strong>methylated "
                    "are exactly the ones that had been tied up &mdash; either in the ring or in "
                    "the glycosidic bond itself.</p>"
                    "<p>The tri-<em>O</em>-methyl fragment carries methyls at C2, C3, and C4. Its "
                    "C5 oxygen was in the ring and its C1 was the hemiacetal, which leaves "
                    "<strong>C6</strong> as the only position that can have been committed to the "
                    "glycosidic bond. So the link runs from the anomeric carbon of one glucose to "
                    "O6 of the other.</p>"
                    "<p>The tetra-<em>O</em>-methyl fragment is the ring that donated its anomeric "
                    "carbon, and the fact that gentiobiose is still <em>reducing</em> confirms "
                    "that only one anomeric carbon is engaged &mdash; the other remains a free "
                    "hemiacetal. Full name: "
                    "6-<em>O</em>-(&beta;-D-glucopyranosyl)-&beta;-D-glucopyranose.</p>"
                ),
            },
            {
                "title": "HW 25.55 - Mutarotation and anomer percentages",
                "source": "McMurry 10e, Problem 25.55",
                "stem": ("<p>&alpha;-D-Galactopyranose has [&alpha;]<sub>D</sub> = +150.7 and "
                         "&beta;-D-galactopyranose has [&alpha;]<sub>D</sub> = +52.8. Either "
                         "anomer dissolved in water reaches an equilibrium rotation of "
                         "+80.2.</p>"
                         "<p>What are the percentages of each anomer at equilibrium?</p>"),
                "choices": [
                    "28% &alpha;, 72% &beta;",
                    "72% &alpha;, 28% &beta;",
                    "50% &alpha;, 50% &beta;",
                    "36% &alpha;, 64% &beta;",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>28% &alpha; and 72% &beta;.</strong></p>"
                    "<p>The observed rotation is the weighted average of the two anomers. Let "
                    "<em>x</em> be the fraction of &alpha;, so 1 &minus; <em>x</em> is the "
                    "fraction of &beta;:</p>"
                    "<p style='margin-left:1.5em'>150.7<em>x</em> + 52.8(1 &minus; <em>x</em>) "
                    "= 80.2<br>97.9<em>x</em> = 27.4<br><em>x</em> = 0.280</p>"
                    "<p>A sanity check before any algebra: 80.2 lies much closer to 52.8 than to "
                    "150.7, so the &beta; anomer must dominate &mdash; which eliminates choices B "
                    "and C immediately.</p>"
                    "<p>Mutarotation happens because the cyclic hemiacetal opens to the free "
                    "aldehyde and recloses, letting the anomeric center equilibrate. &beta; wins "
                    "here because its anomeric &ndash;OH is equatorial.</p>"
                ),
            },
            {
                "title": "HW 25.61 - How many structures are possible for trehalose",
                "source": "McMurry 10e, Problem 25.61",
                "stem": ("<p>Trehalose is a <strong>nonreducing</strong> disaccharide that "
                         "hydrolyzes to two equivalents of D-glucose. Methylation followed by "
                         "hydrolysis gives two equivalents of "
                         "2,3,4,6-tetra-<em>O</em>-methylglucose.</p>"
                         "<p>How many structures are possible for trehalose?</p>"),
                "choices": ["Three", "One", "Two", "Four"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Three.</strong></p>"
                    "<p>Start with what <em>nonreducing</em> tells you. A sugar reduces Tollens' "
                    "reagent only if it has a free hemiacetal that can open to an aldehyde. "
                    "Neither ring can do so here, so <strong>both</strong> anomeric carbons must "
                    "be tied up &mdash; the two glucoses are joined anomeric-carbon to "
                    "anomeric-carbon, a 1,1&prime; link.</p>"
                    "<p>The methylation result agrees: four free hydroxyls per ring (C2, C3, C4, "
                    "C6) means C1 and C5 are accounted for on both rings.</p>"
                    "<p>That fixes the connectivity but not the stereochemistry. Each anomeric "
                    "center can independently be &alpha; or &beta;, and because the two ends are "
                    "equivalent, (&alpha;,&beta;) and (&beta;,&alpha;) are the same compound. That "
                    "leaves <strong>(&alpha;,&alpha;), (&beta;,&beta;), and "
                    "(&alpha;,&beta;)</strong> &mdash; three possibilities. Enzyme specificity "
                    "(Problems 25.62 and 25.63) is what distinguishes them.</p>"
                ),
            },
            {
                "title": "HW 25.62 - The structure of trehalose",
                "source": "McMurry 10e, Problem 25.62",
                "stem": ("<p>Trehalose is cleaved by enzymes that hydrolyze "
                         "<strong>&alpha;</strong>-glycosides but <em>not</em> by enzymes that "
                         "hydrolyze &beta;-glycosides.</p>"
                         "<p>Which of the three possible structures is trehalose?</p>"),
                "choices": [
                    "The (&alpha;,&alpha;) isomer",
                    "The (&beta;,&beta;) isomer",
                    "The (&alpha;,&beta;) isomer",
                    "It cannot be determined from enzyme specificity alone",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&alpha;,&alpha;.</strong></p>"
                    "<p>Glycosidase enzymes are strictly stereospecific: an &alpha;-glycosidase "
                    "cleaves only &alpha; linkages, a &beta;-glycosidase only &beta; ones. Use "
                    "that as a stereochemical assay.</p>"
                    "<p>Trehalose is cleaved by &alpha;-glycosidases, so at least one linkage is "
                    "&alpha;. It is <em>not</em> cleaved by &beta;-glycosidases, so "
                    "<strong>neither</strong> linkage can be &beta;. Both must therefore be "
                    "&alpha;.</p>"
                    "<p>Systematic name: "
                    "1-<em>O</em>-(&alpha;-D-glucopyranosyl)-&alpha;-D-glucopyranose. Trehalose "
                    "is the blood sugar of insects and accumulates in organisms that survive "
                    "complete desiccation &mdash; its resistance to enzymatic and chemical attack "
                    "is precisely what makes it useful for that.</p>"
                ),
            },
            {
                "title": "HW 25.63 - Isotrehalose and neotrehalose",
                "source": "McMurry 10e, Problem 25.63",
                "stem": ("<p>Isotrehalose and neotrehalose are chemically similar to trehalose. "
                         "<strong>Neotrehalose</strong> is hydrolyzed <em>only</em> by "
                         "&beta;-glycosidases; <strong>isotrehalose</strong> is hydrolyzed by "
                         "<em>both</em> &alpha;- and &beta;-glycosidases.</p>"
                         "<p>What are their linkages?</p>"),
                "choices": [
                    "Isotrehalose is (&alpha;,&beta;); neotrehalose is (&beta;,&beta;)",
                    "Isotrehalose is (&beta;,&beta;); neotrehalose is (&alpha;,&beta;)",
                    "Both are (&alpha;,&alpha;)",
                    "Isotrehalose is &alpha;(1&rarr;4); neotrehalose is &beta;(1&rarr;4)",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Isotrehalose &alpha;,&beta;; neotrehalose &beta;,&beta;.</strong></p>"
                    "<p>All three trehaloses share the same 1,1&prime; connectivity established in "
                    "Problem 25.61, so only the two anomeric configurations are in question. "
                    "Read the enzyme data directly:</p>"
                    "<ul>"
                    "<li><strong>Neotrehalose</strong> is cleaved <em>only</em> by "
                    "&beta;-glycosidases. No &alpha; linkage is present, so both centers are "
                    "&beta; &rarr; <strong>(&beta;,&beta;)</strong>.</li>"
                    "<li><strong>Isotrehalose</strong> is cleaved by <em>both</em> enzyme types, "
                    "which means it must contain one linkage of each kind &rarr; "
                    "<strong>(&alpha;,&beta;)</strong>. Either enzyme can attack its own end of "
                    "the molecule.</li>"
                    "</ul>"
                    "<p>Together with trehalose itself (&alpha;,&alpha;) these account for all "
                    "three isomers predicted in Problem 25.61 &mdash; a satisfying case of "
                    "chemical reasoning and enzymology giving the same answer. Systematic names: "
                    "1-<em>O</em>-(&alpha;-D-glucopyranosyl)-&beta;-D-glucopyranose and "
                    "1-<em>O</em>-(&beta;-D-glucopyranosyl)-&beta;-D-glucopyranose.</p>"
                ),
            },
            {
                "title": "HW 25.64 - Why a protected sugar is still reducing",
                "source": "McMurry 10e, Problem 25.64",
                "stem": ("<p>D-Mannose reacts with acetone to give a "
                         "<strong>di</strong>isopropylidene derivative, in which two pairs of "
                         "hydroxyls have become cyclic acetals. The product is still "
                         "<strong>reducing</strong> toward Tollens' reagent.</p>"
                         "<p>Why?</p>"),
                "choices": [
                    "The anomeric &ndash;OH is left free, so the ring is still a hemiacetal and "
                    "can open to the aldehyde",

                    "Acetone acetals are hydrolyzed by Tollens' reagent, regenerating free "
                    "mannose",

                    "One of the isopropylidene acetals can itself open to give an aldehyde",

                    "Mannose is a ketose, and all ketoses reduce Tollens' reagent",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The anomeric position was never protected.</strong></p>"
                    "<p>Acetone forms five-membered cyclic acetals with pairs of hydroxyls that "
                    "are <em>cis</em> and adjacent. In mannopyranose those pairs are C2/C3 and "
                    "C4/C6, which accounts for both isopropylidene groups and leaves the C1 "
                    "hydroxyl untouched.</p>"
                    "<p>That matters because C1 is the anomeric carbon. With a free &ndash;OH "
                    "there, the ring is still a <strong>hemiacetal</strong>, in equilibrium with "
                    "the open-chain aldehyde &mdash; and Tollens' reagent oxidizes that aldehyde, "
                    "so the test is positive.</p>"
                    "<p>The rule worth carrying forward: a sugar is reducing if and only if it "
                    "retains a free hemiacetal (or can tautomerize to one). Convert C1 to a full "
                    "<em>acetal</em> &mdash; a glycoside &mdash; and the ring is locked shut and "
                    "the sugar becomes nonreducing, exactly as in trehalose.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch25_HW.md",
              preview_name="PREVIEW_U26_Ch25_HW.html",
              heading="CHEM 8C U26 — Chapter 25 HW bank")
