#!/usr/bin/env python3
"""
CHEM 8C Chapter 30 -- HOMEWORK banks.

One Canvas multiple-choice question per assigned textbook problem:

  Electrocyclizations HW              30.19, 30.22, 30.23
  Cope & Claisen Rearrangements HW    30.33, 30.45

NAMING NOTE. Chapters 20-26 were built under the "U26" unit prefix. Chapter 30
probably belongs to a different course unit, so these zips are named
CHEM8C_Ch30_* without a unit number; rename if it should carry one.

RENDERING NOTE. Pericyclic stereochemistry (conrotatory vs disrotatory, and the
cis/trans relationship of ring-junction hydrogens) cannot be shown by a flat
skeletal drawing. These items therefore give the substrate as a structure where
that is faithful and ask for the rotational mode and stereochemical outcome in
words -- which is exactly how the textbook poses the questions.

"HW" appears in the bank title, in every question title, and at the end of each
zip filename.

Question data only; packaging lives in qtipack.py.

    python3 build_ch30_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "Ch30_HW")


BANKS = [
    {
        "id": "bank_electrocyclic_hw",
        "zip_name": "CHEM8C_Ch30_1_Electrocyclizations_HW.zip",
        "title": "CHEM 8C HW - Electrocyclizations (Ch. 30)",
        "description": "Homework bank: one item per assigned problem -- 30.19, 30.22, 30.23.",
        "questions": [
            {
                "title": "HW 30.19 - Two pericyclic reactions in sequence",
                "source": "McMurry 10e, Problem 30.19",
                "stem": ("<p>On heating, the deuterium-labeled diene shown scrambles its labels "
                         "by way of two pericyclic reactions in sequence, passing through a "
                         "bicyclic intermediate.</p>"
                         "<p>What are the two reactions, and in what mode do they occur?</p>"),
                "scheme": [mol("[2H]C([2H])=C1CCC1=C([2H])[2H]"),
                           arrow(["heat"]), QMARK],
                "scheme_alt": ("A deuterium-labeled bis(methylene)cyclobutane heated to give a "
                               "rearranged product."),
                "choices": [
                    "Two electrocyclic reactions, each involving two electron pairs "
                    "(4&pi;), each <strong>conrotatory</strong>",

                    "Two electrocyclic reactions, each involving three electron pairs "
                    "(6&pi;), each <strong>disrotatory</strong>",

                    "Two [3,3] sigmatropic rearrangements",

                    "A Diels&ndash;Alder cycloaddition followed by a retro-Diels&ndash;Alder",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two 4&pi; electrocyclic reactions, both conrotatory.</strong></p>"
                    "<p>Count the electrons in the pericyclic array. The substrate is a conjugated "
                    "diene &mdash; the two exocyclic C=C units &mdash; so <strong>two electron "
                    "pairs</strong> (4&pi;) reorganize. Ring closure joins the two terminal "
                    "carbons and gives the strained bicyclic intermediate; the reverse reaction "
                    "then opens it the other way, which is what moves the labels.</p>"
                    "<p>The selection rules follow from the HOMO symmetry. For a "
                    "<strong>4&pi;</strong> system under <strong>thermal</strong> conditions the "
                    "ground-state HOMO has terminal lobes of opposite sign on the same face, so "
                    "the two ends must rotate in the <em>same</em> direction &mdash; "
                    "<strong>conrotatory</strong>. (Disrotatory would require photochemical "
                    "excitation.)</p>"
                    "<p>Because both the closure and the reopening obey the same rule, the "
                    "reaction is fully reversible and the deuterium labels end up distributed "
                    "between the two exocyclic positions. No bonds to the labeled carbons are "
                    "ever broken &mdash; only &pi; bonds reorganize.</p>"
                ),
            },
            {
                "title": "HW 30.22 - Photochemical electrocyclic ring closure",
                "source": "McMurry 10e, Problem 30.22",
                "stem": ("<p>Problem 30.22 shows a conjugated <strong>diene</strong> that closes "
                         "to a cyclobutene under <strong>photochemical</strong> conditions.</p>"
                         "<p>Does the reaction proceed conrotatory or disrotatory, and what is "
                         "the stereochemistry of the two hydrogens in the cyclobutene ring?</p>"),
                "choices": [
                    "Disrotatory; the two hydrogens are <strong>cis</strong>",
                    "Conrotatory; the two hydrogens are <strong>trans</strong>",
                    "Disrotatory; the two hydrogens are <strong>trans</strong>",
                    "Conrotatory; the two hydrogens are <strong>cis</strong>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Disrotatory, giving cis hydrogens.</strong></p>"
                    "<p>Work through the two-step reasoning the selection rules require.</p>"
                    "<p><strong>Step 1: count the electrons.</strong> A conjugated diene closing "
                    "to a cyclobutene is a <strong>4&pi;</strong> system &mdash; two electron "
                    "pairs.</p>"
                    "<p><strong>Step 2: apply the condition.</strong> Under <em>thermal</em> "
                    "conditions a 4&pi; system is conrotatory. Under "
                    "<strong>photochemical</strong> conditions one electron is promoted, so the "
                    "relevant HOMO is the <em>excited-state</em> HOMO &mdash; the next orbital up, "
                    "with one more node. Its terminal lobes now have the same sign on the same "
                    "face, which reverses the requirement to "
                    "<strong>disrotatory</strong>.</p>"
                    "<p><strong>Step 3: read off the stereochemistry.</strong> In a disrotatory "
                    "closure the two ends rotate in <em>opposite</em> directions, which carries "
                    "the two hydrogens onto the same face of the new four-membered ring &mdash; "
                    "they end up <strong>cis</strong>.</p>"
                    "<p>Photochemical conditions invert every thermal selection rule, so it is "
                    "worth memorizing just the thermal cases: 4&pi; conrotatory, 6&pi; "
                    "disrotatory.</p>"
                ),
            },
            {
                "title": "HW 30.23 - Cyclization of 1,3,5-cyclononatriene",
                "source": "McMurry 10e, Problem 30.23",
                "stem": ("<p>Heating (1<em>Z</em>,3<em>Z</em>,5<em>Z</em>)-1,3,5-cyclononatriene "
                         "to 100&nbsp;&deg;C causes cyclization to a bicyclic product.</p>"
                         "<p>Is the reaction conrotatory or disrotatory, and what is the "
                         "relationship of the two hydrogens at the ring junction?</p>"),
                "scheme": [mol("C1=CC=CC=CCCC1"), arrow(["100 °C"]),
                           mol("C1=CC=CC2CCCC12")],
                "scheme_alt": ("1,3,5-Cyclononatriene heated to 100 degrees Celsius, cyclizing to "
                               "a bicyclic diene."),
                "choices": [
                    "Disrotatory; the ring-junction hydrogens are <strong>cis</strong>",
                    "Conrotatory; the ring-junction hydrogens are <strong>trans</strong>",
                    "Disrotatory; the ring-junction hydrogens are <strong>trans</strong>",
                    "Conrotatory; the ring-junction hydrogens are <strong>cis</strong>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Disrotatory, giving cis ring-junction hydrogens.</strong></p>"
                    "<p><strong>Count first.</strong> The three conjugated double bonds make this "
                    "a <strong>6&pi;</strong> system &mdash; three electron pairs. Note that only "
                    "the triene participates; the three saturated CH<sub>2</sub> groups simply "
                    "tether the ends together.</p>"
                    "<p><strong>Apply the rule.</strong> Under <strong>thermal</strong> conditions "
                    "a 6&pi; electrocyclic reaction is <strong>disrotatory</strong>. The "
                    "ground-state HOMO of a hexatriene has terminal lobes of the same sign on the "
                    "same face, so the ends rotate in opposite senses to achieve bonding "
                    "overlap.</p>"
                    "<p><strong>Read the stereochemistry.</strong> Disrotatory motion brings the "
                    "two hydrogens at the newly formed bond onto the same face, so they are "
                    "<strong>cis</strong> &mdash; a <em>cis</em>-fused bicyclic product. This is "
                    "the same 6&pi; disrotatory closure that converts hexatriene to "
                    "cyclohexadiene, and it explains why <em>cis</em>-fused hydrindanes form so "
                    "readily under thermal conditions.</p>"
                    "<p>Had the reaction been run photochemically it would have been conrotatory, "
                    "and a highly strained <em>trans</em>-fused product would have been "
                    "required.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_cope_claisen_hw",
        "zip_name": "CHEM8C_Ch30_2_CopeClaisen_HW.zip",
        "title": "CHEM 8C HW - Cope and Claisen Rearrangements (Ch. 30)",
        "description": "Homework bank: one item per assigned problem -- 30.33, 30.45.",
        "questions": [
            {
                "title": "HW 30.33 - A pericyclic route to dienones",
                "source": "McMurry 10e, Problem 30.33",
                "stem": ("<p>Heating the propargyl vinyl ether shown gives an allenic ketone, "
                         "which acid then isomerizes to a conjugated dienone.</p>"
                         "<p>What kind of pericyclic reaction forms the allenic ketone?</p>"),
                "scheme": [mol("C#CC(C)(C)OC(C)=C"), arrow(["heat"]),
                           mol("CC(C)=C=CCC(C)=O")],
                "scheme_alt": ("A propargyl vinyl ether heated to give an allenic ketone."),
                "choices": [
                    "A [3,3] sigmatropic rearrangement (a propargyl Claisen rearrangement)",
                    "A [1,3] sigmatropic shift",
                    "A 6&pi; electrocyclic ring closure",
                    "A Diels&ndash;Alder cycloaddition",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A [3,3] sigmatropic rearrangement &mdash; a Claisen.</strong></p>"
                    "<p>Number outward from the &sigma; bond that breaks, the C&ndash;O bond. "
                    "Going one way: O(1), C(2), C(3) along the vinyl group. Going the other: "
                    "C(1&prime;), C(2&prime;), C(3&prime;) along the propargyl group. The new bond "
                    "forms between C3 and C3&prime;, so this is a <strong>[3,3]</strong> "
                    "shift &mdash; six electrons cycling through a six-membered transition "
                    "state.</p>"
                    "<p>It is a <strong>Claisen</strong> rearrangement specifically because an "
                    "oxygen sits in the chain (a Cope has all carbons). The twist here is that "
                    "the migrating group is a <em>propargyl</em> rather than an allyl unit: one "
                    "&pi; bond of the alkyne is consumed, and the carbon left behind becomes the "
                    "central sp carbon of an <strong>allene</strong>.</p>"
                    "<p>Formula check: C<sub>8</sub>H<sub>12</sub>O &rarr; "
                    "C<sub>8</sub>H<sub>12</sub>O. A sigmatropic rearrangement is always an "
                    "isomerization &mdash; nothing is added or lost, which rules out the "
                    "cycloaddition in choice D.</p>"
                    "<p>The allene is not the final product: acid catalyzes tautomerization "
                    "through an enol to place the C=C in conjugation with the C=O, giving the "
                    "stable conjugated dienone.</p>"
                ),
            },
            {
                "title": "HW 30.45 - Products of a Claisen rearrangement",
                "source": "McMurry 10e, Problem 30.45(a)",
                "stem": ("<p>Problem 30.45 asks you to predict the products of Claisen "
                         "rearrangements.</p>"
                         "<p>What is the final product from heating the aryl ether shown?</p>"),
                "scheme": [mol("C=C(C)COc1ccccc1"), arrow(["heat"]), QMARK],
                "scheme_alt": ("2-Methylallyl phenyl ether heated, undergoing a Claisen "
                               "rearrangement."),
                "choices": [
                    "2-(2-Methylallyl)phenol",
                    "4-(2-Methylallyl)phenol",
                    "Phenol plus 2-methylpropene",
                    "No reaction; the ether is recovered",
                ],
                "choice_mols": [
                    ([mol("C=C(C)Cc1ccccc1O")], "2-(2-Methylallyl)phenol, the ortho product"),
                    ([mol("C=C(C)Cc1ccc(O)cc1")], "4-(2-Methylallyl)phenol, the para product"),
                    ([mol("Oc1ccccc1")], "Phenol"),
                    ([mol("C=C(C)COc1ccccc1")], "The unchanged ether"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The <em>ortho</em>-substituted phenol.</strong></p>"
                    "<p>The [3,3] shift forms the new C&ndash;C bond at the carbon "
                    "<em>ortho</em> to the oxygen &mdash; that is simply where the six-membered "
                    "transition state reaches. The immediate product is a cyclohexadienone, which "
                    "has lost its aromaticity.</p>"
                    "<p>That intermediate does not survive: a fast tautomerization moves a proton "
                    "from the sp<sup>3</sup> ring carbon to oxygen and <strong>restores the "
                    "aromatic ring</strong>. Aromatic stabilization is what drives the whole "
                    "sequence forward and makes the aryl Claisen essentially "
                    "irreversible.</p>"
                    "<p>Note also that the allyl unit ends up <em>inverted</em> &mdash; the carbon "
                    "that was attached to oxygen is not the one that bonds to the ring. With the "
                    "2-methylallyl group here that inversion is hidden by symmetry, but with a "
                    "crotyl group it is easy to detect.</p>"
                    "<p>The <em>para</em> product (choice B) does form when both ortho positions "
                    "are blocked, but it requires <em>two</em> successive [3,3] shifts &mdash; a "
                    "Claisen followed by a Cope.</p>"
                    "<p><strong>The other parts of Problem 30.45:</strong> (b) is an aliphatic "
                    "allyl vinyl ether, which gives a &gamma;,&delta;-unsaturated "
                    "<em>aldehyde</em> with no tautomerization step; (c) is another aryl ether "
                    "whose product likewise tautomerizes to a phenol.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_Ch30_HW.md",
              preview_name="PREVIEW_Ch30_HW.html",
              heading="CHEM 8C — Chapter 30 HW banks")
