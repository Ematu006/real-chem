#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 23 -- HOMEWORK banks.

One Canvas multiple-choice question per assigned textbook problem, using that
problem's own substrates and reagents:

  Claisen Synthesis HW   23.58, 23.59, 23.60
  Michael Synthesis HW   23.62, 23.63, 23.64, 23.65

Where a textbook problem has several parts, the item is built on the part that
carries the problem's central idea, and the feedback walks through the
remaining parts so the whole problem is covered.

"HW" appears in the bank title, in every question title, and at the end of each
zip filename, matching the Chapter 24 and 26 homework banks.

Question data only; packaging lives in qtipack.py.

    python3 build_ch23_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch23_HW")

PAIR = (165, 140)

# --- addition / condensation mechanisms and aldol (Ch. 23 HW banks 3 and 4) --
CYCLOBUTANONE = "O=C1CCC1"
ALDOL_ADDUCT = "OC1(CCC1)C1CCC1=O"
ALDOL_ENONE = "O=C1CCC1=C1CCC1"
HYDROXY_CYCLOPENTANONE = "CC1(O)CCC(=O)C1"
METHYL_CYCLOPENTENONE = "CC1=CC(=O)CC1"
DIESTER = "CCOC(=O)CCC(C)CCC(=O)OCC"
PENTENONE = "CC(=O)/C=C/C"
CYANOACETATE = "CCOC(=O)CC#N"
CROTONALDEHYDE = "C/C=C/C=O"
ENAMINE = "CC(=CC)N(C)C"
DIETHYL_MALONATE_ = "CCOC(=O)CC(=O)OCC"
BENZALDEHYDE = "O=Cc1ccccc1"
BENZYLIDENE_MALONATE = "CCOC(=O)C(=Cc1ccccc1)C(=O)OCC"
CYCLOHEXANONE_3 = "O=C1CCCCC1"
MANNICH_PRODUCT = "CN(C)C(C)CC1CCCCC1=O"
CHALCONE = "O=C(/C=C/c1ccccc1)c1ccccc1"
HEXANEDIAL = "O=CCCCCC=O"
CYCLOPENTENE_CARBALDEHYDE = "O=CC1=CCCC1"
HEPTANEDIONE = "CC(=O)CCC(=O)CC"
DIMETHYL_CYCLOPENTENONE = "CC1=C(C)C(=O)CC1"
ETHYL_CYCLOPENTENONE = "CCC1=CC(=O)CC1"
TRIMETHYLCYCLOHEXANONE = "CC1CCCC(C)(C)C1=O"
CINNAMALDEHYDE = "O=C/C=C/c1ccccc1"


