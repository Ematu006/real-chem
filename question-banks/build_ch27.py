#!/usr/bin/env python3
"""
CHEM 8C Chapter 27 -- Biomolecules: Lipids.

Three banks:

  1. Lipids HW (Ch. 27)      one item per assigned problem: 27.13, 27.17, 27.28
  2. Lipid Classes           identify TAG / terpenoid / steroid / phosphatide
  3. Fatty Acids and Soap    omega-3 identification, melting-point trends, soap

Question data only; packaging lives in qtipack.py.

    python3 build_ch27.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "Ch27")

# Long fatty-acid chains need a wide, short box; the big lipids need a square one.
FA = (620, 200)
BIG = (420, 300)

# --- fatty acids -----------------------------------------------------------
STEARIC = "CCCCCCCCCCCCCCCCCC(=O)O"                      # 18:0
OLEIC = r"CCCCCCCC/C=C\CCCCCCCC(=O)O"                    # cis-9 18:1
ELAIDIC = "CCCCCCCC/C=C/CCCCCCCC(=O)O"                   # trans-9 18:1
LINOLEIC = r"CCCCC/C=C\C/C=C\CCCCCCCC(=O)O"              # 18:2, omega-6
LINOLENIC = r"CC/C=C\C/C=C\C/C=C\CCCCCCCC(=O)O"          # 18:3, omega-3
EPA = r"CC/C=C\C/C=C\C/C=C\C/C=C\C/C=C\CCCC(=O)O"        # 20:5, omega-3
ARACHIDONIC = r"CCCCC/C=C\C/C=C\C/C=C\C/C=C\CCCC(=O)O"   # 20:4, omega-6
ARACHIDIC = "CCCCCCCCCCCCCCCCCCCC(=O)O"                  # 20:0

# --- lipid classes ---------------------------------------------------------
TAG = "CCCCCCCC(=O)OCC(COC(=O)CCCCCCC)OC(=O)CCCCCCC"
RETINOL = "CC1=C(/C=C/C(C)=C/C=C/C(C)=C/CO)C(C)(C)CCC1"
CHOLESTEROL = ("CC(C)CCC[C@@H](C)[C@H]1CC[C@H]2[C@@H]3CC=C4C[C@@H](O)CC[C@]4(C)"
               "[C@H]3CC[C@]12C")
LECITHIN = "CCCCCCCC(=O)OCC(COP(=O)([O-])OCC[N+](C)(C)C)OC(=O)CCCCCCC"

CLASS_CHOICES = [
    ([mol(TAG)], "A triacylglycerol: glycerol esterified to three fatty acids"),
    ([mol(RETINOL)], "Vitamin A (retinol), a terpenoid"),
    ([mol(CHOLESTEROL)], "Cholesterol, a steroid"),
    ([mol(LECITHIN)], "A lecithin (phosphatidylcholine), a phosphatide"),
]
CLASS_LABELS = [
    "A glycerol backbone esterified to three long-chain fatty acids",
    "An isoprenoid chain ending in a trimethylcyclohexene ring",
    "A fused four-ring carbon skeleton",
    "A glycerol backbone with two fatty acids and a phosphate&ndash;choline group",
]


def class_question(title, target, correct, extra):
    """One 'which structure is a ...' item over the shared four-lipid line-up."""
    return {
        "title": title,
        "source": "Lipid classification",
        "stem": f"<p>Which structure is <strong>{target}</strong>?</p>",
        "choice_mol_size": BIG,
        "choices": CLASS_LABELS,
        "choice_mols": CLASS_CHOICES,
        "correct": correct,
        "feedback": extra,
    }


BANKS = [
    {
        "id": "bank_lipids_hw",
        "zip_name": "CHEM8C_Ch27_1_Lipids_HW.zip",
        "title": "CHEM 8C HW - Lipids (Ch. 27)",
        "description": "Homework bank: one item per assigned problem -- 27.13, 27.17, 27.28.",
        "questions": [
            {
                "title": "HW 27.13 - Identifying a fatty acid",
                "source": "McMurry 10e, Problem 27.13",
                "stem": ("<p>Identify the fatty acid shown, and decide whether it is more likely "
                         "to be found in <strong>peanut oil</strong> or in "
                         "<strong>red meat</strong>.</p>"),
                "scheme_mol_size": FA,
                "scheme": [mol(LINOLEIC)],
                "scheme_alt": ("An eighteen-carbon fatty acid with two cis double bonds."),
                "choices": [
                    "Linoleic acid &mdash; more likely in <strong>peanut oil</strong>",
                    "Linoleic acid &mdash; more likely in <strong>red meat</strong>",
                    "Stearic acid &mdash; more likely in peanut oil",
                    "Oleic acid &mdash; more likely in red meat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Linoleic acid, and it points to peanut oil.</strong></p>"
                    "<p>Read the structure: eighteen carbons ending in "
                    "&ndash;CO<sub>2</sub>H, with <strong>two</strong> <em>cis</em> double bonds "
                    "(at C9 and C12). That is linoleic acid, 18:2. Stearic acid would be fully "
                    "saturated and oleic acid would have only one double bond.</p>"
                    "<p><strong>Why peanut oil.</strong> Polyunsaturated fatty acids are "
                    "characteristic of <em>plant</em> oils; animal fats such as those in red meat "
                    "are dominated by saturated acids like palmitic (16:0) and stearic (18:0).</p>"
                    "<p>The structural reason is the same one that governs melting point: each "
                    "<em>cis</em> double bond puts a rigid ~30&deg; kink in the chain, so the "
                    "molecules cannot pack tightly. Poor packing means weaker dispersion forces, "
                    "a lower melting point, and a substance that is liquid at room temperature "
                    "&mdash; an <em>oil</em> rather than a <em>fat</em>.</p>"
                ),
            },
            {
                "title": "HW 27.17 - Structure of an omega-3 fatty acid",
                "source": "McMurry 10e, Problem 27.17",
                "stem": ("<p>Fatty fish are rich in <strong>omega-3</strong> fatty acids, which "
                         "have a double bond three carbons in from the noncarboxyl end of the "
                         "chain.</p>"
                         "<p>Which structure is <strong>5,8,11,14,17-eicosapentaenoic acid "
                         "(EPA)</strong>? (Eicosane = C<sub>20</sub>H<sub>42</sub>.)</p>"),
                "choice_mol_size": FA,
                "choices": [
                    "Twenty carbons with five <em>cis</em> double bonds",
                    "Twenty carbons with four <em>cis</em> double bonds",
                    "Twenty carbons, fully saturated",
                    "Eighteen carbons with three <em>cis</em> double bonds",
                ],
                "choice_mols": [
                    ([mol(EPA)], "Eicosapentaenoic acid, 20 carbons, five cis double bonds"),
                    ([mol(ARACHIDONIC)], "Arachidonic acid, 20 carbons, four cis double bonds"),
                    ([mol(ARACHIDIC)], "Arachidic acid, 20 carbons, saturated"),
                    ([mol(LINOLENIC)],
                     "alpha-Linolenic acid, 18 carbons, three cis double bonds"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Twenty carbons, five <em>cis</em> double bonds.</strong></p>"
                    "<p>Decode the name piece by piece:</p>"
                    "<ul>"
                    "<li><strong>eicosa-</strong> &mdash; a twenty-carbon chain (eicosane = "
                    "C<sub>20</sub>H<sub>42</sub>).</li>"
                    "<li><strong>-penta-en-</strong> &mdash; five carbon&ndash;carbon double "
                    "bonds.</li>"
                    "<li><strong>-oic acid</strong> &mdash; a carboxylic acid, so numbering "
                    "starts at that carbon.</li>"
                    "<li><strong>5,8,11,14,17-</strong> &mdash; the double bonds are all "
                    "<em>methylene-interrupted</em>, one CH<sub>2</sub> apart rather than "
                    "conjugated. As in nearly all natural unsaturated fatty acids, they are "
                    "<em>cis</em>.</li>"
                    "</ul>"
                    "<p><strong>Why it is omega-3:</strong> counting from the far "
                    "(&omega;, methyl) end instead, C20 is &omega;-1, so the C17 double bond sits "
                    "three carbons in &mdash; &omega;-3. Arachidonic acid (choice B) is the same "
                    "length but has one fewer double bond and is an &omega;-6 acid, which places "
                    "it in a different metabolic family.</p>"
                ),
            },
            {
                "title": "HW 27.28 - Chirality centers in a terpenoid",
                "source": "McMurry 10e, Problem 27.28",
                "stem": ("<p>Sabinene, a bicyclic monoterpenoid, is shown.</p>"
                         "<p>How many chirality centers does it contain, and what is the "
                         "<strong>maximum</strong> possible number of stereoisomers?</p>"),
                "scheme": [mol("CC(C)C12CCC(=C)C1C2")],
                "scheme_alt": "Sabinene, a bicyclo[3.1.0]hexane monoterpenoid.",
                "choices": [
                    "2 chirality centers; 4 stereoisomers",
                    "3 chirality centers; 8 stereoisomers",
                    "2 chirality centers; 2 stereoisomers",
                    "4 chirality centers; 16 stereoisomers",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two chirality centers, so 2<sup>2</sup> = 4 stereoisomers "
                    "maximum.</strong></p>"
                    "<p>The chirality centers are the two carbons shared between the "
                    "five-membered and three-membered rings &mdash; each carries four different "
                    "groups once you trace around the bicyclic framework in both directions. "
                    "The isopropyl carbon is <em>not</em> a stereocenter (two identical methyls), "
                    "and neither is the exocyclic alkene carbon.</p>"
                    "<p>The general rule: a compound with <em>n</em> chirality centers has at "
                    "most <strong>2<sup>n</sup></strong> stereoisomers. Guaiol, the other "
                    "terpenoid in this problem, has three chirality centers and therefore up to "
                    "eight.</p>"
                    "<p>&ldquo;Maximum&rdquo; is the operative word. The real count can be lower "
                    "&mdash; meso forms collapse pairs together, and in fused-ring systems like "
                    "this one some combinations would require impossibly strained ring fusions. "
                    "Nature typically makes just one of the possible stereoisomers.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_lipid_classes",
        "zip_name": "CHEM8C_Ch27_2_LipidClasses.zip",
        "title": "CHEM 8C - Lipid Classes (Ch. 27)",
        "description": "Identify a triacylglycerol, a terpenoid, a steroid, and a phosphatide "
                       "from their structures.",
        "questions": [
            class_question(
                "Lipid classes - Identify the triacylglycerol",
                "a triacylglycerol (a fat or oil)", 0,
                "<p><strong>Glycerol plus three fatty acids.</strong></p>"
                "<p>A triacylglycerol (TAG) is a <em>triester</em>: the three-carbon glycerol "
                "backbone has each of its hydroxyls acylated by a long-chain fatty acid. Look "
                "for the short three-carbon spine with three C(=O)O linkages branching off "
                "it &mdash; and, importantly, <strong>no other functional groups</strong>.</p>"
                "<p>That last point separates a TAG from a phosphatide: replace one fatty acid "
                "with a phosphate ester and you get a phospholipid instead. TAGs are entirely "
                "nonpolar, which is why they are the body's energy storage form and why they "
                "coalesce into oil droplets rather than forming membranes.</p>"
                "<p>Whether a given TAG is a solid <em>fat</em> or a liquid <em>oil</em> depends "
                "only on the fatty acids it carries &mdash; more <em>cis</em> unsaturation means "
                "a lower melting point.</p>"),
            class_question(
                "Lipid classes - Identify the terpenoid",
                "a terpenoid", 1,
                "<p><strong>Vitamin A (retinol).</strong></p>"
                "<p>Terpenoids are built from <strong>isoprene</strong> "
                "(2-methyl-1,3-butadiene) units, so the diagnostic signs are a carbon count that "
                "is a multiple of five and methyl branches appearing at regular intervals along "
                "a chain of double bonds.</p>"
                "<p>Retinol has twenty carbons &mdash; four isoprene units, making it a "
                "<em>diterpenoid</em> &mdash; with a conjugated polyene chain, methyl groups "
                "hanging off it, a trimethyl-substituted cyclohexene ring at one end, and a "
                "primary alcohol at the other. That extended conjugation is what makes retinal, "
                "its aldehyde, able to absorb visible light and drive vision.</p>"
                "<p>Note that terpenoids are classified by their <em>biosynthetic origin</em>, "
                "not by a functional group, which is why they look so varied: menthol, camphor, "
                "&beta;-carotene, and the steroids all trace back to isoprene units.</p>"),
            class_question(
                "Lipid classes - Identify the steroid",
                "a steroid", 2,
                "<p><strong>Cholesterol.</strong></p>"
                "<p>Every steroid is built on the same skeleton: <strong>four fused rings</strong> "
                "&mdash; three six-membered and one five-membered, labeled A, B, C, and D. Spot "
                "that fused tetracyclic core and you have a steroid, regardless of what "
                "substituents hang off it.</p>"
                "<p>Cholesterol adds a 3-hydroxyl, a C5&ndash;C6 double bond, two angular methyl "
                "groups, and an eight-carbon side chain. That single &ndash;OH gives it a small "
                "polar end on an otherwise rigid, greasy molecule, so it inserts into cell "
                "membranes alongside the phospholipids and modulates their fluidity.</p>"
                "<p>Cholesterol is also the biosynthetic precursor of the steroid hormones and "
                "of the bile acids. Despite the very different appearance, steroids are "
                "<em>also</em> terpenoid-derived &mdash; they are built from squalene, a "
                "triterpene.</p>"),
            class_question(
                "Lipid classes - Identify the phosphatide",
                "a phosphatide (a phospholipid)", 3,
                "<p><strong>A lecithin &mdash; phosphatidylcholine.</strong></p>"
                "<p>The giveaway is the <strong>phosphorus</strong>. A phosphatide has the same "
                "glycerol backbone as a triacylglycerol, but only <em>two</em> of its hydroxyls "
                "carry fatty acids; the third bears a phosphate that is in turn esterified to a "
                "small polar molecule &mdash; choline here, giving the "
                "&ndash;N(CH<sub>3</sub>)<sub>3</sub><sup>+</sup> group.</p>"
                "<p>That architecture makes the molecule <strong>amphipathic</strong>: two long "
                "nonpolar tails and a strongly charged, zwitterionic head. In water such "
                "molecules spontaneously assemble tails-inward into a "
                "<strong>lipid bilayer</strong> &mdash; the structural basis of every cell "
                "membrane.</p>"
                "<p>Compare the triacylglycerol in this line-up: three tails, no charge, no "
                "membrane. One structural substitution changes the molecule's entire biological "
                "role from energy storage to compartment boundary.</p>"),
        ],
    },
    {
        "id": "bank_fatty_acids_soap",
        "zip_name": "CHEM8C_Ch27_3_FattyAcidsAndSoap.zip",
        "title": "CHEM 8C - Fatty Acids and Soap (Ch. 27)",
        "description": "Omega-3 identification, melting-point trends with unsaturation and "
                       "cis/trans geometry, and the action of soap.",
        "questions": [
            {
                "title": "Fatty acids - Identify the omega-3",
                "source": "Omega-3 identification",
                "stem": ("<p>All four fatty acids below have <strong>eighteen carbons</strong>.</p>"
                         "<p>Which one is an <strong>omega-3</strong> fatty acid?</p>"),
                "choice_mol_size": FA,
                "choices": [
                    "&alpha;-Linolenic acid (18:3, &Delta;9,12,15)",
                    "Linoleic acid (18:2, &Delta;9,12)",
                    "Oleic acid (18:1, &Delta;9)",
                    "Stearic acid (18:0)",
                ],
                "choice_mols": [
                    ([mol(LINOLENIC)], "alpha-Linolenic acid, three cis double bonds"),
                    ([mol(LINOLEIC)], "Linoleic acid, two cis double bonds"),
                    ([mol(OLEIC)], "Oleic acid, one cis double bond"),
                    ([mol(STEARIC)], "Stearic acid, saturated"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&alpha;-Linolenic acid.</strong></p>"
                    "<p>The &omega; (omega) classification counts from the <strong>methyl "
                    "end</strong> of the chain &mdash; the opposite end from the usual "
                    "&Delta; numbering. An &omega;-3 acid has its first double bond three "
                    "carbons in from that terminal CH<sub>3</sub>.</p>"
                    "<p>Because all four acids here are C18, you can convert directly: "
                    "&omega;-position = 19 &minus; (highest &Delta; number).</p>"
                    "<ul>"
                    "<li>&alpha;-Linolenic, highest &Delta; = 15 &rarr; 19 &minus; 15 = "
                    "<strong>&omega;-3</strong> &check;</li>"
                    "<li>Linoleic, highest &Delta; = 12 &rarr; &omega;-6</li>"
                    "<li>Oleic, highest &Delta; = 9 &rarr; &omega;-9</li>"
                    "<li>Stearic &mdash; no double bonds, so no &omega; classification</li>"
                    "</ul>"
                    "<p>Visually, the omega-3 is the one whose double bond sits closest to the "
                    "methyl tail. The distinction matters biologically: humans cannot introduce "
                    "double bonds beyond C9, so both &omega;-3 and &omega;-6 acids are "
                    "<em>essential</em> and must come from the diet, and the two families are "
                    "not interconvertible.</p>"
                ),
            },
            {
                "title": "Melting point - Effect of the number of double bonds (highest)",
                "source": "Melting-point trends",
                "stem": ("<p>All four of these fatty acids have eighteen carbons.</p>"
                         "<p>Which has the <strong>highest</strong> melting point?</p>"),
                "choice_mol_size": FA,
                "choices": [
                    "Stearic acid (18:0)",
                    "Oleic acid (18:1, <em>cis</em>)",
                    "Linoleic acid (18:2, all <em>cis</em>)",
                    "&alpha;-Linolenic acid (18:3, all <em>cis</em>)",
                ],
                "choice_mols": [
                    ([mol(STEARIC)], "Stearic acid, saturated"),
                    ([mol(OLEIC)], "Oleic acid, one cis double bond"),
                    ([mol(LINOLEIC)], "Linoleic acid, two cis double bonds"),
                    ([mol(LINOLENIC)], "alpha-Linolenic acid, three cis double bonds"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Stearic acid, the saturated one (mp &asymp; 70&nbsp;&deg;C).</strong></p>"
                    "<p>With chain length held constant, melting point is governed by how well "
                    "the molecules <em>pack</em>. A saturated chain is free to adopt a fully "
                    "extended zig-zag, so neighbouring molecules lie flat against one another "
                    "with maximal surface contact and maximal London dispersion forces. "
                    "Breaking up that crystal takes a lot of energy.</p>"
                    "<p>Each <em>cis</em> double bond introduces a rigid ~30&deg; kink that "
                    "cannot be rotated away, forcing chains apart and cutting the contact area. "
                    "The measured values fall steeply:</p>"
                    "<ul>"
                    "<li>Stearic (18:0): <strong>70&nbsp;&deg;C</strong></li>"
                    "<li>Oleic (18:1): 13&nbsp;&deg;C</li>"
                    "<li>Linoleic (18:2): &minus;5&nbsp;&deg;C</li>"
                    "<li>&alpha;-Linolenic (18:3): &minus;11&nbsp;&deg;C</li>"
                    "</ul>"
                    "<p>One double bond costs nearly 60&nbsp;&deg;C &mdash; which is precisely "
                    "why animal fats (saturated) are solid and plant oils (unsaturated) are "
                    "liquid at room temperature.</p>"
                ),
            },
            {
                "title": "Melting point - Effect of the number of double bonds (lowest)",
                "source": "Melting-point trends",
                "stem": ("<p>All four of these fatty acids have eighteen carbons.</p>"
                         "<p>Which has the <strong>lowest</strong> melting point?</p>"),
                "choice_mol_size": FA,
                "choices": [
                    "&alpha;-Linolenic acid (18:3, all <em>cis</em>)",
                    "Linoleic acid (18:2, all <em>cis</em>)",
                    "Oleic acid (18:1, <em>cis</em>)",
                    "Stearic acid (18:0)",
                ],
                "choice_mols": [
                    ([mol(LINOLENIC)], "alpha-Linolenic acid, three cis double bonds"),
                    ([mol(LINOLEIC)], "Linoleic acid, two cis double bonds"),
                    ([mol(OLEIC)], "Oleic acid, one cis double bond"),
                    ([mol(STEARIC)], "Stearic acid, saturated"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&alpha;-Linolenic acid, with three <em>cis</em> double bonds "
                    "(mp &asymp; &minus;11&nbsp;&deg;C).</strong></p>"
                    "<p>This is the same trend as the previous question read from the other end: "
                    "<strong>more <em>cis</em> double bonds &rarr; lower melting point</strong>. "
                    "Each kink further disrupts crystal packing, so less thermal energy is needed "
                    "to melt the solid.</p>"
                    "<p>Note that the effect is not linear &mdash; the first double bond does the "
                    "most damage, dropping the melting point by roughly 57&nbsp;&deg;C "
                    "(70 &rarr; 13&nbsp;&deg;C), while the second and third contribute about "
                    "18&nbsp;&deg;C and 6&nbsp;&deg;C. Once the chain can no longer pack neatly, "
                    "additional kinks have diminishing returns.</p>"
                    "<p>Biologically this is how organisms tune membrane fluidity: cold-water "
                    "fish and plants that survive freezing build their membranes from highly "
                    "unsaturated fatty acids so the bilayer stays fluid at low temperature.</p>"
                ),
            },
            {
                "title": "Melting point - cis versus trans geometry",
                "source": "Melting-point trends",
                "stem": ("<p>Oleic acid and elaidic acid are <strong>geometric isomers</strong>: "
                         "both are 18:1 with the double bond at C9. In oleic acid it is "
                         "<em>cis</em>; in elaidic acid it is <em>trans</em>.</p>"
                         "<p>Which has the higher melting point?</p>"),
                "scheme_mol_size": FA,
                "scheme": [txt("elaidic (trans)", 14), mol(ELAIDIC),
                           txt("oleic (cis)", 14), mol(OLEIC)],
                "scheme_alt": ("Elaidic acid, drawn as an almost straight chain, above oleic "
                               "acid, drawn with a sharp kink at the cis double bond."),
                "choices": [
                    "Elaidic acid, the <em>trans</em> isomer",
                    "Oleic acid, the <em>cis</em> isomer",
                    "They melt at the same temperature, since they are isomers",
                    "Neither &mdash; unsaturated fatty acids do not have sharp melting points",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The <em>trans</em> isomer, elaidic acid "
                    "(45&nbsp;&deg;C vs 13&nbsp;&deg;C for oleic).</strong></p>"
                    "<p>Same formula, same chain length, same double-bond position &mdash; the "
                    "<em>only</em> difference is geometry, and it is worth over "
                    "30&nbsp;&deg;C.</p>"
                    "<p>A <strong><em>cis</em></strong> double bond puts both chain segments on "
                    "the same side, bending the molecule sharply. A "
                    "<strong><em>trans</em></strong> double bond puts them on opposite sides, so "
                    "the chain continues in nearly a straight line &mdash; almost as extended as "
                    "a saturated chain. Straight chains stack efficiently, so elaidic acid melts "
                    "much closer to stearic acid (70&nbsp;&deg;C) than to its own "
                    "<em>cis</em> isomer.</p>"
                    "<p>This is exactly why <em>trans</em> fats behave like saturated fats in "
                    "food. Partial hydrogenation of vegetable oil isomerizes some "
                    "<em>cis</em> double bonds to <em>trans</em>, producing a solid spread from a "
                    "liquid oil &mdash; and the resulting trans fatty acids raise LDL cholesterol, "
                    "which is why they have been restricted in the food supply.</p>"
                ),
            },
            {
                "title": "Melting point - Ranking saturated, trans, and cis",
                "source": "Melting-point trends",
                "stem": ("<p>Consider three eighteen-carbon fatty acids: <strong>stearic</strong> "
                         "(18:0), <strong>elaidic</strong> (18:1, <em>trans</em>-9), and "
                         "<strong>oleic</strong> (18:1, <em>cis</em>-9).</p>"
                         "<p>Rank them from <strong>highest to lowest</strong> melting "
                         "point.</p>"),
                "choices": [
                    "stearic &gt; elaidic &gt; oleic",
                    "stearic &gt; oleic &gt; elaidic",
                    "oleic &gt; elaidic &gt; stearic",
                    "elaidic &gt; stearic &gt; oleic",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>stearic (70&nbsp;&deg;C) &gt; elaidic (45&nbsp;&deg;C) &gt; "
                    "oleic (13&nbsp;&deg;C)</strong></p>"
                    "<p>Rank by how straight the chain is, because straightness determines "
                    "packing efficiency, which determines the strength of the dispersion forces "
                    "holding the crystal together:</p>"
                    "<ol>"
                    "<li><strong>Stearic</strong> &mdash; fully saturated, perfectly extendable "
                    "zig-zag. Best packing, highest melting point.</li>"
                    "<li><strong>Elaidic</strong> &mdash; one <em>trans</em> double bond. The "
                    "chain stays nearly linear, so packing is only mildly disrupted; it melts "
                    "well above room temperature.</li>"
                    "<li><strong>Oleic</strong> &mdash; one <em>cis</em> double bond puts a sharp "
                    "kink in the middle of the chain. Packing is badly disrupted, and it is a "
                    "liquid at room temperature.</li>"
                    "</ol>"
                    "<p>The instructive comparison is elaidic vs oleic: identical composition and "
                    "an identical <em>number</em> of double bonds, yet a 32&nbsp;&deg;C gap. "
                    "Geometry alone can matter nearly as much as saturation.</p>"
                ),
            },
            {
                "title": "Soap - How micelles dissolve grease",
                "source": "Soap and micelles",
                "stem": ("<p>Soap is made by saponifying a fat &mdash; hydrolyzing its ester "
                         "bonds with NaOH to give glycerol plus the sodium salts of long-chain "
                         "fatty acids.</p>"
                         "<p>How does the resulting soap dissolve grease in water?</p>"),
                "choices": [
                    "Each soap molecule has an ionic carboxylate head and a long hydrocarbon "
                    "tail; in water they cluster into <strong>micelles</strong> with tails "
                    "inward, dissolving grease in the nonpolar interior while the charged "
                    "surface keeps the droplet suspended",

                    "Soap chemically oxidizes grease into small water-soluble molecules",

                    "Soap raises the pH enough to hydrolyze the grease into glycerol and fatty "
                    "acids",

                    "Soap forms covalent bonds to grease molecules, tethering them to water",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Soap works physically, not chemically &mdash; by forming "
                    "micelles.</strong></p>"
                    "<p>A soap molecule such as sodium stearate is <strong>amphipathic</strong>: "
                    "a ~17-carbon hydrocarbon tail that is entirely nonpolar, attached to a "
                    "&ndash;CO<sub>2</sub><sup>&minus;</sup>Na<sup>+</sup> head that is strongly "
                    "ionic. Neither end can satisfy both environments, so the molecule "
                    "compromises.</p>"
                    "<p>Above a threshold concentration, soap molecules spontaneously aggregate "
                    "into spherical <strong>micelles</strong>: tails buried in the interior, away "
                    "from water; charged heads on the outside, solvated by it. Grease &mdash; "
                    "also nonpolar &mdash; partitions into that hydrocarbon interior.</p>"
                    "<p>Two things then keep the grease suspended. The micelle's exterior is "
                    "charged, so it is hydrated like any ion; and because every micelle carries "
                    "the <em>same</em> charge, they repel one another and cannot coalesce back "
                    "into a separate oil layer. Rinsing carries the whole assembly away.</p>"
                    "<p>Nothing is oxidized or covalently bonded &mdash; the grease is chemically "
                    "unchanged, merely relocated. This is the same amphipathic principle that "
                    "makes phospholipids form membranes; the difference is that a soap has one "
                    "tail and forms micelles, while a phospholipid has two and forms "
                    "bilayers.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_Ch27.md",
              preview_name="PREVIEW_Ch27.html",
              heading="CHEM 8C — Chapter 27 lipid banks")
