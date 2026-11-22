#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 25 question bank (McMurry/OpenStax Organic
Chemistry 10e) -- Biomolecules: Carbohydrates.

Question data only; packaging lives in qtipack.py.

    python3 build_ch25.py

Drawn from the assigned General Problems set: 25.36, 25.37, 25.38, 25.39,
25.43, 25.50, 25.54, 25.55, 25.61, 25.62, 25.64.

RENDERING NOTE. RDKit draws skeletal structures, not Fischer or Haworth
projections. Open-chain sugars and pyranose rings come out chemically correct
and readable, but two anomers differ only in the wedge/hash direction of a
single bond -- a visual difference of a few dozen pixels. Items in this bank
therefore never ask students to tell an alpha anomer from a beta anomer by
comparing rendered structures; anomeric configuration is always addressed in
words. Problems 25.44-25.48, 25.51 and 25.63, which require reading or drawing
a specific projection, are deliberately not represented here.
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch25")


BANKS = [
    {
        "id": "bank_carbohydrates",
        "zip_name": "CHEM8C_U26_Ch25_1_Carbohydrates.zip",
        "title": "CHEM 8C U26 - Carbohydrates: General Problems (Ch. 25)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "25.36, 25.37, 25.38, 25.39, 25.43, 25.50, 25.54, 25.55, 25.61, "
                       "25.62, 25.64.",
        "questions": [
            {
                "title": "Classifying a monosaccharide",
                "source": "McMurry 10e, Problem 25.36(c)",
                "stem": ("<p>Classify the monosaccharide shown, using the same scheme by which "
                         "glucose is an aldohexose.</p>"),
                "scheme": [mol("O=C[C@@H](O)[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO")],
                "scheme_alt": ("An open-chain monosaccharide with an aldehyde group and seven "
                               "carbons."),
                "choices": [
                    "An aldoheptose",
                    "A ketoheptose",
                    "An aldohexose",
                    "A ketohexose",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aldoheptose.</strong></p>"
                    "<p>Monosaccharide names encode two pieces of information, and you read them "
                    "independently:</p>"
                    "<ul>"
                    "<li><strong>Carbonyl type.</strong> A CHO at the end of the chain makes it "
                    "an <em>aldo</em>se; a C=O at an interior carbon (almost always C2) makes it "
                    "a <em>keto</em>se. This one ends in CHO.</li>"
                    "<li><strong>Chain length.</strong> Count every carbon, including the "
                    "carbonyl carbon and the terminal CH<sub>2</sub>OH. Seven carbons gives "
                    "&ldquo;<em>heptose</em>&rdquo;.</li>"
                    "</ul>"
                    "<p>Combine them: aldoheptose. Note that the classification says nothing "
                    "about stereochemistry &mdash; all the D and L aldoheptoses share this same "
                    "class name.</p>"
                ),
            },
            {
                "title": "Recognizing a ketopentose",
                "source": "McMurry 10e, Problem 25.37(b)",
                "stem": "<p>Which open-chain structure is a <strong>ketopentose</strong>?</p>",
                "choices": [
                    "A five-carbon sugar with a ketone at C2",
                    "A five-carbon sugar with an aldehyde at C1",
                    "A four-carbon sugar with a ketone at C2",
                    "A six-carbon sugar with a ketone at C2",
                ],
                "choice_mols": [
                    ([mol("OCC(=O)[C@H](O)[C@H](O)CO")], "A ketopentose: five carbons, ketone"),
                    ([mol("O=C[C@H](O)[C@H](O)[C@H](O)CO")],
                     "An aldopentose: five carbons, aldehyde"),
                    ([mol("OCC(=O)[C@H](O)CO")], "A ketotetrose: four carbons, ketone"),
                    ([mol("OCC(=O)[C@@H](O)[C@H](O)[C@H](O)CO")],
                     "A ketohexose: six carbons, ketone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Five carbons and a ketone.</strong></p>"
                    "<p>Check the two criteria separately. The carbonyl must be a "
                    "<em>ketone</em>, which rules out choice B &mdash; that one terminates in "
                    "CHO and is an aldopentose. Then count carbons: five, which rules out the "
                    "four-carbon ketotetrose (C) and the six-carbon ketohexose (D).</p>"
                    "<p>Only the first structure satisfies both. A useful check: a ketose always "
                    "has CH<sub>2</sub>OH groups at <em>both</em> ends of the chain, whereas an "
                    "aldose has CHO at one end and CH<sub>2</sub>OH at the other.</p>"
                ),
            },
            {
                "title": "Stereochemical relationship between two different sugars",
                "source": "McMurry 10e, Problem 25.38",
                "stem": ("<p>What is the stereochemical relationship between "
                         "<strong>D-ribose</strong> and <strong>L-xylose</strong>, and what "
                         "does that imply about their physical properties?</p>"),
                "choices": [
                    "Diastereomers &mdash; they differ in melting point, solubility, density, "
                    "and specific rotation",

                    "Enantiomers &mdash; all properties are identical except that their specific "
                    "rotations are equal and opposite",

                    "Anomers &mdash; they interconvert in water and share one equilibrium "
                    "rotation",

                    "They are the same compound drawn two different ways",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Diastereomers.</strong></p>"
                    "<p>Ribose and xylose are <em>different sugars</em> &mdash; different names "
                    "mean a different arrangement of hydroxyls, not just a different D/L label. "
                    "Two stereoisomers that are not mirror images are diastereomers, and "
                    "diastereomers are genuinely different compounds: different melting points, "
                    "solubilities, densities, and rotations.</p>"
                    "<p>Enantiomers would require the <em>same</em> sugar name with opposite "
                    "configurations at every center &mdash; D-ribose and L-ribose. Those two do "
                    "share all scalar physical properties and differ only in the sign of "
                    "[&alpha;]<sub>D</sub>.</p>"
                    "<p>If D-ribose and L-xylose happened to match in some measured property, "
                    "that would be coincidence, not a consequence of their relationship.</p>"
                ),
            },
            {
                "title": "Assigning D or L to a natural product",
                "source": "McMurry 10e, Problem 25.39",
                "stem": ("<p>Ascorbic acid (vitamin C) is shown.</p>"
                         "<p>Does it have a D or an L configuration, and on what basis?</p>"),
                "scheme": [mol("OC[C@@H](O)[C@H]1OC(=O)C(O)=C1O")],
                "scheme_alt": "Ascorbic acid, vitamin C.",
                "choices": [
                    "L &mdash; the &ndash;OH at the chirality center farthest from the carbonyl "
                    "points to the left in the Fischer projection",

                    "D &mdash; the &ndash;OH at the chirality center farthest from the carbonyl "
                    "points to the right in the Fischer projection",

                    "D &mdash; because it occurs naturally, and natural sugars are D",

                    "Neither &mdash; ascorbic acid has no chirality centers",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>L-ascorbic acid.</strong></p>"
                    "<p>The D/L designation is decided by a single center: the chirality center "
                    "<em>farthest</em> from the carbonyl group (the bottom-most one in a Fischer "
                    "projection). If its &ndash;OH points right, the compound is D; if left, it "
                    "is L. In ascorbic acid that hydroxyl points left.</p>"
                    "<p>Note that this convention is purely about that one reference center and "
                    "says nothing about the direction the compound rotates plane-polarized "
                    "light. Choice C states a common but unreliable rule of thumb &mdash; most "
                    "natural sugars are D, but vitamin C is precisely the counterexample.</p>"
                ),
            },
            {
                "title": "Counting stereoisomers after chain extension",
                "source": "McMurry 10e, Problem 25.43",
                "stem": ("<p>Consider the D aldoheptoses whose configurations at C3, C4, C5, and "
                         "C6 are the same as those of D-glucose at C2, C3, C4, and C5.</p>"
                         "<p>How many such aldoheptoses are there?</p>"),
                "choices": ["Two", "One", "Four", "Eight"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two.</strong></p>"
                    "<p>Think of it as adding one carbon to the top of D-glucose's Fischer "
                    "projection. Glucose's four stereocenters shift down the numbering "
                    "(C2&rarr;C3, C3&rarr;C4, C4&rarr;C5, C5&rarr;C6) and their configurations "
                    "are fixed by the problem statement.</p>"
                    "<p>The new C2 is the only stereocenter left free, and it can be either "
                    "R or S &mdash; its &ndash;OH can point right or left. One new stereocenter "
                    "means 2<sup>1</sup> = <strong>two</strong> possibilities, which are "
                    "C2 epimers of each other.</p>"
                    "<p>This is exactly the situation produced by a Kiliani&ndash;Fischer chain "
                    "extension, which lengthens an aldose by one carbon and always gives a pair "
                    "of C2 epimers.</p>"
                ),
            },
            {
                "title": "How many D-2-ketohexoses",
                "source": "McMurry 10e, Problem 25.50",
                "stem": "<p>How many <strong>D-2-ketohexoses</strong> are possible?</p>",
                "choices": ["Four", "Eight", "Two", "Sixteen"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Four.</strong></p>"
                    "<p>Locate the stereocenters first. A 2-ketohexose is "
                    "CH<sub>2</sub>OH&ndash;CO&ndash;CHOH&ndash;CHOH&ndash;CHOH&ndash;"
                    "CH<sub>2</sub>OH. C1 and C6 are CH<sub>2</sub>OH groups and C2 is the "
                    "carbonyl, so none of those are stereocenters &mdash; only C3, C4, and C5 "
                    "are, giving three in total.</p>"
                    "<p>But the <strong>D</strong> prefix fixes the configuration at C5, the "
                    "center farthest from the carbonyl. That leaves C3 and C4 free: "
                    "2<sup>2</sup> = <strong>four</strong> isomers. They are D-psicose, "
                    "D-fructose, D-sorbose, and D-tagatose.</p>"
                    "<p>Compare the aldohexoses, which have four stereocenters (C2&ndash;C5); "
                    "fixing C5 leaves three free and gives 2<sup>3</sup> = eight D "
                    "aldohexoses.</p>"
                ),
            },
            {
                "title": "Mutarotation and anomer percentages",
                "source": "McMurry 10e, Problem 25.55",
                "stem": ("<p>&alpha;-D-Galactopyranose has [&alpha;]<sub>D</sub> = +150.7 and "
                         "&beta;-D-galactopyranose has [&alpha;]<sub>D</sub> = +52.8. When "
                         "either anomer is dissolved in water and allowed to reach equilibrium, "
                         "the solution reads +80.2.</p>"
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
                    "<p>The observed rotation is the weighted average of the two anomers' "
                    "rotations. Let <em>x</em> be the fraction of &alpha;, so 1 &minus; <em>x</em> "
                    "is the fraction of &beta;:</p>"
                    "<p style='margin-left:1.5em'>150.7<em>x</em> + 52.8(1 &minus; <em>x</em>) "
                    "= 80.2<br>"
                    "97.9<em>x</em> = 27.4<br>"
                    "<em>x</em> = 0.280</p>"
                    "<p>A quick sanity check before doing any algebra: 80.2 sits much closer to "
                    "52.8 than to 150.7, so the &beta; anomer must dominate &mdash; which "
                    "immediately eliminates choices B and C.</p>"
                    "<p>Mutarotation happens because the cyclic hemiacetal opens to the free "
                    "aldehyde and recloses, letting the anomeric center equilibrate. The &beta; "
                    "anomer predominates here because its anomeric &ndash;OH is equatorial.</p>"
                ),
            },
            {
                "title": "Locating a glycosidic link by methylation",
                "source": "McMurry 10e, Problem 25.54",
                "stem": ("<p>Gentiobiose is a <strong>reducing</strong> disaccharide that gives "
                         "only D-glucose on hydrolysis. Methylation with CH<sub>3</sub>I/"
                         "Ag<sub>2</sub>O followed by hydrolysis gives one equivalent of "
                         "2,3,4,6-tetra-<em>O</em>-methyl-D-glucopyranose and one equivalent of "
                         "2,3,4-tri-<em>O</em>-methyl-D-glucopyranose.</p>"
                         "<p>Which glycosidic linkage does gentiobiose contain?</p>"),
                "choices": [
                    "&beta;(1&rarr;6)",
                    "&beta;(1&rarr;4)",
                    "&alpha;(1&rarr;4)",
                    "&beta;(1&rarr;2)",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&beta;(1&rarr;6).</strong></p>"
                    "<p>Methylation caps every <em>free</em> hydroxyl. After hydrolysis, the "
                    "positions that come back <em>un</em>methylated are exactly the ones that "
                    "were tied up &mdash; either in the ring or in the glycosidic bond.</p>"
                    "<p>The tri-<em>O</em>-methyl fragment carries methyls at C2, C3, and C4. Its "
                    "C5 oxygen was in the ring and its C1 was the hemiacetal, which leaves "
                    "<strong>C6</strong> as the only position that must have been committed to "
                    "the glycosidic bond. So the link runs from the anomeric carbon of one "
                    "glucose to O6 of the other: (1&rarr;6).</p>"
                    "<p>The problem states the link is &beta;, and the fact that gentiobiose is "
                    "still <em>reducing</em> confirms only one anomeric carbon is engaged &mdash; "
                    "the other remains a free hemiacetal.</p>"
                ),
            },
            {
                "title": "Deducing the structure of a nonreducing disaccharide",
                "source": "McMurry 10e, Problems 25.61, 25.62",
                "stem": ("<p>Trehalose is a <strong>nonreducing</strong> disaccharide that "
                         "hydrolyzes to two equivalents of D-glucose. Methylation followed by "
                         "hydrolysis gives two equivalents of "
                         "2,3,4,6-tetra-<em>O</em>-methylglucose. It is cleaved by "
                         "&alpha;-glycosidases but <em>not</em> by &beta;-glycosidases.</p>"
                         "<p>What is its glycosidic linkage?</p>"),
                "choices": [
                    "1,1&prime; with both anomeric centers &alpha;",
                    "1,1&prime; with both anomeric centers &beta;",
                    "1,1&prime; with one &alpha; and one &beta; centre",
                    "&alpha;(1&rarr;4)",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An &alpha;,&alpha;-1,1&prime; linkage.</strong></p>"
                    "<p>Read the evidence one clue at a time.</p>"
                    "<p><em>Nonreducing.</em> A sugar reduces Tollens' reagent only if it has a "
                    "free hemiacetal that can open to an aldehyde. Neither ring can do so here, "
                    "so <strong>both</strong> anomeric carbons must be committed &mdash; the two "
                    "glucoses are joined anomeric-carbon-to-anomeric-carbon, a 1,1&prime; "
                    "link.</p>"
                    "<p><em>Two tetra-O-methyl products.</em> Consistent with the same conclusion: "
                    "each ring has four free hydroxyls, at C2, C3, C4, and C6.</p>"
                    "<p><em>Enzyme specificity.</em> A 1,1&prime; link still leaves three "
                    "stereochemical possibilities &mdash; (&alpha;,&alpha;), (&beta;,&beta;), and "
                    "(&alpha;,&beta;). Since &beta;-glycosidases cannot touch it, neither centre "
                    "is &beta;, so it must be &alpha;,&alpha;. Systematic name: "
                    "1-<em>O</em>-(&alpha;-D-glucopyranosyl)-&alpha;-D-glucopyranose.</p>"
                ),
            },
            {
                "title": "Why a protected sugar is still reducing",
                "source": "McMurry 10e, Problem 25.64",
                "stem": ("<p>D-Mannose reacts with acetone to give a "
                         "<strong>di</strong>isopropylidene (diacetonide) derivative, in which "
                         "two pairs of hydroxyls have been converted to cyclic acetals. The "
                         "product is still <strong>reducing</strong> toward Tollens' "
                         "reagent.</p><p>Why?</p>"),
                "choices": [
                    "The anomeric &ndash;OH is left free, so the ring is still a hemiacetal and "
                    "can open to the free aldehyde",

                    "Acetone acetals are hydrolyzed by Tollens' reagent, regenerating free "
                    "mannose",

                    "One of the isopropylidene acetals can open directly to give an aldehyde",

                    "Mannose is a ketose, and all ketoses reduce Tollens' reagent",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The anomeric position was never protected.</strong></p>"
                    "<p>Acetone forms five-membered cyclic acetals with pairs of hydroxyls that "
                    "are <em>cis</em> and adjacent. In mannopyranose those pairs are at "
                    "C2/C3 and C4/C6, which accounts for both isopropylidene groups &mdash; and "
                    "leaves the C1 hydroxyl untouched.</p>"
                    "<p>That matters because C1 is the anomeric carbon. With a free &ndash;OH "
                    "there, the ring remains a <strong>hemiacetal</strong>, which is in "
                    "equilibrium with the open-chain aldehyde. Tollens' reagent oxidizes that "
                    "aldehyde, so the test is positive.</p>"
                    "<p>The general rule worth carrying forward: a sugar is reducing if and only "
                    "if it retains a free hemiacetal (or can tautomerize to one). Convert C1 to a "
                    "full <em>acetal</em> &mdash; a glycoside &mdash; and the ring is locked shut "
                    "and the sugar becomes nonreducing, exactly as in trehalose.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch25.md",
              preview_name="PREVIEW_U26_Ch25.html",
              heading="CHEM 8C U26 — Chapter 25 question bank")