BANKS = [
    {
        "id": "bank_claisen_hw",
        "zip_name": "CHEM8C_U26_Ch23_3_ClaisenSynthesis_HW.zip",
        "title": "CHEM 8C U26 HW - Claisen Synthesis (Ch. 23)",
        "description": "Homework bank: one item per assigned problem -- 23.58, 23.59, 23.60.",
        "questions": [
            {
                "title": "HW 23.58 - Possible Claisen condensation products",
                "source": "McMurry 10e, Problem 23.58",
                "stem": ("<p>Problem 23.58 lists four base-promoted reactions and asks which "
                         "product, if any, should predominate in each.</p>"
                         "<p>In which reaction does a mixture of <strong>four</strong> "
                         "condensation products form, making it useless as a synthesis?</p>"),
                "choice_mol_size": PAIR,
                "choices": [
                    "Ethyl acetate + ethyl propanoate",
                    "Ethyl benzoate + ethyl phenylacetate",
                    "Cyclohexanone + diethyl carbonate",
                    "Benzaldehyde + ethyl acetate",
                ],
                "choice_mols": [
                    ([mol("CC(=O)OCC"), PLUS, mol("CCC(=O)OCC")],
                     "Ethyl acetate plus ethyl propanoate"),
                    ([mol("CCOC(=O)c1ccccc1"), PLUS, mol("CCOC(=O)Cc1ccccc1")],
                     "Ethyl benzoate plus ethyl phenylacetate"),
                    ([mol("O=C1CCCCC1"), PLUS, mol("CCOC(=O)OCC")],
                     "Cyclohexanone plus diethyl carbonate"),
                    ([mol("O=Cc1ccccc1"), PLUS, mol("CC(=O)OCC")],
                     "Benzaldehyde plus ethyl acetate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Part (a): two esters that can each play either role.</strong></p>"
                    "<p>A Claisen condensation pairs an ester <em>enolate</em> (nucleophile) with "
                    "an intact ester (electrophile). Ethyl acetate and ethyl propanoate both have "
                    "&alpha; hydrogens and comparable reactivity, so either can be the "
                    "nucleophile and either can be the electrophile. That gives two "
                    "self-condensation products and two mixed products &mdash; four &beta;-keto "
                    "esters in roughly equal amounts.</p>"
                    "<p><strong>The other three parts all work, for different reasons:</strong></p>"
                    "<ul>"
                    "<li><strong>(b) Ethyl benzoate + ethyl phenylacetate.</strong> Ethyl "
                    "benzoate has <em>no</em> &alpha; hydrogens, so it can only be the "
                    "electrophile. The mixed product predominates. (Ethyl phenylacetate can still "
                    "self-condense, so it is not perfectly clean.)</li>"
                    "<li><strong>(c) Cyclohexanone + diethyl carbonate.</strong> Diethyl "
                    "carbonate has no &alpha; hydrogens either, so the ketone enolate attacks it "
                    "and the only Claisen product is ethyl 2-oxocyclohexanecarboxylate &mdash; a "
                    "&beta;-keto ester. Some aldol self-condensation of cyclohexanone also "
                    "occurs.</li>"
                    "<li><strong>(d) Benzaldehyde + ethyl acetate.</strong> The aldehyde has no "
                    "&alpha; hydrogens <em>and</em> a far more electrophilic carbonyl than an "
                    "ester, so the ester enolate adds to it. The product is the mixed <em>aldol</em> "
                    "condensation product, ethyl cinnamate.</li>"
                    "</ul>"
                    "<p>The general rule: a mixed Claisen is only practical when one partner "
                    "cannot enolize. Ethyl formate, diethyl carbonate, diethyl oxalate, and ethyl "
                    "benzoate are the standard choices.</p>"
                ),
            },
            {
                "title": "HW 23.59 - Order of addition in a mixed Claisen",
                "source": "McMurry 10e, Problem 23.59",
                "stem": ("<p>In the mixed Claisen condensation of <strong>cyclopentanone</strong> "
                         "with <strong>ethyl formate</strong>, a much higher yield is obtained by "
                         "mixing the two carbonyl compounds <em>first</em> and then adding base, "
                         "rather than by treating cyclopentanone with base and then adding the "
                         "ethyl formate.</p><p>Why?</p>"),
                "scheme": [mol("O=C1CCCC1"), PLUS, mol("O=COCC"),
                           arrow(["NaOEt"]), QMARK],
                "scheme_alt": "Cyclopentanone and ethyl formate with sodium ethoxide.",
                "choices": [
                    "Base plus cyclopentanone alone lets the ketone undergo aldol "
                    "self-condensation before any ethyl formate is present to compete",

                    "Ethyl formate is destroyed by sodium ethoxide before it can react with the "
                    "ketone",

                    "Cyclopentanone is deprotonated only very slowly, so it must be given extra "
                    "time alone with the base",

                    "The mixed Claisen product decomposes if the base is added last",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>It is a question of what the enolate encounters first.</strong></p>"
                    "<p>Cyclopentanone is both the enolate source and, unavoidably, a good "
                    "electrophile in its own right. If you generate its enolate in a flask "
                    "containing nothing but more cyclopentanone, the only thing available to "
                    "attack is another ketone molecule &mdash; so aldol self-condensation "
                    "consumes the material before the ethyl formate ever arrives.</p>"
                    "<p>Mixing both carbonyl partners <em>before</em> adding base means every "
                    "enolate that forms is surrounded by ethyl formate as well. Formate esters "
                    "are small, unhindered, and reactive, so the desired mixed Claisen "
                    "outcompetes self-condensation.</p>"
                    "<p>Ethyl formate is a good mixed-Claisen partner in the first place because "
                    "it has <strong>no &alpha; hydrogens</strong> &mdash; it cannot enolize, so it "
                    "can only ever be the electrophile. The product here is the "
                    "2-formylcyclopentanone (hydroxymethylene ketone).</p>"
                    "<p>The general lesson is practical: with a reactive enolate, control what is "
                    "available for it to react with at the moment it is generated.</p>"
                ),
            },
            {
                "title": "HW 23.60 - Retro-Claisen cleavage",
                "source": "McMurry 10e, Problem 23.60",
                "stem": ("<p>Ethyl dimethylacetoacetate reacts <em>instantly</em> at room "
                         "temperature with ethoxide ion, cleaving to give two esters.</p>"
                         "<p>What are the two products?</p>"),
                "scheme": [mol("CC(=O)C(C)(C)C(=O)OCC"),
                           arrow(["Na^+ ‾OEt", "EtOH"]), QMARK],
                "scheme_alt": ("Ethyl 2,2-dimethylacetoacetate treated with sodium ethoxide in "
                               "ethanol, cleaving to two products."),
                "choice_mol_size": PAIR,
                "choices": [
                    "Ethyl acetate + ethyl 2-methylpropanoate",
                    "Ethyl acetate + ethyl propanoate",
                    "Acetone + diethyl carbonate",
                    "Acetic acid + 2-methylpropanoic acid",
                ],
                "choice_mols": [
                    ([mol("CC(=O)OCC"), PLUS, mol("CC(C)C(=O)OCC")],
                     "Ethyl acetate plus ethyl 2-methylpropanoate"),
                    ([mol("CC(=O)OCC"), PLUS, mol("CCC(=O)OCC")],
                     "Ethyl acetate plus ethyl propanoate"),
                    ([mol("CC(C)=O"), PLUS, mol("CCOC(=O)OCC")],
                     "Acetone plus diethyl carbonate"),
                    ([mol("CC(=O)O"), PLUS, mol("CC(C)C(=O)O")],
                     "Acetic acid plus 2-methylpropanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A reverse (retro) Claisen condensation.</strong></p>"
                    "<p>Run the Claisen backwards. Ethoxide adds to the <em>ketone</em> carbonyl "
                    "of the &beta;-keto ester, giving a tetrahedral alkoxide. That intermediate "
                    "collapses by expelling the fragment that gives the more stable anion &mdash; "
                    "here the ester enolate of ethyl 2-methylpropanoate. The carbon that carried "
                    "the ketone leaves as <strong>ethyl acetate</strong>, and protonation by "
                    "ethanol finishes the other piece as <strong>ethyl "
                    "2-methylpropanoate</strong>.</p>"
                    "<p><strong>Why this one is so fast:</strong> its &alpha; carbon is fully "
                    "substituted &mdash; two methyls and no hydrogen &mdash; so there is "
                    "<em>no acidic proton between the two carbonyls</em>. Ethoxide has nothing to "
                    "deprotonate, so it attacks the carbonyl instead.</p>"
                    "<p>Contrast ordinary ethyl acetoacetate (Problem 23.61): ethoxide simply "
                    "removes its doubly activated &alpha; hydrogen, and the resulting stabilized "
                    "anion is unreactive toward further nucleophilic attack. That is why "
                    "acetoacetate requires temperatures above 150&nbsp;&deg;C to undergo the same "
                    "cleavage.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_michael_hw",
        "zip_name": "CHEM8C_U26_Ch23_4_MichaelSynthesis_HW.zip",
        "title": "CHEM 8C U26 HW - Michael Synthesis (Ch. 23)",
        "description": "Homework bank: one item per assigned problem -- 23.62, 23.63, 23.64, "
                       "23.65.",
        "questions": [
            {
                "title": "HW 23.62 - Identifying the Michael donor and acceptor",
                "source": "McMurry 10e, Problem 23.62(b)",
                "stem": ("<p>Problem 23.62 asks you to identify the nucleophilic donor and the "
                         "electrophilic acceptor that would make each of several compounds by a "
                         "Michael reaction.</p>"
                         "<p>Which pair gives <strong>2,6-heptanedione</strong>, after the "
                         "Michael addition is followed by hydrolysis and decarboxylation?</p>"),
                "scheme": [QMARK, arrow(["1. NaOEt", "2. H_3O^+, heat"]),
                           mol("CC(=O)CCCC(C)=O")],
                "scheme_alt": ("An unknown Michael donor and acceptor combining to give "
                               "2,6-heptanedione."),
                "choice_mol_size": PAIR,
                "choices": [
                    "Ethyl acetoacetate + 3-buten-2-one",
                    "Acetone + 3-buten-2-one",
                    "Diethyl malonate + 3-buten-2-one",
                    "Ethyl acetoacetate + acrolein",
                ],
                "choice_mols": [
                    ([mol("CC(=O)CC(=O)OCC"), PLUS, mol("CC(=O)C=C")],
                     "Ethyl acetoacetate plus 3-buten-2-one"),
                    ([mol("CC(C)=O"), PLUS, mol("CC(=O)C=C")],
                     "Acetone plus 3-buten-2-one"),
                    ([mol("CCOC(=O)CC(=O)OCC"), PLUS, mol("CC(=O)C=C")],
                     "Diethyl malonate plus 3-buten-2-one"),
                    ([mol("CC(=O)CC(=O)OCC"), PLUS, mol("C=CC=O")],
                     "Ethyl acetoacetate plus acrolein"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Ethyl acetoacetate + methyl vinyl ketone.</strong></p>"
                    "<p>When the Michael product has been <em>decarboxylated</em>, the original "
                    "donor is harder to spot &mdash; you have to mentally put the "
                    "CO<sub>2</sub>Et back. Work backwards: 2,6-heptanedione is "
                    "CH<sub>3</sub>CO&ndash;CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>&ndash;COCH<sub>3</sub>, "
                    "and a Michael addition always installs a three-carbon spacer, giving that "
                    "1,5-dicarbonyl relationship.</p>"
                    "<p>Break the chain three carbons from one ketone: one fragment is the "
                    "acetoacetate unit (whose ester survives the addition and is then removed by "
                    "hydrolysis and decarboxylation), the other is 3-buten-2-one.</p>"
                    "<p><strong>Why not acetone (choice B)?</strong> It would give the right "
                    "skeleton in principle, but its pK<sub>a</sub> of ~19 is far too high for "
                    "ethoxide to generate a useful enolate concentration. That is exactly why "
                    "&beta;-keto esters are used as donors &mdash; the extra ester lowers the "
                    "pK<sub>a</sub> to ~11, and it is discarded afterward.</p>"
                    "<p><strong>The other parts of Problem 23.62</strong> follow the same "
                    "donor/acceptor logic: (a) ethyl acetoacetate + phenyl vinyl ketone; "
                    "(c) diethyl malonate + acrylonitrile; (d) nitroethane + ethyl acrylate; "
                    "(e) diethyl malonate + nitroethylene; (f) nitromethane + 2-cyclohexenone. "
                    "In every case the donor is a carbon acid flanked by electron-withdrawing "
                    "groups, and the acceptor is an &alpha;,&beta;-unsaturated carbonyl, nitrile, "
                    "or nitro compound.</p>"
                ),
            },
            {
                "title": "HW 23.63 - Wieland-Miescher ketone by Robinson annulation",
                "source": "McMurry 10e, Problem 23.63",
                "stem": ("<p>The Wieland&ndash;Miescher ketone is a valuable starting material "
                         "for steroid synthesis.</p>"
                         "<p>Which sequence prepares it from "
                         "<strong>1,3-cyclohexanedione</strong>?</p>"),
                "scheme": [mol("O=C1CC(=O)CCC1"), arrow(["?"]),
                           mol("CC12CCC(=O)C=C1CCCC2=O")],
                "scheme_alt": ("1,3-Cyclohexanedione converted to the Wieland-Miescher ketone by "
                               "unknown reagents."),
                "choices": [
                    "1. Na<sup>+</sup> <sup>&minus;</sup>OEt, CH<sub>3</sub>I &nbsp;&rarr;&nbsp; "
                    "2. Na<sup>+</sup> <sup>&minus;</sup>OEt, 3-buten-2-one &nbsp;&rarr;&nbsp; "
                    "3. Na<sup>+</sup> <sup>&minus;</sup>OEt, heat",

                    "1. Na<sup>+</sup> <sup>&minus;</sup>OEt, 3-buten-2-one &nbsp;&rarr;&nbsp; "
                    "2. Na<sup>+</sup> <sup>&minus;</sup>OEt, CH<sub>3</sub>I &nbsp;&rarr;&nbsp; "
                    "3. heat",

                    "1. Na<sup>+</sup> <sup>&minus;</sup>OEt, CH<sub>3</sub>I &nbsp;&rarr;&nbsp; "
                    "2. Na<sup>+</sup> <sup>&minus;</sup>OEt, acrolein &nbsp;&rarr;&nbsp; "
                    "3. heat",

                    "1. CH<sub>3</sub>MgBr, then H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. 3-buten-2-one, NaOEt &nbsp;&rarr;&nbsp; 3. heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Methylate first, then annulate.</strong></p>"
                    "<p>Work backwards from the target. The Wieland&ndash;Miescher ketone has an "
                    "<strong>angular methyl group at the ring fusion</strong> and a conjugated "
                    "enone in the new ring. Both features tell you what to do:</p>"
                    "<ol>"
                    "<li><strong>Alkylation.</strong> The C2 position of 1,3-cyclohexanedione "
                    "sits between two carbonyls (pK<sub>a</sub> &asymp; 5&ndash;9), so ethoxide "
                    "deprotonates it cleanly and CH<sub>3</sub>I installs the methyl. This "
                    "carbon becomes the quaternary ring-fusion center.</li>"
                    "<li><strong>Michael addition.</strong> The same doubly stabilized position "
                    "still has one acidic hydrogen left, which adds 1,4 to methyl vinyl ketone, "
                    "delivering the four carbons of the new ring.</li>"
                    "<li><strong>Intramolecular aldol condensation.</strong> Base and heat close "
                    "the ring, and dehydration gives the conjugated enone.</li>"
                    "</ol>"
                    "<p>Steps 2 and 3 together are a <strong>Robinson annulation</strong>. The "
                    "order in choice B fails because after the Michael addition the C2 position "
                    "is needed for ring closure &mdash; methylating it then would block the "
                    "annulation. Acrolein (choice C) supplies only three carbons and has no "
                    "methyl ketone to enolize for the aldol step.</p>"
                ),
            },
            {
                "title": "HW 23.64 - Stork enamine plus intramolecular aldol",
                "source": "McMurry 10e, Problem 23.64",
                "stem": ("<p>The pyrrolidine enamine of cyclohexanone reacts with 3-buten-2-one; "
                         "enamine hydrolysis and base treatment then give the bicyclic enone "
                         "shown.</p><p>Which sequence of steps is correct?</p>"),
                "scheme": [mol("C1CCN(C1)C1=CCCCC1"), PLUS, mol("CC(=O)C=C"),
                           arrow(["1. H_3O^+", "2. ‾OH, heat"]),
                           mol("O=C1CCC2CCCCC2=C1")],
                "scheme_alt": ("The pyrrolidine enamine of cyclohexanone adding to methyl vinyl "
                               "ketone, then hydrolysis and base, giving a bicyclic enone."),
                "choices": [
                    "Conjugate addition of the enamine to the enone &rarr; tautomerization "
                    "&rarr; hydrolysis of the enamine back to the ketone &rarr; base-mediated "
                    "intramolecular aldol condensation and dehydration",

                    "Intramolecular aldol condensation first &rarr; then conjugate addition of "
                    "the enamine",

                    "Alkylation at the enamine <em>nitrogen</em> &rarr; then elimination to form "
                    "the ring",

                    "Reductive amination of the enone &rarr; then Michael addition",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Michael first, unmask the ketone, then close the ring.</strong></p>"
                    "<p>The six steps are: (1) conjugate addition of the enamine to methyl vinyl "
                    "ketone; (2) tautomerization of the resulting iminium; (3) enamine hydrolysis "
                    "with aqueous acid, regenerating the cyclohexanone; (4) hydroxide removes an "
                    "&alpha; proton; (5) intramolecular aldol addition closes the six-membered "
                    "ring; (6) dehydration gives the conjugated enone.</p>"
                    "<p><em>Why an enamine rather than the enolate?</em> Making the enolate of "
                    "cyclohexanone with hydroxide creates an anion surrounded by unreacted "
                    "cyclohexanone, so aldol self-condensation competes immediately. An enamine "
                    "is <strong>neutral</strong> yet still nucleophilic at the &alpha; carbon "
                    "(the nitrogen lone pair is delocalized into the C=C) &mdash; reactive enough "
                    "for a clean conjugate addition, but not reactive enough to attack another "
                    "ketone.</p>"
                    "<p>Note that an enamine reacts through <em>carbon</em>, not nitrogen, which "
                    "rules out choice C. Overall this is a Robinson annulation carried out under "
                    "mild, controlled conditions, with the enamine acting as a tamed enolate "
                    "equivalent.</p>"
                ),
            },
            {
                "title": "HW 23.65 - Choosing the acceptor for a substituted annulation",
                "source": "McMurry 10e, Problem 23.65(a)",
                "stem": ("<p>Problem 23.65 asks how to prepare several cyclohexenones by "
                         "combining a Stork enamine reaction with an intramolecular aldol "
                         "condensation.</p>"
                         "<p>Starting from cyclohexanone via its pyrrolidine enamine, which "
                         "Michael acceptor gives the product shown?</p>"),
                "scheme": [mol("O=C1CCCCC1"), PLUS, QMARK,
                           arrow(["1. pyrrolidine", "2. H_3O^+", "3. ‾OH, heat"]),
                           mol("O=C1CCC2CCCCC2=C1C")],
                "scheme_alt": ("Cyclohexanone converted through its enamine and an unknown "
                               "acceptor to a methyl-substituted bicyclic enone."),
                "choices": [
                    "1-Penten-3-one (ethyl vinyl ketone)",
                    "3-Buten-2-one (methyl vinyl ketone)",
                    "Acrolein (2-propenal)",
                    "4-Methyl-3-penten-2-one",
                ],
                "choice_mols": [
                    ([mol("CCC(=O)C=C")], "1-Penten-3-one, ethyl vinyl ketone"),
                    ([mol("CC(=O)C=C")], "3-Buten-2-one, methyl vinyl ketone"),
                    ([mol("C=CC=O")], "Acrolein"),
                    ([mol("CC(=O)C=C(C)C")], "4-Methyl-3-penten-2-one"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Ethyl vinyl ketone.</strong></p>"
                    "<p>The clue is the extra methyl group on the alkene carbon next to the new "
                    "carbonyl. Trace where each carbon comes from in a Robinson annulation:</p>"
                    "<ul>"
                    "<li>The acceptor's vinyl carbons become the "
                    "CH<sub>2</sub>CH<sub>2</sub> link created by the Michael addition.</li>"
                    "<li>The acceptor's own carbonyl becomes the new ring's ketone.</li>"
                    "<li>The carbon on the far side of that carbonyl must supply the enolate for "
                    "the ring-closing aldol.</li>"
                    "</ul>"
                    "<p>With methyl vinyl ketone that last carbon is a CH<sub>3</sub>, which "
                    "becomes an unsubstituted ring carbon &mdash; that is the product of Problem "
                    "23.64. With ethyl vinyl ketone it is a CH<sub>2</sub> bearing a methyl, and "
                    "that methyl survives as the substituent you see on the product. Same "
                    "skeleton, one extra carbon, placed exactly where the target needs it.</p>"
                    "<p>Acrolein has no carbon beyond its carbonyl at all, so it cannot form the "
                    "aldol enolate; 4-methyl-3-penten-2-one is &beta;,&beta;-disubstituted and far "
                    "too hindered for conjugate addition.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_condensation_mech_hw",
        "zip_name": "CHEM8C_U26_Ch23_1_CondensationMechanisms_HW.zip",
        "title": "CHEM 8C U26 HW - Addition and Condensation Mechanisms (Ch. 23)",
        "description": "Homework bank: one item per assigned problem -- 23.27, 23.28, 23.29, "
                       "23.30, 23.31, 23.32, 23.38, 23.41, 23.42, 23.43, 23.45, 23.47.",
        "questions": [
            # ---------------------------------------------------------- 23.27
            {
                "title": "HW 23.27 - Aldol addition product of cyclobutanone",
                "source": "McMurry 10e, Problem 23.27(a)",
                "stem": ("<p>Problem 23.27 asks you to predict the <strong>addition</strong> "
                         "product for each reaction and write the mechanism.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(CYCLOBUTANONE), arrow(["NaOH"], ["CH_3CH_2OH"]), QMARK],
                "scheme_alt": "Cyclobutanone treated with sodium hydroxide in ethanol.",
                "choice_mol_size": (215, 165),
                "choices": [
                    "1-(2-Oxocyclobutyl)cyclobutan-1-ol, a beta-hydroxy ketone",
                    "2-Cyclobutylidenecyclobutan-1-one, an enone",
                    "Cyclobutanol",
                    "Cyclobutanecarboxylic acid",
                ],
                "choice_mols": [
                    ([mol(ALDOL_ADDUCT)],
                     "A beta-hydroxy ketone joining two cyclobutane rings"),
                    ([mol(ALDOL_ENONE)],
                     "The dehydrated enone joining two cyclobutane rings"),
                    ([mol("OC1CCC1")], "Cyclobutanol"),
                    ([mol("OC(=O)C1CCC1")], "Cyclobutanecarboxylic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A &beta;-hydroxy ketone &mdash; the aldol "
                    "<em>addition</em> product.</strong></p>"
                    "<p>The problem specifically asks for the addition product, which is the "
                    "answer before any dehydration. The mechanism has three steps:</p>"
                    "<ol>"
                    "<li>Hydroxide removes an &alpha; hydrogen from one molecule of "
                    "cyclobutanone, giving the enolate.</li>"
                    "<li>That enolate carbon attacks the carbonyl carbon of a "
                    "<em>second</em> molecule &mdash; nucleophilic addition, forming the new "
                    "C&ndash;C bond.</li>"
                    "<li>The resulting alkoxide takes a proton from the solvent.</li>"
                    "</ol>"
                    "<p>The product therefore contains <strong>two</strong> cyclobutane units: "
                    "one still bearing its ketone, the other now a tertiary alcohol. The "
                    "&ndash;OH sits &beta; to the C=O, which is the signature of every aldol "
                    "addition.</p>"
                    "<p>Note that the aldol addition is <strong>reversible</strong> &mdash; "
                    "hydroxide can remove the &alpha; hydrogen again and expel the enolate in a "
                    "retro-aldol. For most ketones the equilibrium actually favours starting "
                    "material, which is why aldol reactions of ketones are often driven forward "
                    "by dehydration.</p>"
                    "<p><strong>Part (b)</strong> is intramolecular: <strong>2,5-hexanedione</strong> "
                    "forms an enolate at one terminal methyl that reaches across to the other "
                    "carbonyl, closing a favourable <strong>five-membered ring</strong> and "
                    "giving 3-hydroxy-3-methylcyclopentanone.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.28
            {
                "title": "HW 23.28 - Dehydration to the conjugated enone",
                "source": "McMurry 10e, Problem 23.28",
                "stem": ("<p>Problem 23.28: based on your answers to Problem 23.27, predict the "
                         "<strong>dehydration</strong> product for both reactions and write the "
                         "mechanism.</p>"
                         "<p>What is the dehydration product from part (b), whose addition "
                         "product was 3-hydroxy-3-methylcyclopentanone?</p>"),
                "scheme": [mol(HYDROXY_CYCLOPENTANONE), arrow(["−OH"], ["heat"]), QMARK],
                "scheme_alt": "3-Hydroxy-3-methylcyclopentanone losing water.",
                "choice_mol_size": PAIR,
                "choices": [
                    "3-Methylcyclopent-2-enone",
                    "3-Methylcyclopent-3-enone",
                    "2-Methylcyclopentanone",
                    "3-Methylcyclopentanone",
                ],
                "choice_mols": [
                    ([mol(METHYL_CYCLOPENTENONE)],
                     "3-Methylcyclopent-2-enone, conjugated with the carbonyl"),
                    ([mol("CC1=CCC(=O)C1")],
                     "3-Methylcyclopent-3-enone, not conjugated with the carbonyl"),
                    ([mol("CC1CCCC1=O")], "2-Methylcyclopentanone"),
                    ([mol("CC1CCC(=O)C1")], "3-Methylcyclopentanone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The C=C must end up conjugated with the C=O.</strong></p>"
                    "<p>Aldol dehydration is not an ordinary E1 or E2. It is an "
                    "<strong>E1cb</strong>: hydroxide removes the &alpha; hydrogen to give an "
                    "enolate, and that enolate then expels the &beta; hydroxide as the C=C "
                    "forms.</p>"
                    "<p>That mechanism dictates the position of the double bond. The proton must "
                    "come from an <strong>&alpha;</strong> carbon (nowhere else gives a "
                    "stabilized carbanion) and the &ndash;OH leaves from the "
                    "<strong>&beta;</strong> carbon, so the new C=C is necessarily between "
                    "&alpha; and &beta; &mdash; conjugated with the carbonyl. The non-conjugated "
                    "isomer would require removing a hydrogen from a carbon that cannot "
                    "stabilize the resulting charge.</p>"
                    "<p>Hydroxide is normally a terrible leaving group, which is why alcohols do "
                    "not simply dehydrate in base. It works here only because the carbanion is "
                    "stabilized by the adjacent carbonyl &mdash; and because the conjugated "
                    "product is thermodynamically downhill, making this the step that pulls the "
                    "reversible aldol addition to completion.</p>"
                    "<p>The two saturated ketones offered are reduction products, not "
                    "dehydration products; dehydration removes H&ndash;OH and creates a "
                    "&pi; bond.</p>"
                    "<p><strong>For part (a)</strong>, the cyclobutanone aldol loses water the "
                    "same way, giving the conjugated enone "
                    "<strong>2-cyclobutylidenecyclobutan-1-one</strong>.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.29
            {
                "title": "HW 23.29 - Dieckmann cyclization of a diester",
                "source": "McMurry 10e, Problem 23.29(a)",
                "stem": ("<p>Problem 23.29 asks you to predict the products and provide the "
                         "mechanisms.</p>"
                         "<p>Part (a) treats a <strong>diester</strong> with sodium ethoxide, "
                         "then aqueous acid. What kind of product forms?</p>"),
                "scheme": [mol(DIESTER), arrow(["1. NaOCH_2CH_3", "2. H_3O^+"]), QMARK],
                "scheme_alt": "A diethyl ester of a branched diacid treated with sodium "
                              "ethoxide, then aqueous acid.",
                "choices": [
                    "A cyclic &beta;-keto ester, from an intramolecular Claisen "
                    "(Dieckmann) condensation",

                    "A cyclic diketone, from an intramolecular aldol condensation",

                    "A lactone, from intramolecular transesterification",

                    "A diol, from reduction of both ester groups",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A Dieckmann cyclization &mdash; the intramolecular Claisen "
                    "condensation.</strong></p>"
                    "<p>Two esters plus an alkoxide base is the signature of a Claisen "
                    "condensation, and when both esters are in the <em>same molecule</em> the "
                    "condensation closes a ring.</p>"
                    "<ol>"
                    "<li>Ethoxide removes an &alpha; hydrogen next to one ester, giving an ester "
                    "enolate.</li>"
                    "<li>That enolate carbon attacks the <em>other</em> ester's carbonyl within "
                    "the same molecule.</li>"
                    "<li>The tetrahedral intermediate collapses, expelling ethoxide &mdash; this "
                    "is what makes it a <strong>substitution</strong>, not an addition, and it "
                    "is the crucial difference from an aldol.</li>"
                    "<li>The product is a cyclic <strong>&beta;-keto ester</strong>, and its "
                    "doubly activated hydrogen is removed by base. That final, strongly "
                    "favourable deprotonation is what drives the whole equilibrium &mdash; which "
                    "is why a full equivalent of base is required, and why step 2 "
                    "(H<sub>3</sub>O<sup>+</sup>) is needed to give the neutral product.</li>"
                    "</ol>"
                    "<p>Ring size follows from the chain. This substrate is a seven-carbon "
                    "diester (a substituted heptanedioate), and the enolate &alpha; to one "
                    "ester reaches the other ester carbon across five intervening bonds, "
                    "closing a <strong>six-membered</strong> ring. A six-carbon diester "
                    "would give a five-membered ring. Rings of other sizes form poorly.</p>"
                    "<p><strong>Part (b)</strong> is an ordinary intermolecular Claisen: "
                    "<strong>methyl phenylacetate</strong> with sodium methoxide condenses with "
                    "itself, one molecule serving as the enolate and the other as the "
                    "electrophile, giving <strong>methyl 2,4-diphenyl-3-oxobutanoate</strong>.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.30
            {
                "title": "HW 23.30 - Michael addition of a stabilized enolate",
                "source": "McMurry 10e, Problem 23.30(a)",
                "stem": ("<p>Problem 23.30 asks you to predict the products and provide the "
                         "mechanisms.</p>"
                         "<p>In part (a), 3-penten-2-one is combined with ethyl cyanoacetate and "
                         "sodium ethoxide. Where does the nucleophile attack?</p>"),
                "scheme": [mol(PENTENONE), PLUS, mol(CYANOACETATE),
                           arrow(["1. NaOCH_2CH_3", "2. H_3O^+"]), QMARK],
                "scheme_alt": "3-Penten-2-one and ethyl cyanoacetate with sodium ethoxide.",
                "choices": [
                    "At the &beta; carbon of the enone &mdash; conjugate (1,4) addition, giving "
                    "a 1,5-dicarbonyl compound",

                    "At the carbonyl carbon of the enone &mdash; direct (1,2) addition, giving "
                    "an alcohol",

                    "At the nitrile carbon of the ester, giving an imine",

                    "At the ester carbonyl, displacing ethoxide",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Conjugate addition at the &beta; carbon &mdash; a Michael "
                    "reaction.</strong></p>"
                    "<p>An &alpha;,&beta;-unsaturated carbonyl compound is electrophilic at "
                    "<em>two</em> positions, because the resonance structures place positive "
                    "character on both the carbonyl carbon and the &beta; carbon. Which one a "
                    "nucleophile chooses depends on the nucleophile:</p>"
                    "<ul>"
                    "<li><strong>Stabilized</strong>, relatively weak nucleophiles &mdash; the "
                    "enolates of &beta;-keto esters, malonates, and cyanoacetates &mdash; add "
                    "<strong>1,4</strong>. Their addition is reversible, so the reaction settles "
                    "on the thermodynamically preferred product, and conjugate addition wins "
                    "because it preserves the strong C=O.</li>"
                    "<li>Hard, reactive nucleophiles such as Grignard and organolithium reagents "
                    "add 1,2 to the carbonyl instead.</li>"
                    "</ul>"
                    "<p>Ethyl cyanoacetate is exactly the stabilized case: its CH<sub>2</sub> "
                    "sits between a nitrile and an ester, so ethoxide deprotonates it readily and "
                    "the resulting enolate is a classic Michael donor.</p>"
                    "<p>After the enolate adds to the &beta; carbon, protonation of the resulting "
                    "enolate gives a <strong>1,5-dicarbonyl</strong> compound &mdash; the "
                    "structural fingerprint of every Michael reaction, and the starting point "
                    "for a Robinson annulation.</p>"
                    "<p><strong>Part (b)</strong> pairs <strong>ethyl acrylate</strong> with "
                    "<strong>ethyl acetoacetate</strong> &mdash; again a doubly stabilized donor "
                    "and a conjugated acceptor, again giving the 1,5-dicarbonyl product.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.31
            {
                "title": "HW 23.31 - The Stork enamine reaction",
                "source": "McMurry 10e, Problem 23.31(a)",
                "stem": ("<p>Problem 23.31 asks you to predict the products and provide the "
                         "mechanisms.</p>"
                         "<p>Part (a) combines an <strong>enamine</strong> with "
                         "2-butenal, then treats the mixture with aqueous acid. What happens?</p>"),
                "scheme": [mol(CROTONALDEHYDE), PLUS, mol(ENAMINE),
                           arrow(["1. THF", "2. H_3O^+"]), QMARK],
                "scheme_alt": "2-Butenal and an N,N-dimethyl enamine in THF, then aqueous acid.",
                "choices": [
                    "The enamine carbon adds 1,4 to the enal, and hydrolysis of the resulting "
                    "iminium ion gives a 1,5-dicarbonyl compound",

                    "The enamine nitrogen attacks the aldehyde carbonyl to give a new enamine",

                    "The enamine is hydrolyzed first, and the two carbonyl compounds then "
                    "undergo an aldol condensation",

                    "The enamine adds 1,2 to the aldehyde, giving an amino alcohol",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A Stork enamine reaction &mdash; a Michael addition with an "
                    "enamine as the donor.</strong></p>"
                    "<p>An enamine is the nitrogen analogue of an enol, and it is nucleophilic "
                    "at the same place: the <strong>&beta; carbon</strong> of the C=C. The "
                    "nitrogen lone pair is delocalized into the double bond, which is what "
                    "activates that carbon.</p>"
                    "<ol>"
                    "<li>The enamine carbon attacks the &beta; carbon of the enal &mdash; "
                    "conjugate addition, for the same reasons as in Problem 23.30.</li>"
                    "<li>That gives an <strong>iminium ion</strong>, which the "
                    "H<sub>3</sub>O<sup>+</sup> step hydrolyzes back to a ketone.</li>"
                    "</ol>"
                    "<p>The overall result is that a ketone has been alkylated at its "
                    "&alpha; carbon by a Michael acceptor, and the product is a "
                    "<strong>1,5-dicarbonyl</strong> compound.</p>"
                    "<p><strong>Why bother with the enamine?</strong> It is a way of using a "
                    "ketone enolate without ever making a strong base or a charged species. The "
                    "enamine is neutral, it is far less basic than an enolate, and it does not "
                    "self-condense &mdash; so the side reactions that plague direct enolate "
                    "chemistry are avoided. The amine is installed, used, and then removed by "
                    "hydrolysis; it functions purely as a temporary activating group.</p>"
                    "<p>Nitrogen itself does not act as the nucleophile here: it is already "
                    "donating its lone pair into the &pi; system, which is precisely what makes "
                    "the carbon nucleophilic.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.32
            {
                "title": "HW 23.32 - Mechanism of the Knoevenagel condensation",
                "source": "McMurry 10e, Problem 23.32",
                "stem": ("<p>Problem 23.32: the Knoevenagel condensation involves an "
                         "<strong>active methylene compound</strong> (a CH<sub>2</sub> flanked "
                         "by two electron-withdrawing groups) and an aldehyde or ketone. You are "
                         "asked to propose a mechanism.</p>"
                         "<p>Which sequence is correct?</p>"),
                "choices": [
                    "Deprotonate the active methylene; the resulting stabilized enolate adds to "
                    "the carbonyl; then dehydrate to give a conjugated alkene",

                    "Deprotonate the aldehyde at its &alpha; carbon; that enolate then attacks "
                    "the active methylene compound",

                    "The active methylene compound attacks the carbonyl oxygen, and the "
                    "resulting alkoxide eliminates",

                    "The two electron-withdrawing groups are first removed, and a normal aldol "
                    "condensation follows",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aldol addition followed by dehydration &mdash; with a "
                    "particularly acidic donor.</strong></p>"
                    "<p>A Knoevenagel condensation is a mixed aldol condensation in which the "
                    "nucleophilic partner is chosen to be unusually acidic:</p>"
                    "<ol>"
                    "<li><strong>Deprotonation.</strong> The CH<sub>2</sub> sits between two "
                    "electron-withdrawing groups, so its anion is delocalized onto both. "
                    "Diethyl malonate has p<em>K</em><sub>a</sub> &asymp; 13, far more acidic "
                    "than an ordinary ketone at 19&ndash;20, so a mild amine base is enough to "
                    "form the enolate in useful concentration.</li>"
                    "<li><strong>Addition.</strong> That stabilized enolate adds to the carbonyl "
                    "carbon of the aldehyde, giving an alkoxide that is protonated to the "
                    "&beta;-hydroxy compound.</li>"
                    "<li><strong>Dehydration.</strong> Loss of water gives the alkene, now "
                    "conjugated with <em>both</em> withdrawing groups. This step is especially "
                    "favourable here, which is why Knoevenagel reactions stop at the "
                    "condensation product rather than the addition product.</li>"
                    "</ol>"
                    "<p><strong>Why the roles cannot be swapped.</strong> Making the aldehyde the "
                    "donor would produce a mixture &mdash; and the standard Knoevenagel partner "
                    "is an aldehyde like benzaldehyde with <em>no</em> &alpha; hydrogens, so it "
                    "cannot enolize at all. That is what makes the mixed condensation clean: "
                    "only one partner can be the nucleophile, and only the other can be the "
                    "electrophile.</p>"
                    "<p>Nucleophiles attack the carbonyl <em>carbon</em>, never the oxygen; and "
                    "the withdrawing groups are the whole point of the reaction, not something "
                    "to be removed.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.38
            {
                "title": "HW 23.38 - Knoevenagel of diethyl malonate with benzaldehyde",
                "source": "McMurry 10e, Problem 23.38",
                "stem": ("<p>Problem 23.38 asks you to show the mechanism for the Knoevenagel "
                         "reaction of <strong>diethyl malonate</strong> with "
                         "<strong>benzaldehyde</strong>.</p>"
                         "<p>What is the final product?</p>"),
                "scheme": [mol(DIETHYL_MALONATE_), PLUS, mol(BENZALDEHYDE),
                           arrow(["base"]), QMARK],
                "scheme_alt": "Diethyl malonate condensing with benzaldehyde.",
                "choice_mol_size": (240, 175),
                "choices": [
                    "Diethyl benzylidenemalonate, the alkene from condensation and loss of water",
                    "Diethyl 2-(hydroxy(phenyl)methyl)malonate, the addition product",
                    "Ethyl cinnamate",
                    "Diethyl 2-benzylmalonate",
                ],
                "choice_mols": [
                    ([mol(BENZYLIDENE_MALONATE)],
                     "Diethyl benzylidenemalonate, with a C=C to the phenyl-bearing carbon"),
                    ([mol("CCOC(=O)C(C(=O)OCC)C(O)c1ccccc1")],
                     "The beta-hydroxy addition product"),
                    ([mol("CCOC(=O)/C=C/c1ccccc1")], "Ethyl cinnamate"),
                    ([mol("CCOC(=O)C(Cc1ccccc1)C(=O)OCC")], "Diethyl 2-benzylmalonate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The condensation product: diethyl "
                    "benzylidenemalonate.</strong></p>"
                    "<p>This is the classic pairing, and each partner is chosen for what it "
                    "cannot do:</p>"
                    "<ul>"
                    "<li><strong>Benzaldehyde has no &alpha; hydrogens</strong>, so it can only "
                    "be the electrophile. No self-condensation is possible.</li>"
                    "<li><strong>Diethyl malonate is doubly activated</strong> "
                    "(p<em>K</em><sub>a</sub> &asymp; 13), so it is the donor. Its own carbonyls "
                    "are esters and poor electrophiles by comparison.</li>"
                    "</ul>"
                    "<p>The malonate enolate adds to the benzaldehyde carbonyl, and the "
                    "&beta;-hydroxy intermediate loses water. The alkene that results is "
                    "conjugated with the phenyl ring <em>and</em> with both ester carbonyls, "
                    "which is a large enough gain that the reaction does not stop at the "
                    "addition stage.</p>"
                    "<p><strong>The distractors are each one step off.</strong> The "
                    "&beta;-hydroxy compound is the intermediate, not the product. Ethyl "
                    "cinnamate has lost an ester group &mdash; that would require a subsequent "
                    "hydrolysis and decarboxylation (which is, in fact, exactly how cinnamic "
                    "acid is made from this product). Diethyl benzylmalonate has a "
                    "CH<sub>2</sub> and no double bond; it is an alkylation product, from "
                    "malonate plus benzyl bromide.</p>"
                    "<p>Note that a Knoevenagel makes a C=C, whereas an alkylation makes a "
                    "C&ndash;C single bond &mdash; different chemistry from the same "
                    "nucleophile.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.41
            {
                "title": "HW 23.41 - Michael then aldol, both intramolecular",
                "source": "McMurry 10e, Problem 23.41",
                "stem": ("<p>Problem 23.41 states that the reaction shown involves an "
                         "<strong>intramolecular Michael reaction followed by an intramolecular "
                         "aldol reaction</strong>, and asks you to write both steps and show "
                         "their mechanisms.</p>"
                         "<p>What is the net structural result of that pair of steps?</p>"),
                "choices": [
                    "Two new carbon&ndash;carbon bonds and two new rings &mdash; a ring-forming "
                    "sequence of the Robinson annulation type",

                    "One new carbon&ndash;carbon bond and one new ring, since the aldol only "
                    "dehydrates what the Michael step made",

                    "No new carbon&ndash;carbon bonds; only a double bond migrates",

                    "One new carbon&ndash;oxygen bond, forming a cyclic ether",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Two C&ndash;C bonds, two rings.</strong></p>"
                    "<p>Both named reactions are carbon&ndash;carbon bond-forming, and running "
                    "each one intramolecularly turns each bond into a ring:</p>"
                    "<ol>"
                    "<li><strong>Intramolecular Michael.</strong> A base generates an enolate at "
                    "one carbonyl; that enolate carbon reaches across the molecule and adds "
                    "<strong>1,4</strong> to a conjugated acceptor elsewhere in the same "
                    "molecule. One new C&ndash;C bond, one new ring.</li>"
                    "<li><strong>Intramolecular aldol.</strong> The Michael step left a "
                    "1,5-dicarbonyl relationship. A new enolate now attacks the other carbonyl "
                    "directly &mdash; a <strong>1,2</strong> addition this time &mdash; closing "
                    "a second ring. Dehydration usually follows to give the conjugated "
                    "enone.</li>"
                    "</ol>"
                    "<p>This Michael-then-aldol pairing is precisely the "
                    "<strong>Robinson annulation</strong>, the standard way to build a new "
                    "six-membered ring onto an existing framework, and the reason it appears so "
                    "often in steroid and terpenoid synthesis.</p>"
                    "<p>Keep the two steps distinguished by <em>where</em> the enolate attacks: a "
                    "Michael adds to the &beta; carbon of a conjugated system; an aldol adds "
                    "directly to a carbonyl carbon. Same nucleophile, different electrophilic "
                    "site.</p>"
                    "<p><strong>Companion problems</strong> in this set pair other reaction types "
                    "the same way: 23.42 is a conjugate addition followed by an intramolecular "
                    "<em>Claisen</em>, and 23.43 is an intramolecular aldol followed by a "
                    "<em>retro</em>-aldol.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.42
            {
                "title": "HW 23.42 - Conjugate addition then intramolecular Claisen",
                "source": "McMurry 10e, Problem 23.42",
                "stem": ("<p>Problem 23.42 states that the reaction involves a "
                         "<strong>conjugate addition followed by an intramolecular Claisen "
                         "condensation</strong>, and asks for both mechanisms.</p>"
                         "<p>How does the second step differ from the intramolecular "
                         "<em>aldol</em> of Problem 23.41?</p>"),
                "choices": [
                    "The Claisen attacks an ester, so the tetrahedral intermediate expels an "
                    "alkoxide and the product is a &beta;-keto ester; an aldol attacks a ketone "
                    "or aldehyde, which has no leaving group, so the product is a "
                    "&beta;-hydroxy carbonyl",

                    "The Claisen forms a carbon&ndash;oxygen bond, whereas the aldol forms a "
                    "carbon&ndash;carbon bond",

                    "The Claisen requires acid catalysis, whereas the aldol requires base",

                    "The Claisen is an addition and the aldol is a substitution",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>It comes down to whether the electrophile has a leaving "
                    "group.</strong></p>"
                    "<p>Both reactions begin identically: base forms an enolate, and that "
                    "enolate carbon attacks a carbonyl carbon, forming a C&ndash;C bond and a "
                    "tetrahedral alkoxide. What happens next is decided entirely by what else is "
                    "attached to that carbon.</p>"
                    "<ul>"
                    "<li><strong>Aldol (ketone or aldehyde).</strong> The tetrahedral "
                    "intermediate has no group worth expelling &mdash; the alternatives would be "
                    "hydride or a carbanion. So it is simply protonated, and the product keeps "
                    "the new &ndash;OH: a <strong>&beta;-hydroxy carbonyl</strong>, a "
                    "nucleophilic <em>addition</em>.</li>"
                    "<li><strong>Claisen (ester).</strong> The tetrahedral intermediate carries "
                    "an &ndash;OR group, which leaves as alkoxide. The carbonyl re-forms and the "
                    "product is a <strong>&beta;-keto ester</strong>: a nucleophilic acyl "
                    "<em>substitution</em>.</li>"
                    "</ul>"
                    "<p>So the third and fourth options have it backwards: the Claisen is the "
                    "substitution and the aldol is the addition, and both are base-promoted. "
                    "Both form carbon&ndash;carbon bonds, never carbon&ndash;oxygen.</p>"
                    "<p>One practical consequence: because the Claisen product is a "
                    "&beta;-keto ester, its doubly activated hydrogen is removed by the base, "
                    "and that irreversible deprotonation drives the reaction. It is also why a "
                    "<strong>full equivalent</strong> of base is needed for a Claisen, while an "
                    "aldol runs on a catalytic amount.</p>"
                    "<p>The first step of this problem, the conjugate addition, is the Michael "
                    "chemistry of Problem 23.30 &mdash; the stabilized enolate adds to the "
                    "&beta; carbon of the acceptor and sets up the chain for the ring "
                    "closure.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.43
            {
                "title": "HW 23.43 - An aldol followed by a retro-aldol",
                "source": "McMurry 10e, Problem 23.43",
                "stem": ("<p>Problem 23.43 states that the reaction involves an "
                         "<strong>intramolecular aldol reaction followed by a retro aldol-like "
                         "reaction</strong>, and asks for both mechanisms.</p>"
                         "<p>What happens in the retro-aldol step?</p>"),
                "choices": [
                    "A &beta;-alkoxide fragments: the C&ndash;C bond between the &alpha; and "
                    "&beta; carbons breaks, expelling a stabilized enolate and leaving a "
                    "carbonyl behind",

                    "Water adds back across the C=C of the enone formed in the first step",

                    "The alcohol is oxidized back to a ketone, reversing the aldol",

                    "The ring formed in the first step is opened by attack of hydroxide on a "
                    "carbonyl carbon",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The aldol addition run in reverse.</strong></p>"
                    "<p>Every step of an aldol addition is reversible, and the reverse direction "
                    "has its own requirements. A retro-aldol needs a "
                    "<strong>&beta;-hydroxy carbonyl</strong> (or its alkoxide):</p>"
                    "<ol>"
                    "<li>Base removes the &beta; hydroxyl proton, giving an alkoxide.</li>"
                    "<li>That alkoxide collapses to a C=O, and the electrons of the "
                    "C<sub>&alpha;</sub>&ndash;C<sub>&beta;</sub> bond are pushed out as a "
                    "<strong>stabilized enolate</strong>.</li>"
                    "</ol>"
                    "<p>The C&ndash;C bond breaks because the fragment leaving is an enolate, "
                    "which is stabilized by its own carbonyl. Take that stabilization away and "
                    "the fragmentation would not happen &mdash; an ordinary alcohol does not "
                    "spontaneously cleave.</p>"
                    "<p><strong>Why a molecule would do this after just forming the bond:</strong> "
                    "the sequence lets a skeleton be taken apart and reassembled. The first, "
                    "intramolecular aldol makes one ring; the retro-aldol then breaks a "
                    "<em>different</em> C&ndash;C bond, so the net result is a rearranged "
                    "carbon framework that no single step could reach. Nature uses exactly this "
                    "pairing &mdash; the aldolase enzymes of glycolysis run a retro-aldol to "
                    "split fructose 1,6-bisphosphate into two three-carbon fragments.</p>"
                    "<p>Note that the retro-aldol reverses the <em>addition</em>, not the "
                    "dehydration &mdash; so it requires the &beta;-hydroxy compound, not the "
                    "enone. And no oxidation or reduction occurs anywhere in the sequence.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.45
            {
                "title": "HW 23.45 - The Mannich reaction",
                "source": "McMurry 10e, Problem 23.45",
                "stem": ("<p>Problem 23.45: the Mannich reaction combines a ketone, an amine and "
                         "an aldehyde. Cyclohexanone, dimethylamine and acetaldehyde give an "
                         "amino ketone in two steps.</p>"
                         "<p>Part (a) asks for the intermediate formed in the first step, "
                         "between the <em>aldehyde and the amine</em>. What is it, and what "
                         "attacks it in part (b)?</p>"),
                "scheme": [mol(CYCLOHEXANONE_3), PLUS, txt("(CH_3)_2NH"), PLUS,
                           txt("CH_3CHO"), arrow([]), mol(MANNICH_PRODUCT)],
                "scheme_alt": "Cyclohexanone, dimethylamine and acetaldehyde combining to give "
                              "an amino ketone.",
                "choices": [
                    "An iminium ion from the aldehyde and the amine; the enol of the ketone then "
                    "attacks it",

                    "An enamine from the aldehyde and the amine; the ketone carbonyl then "
                    "attacks it",

                    "A hemiaminal that persists unchanged; the amine then attacks the ketone",

                    "An aldol adduct of the aldehyde and the ketone; the amine then displaces "
                    "the hydroxyl",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An iminium ion, attacked by the enol of the ketone.</strong></p>"
                    "<p>The problem tells you the answer is an iminium ion, "
                    "R<sub>2</sub>C=NR<sub>2</sub><sup>+</sup>. Getting there is standard "
                    "carbonyl chemistry:</p>"
                    "<p><strong>Step (a).</strong> The amine nitrogen adds to the aldehyde "
                    "carbonyl to give a hemiaminal (a carbinolamine). Protonation of its "
                    "&ndash;OH turns that into water, which leaves, and the nitrogen lone pair "
                    "pushes in to form the C=N. Because the amine here is "
                    "<em>secondary</em>, the nitrogen has no remaining hydrogen to lose &mdash; "
                    "so the species stops at the positively charged <strong>iminium</strong> "
                    "ion rather than going on to a neutral imine.</p>"
                    "<p><strong>Step (b).</strong> That iminium ion is a strong electrophile "
                    "&mdash; better than the neutral aldehyde it came from, since the carbon "
                    "carries a full positive charge. The ketone enolizes, and its nucleophilic "
                    "&alpha; carbon attacks the iminium carbon, forming the C&ndash;C bond. Loss "
                    "of the enol's O&ndash;H proton gives the &beta;-amino ketone.</p>"
                    "<p><strong>Why three components do not simply scramble.</strong> The "
                    "reaction works because each partner has a distinct role that the others "
                    "cannot fill: the aldehyde is the more reactive carbonyl and is consumed "
                    "first by the amine; the ketone is the only enolizable partner and so must "
                    "be the nucleophile.</p>"
                    "<p>A hemiaminal is an intermediate, not a resting state; and if the ketone "
                    "and aldehyde had simply condensed, the product would be an aldol, with no "
                    "nitrogen in it at all.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.47
            {
                "title": "HW 23.47 - Alkylation of an enamine",
                "source": "McMurry 10e, Problem 23.47",
                "stem": ("<p>Problem 23.47 asks you to propose a mechanism for the reaction of "
                         "an <strong>enamine with an alkyl halide</strong>.</p>"
                         "<p>Which sequence is correct?</p>"),
                "choices": [
                    "The nucleophilic carbon of the enamine displaces halide by "
                    "S<sub>N</sub>2, giving an iminium ion that is hydrolyzed to an "
                    "&alpha;-alkylated ketone",

                    "The enamine nitrogen displaces halide, giving a quaternary ammonium salt "
                    "that is the final product",

                    "The alkyl halide ionizes to a carbocation, which is captured by the "
                    "nitrogen lone pair",

                    "The enamine is hydrolyzed to the ketone first, and the ketone then "
                    "undergoes S<sub>N</sub>2 with the halide",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Carbon attacks, then hydrolysis reveals the "
                    "ketone.</strong></p>"
                    "<p>An enamine has its nitrogen lone pair delocalized into the C=C, which "
                    "puts electron density on the <strong>&beta; carbon</strong> &mdash; the "
                    "same position that is nucleophilic in an enol or enolate. That carbon is "
                    "the nucleophile:</p>"
                    "<ol>"
                    "<li>The enamine carbon displaces halide in an "
                    "<strong>S<sub>N</sub>2</strong> reaction, forming the new C&ndash;C "
                    "bond.</li>"
                    "<li>The nitrogen is left as an <strong>iminium ion</strong>, since it must "
                    "now bear the positive charge.</li>"
                    "<li>Aqueous workup <strong>hydrolyzes</strong> that iminium back to a "
                    "carbonyl, releasing the secondary amine and leaving an "
                    "&alpha;-alkylated ketone.</li>"
                    "</ol>"
                    "<p>The net transformation &mdash; ketone to &alpha;-alkylated ketone "
                    "&mdash; is the <strong>Stork enamine alkylation</strong>, and its appeal "
                    "is that it never requires a strong base. It also tends to give clean "
                    "<em>mono</em>alkylation, because the product is a neutral ketone rather "
                    "than another nucleophile competing for the halide.</p>"
                    "<p><strong>Why nitrogen does not win.</strong> Nitrogen does have a lone "
                    "pair, and N-alkylation is a genuine competing pathway &mdash; but it is "
                    "reversible, whereas C-alkylation is not, so the carbon product accumulates. "
                    "In any case a quaternary ammonium salt would be a dead end, not the amino "
                    "ketone the reaction produces.</p>"
                    "<p>Because the alkylation step is S<sub>N</sub>2, it carries the usual "
                    "restriction: methyl, primary, benzylic and allylic halides work well; "
                    "tertiary halides give elimination instead.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_aldol_hw",
        "zip_name": "CHEM8C_U26_Ch23_2_AldolSynthesis_HW.zip",
        "title": "CHEM 8C U26 HW - Aldol Synthesis (Ch. 23)",
        "description": "Homework bank: one item per assigned problem -- 23.48, 23.49, 23.50, "
                       "23.51, 23.54, 23.55, 23.56.",
        "questions": [
            # ---------------------------------------------------------- 23.48
            {
                "title": "HW 23.48 - Which compounds undergo aldol self-condensation",
                "source": "McMurry 10e, Problem 23.48",
                "stem": ("<p>Problem 23.48 asks which of the following would undergo aldol "
                         "self-condensation: (a) trimethylacetaldehyde, (b) cyclobutanone, "
                         "(c) benzophenone, (d) 3-pentanone, (e) decanal, "
                         "(f) 3-phenyl-2-propenal.</p>"),
                "choices": [
                    "(b), (d) and (e)",
                    "(b), (d), (e) and (f)",
                    "All except (c)",
                    "(a), (b), (d) and (e)",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The test is a hydrogen on an sp<sup>3</sup> &alpha; "
                    "carbon.</strong></p>"
                    "<p>Self-condensation needs one molecule to become the enolate and another "
                    "to be the electrophile. No &alpha; hydrogen means no enolate, and nothing "
                    "happens.</p>"
                    "<p><strong>The three that work:</strong></p>"
                    "<ul>"
                    "<li><strong>(b) Cyclobutanone</strong> &mdash; two &alpha; CH<sub>2</sub> "
                    "groups.</li>"
                    "<li><strong>(d) 3-Pentanone</strong> &mdash; two &alpha; CH<sub>2</sub> "
                    "groups.</li>"
                    "<li><strong>(e) Decanal</strong> &mdash; an ordinary aldehyde with an "
                    "&alpha; CH<sub>2</sub>. Aldehydes are the best aldol substrates, since "
                    "their carbonyls are the most electrophilic and least hindered.</li>"
                    "</ul>"
                    "<p><strong>The three that fail, each for a different reason:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) Trimethylacetaldehyde</strong>, "
                    "(CH<sub>3</sub>)<sub>3</sub>C&ndash;CHO. Its &alpha; carbon is quaternary, "
                    "carrying three methyls and <em>no</em> hydrogen. It can still act as the "
                    "electrophile in a mixed aldol, but it cannot enolize.</li>"
                    "<li><strong>(c) Benzophenone</strong>. Both groups on the carbonyl are "
                    "phenyl rings, so there is no &alpha; carbon at all &mdash; and its carbonyl "
                    "is doubly hindered besides.</li>"
                    "<li><strong>(f) 3-Phenyl-2-propenal</strong> (cinnamaldehyde). The "
                    "subtlest case: it <em>looks</em> as though it has an &alpha; hydrogen, but "
                    "that carbon is part of the C=C, so the hydrogen is <strong>vinylic</strong> "
                    "and sits on an sp<sup>2</sup> carbon. Removing it would leave a lone pair "
                    "perpendicular to the &pi; system, with no stabilization &mdash; the same "
                    "argument as Problem 22.41.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 23.49
            {
                "title": "HW 23.49 - Working an aldol backwards",
                "source": "McMurry 10e, Problem 23.49(a)",
                "stem": ("<p>Problem 23.49 asks how you might synthesize each compound using an "
                         "aldol reaction, showing the starting aldehyde(s) or ketone(s).</p>"
                         "<p>What starting materials give the enone in part (a)?</p>"),
                "scheme": [mol(CHALCONE)],
                "scheme_alt": "An enone with a phenyl group at each end, "
                              "1,3-diphenyl-2-propen-1-one.",
                "choices": [
                    "Benzaldehyde and acetophenone",
                    "Two molecules of acetophenone",
                    "Benzaldehyde and benzyl methyl ketone",
                    "Two molecules of benzaldehyde",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Cut the C=C to work backwards.</strong></p>"
                    "<p>Every aldol condensation product has the same skeleton: a C=C between "
                    "the &alpha; and &beta; carbons of a carbonyl compound. To find the starting "
                    "materials, break that double bond and give the pieces back their "
                    "oxygens:</p>"
                    "<ul>"
                    "<li>The carbon that keeps the <strong>C=O</strong> came from the "
                    "<strong>enolate</strong> partner &mdash; here PhCO&ndash;CH<sub>2</sub>, so "
                    "the donor was <strong>acetophenone</strong>.</li>"
                    "<li>The other carbon of the C=C becomes a <strong>carbonyl</strong> "
                    "&mdash; here PhCH, so the electrophile was "
                    "<strong>benzaldehyde</strong>.</li>"
                    "</ul>"
                    "<p><strong>Why this mixed aldol is clean.</strong> Ordinarily mixing two "
                    "carbonyl compounds gives four products. Here benzaldehyde has "
                    "<strong>no &alpha; hydrogens</strong>, so it can only be the electrophile, "
                    "and its aldehyde carbonyl is considerably more reactive than acetophenone's "
                    "ketone. Only one combination is available, and the product "
                    "&mdash; chalcone &mdash; forms in good yield.</p>"
                    "<p>Two molecules of benzaldehyde could not react at all, for want of an "
                    "&alpha; hydrogen. Acetophenone can self-condense, but that would put a "
                    "methyl where the problem shows a phenyl. And benzyl methyl ketone would "
                    "contribute an extra CH<sub>2</sub>.</p>"
                    "<p>The same retrosynthetic cut handles the rest of the problem: (b) and (c) "
                    "are intramolecular aldols of a diketone and a keto aldehyde, and (d) is the "
                    "double condensation of dibenzyl ketone with benzil that gives "
                    "tetraphenylcyclopentadienone.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.50
            {
                "title": "HW 23.50 - Aldol cyclization of hexanedial",
                "source": "McMurry 10e, Problem 23.50",
                "stem": ("<p>Problem 23.50: what product would you expect from aldol cyclization "
                         "of <strong>hexanedial</strong>, "
                         "OHCCH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CH<sub>2</sub>CHO?</p>"),
                "scheme": [mol(HEXANEDIAL), arrow(["−OH"]), QMARK],
                "scheme_alt": "Hexanedial treated with base.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Cyclopent-1-ene-1-carbaldehyde",
                    "Cyclohex-1-ene-1-carbaldehyde",
                    "Cyclopentanone",
                    "Cyclohexane-1,2-diol",
                ],
                "choice_mols": [
                    ([mol(CYCLOPENTENE_CARBALDEHYDE)],
                     "Cyclopent-1-ene-1-carbaldehyde, a five-membered ring bearing a CHO"),
                    ([mol("O=CC1=CCCCC1")],
                     "Cyclohex-1-ene-1-carbaldehyde, a six-membered ring bearing a CHO"),
                    ([mol("O=C1CCCC1")], "Cyclopentanone"),
                    ([mol("OC1CCCCC1O")], "Cyclohexane-1,2-diol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A five-membered ring, still carrying its aldehyde.</strong></p>"
                    "<p>Intramolecular aldols form whichever ring is most favourable, and for a "
                    "dialdehyde like this one that means <strong>five</strong>. Count it out: an "
                    "enolate at C2 attacking the carbonyl at C6 encloses C2, C3, C4, C5 and C6 "
                    "&mdash; a five-membered ring. Three- and four-membered rings are too "
                    "strained, and seven and larger close too slowly to compete.</p>"
                    "<p>After the addition, dehydration gives the conjugated enone (strictly, an "
                    "enal). The C=C ends up between the &alpha; and &beta; carbons, conjugated "
                    "with the surviving CHO &mdash; the E1cb mechanism of Problem 23.28 allows "
                    "nothing else.</p>"
                    "<p><strong>Only one of the two aldehydes is consumed.</strong> One carbonyl "
                    "becomes the ring carbon attacked by the enolate and is lost to dehydration; "
                    "the other stays intact as the substituent. This is worth noticing: the "
                    "product is not a cyclic ketone but a ring bearing an "
                    "<strong>exocyclic</strong> aldehyde.</p>"
                    "<p>Cyclopentanone would require losing a carbon entirely, and the diol "
                    "would need a reduction &mdash; neither is available from base alone.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.51
            {
                "title": "HW 23.51 - The 9:1 product ratio from 2,5-heptanedione",
                "source": "McMurry 10e, Problems 23.51, 23.52",
                "stem": ("<p>Problem 23.51: intramolecular aldol cyclization of "
                         "<strong>2,5-heptanedione</strong> with aqueous NaOH gives two enone "
                         "products in roughly a 9:1 ratio, and asks you to write their "
                         "structures and show how each forms.</p>"
                         "<p>Problem 23.52 adds that the major product shows two singlets in the "
                         "<sup>1</sup>H NMR at 1.65 and 1.90 &delta; and nothing between 3 and "
                         "10 &delta;. Which is the major product?</p>"),
                "scheme": [mol(HEPTANEDIONE), arrow(["NaOH"], ["H_2O"]), QMARK],
                "scheme_alt": "2,5-Heptanedione treated with aqueous sodium hydroxide.",
                "choice_mol_size": PAIR,
                "choices": [
                    "2,3-Dimethylcyclopent-2-enone",
                    "3-Ethylcyclopent-2-enone",
                    "3-Methylcyclohex-2-enone",
                    "2,3-Dimethylcyclohex-2-enone",
                ],
                "choice_mols": [
                    ([mol(DIMETHYL_CYCLOPENTENONE)],
                     "2,3-Dimethylcyclopent-2-enone, with methyls on both alkene carbons"),
                    ([mol(ETHYL_CYCLOPENTENONE)],
                     "3-Ethylcyclopent-2-enone, with a vinylic hydrogen"),
                    ([mol("CC1=CC(=O)CCC1")], "3-Methylcyclohex-2-enone"),
                    ([mol("CC1=C(C)C(=O)CCC1")], "2,3-Dimethylcyclohex-2-enone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The NMR settles it: no vinylic hydrogen.</strong></p>"
                    "<p>&ldquo;No absorptions between 3 and 10 &delta;&rdquo; is a strong "
                    "statement. A conjugated enone's vinylic hydrogen appears near 6 &delta;, so "
                    "its absence means the major product has <strong>no hydrogen on either "
                    "alkene carbon</strong> &mdash; both must be substituted. Add the two "
                    "three-proton singlets and you have two methyl groups, each attached to a "
                    "carbon bearing no hydrogens.</p>"
                    "<p>That is <strong>2,3-dimethylcyclopent-2-enone</strong>.</p>"
                    "<p><strong>How the two products arise.</strong> 2,5-Heptanedione is "
                    "CH<sub>3</sub>CO&ndash;CH<sub>2</sub>CH<sub>2</sub>&ndash;COCH<sub>2</sub>CH<sub>3</sub>, "
                    "and both routes close a five-membered ring &mdash; they differ only in "
                    "which &alpha; carbon becomes the enolate:</p>"
                    "<ul>"
                    "<li><strong>Major:</strong> the enolate forms on the CH<sub>2</sub> of the "
                    "ethyl group and attacks the other ketone. Dehydration leaves methyls on "
                    "both alkene carbons.</li>"
                    "<li><strong>Minor:</strong> the enolate forms on the terminal "
                    "CH<sub>3</sub> and attacks the other carbonyl, giving "
                    "<strong>3-ethylcyclopent-2-enone</strong> &mdash; which does have a vinylic "
                    "hydrogen, and so is excluded by the NMR.</li>"
                    "</ul>"
                    "<p><strong>Why 9:1.</strong> Aldol reactions are reversible, so the "
                    "product ratio reflects stability rather than which enolate forms faster. "
                    "The major product has the more highly substituted C=C, and it is "
                    "conjugated with the carbonyl. Both six-membered options are excluded "
                    "because no arrangement of this skeleton closes a six-membered ring.</p>"
                    "<p>Problem 23.53 completes the story: treating the minor product with NaOH "
                    "converts it into the major one, exactly as reversibility predicts.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.54
            {
                "title": "HW 23.54 - A ketone with an alpha hydrogen but no aldol",
                "source": "McMurry 10e, Problem 23.54",
                "stem": ("<p>Problem 23.54: how can you account for the fact that "
                         "<strong>2,2,6-trimethylcyclohexanone</strong> yields no detectable "
                         "aldol product, even though it has an acidic &alpha; hydrogen?</p>"),
                "scheme": [mol(TRIMETHYLCYCLOHEXANONE), arrow(["−OH"]),
                           txt("no aldol product", 14)],
                "scheme_alt": "2,2,6-Trimethylcyclohexanone treated with base, giving no aldol "
                              "product.",
                "choices": [
                    "The enolate forms, but the carbonyl it would have to attack is flanked by "
                    "three methyl groups; the aldol addition is reversible, and the crowded "
                    "adduct simply reverts",

                    "The compound has no &alpha; hydrogen, so no enolate can form",

                    "The enolate is aromatic and therefore unreactive",

                    "Base converts the ketone to its enol, which is more stable than the keto "
                    "form and does not react further",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Enolate formation is not the problem &mdash; the electrophile "
                    "is.</strong></p>"
                    "<p>The problem statement concedes that an acidic &alpha; hydrogen exists, "
                    "at C6, so the enolate does form. An aldol needs <em>both</em> partners to "
                    "cooperate, and it is the second role that fails here.</p>"
                    "<p>For a self-condensation, this enolate must attack the carbonyl of "
                    "another molecule of the same ketone &mdash; a carbonyl with a "
                    "<strong>quaternary carbon bearing two methyls on one side and a "
                    "methyl-bearing carbon on the other</strong>. Attack means rehybridizing "
                    "that carbon from trigonal planar to tetrahedral, forcing its substituents "
                    "closer together. In this substrate that is prohibitively crowded, and the "
                    "nucleophile is itself a hindered tertiary carbon.</p>"
                    "<p><strong>Reversibility does the rest.</strong> Aldol addition is an "
                    "equilibrium. Even when a crowded adduct does form, the retro-aldol is fast "
                    "and the equilibrium lies far toward starting material &mdash; so no product "
                    "accumulates. Problem 23.57 makes the same point about a bicyclic ketone "
                    "whose &alpha; carbon cannot achieve the geometry an enolate requires.</p>"
                    "<p>The remaining options each contradict the question or the chemistry: the "
                    "compound plainly has an &alpha; hydrogen, an enolate of this ring is not "
                    "aromatic, and for a simple ketone the keto form is far more stable than the "
                    "enol.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.55
            {
                "title": "HW 23.55 - The nucleophile in an acid-catalyzed aldol",
                "source": "McMurry 10e, Problem 23.55",
                "stem": ("<p>Problem 23.55: the aldol reaction is catalyzed by acid as well as "
                         "base. You are asked what the reactive nucleophile is in the "
                         "acid-catalyzed aldol reaction, and to propose a mechanism.</p>"),
                "choices": [
                    "The enol &mdash; a neutral species, since an enolate cannot exist in acid",
                    "The enolate, formed by the conjugate base of the acid catalyst",
                    "Water, which adds to the carbonyl first",
                    "The protonated carbonyl itself, acting as its own nucleophile",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The enol.</strong></p>"
                    "<p>Acid and base catalysis reach the same product by mirror-image logic. "
                    "Under acidic conditions every intermediate is neutral or positively charged "
                    "&mdash; an anion such as an enolate could not survive &mdash; so the "
                    "nucleophile has to be the neutral <strong>enol</strong>.</p>"
                    "<p>The enol is a weaker nucleophile than an enolate, but acid compensates "
                    "on the other side by making the electrophile stronger:</p>"
                    "<ol>"
                    "<li>Protonation of a carbonyl oxygen, then loss of an &alpha; hydrogen, "
                    "gives the <strong>enol</strong>.</li>"
                    "<li>A second molecule is protonated on its carbonyl oxygen, making that "
                    "carbon much more electrophilic.</li>"
                    "<li>The enol's nucleophilic &alpha; carbon attacks the protonated carbonyl, "
                    "forming the C&ndash;C bond; loss of the enol's O&ndash;H proton gives the "
                    "&beta;-hydroxy carbonyl compound.</li>"
                    "<li>Dehydration usually follows &mdash; and under acid it is an "
                    "<strong>E1</strong>: protonate the &ndash;OH, lose water to a carbocation "
                    "stabilized by the enol, then lose an &alpha; proton. Contrast the "
                    "<strong>E1cb</strong> route in base (Problem 23.28).</li>"
                    "</ol>"
                    "<p>Under acid the dehydration is generally hard to avoid, so acid-catalyzed "
                    "aldols tend to run straight through to the conjugated enone rather than "
                    "stopping at the addition product.</p>"
                ),
            },
            # ---------------------------------------------------------- 23.56
            {
                "title": "HW 23.56 - Cinnamaldehyde by a mixed aldol",
                "source": "McMurry 10e, Problem 23.56",
                "stem": ("<p>Problem 23.56: cinnamaldehyde, the aromatic constituent of cinnamon "
                         "oil, can be synthesized by a <strong>mixed aldol condensation</strong>. "
                         "You are asked for the starting materials.</p>"),
                "scheme": [mol(CINNAMALDEHYDE)],
                "scheme_alt": "Cinnamaldehyde, 3-phenyl-2-propenal.",
                "choices": [
                    "Benzaldehyde and acetaldehyde",
                    "Benzaldehyde and formaldehyde",
                    "Two molecules of benzaldehyde",
                    "Acetophenone and formaldehyde",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Benzaldehyde and acetaldehyde.</strong></p>"
                    "<p>Apply the same retrosynthetic cut as Problem 23.49: break the C=C and "
                    "put a carbonyl oxygen on each carbon.</p>"
                    "<p>Cinnamaldehyde is PhCH=CH&ndash;CHO. The carbon bearing the "
                    "&ndash;CHO came from the <strong>enolate</strong>, and with only one more "
                    "carbon attached that partner must be <strong>acetaldehyde</strong>, "
                    "CH<sub>3</sub>CHO. The PhCH carbon becomes a carbonyl, giving "
                    "<strong>benzaldehyde</strong>.</p>"
                    "<p><strong>Why a mixed aldol works here.</strong> Mixing two carbonyl "
                    "compounds usually gives an unusable mixture of four products. This pairing "
                    "avoids that because benzaldehyde has <strong>no &alpha; hydrogens</strong> "
                    "and cannot enolize &mdash; it can only be the electrophile. Acetaldehyde "
                    "can in principle self-condense, so it is added slowly to an excess of "
                    "benzaldehyde to keep its own concentration low.</p>"
                    "<p>The condensation product is strongly favoured: its C=C is conjugated "
                    "with both the benzene ring and the aldehyde.</p>"
                    "<p><strong>Why not the others.</strong> Formaldehyde has no "
                    "&alpha; hydrogens either, so pairing it with benzaldehyde leaves no "
                    "nucleophile at all. Two benzaldehydes cannot react for the same reason. And "
                    "acetophenone with formaldehyde would build the skeleton the wrong way "
                    "round, putting the phenyl on the carbonyl carbon.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch23_HW.md",
              preview_name="PREVIEW_U26_Ch23_HW.html",
              heading="CHEM 8C U26 — Chapter 23 HW banks")
