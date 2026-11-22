#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 23 question banks (McMurry/OpenStax Organic
Chemistry 10e) -- Carbonyl Condensation Reactions.

Question data only; packaging lives in qtipack.py.

    python3 build_ch23.py

Four banks of five, matching the four assigned problem sets:
  1 mechanisms   23.27, 23.28, 23.38, 23.45, 23.47
  2 aldol        23.48, 23.50, 23.51, 23.55, 23.56
  3 Claisen      23.58(a), 23.58(c), 23.58(d), 23.59, 23.60
  4 Michael      23.62(b), 23.62(f), 23.63, 23.64, 23.65(a)
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch23")

# Two-structure answer choices need a smaller per-molecule box so the pair
# still fits the ~300 px column the choice list renders into.
PAIR = (165, 140)


BANKS = [
    {
        "id": "bank_condensation_mech",
        "zip_name": "CHEM8C_U26_Ch23_1_CondensationMechanisms.zip",
        "title": "CHEM 8C U26 - Addition and Condensation Mechanisms (Ch. 23)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "23.27, 23.28, 23.38, 23.45, 23.47.",
        "questions": [
            {
                "title": "Intramolecular aldol addition",
                "source": "McMurry 10e, Problem 23.27(b)",
                "stem": ("<p>2,5-Hexanedione is treated with NaOH in ethanol at room "
                         "temperature.</p><p>What is the aldol <em>addition</em> product?</p>"),
                "scheme": [mol("CC(=O)CCC(C)=O"), arrow(["NaOH", "CH_3CH_2OH"]), QMARK],
                "scheme_alt": ("2,5-Hexanedione treated with sodium hydroxide in ethanol, "
                               "giving an unknown cyclic product."),
                "choices": [
                    "3-Hydroxy-3-methylcyclopentanone",
                    "3-Methyl-2-cyclopentenone",
                    "4-Hydroxy-4-methylcyclohexanone",
                    "No reaction",
                ],
                "choice_mols": [
                    ([mol("O=C1CCC(C)(O)C1")], "3-Hydroxy-3-methylcyclopentanone"),
                    ([mol("O=C1C=C(C)CC1")], "3-Methyl-2-cyclopentenone"),
                    ([mol("O=C1CCC(C)(O)CC1")], "4-Hydroxy-4-methylcyclohexanone"),
                    ([mol("CC(=O)CCC(C)=O")], "2,5-Hexanedione, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A five-membered &beta;-hydroxy ketone.</strong></p>"
                    "<p>Both ends of this diketone can enolize, so the reaction is an "
                    "<em>intramolecular</em> aldol: hydroxide forms the enolate at one terminal "
                    "methyl, and that carbon attacks the other ketone's carbonyl carbon. Counting "
                    "around the chain, closing onto the far carbonyl builds a "
                    "<strong>five-membered</strong> ring &mdash; the favored size, since "
                    "five- and six-membered rings form far faster than three-, four-, or "
                    "seven-membered ones.</p>"
                    "<p>The carbon that was the electrophilic carbonyl becomes the alcohol "
                    "carbon, and it keeps its methyl group. Choice B is what you get after "
                    "<em>dehydration</em> &mdash; the condensation product &mdash; which needs "
                    "heat; this question stops at the addition stage.</p>"
                ),
            },
            {
                "title": "Aldol condensation after dehydration",
                "source": "McMurry 10e, Problem 23.28(a)",
                "stem": ("<p>Cyclobutanone is treated with NaOH in ethanol and the mixture is "
                         "then heated.</p><p>What is the final product?</p>"),
                "scheme": [txt("2", 17), mol("O=C1CCC1"),
                           arrow(["NaOH, CH_3CH_2OH", "then heat"]), QMARK],
                "scheme_alt": ("Two equivalents of cyclobutanone with sodium hydroxide in "
                               "ethanol, then heat."),
                "choices": [
                    "2-Cyclobutylidenecyclobutan-1-one",
                    "1-(2-Oxocyclobutyl)cyclobutan-1-ol",
                    "Cyclobutanol",
                    "Cyclobutanecarboxylic acid",
                ],
                "choice_mols": [
                    ([mol("O=C1CCC1=C1CCC1")], "2-Cyclobutylidenecyclobutan-1-one"),
                    ([mol("O=C1CCC1C1(O)CCC1")], "1-(2-Oxocyclobutyl)cyclobutan-1-ol"),
                    ([mol("OC1CCC1")], "Cyclobutanol"),
                    ([mol("OC(=O)C1CCC1")], "Cyclobutanecarboxylic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The dehydrated enone.</strong></p>"
                    "<p>Self-condensation begins exactly as in the previous question: the "
                    "enolate of one cyclobutanone adds to the carbonyl of another, giving the "
                    "&beta;-hydroxy ketone (choice B). On heating, that adduct loses water by an "
                    "E1cB pathway &mdash; the enolate re-forms and expels hydroxide from the "
                    "adjacent carbon.</p>"
                    "<p>Dehydration is what makes aldol condensations go to completion. Every "
                    "step up to that point is reversible and often unfavorable, but forming the "
                    "conjugated C=C&ndash;C=O system is thermodynamically downhill and is "
                    "effectively irreversible &mdash; it drags the whole equilibrium forward.</p>"
                ),
            },
            {
                "title": "The Knoevenagel condensation",
                "source": "McMurry 10e, Problems 23.32, 23.38",
                "stem": ("<p>Diethyl malonate reacts with benzaldehyde in the presence of a weak "
                         "amine base.</p><p>What is the product?</p>"),
                "scheme": [mol("CCOC(=O)CC(=O)OCC"), PLUS, mol("O=Cc1ccccc1"),
                           arrow(["base"]), QMARK],
                "scheme_alt": ("Diethyl malonate and benzaldehyde with base, giving an unknown "
                               "condensation product."),
                "choices": [
                    "Diethyl benzylidenemalonate",
                    "Diethyl 2-(hydroxy(phenyl)methyl)malonate",
                    "Ethyl cinnamate",
                    "Diethyl 2-benzylmalonate",
                ],
                "choice_mols": [
                    ([mol("CCOC(=O)C(=Cc1ccccc1)C(=O)OCC")], "Diethyl benzylidenemalonate"),
                    ([mol("CCOC(=O)C(C(O)c1ccccc1)C(=O)OCC")],
                     "Diethyl 2-(hydroxy(phenyl)methyl)malonate, the addition product"),
                    ([mol("CCOC(=O)/C=C/c1ccccc1")], "Ethyl cinnamate"),
                    ([mol("CCOC(=O)C(Cc1ccccc1)C(=O)OCC")], "Diethyl 2-benzylmalonate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The alkene, with both ester groups retained.</strong></p>"
                    "<p>A Knoevenagel condensation is an aldol condensation in which the "
                    "nucleophile is an <em>active methylene</em> compound &mdash; a "
                    "CH<sub>2</sub> flanked by two electron-withdrawing groups. Diethyl "
                    "malonate's central hydrogens have pK<sub>a</sub> &asymp; 13, so even a weak "
                    "amine base generates a useful concentration of the doubly stabilized "
                    "enolate. No strong base is needed.</p>"
                    "<p>That enolate adds to the aldehyde carbonyl to give the &beta;-hydroxy "
                    "diester (choice B, a real but transient intermediate), which dehydrates "
                    "readily because the resulting C=C ends up conjugated with <em>both</em> "
                    "esters and the benzene ring. Benzaldehyde has no &alpha; hydrogens, so it "
                    "cannot compete as the nucleophile &mdash; which is why this mixed "
                    "condensation is clean.</p>"
                ),
            },
            {
                "title": "The electrophile in a Mannich reaction",
                "source": "McMurry 10e, Problem 23.45",
                "stem": ("<p>The Mannich reaction combines three components. Cyclohexanone, "
                         "dimethylamine, and acetaldehyde react to give the amino ketone "
                         "shown.</p>"
                         "<p>What species does the ketone actually attack?</p>"),
                "scheme": [mol("O=C1CCCCC1"), PLUS, txt("HN(CH_3)_2"), PLUS,
                           mol("CC=O"), arrow([]), mol("CC(N(C)C)C1CCCCC1=O")],
                "scheme_alt": ("Cyclohexanone, dimethylamine, and acetaldehyde combining to give "
                               "2-(1-(dimethylamino)ethyl)cyclohexan-1-one."),
                "choices": [
                    "An iminium ion, CH<sub>3</sub>CH=N<sup>+</sup>(CH<sub>3</sub>)<sub>2</sub>, "
                    "formed from the aldehyde and the amine",

                    "The protonated aldehyde, CH<sub>3</sub>CH=OH<sup>+</sup>",

                    "The enol of acetaldehyde",

                    "Dimethylamine acting directly as an electrophile",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An iminium ion.</strong></p>"
                    "<p>The Mannich reaction runs in two stages, and both are reactions you "
                    "already know.</p>"
                    "<p><em>Stage 1.</em> The amine and the aldehyde undergo nucleophilic "
                    "addition followed by loss of water &mdash; the standard route to an imine, "
                    "but because dimethylamine is secondary the nitrogen keeps both methyls and "
                    "the product is a positively charged <strong>iminium ion</strong>, "
                    "CH<sub>3</sub>CH=N<sup>+</sup>(CH<sub>3</sub>)<sub>2</sub>.</p>"
                    "<p><em>Stage 2.</em> That cation is a far better electrophile than a neutral "
                    "carbonyl, and the enol of cyclohexanone attacks it in an aldol-like "
                    "addition. Loss of a proton gives the &beta;-amino ketone. The new "
                    "C&ndash;C bond forms at the &alpha; carbon of the ketone.</p>"
                ),
            },
            {
                "title": "Stork enamine alkylation",
                "source": "McMurry 10e, Problem 23.47",
                "stem": ("<p>The pyrrolidine enamine of cyclohexanone is treated with "
                         "iodoethane, and the mixture is then hydrolyzed with aqueous acid.</p>"
                         "<p>What is the product?</p>"),
                "scheme": [mol("C1CCN(C1)C1=CCCCC1"),
                           arrow(["1. CH_3CH_2I", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("The pyrrolidine enamine of cyclohexanone treated with iodoethane, "
                               "then aqueous acid."),
                "choices": [
                    "2-Ethylcyclohexanone",
                    "3-Ethylcyclohexanone",
                    "1-Ethylcyclohexanol",
                    "Cyclohexanone",
                ],
                "choice_mols": [
                    ([mol("CCC1CCCCC1=O")], "2-Ethylcyclohexanone"),
                    ([mol("CCC1CCCC(=O)C1")], "3-Ethylcyclohexanone"),
                    ([mol("CCC1(O)CCCCC1")], "1-Ethylcyclohexanol"),
                    ([mol("O=C1CCCCC1")], "Cyclohexanone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The &alpha;-alkylated ketone.</strong></p>"
                    "<p>An enamine is the nitrogen analogue of an enol. The nitrogen lone pair is "
                    "delocalized into the C=C, which makes the far carbon &mdash; the one that "
                    "was &alpha; to the original ketone &mdash; distinctly nucleophilic. It "
                    "performs an S<sub>N</sub>2 displacement on iodoethane, giving an iminium "
                    "ion. Aqueous acid then hydrolyzes that iminium back to the C=O, releasing "
                    "pyrrolidine.</p>"
                    "<p>Net effect: one alkyl group installed on the &alpha; carbon. The reason "
                    "to bother with the enamine at all &mdash; rather than just making the "
                    "enolate with base &mdash; is control. An enamine is <em>neutral</em>, so it "
                    "is nucleophilic enough to alkylate once but not reactive enough to "
                    "over-alkylate or to attack another molecule of ketone in a self-condensation."
                    "</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_aldol",
        "zip_name": "CHEM8C_U26_Ch23_2_AldolSynthesis.zip",
        "title": "CHEM 8C U26 - Aldol Synthesis (Ch. 23)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "23.48, 23.50, 23.51, 23.55, 23.56.",
        "questions": [
            {
                "title": "Which carbonyl compound self-condenses",
                "source": "McMurry 10e, Problem 23.48",
                "stem": ("<p>Which of these compounds undergoes <strong>aldol "
                         "self-condensation</strong> on treatment with NaOH in ethanol?</p>"),
                "choices": [
                    "3-Pentanone",
                    "Trimethylacetaldehyde",
                    "Benzophenone",
                    "3-Phenyl-2-propenal (cinnamaldehyde)",
                ],
                "choice_mols": [
                    ([mol("CCC(=O)CC")], "3-Pentanone"),
                    ([mol("O=CC(C)(C)C")], "Trimethylacetaldehyde"),
                    ([mol("O=C(c1ccccc1)c1ccccc1")], "Benzophenone"),
                    ([mol("O=C/C=C/c1ccccc1")], "Cinnamaldehyde"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>3-Pentanone &mdash; it is the only one with a usable &alpha; "
                    "hydrogen.</strong></p>"
                    "<p>An aldol reaction needs a nucleophilic partner, and that means an "
                    "enolate, and that means a hydrogen on a carbon next to the carbonyl. Check "
                    "each:</p>"
                    "<ul>"
                    "<li><strong>Trimethylacetaldehyde</strong>, (CH<sub>3</sub>)<sub>3</sub>CCHO: "
                    "its only &alpha; carbon is quaternary &mdash; no &alpha; hydrogens.</li>"
                    "<li><strong>Benzophenone</strong>: both groups on the carbonyl are aryl "
                    "rings, so again there are no &alpha; hydrogens.</li>"
                    "<li><strong>Cinnamaldehyde</strong>: its &alpha; hydrogen is vinylic, on an "
                    "sp<sup>2</sup> carbon of the C=C, so the anion cannot overlap with the "
                    "carbonyl and is not stabilized.</li>"
                    "</ul>"
                    "<p>3-Pentanone has four ordinary &alpha; hydrogens and condenses normally, "
                    "giving the conjugated enone after dehydration.</p>"
                ),
            },
            {
                "title": "A mixed aldol synthesis of cinnamaldehyde",
                "source": "McMurry 10e, Problem 23.56",
                "stem": ("<p>Cinnamaldehyde, the aroma of cinnamon oil, is made by a "
                         "<strong>mixed</strong> aldol condensation.</p>"
                         "<p>Which pair of starting materials would you use?</p>"),
                "scheme": [QMARK, arrow(["1. NaOH, EtOH", "2. heat"]),
                           mol("O=C/C=C/c1ccccc1")],
                "scheme_alt": "An unknown pair of carbonyl compounds condensing to cinnamaldehyde.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Benzaldehyde + acetaldehyde",
                    "Benzaldehyde + benzaldehyde",
                    "Acetophenone + formaldehyde",
                    "Phenylacetaldehyde + formaldehyde",
                ],
                "choice_mols": [
                    ([mol("O=Cc1ccccc1"), PLUS, mol("CC=O")], "Benzaldehyde plus acetaldehyde"),
                    ([mol("O=Cc1ccccc1"), PLUS, mol("O=Cc1ccccc1")],
                     "Benzaldehyde plus benzaldehyde"),
                    ([mol("CC(=O)c1ccccc1"), PLUS, mol("C=O")],
                     "Acetophenone plus formaldehyde"),
                    ([mol("O=CCc1ccccc1"), PLUS, mol("C=O")],
                     "Phenylacetaldehyde plus formaldehyde"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Benzaldehyde + acetaldehyde.</strong></p>"
                    "<p>To work backwards from any aldol condensation product, find the C=C "
                    "formed by dehydration, cut it, and put a carbonyl oxygen on the carbon that "
                    "came from the electrophile. Cutting cinnamaldehyde's alkene gives a "
                    "C<sub>6</sub>H<sub>5</sub>CH= fragment (from benzaldehyde) and a "
                    "=CHCHO fragment (from acetaldehyde).</p>"
                    "<p>A mixed aldol between two <em>different</em> partners is only practical "
                    "when one of them cannot enolize. Benzaldehyde has no &alpha; hydrogens, so "
                    "it can serve only as the electrophile; acetaldehyde supplies the enolate. "
                    "Acetaldehyde can of course self-condense as well, but the mixed product "
                    "dominates because benzaldehyde's carbonyl is the more reactive "
                    "electrophile.</p>"
                ),
            },
            {
                "title": "Ring size in an intramolecular aldol",
                "source": "McMurry 10e, Problem 23.50",
                "stem": ("<p>Hexanedial, OHC(CH<sub>2</sub>)<sub>4</sub>CHO, is treated with base "
                         "and the mixture is heated.</p><p>What is the product?</p>"),
                "scheme": [mol("O=CCCCCC=O"), arrow(["‾OH", "then heat"]), QMARK],
                "scheme_alt": "Hexanedial treated with hydroxide, then heated.",
                "choices": [
                    "1-Cyclopentene-1-carbaldehyde",
                    "1-Cyclohexene-1-carbaldehyde",
                    "2-Hydroxycyclohexanone",
                    "Cyclohexanone",
                ],
                "choice_mols": [
                    ([mol("O=CC1=CCCC1")], "1-Cyclopentene-1-carbaldehyde"),
                    ([mol("O=CC1=CCCCC1")], "1-Cyclohexene-1-carbaldehyde"),
                    ([mol("O=C1CCCCC1O")], "2-Hydroxycyclohexanone"),
                    ([mol("O=C1CCCCC1")], "Cyclohexanone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A five-membered ring bearing an aldehyde.</strong></p>"
                    "<p>Base removes an &alpha; hydrogen from C2; that carbanion then reaches "
                    "across the chain and adds to the other aldehyde carbonyl at C6. Counting "
                    "the atoms in the new ring &mdash; C2 through C6 &mdash; gives "
                    "<strong>five</strong>. Dehydration of the resulting &beta;-hydroxy aldehyde "
                    "then puts the C=C in conjugation with the remaining CHO.</p>"
                    "<p>Intramolecular aldols essentially always close to five- or six-membered "
                    "rings; smaller rings are too strained and larger ones require the two ends "
                    "to find each other against unfavorable entropy. The aldehyde carbon that "
                    "acted as the electrophile stays in the ring, while the CHO you see hanging "
                    "off it is the carbon that was the nucleophile's own carbonyl.</p>"
                ),
            },
            {
                "title": "The major product of an intramolecular aldol cyclization",
                "source": "McMurry 10e, Problems 23.51, 23.52",
                "stem": ("<p>Intramolecular aldol cyclization of 2,5-heptanedione with aqueous "
                         "NaOH gives two enones in about a 9:1 ratio. The major product shows "
                         "<strong>two singlet methyl signals</strong> in its "
                         "<sup>1</sup>H NMR and <strong>no vinylic hydrogens</strong>.</p>"
                         "<p>What is the major product?</p>"),
                "scheme": [mol("CC(=O)CCC(=O)CC"), arrow(["NaOH", "H_2O"]), QMARK],
                "scheme_alt": "2,5-Heptanedione cyclized with aqueous sodium hydroxide.",
                "choices": [
                    "2,3-Dimethyl-2-cyclopentenone",
                    "3-Ethyl-2-cyclopentenone",
                    "3-Methyl-2-cyclohexenone",
                    "2-Methyl-2-cyclohexenone",
                ],
                "choice_mols": [
                    ([mol("O=C1C(C)=C(C)CC1")], "2,3-Dimethyl-2-cyclopentenone"),
                    ([mol("O=C1C=C(CC)CC1")], "3-Ethyl-2-cyclopentenone"),
                    ([mol("O=C1C=C(C)CCC1")], "3-Methyl-2-cyclohexenone"),
                    ([mol("O=C1C(C)=CCCC1")], "2-Methyl-2-cyclohexenone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>2,3-Dimethyl-2-cyclopentenone.</strong></p>"
                    "<p>This diketone can enolize at either end, so two different five-membered "
                    "rings are possible. The NMR settles which one dominates:</p>"
                    "<ul>"
                    "<li><strong>Two methyl singlets</strong> means two CH<sub>3</sub> groups, "
                    "each with no neighboring hydrogens. An ethyl group would appear as a "
                    "triplet plus a quartet.</li>"
                    "<li><strong>No vinylic hydrogens</strong> means both alkene carbons are "
                    "fully substituted &mdash; so both methyls sit on the C=C.</li>"
                    "</ul>"
                    "<p>The minor product (choice B) is the 3-ethyl isomer, formed by enolizing "
                    "at the other end. Because every step of the aldol is reversible, the "
                    "mixture equilibrates toward the more stable, more highly substituted "
                    "conjugated enone &mdash; which is why the ratio favors it 9:1.</p>"
                ),
            },
            {
                "title": "The nucleophile in an acid-catalyzed aldol",
                "source": "McMurry 10e, Problem 23.55",
                "stem": ("<p>The aldol reaction is catalyzed by acid as well as by base.</p>"
                         "<p>Under <strong>acidic</strong> conditions, what is the reactive "
                         "nucleophile?</p>"),
                "choices": [
                    "The <strong>enol</strong> of one carbonyl partner, which attacks the "
                    "protonated carbonyl of the other",

                    "The enolate ion, which forms even in acid",

                    "Water, which adds to the carbonyl first",

                    "The protonated carbonyl compound itself",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The enol.</strong></p>"
                    "<p>Acid and base catalysis reach the same product by mirror-image routes, "
                    "and the difference is which activated species you can generate:</p>"
                    "<ul>"
                    "<li><strong>Base:</strong> hydroxide removes an &alpha; proton to give the "
                    "<em>enolate</em>, a strong anionic nucleophile, which attacks a neutral "
                    "carbonyl.</li>"
                    "<li><strong>Acid:</strong> no strong base is present, so no anion can form. "
                    "Instead the carbonyl is protonated and loses an &alpha; proton to give the "
                    "neutral <em>enol</em>. An enol is a much weaker nucleophile than an "
                    "enolate &mdash; but acid compensates by also protonating the other partner's "
                    "carbonyl, making it a much stronger electrophile.</li>"
                    "</ul>"
                    "<p>So acid activates <em>both</em> partners: weak nucleophile plus strong "
                    "electrophile. Loss of a proton from oxygen then gives the same &beta;-hydroxy "
                    "carbonyl product, which dehydrates readily under the acidic conditions.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_claisen",
        "zip_name": "CHEM8C_U26_Ch23_3_ClaisenSynthesis.zip",
        "title": "CHEM 8C U26 - Claisen Synthesis (Ch. 23)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "23.58, 23.59, 23.60.",
        "questions": [
            {
                "title": "Why some mixed Claisen reactions are useless",
                "source": "McMurry 10e, Problem 23.58(a)",
                "stem": ("<p>Ethyl acetate and ethyl propanoate are treated together with sodium "
                         "ethoxide.</p><p>Why is this a poor synthetic reaction?</p>"),
                "scheme": [mol("CC(=O)OCC"), PLUS, mol("CCC(=O)OCC"),
                           arrow(["1. NaOEt, EtOH", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Ethyl acetate and ethyl propanoate treated with sodium ethoxide, "
                               "then aqueous acid."),
                "choices": [
                    "Both esters have &alpha; hydrogens, so each can act as nucleophile or "
                    "electrophile &mdash; four products form in comparable amounts",

                    "Neither ester can form an enolate under these conditions",

                    "Sodium ethoxide is not a strong enough base for either ester",

                    "The Claisen condensation is thermodynamically unfavorable for both esters",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Four products, none of them dominant.</strong></p>"
                    "<p>A Claisen condensation pairs an ester enolate (nucleophile) with an "
                    "intact ester (electrophile). When <em>both</em> partners have &alpha; "
                    "hydrogens and comparable reactivity, either one can play either role. That "
                    "gives two self-condensation products and two mixed products &mdash; four "
                    "&beta;-keto esters in roughly equal amounts, a separation nightmare.</p>"
                    "<p>Mixed Claisen reactions are only practical when one partner has "
                    "<strong>no &alpha; hydrogens</strong> and can therefore serve only as the "
                    "electrophile. Ethyl formate, diethyl carbonate, diethyl oxalate, and ethyl "
                    "benzoate are the usual choices.</p>"
                ),
            },
            {
                "title": "A clean mixed Claisen with diethyl carbonate",
                "source": "McMurry 10e, Problem 23.58(c)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("O=C1CCCCC1"), PLUS, mol("CCOC(=O)OCC"),
                           arrow(["1. NaOEt, EtOH", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Cyclohexanone and diethyl carbonate treated with sodium ethoxide, "
                               "then aqueous acid."),
                "choices": [
                    "Ethyl 2-oxocyclohexanecarboxylate",
                    "2-(1-Hydroxycyclohexyl)cyclohexanone",
                    "Ethyl cyclohexanecarboxylate",
                    "2-Ethoxycyclohexanone",
                ],
                "choice_mols": [
                    ([mol("O=C1CCCCC1C(=O)OCC")], "Ethyl 2-oxocyclohexanecarboxylate"),
                    ([mol("OC1(CCCCC1)C1CCCCC1=O")], "2-(1-Hydroxycyclohexyl)cyclohexanone"),
                    ([mol("CCOC(=O)C1CCCCC1")], "Ethyl cyclohexanecarboxylate"),
                    ([mol("CCOC1CCCCC1=O")], "2-Ethoxycyclohexanone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A &beta;-keto ester.</strong></p>"
                    "<p>Diethyl carbonate, (EtO)<sub>2</sub>C=O, has <em>no</em> &alpha; "
                    "hydrogens, so it cannot enolize and can only be the electrophile. "
                    "Cyclohexanone supplies the enolate, which attacks the carbonate carbonyl; "
                    "the tetrahedral intermediate then expels ethoxide.</p>"
                    "<p>The result is a carbethoxy group installed on the carbon &alpha; to the "
                    "ketone &mdash; exactly the 1,3-dicarbonyl relationship that makes "
                    "&beta;-keto esters so useful for subsequent alkylation and decarboxylation. "
                    "Choice B is the aldol self-condensation product of cyclohexanone, which does "
                    "form to a small extent as a side reaction.</p>"
                ),
            },
            {
                "title": "An ester enolate meeting an aldehyde",
                "source": "McMurry 10e, Problem 23.58(d)",
                "stem": "<p>What is the major product of the reaction shown?</p>",
                "scheme": [mol("O=Cc1ccccc1"), PLUS, mol("CC(=O)OCC"),
                           arrow(["1. NaOEt, EtOH", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Benzaldehyde and ethyl acetate treated with sodium ethoxide, "
                               "then aqueous acid."),
                "choices": [
                    "Ethyl cinnamate",
                    "Ethyl acetoacetate",
                    "Ethyl 3-hydroxy-3-phenylpropanoate",
                    "Benzyl acetate",
                ],
                "choice_mols": [
                    ([mol("CCOC(=O)/C=C/c1ccccc1")], "Ethyl cinnamate"),
                    ([mol("CC(=O)CC(=O)OCC")], "Ethyl acetoacetate"),
                    ([mol("CCOC(=O)CC(O)c1ccccc1")], "Ethyl 3-hydroxy-3-phenylpropanoate"),
                    ([mol("CC(=O)OCc1ccccc1")], "Benzyl acetate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The mixed aldol condensation product wins.</strong></p>"
                    "<p>Two reactions compete here. Ethyl acetate can condense with itself "
                    "(a Claisen, giving ethyl acetoacetate), or its enolate can attack "
                    "benzaldehyde (a mixed aldol). The aldehyde wins: aldehyde carbonyls are "
                    "considerably more electrophilic than ester carbonyls, whose lone-pair "
                    "donation from the alkoxy oxygen makes them relatively unreactive.</p>"
                    "<p>The initial &beta;-hydroxy ester (choice C) then dehydrates, because the "
                    "resulting alkene is conjugated with both the ester and the benzene ring. "
                    "Note the distinction: a Claisen <em>substitutes</em> at the acyl carbon and "
                    "keeps the C=O; an aldol <em>adds</em> to the carbonyl and then eliminates "
                    "water.</p>"
                ),
            },
            {
                "title": "Why the order of addition matters",
                "source": "McMurry 10e, Problem 23.59",
                "stem": ("<p>In the mixed Claisen condensation of cyclopentanone with ethyl "
                         "formate, a much better yield is obtained by mixing the two carbonyl "
                         "compounds <em>first</em> and then adding base, rather than by treating "
                         "cyclopentanone with base and then adding ethyl formate.</p>"
                         "<p>Why?</p>"),
                "scheme": [mol("O=C1CCCC1"), PLUS, mol("O=COCC"),
                           arrow(["NaOEt"]), QMARK],
                "scheme_alt": "Cyclopentanone and ethyl formate with sodium ethoxide.",
                "choices": [
                    "Base plus cyclopentanone alone lets the ketone self-condense before the "
                    "ethyl formate is ever present to compete",

                    "Ethyl formate is destroyed by sodium ethoxide before it can react",

                    "Cyclopentanone is deprotonated only very slowly, so it must be given extra "
                    "time with the base",

                    "The mixed Claisen product decomposes if base is added last",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>It is a question of what the enolate meets first.</strong></p>"
                    "<p>Cyclopentanone is both the enolate source and, unavoidably, a good "
                    "electrophile. If you generate its enolate in a flask containing nothing but "
                    "more cyclopentanone, the only thing it can attack is another ketone molecule "
                    "&mdash; aldol self-condensation, and that material is lost before the ethyl "
                    "formate arrives.</p>"
                    "<p>Mixing both carbonyl partners before adding base means that every enolate "
                    "formed is surrounded by ethyl formate as well. Formate esters are "
                    "unhindered and reactive, so the desired mixed Claisen outcompetes "
                    "self-condensation. This is a general practical lesson: with a reactive "
                    "enolate, control what is available for it to react with at the moment it "
                    "is generated.</p>"
                ),
            },
            {
                "title": "Retro-Claisen cleavage",
                "source": "McMurry 10e, Problem 23.60",
                "stem": ("<p>Ethyl 2,2-dimethylacetoacetate reacts instantly at room temperature "
                         "with ethoxide ion, cleaving into two esters.</p>"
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
                    "collapses by expelling the fragment that makes the more stable anion "
                    "&mdash; here, the ester enolate of ethyl 2-methylpropanoate. The carbon that "
                    "held the ketone leaves as ethyl acetate; protonation by ethanol finishes "
                    "the other piece.</p>"
                    "<p>Why is this one so fast? Its &alpha; carbon is fully substituted, so "
                    "there is <strong>no acidic hydrogen between the two carbonyls</strong>. "
                    "Ordinary ethyl acetoacetate simply gets deprotonated by ethoxide instead, "
                    "and the resulting stabilized anion is unreactive toward further nucleophilic "
                    "attack &mdash; which is why it needs over 150&nbsp;&deg;C to cleave.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_michael",
        "zip_name": "CHEM8C_U26_Ch23_4_MichaelSynthesis.zip",
        "title": "CHEM 8C U26 - Michael Synthesis (Ch. 23)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "23.62, 23.63, 23.64, 23.65.",
        "questions": [
            {
                "title": "Conjugate versus direct addition",
                "source": "McMurry 10e, Problem 23.62(f)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("C[N+](=O)[O-]"), PLUS, mol("O=C1C=CCCC1"),
                           arrow(["1. NaOEt, EtOH", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Nitromethane and 2-cyclohexenone treated with sodium ethoxide, "
                               "then aqueous acid."),
                "choices": [
                    "3-(Nitromethyl)cyclohexanone",
                    "2-(Nitromethyl)cyclohexanone",
                    "1-(Nitromethyl)-2-cyclohexen-1-ol",
                    "2-(Nitromethylene)cyclohexanone",
                ],
                "choice_mols": [
                    ([mol("O=C1CCCC(C[N+](=O)[O-])C1")], "3-(Nitromethyl)cyclohexanone"),
                    ([mol("O=C1CCCCC1C[N+](=O)[O-]")], "2-(Nitromethyl)cyclohexanone"),
                    ([mol("OC1(C[N+](=O)[O-])C=CCCC1")],
                     "1-(Nitromethyl)-2-cyclohexen-1-ol"),
                    ([mol("O=C1CCCCC1=C[N+](=O)[O-]")], "2-(Nitromethylene)cyclohexanone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>1,4-addition at the &beta; carbon.</strong></p>"
                    "<p>A Michael reaction is a conjugate addition: a stabilized enolate adds to "
                    "the C=C of an &alpha;,&beta;-unsaturated carbonyl rather than to its C=O. "
                    "Nitromethane is the donor here &mdash; its C&ndash;H has "
                    "pK<sub>a</sub> &asymp; 10 because the nitro group is powerfully "
                    "electron-withdrawing, so ethoxide deprotonates it easily.</p>"
                    "<p>The new bond forms at the &beta; carbon (C3), because that is where the "
                    "electrophilic character of a conjugated enone resides &mdash; resonance puts "
                    "a partial positive charge there as well as on the carbonyl carbon. "
                    "Tautomerization then restores the ketone, giving a "
                    "<strong>1,5-dicarbonyl-type</strong> relationship between the nitro group "
                    "and the C=O. Highly stabilized (soft) nucleophiles like this one favor 1,4- "
                    "over 1,2-addition; choice C is the 1,2-adduct you would get from a Grignard "
                    "reagent instead.</p>"
                ),
            },
            {
                "title": "Identifying the Michael donor and acceptor",
                "source": "McMurry 10e, Problem 23.62(b)",
                "stem": ("<p>2,6-Heptanedione can be made by a Michael reaction followed by "
                         "hydrolysis and decarboxylation.</p>"
                         "<p>Which donor/acceptor pair would you use?</p>"),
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
                    "<p>When a Michael product has been decarboxylated, the original donor is "
                    "harder to spot &mdash; you have to put the CO<sub>2</sub>Et back. Work "
                    "backwards: 2,6-heptanedione is CH<sub>3</sub>CO&ndash;CH<sub>2</sub>"
                    "CH<sub>2</sub>CH<sub>2</sub>&ndash;COCH<sub>3</sub>. Break the chain three "
                    "carbons from one ketone (a Michael addition always installs a "
                    "three-carbon-spaced, 1,5-dicarbonyl relationship).</p>"
                    "<p>One fragment is the acetoacetate unit, whose ester survives the addition "
                    "and is then removed by hydrolysis and decarboxylation; the other is "
                    "3-buten-2-one, the acceptor. Acetone (choice B) would work in principle but "
                    "its pK<sub>a</sub> of ~19 is too high for ethoxide to give a useful enolate "
                    "concentration &mdash; that is exactly why &beta;-keto esters are used as "
                    "donors and the extra ester is discarded afterward.</p>"
                ),
            },
            {
                "title": "The Robinson annulation",
                "source": "McMurry 10e, Problem 23.63",
                "stem": ("<p>The Wieland&ndash;Miescher ketone, a steroid-synthesis building "
                         "block, is prepared from 2-methyl-1,3-cyclohexanedione by a Robinson "
                         "annulation.</p><p>What is the required Michael acceptor?</p>"),
                "scheme": [mol("CC1C(=O)CCCC1=O"), PLUS, QMARK,
                           arrow(["1. NaOEt", "2. heat"]),
                           mol("CC12CCC(=O)C=C1CCCC2=O")],
                "scheme_alt": ("2-Methyl-1,3-cyclohexanedione plus an unknown acceptor giving the "
                               "Wieland-Miescher ketone."),
                "choices": [
                    "3-Buten-2-one (methyl vinyl ketone)",
                    "Acrolein (2-propenal)",
                    "Ethyl acrylate",
                    "2-Cyclohexenone",
                ],
                "choice_mols": [
                    ([mol("CC(=O)C=C")], "3-Buten-2-one, methyl vinyl ketone"),
                    ([mol("C=CC=O")], "Acrolein"),
                    ([mol("CCOC(=O)C=C")], "Ethyl acrylate"),
                    ([mol("O=C1C=CCCC1")], "2-Cyclohexenone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Methyl vinyl ketone.</strong></p>"
                    "<p>A Robinson annulation is two reactions in sequence, and it builds a new "
                    "six-membered ring:</p>"
                    "<ol>"
                    "<li><strong>Michael addition.</strong> The doubly stabilized enolate of the "
                    "1,3-diketone adds 1,4 to the enone, attaching a four-carbon chain.</li>"
                    "<li><strong>Intramolecular aldol condensation.</strong> On warming with "
                    "base, an enolate formed from the newly delivered methyl ketone closes onto "
                    "a ring carbonyl, and dehydration gives the conjugated enone.</li>"
                    "</ol>"
                    "<p>Counting carbons tells you the acceptor: the new ring needs four carbons "
                    "from the Michael acceptor plus two from the diketone. MVK supplies exactly "
                    "four, with its methyl group positioned to become the aldol nucleophile. "
                    "Acrolein has only three carbons, and ethyl acrylate's ester cannot serve as "
                    "the ketone needed for ring closure.</p>"
                ),
            },
            {
                "title": "Why use an enamine instead of an enolate",
                "source": "McMurry 10e, Problem 23.64",
                "stem": ("<p>Cyclohexenones can be built by adding the pyrrolidine "
                         "<strong>enamine</strong> of a ketone to an enone, then hydrolyzing and "
                         "treating with base &mdash; the Stork enamine route.</p>"
                         "<p>Why use the enamine rather than simply making the ketone's enolate "
                         "with NaOH?</p>"),
                "scheme": [mol("C1CCN(C1)C1=CCCCC1"), PLUS, mol("CC(=O)C=C"),
                           arrow(["1. H_3O^+", "2. ‾OH, heat"]),
                           mol("O=C1CCC2CCCCC2=C1")],
                "scheme_alt": ("The pyrrolidine enamine of cyclohexanone adding to methyl vinyl "
                               "ketone, then hydrolysis and base, giving a bicyclic enone."),
                "choices": [
                    "The enamine is a neutral, moderated nucleophile that adds cleanly 1,4 "
                    "without self-condensing or over-reacting",

                    "Enamines are far stronger bases than enolate ions",

                    "Cyclohexanone has no &alpha; hydrogens, so no enolate is possible",

                    "Enamines react through nitrogen, which gives the desired product directly",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Control.</strong></p>"
                    "<p>Making the enolate of cyclohexanone with hydroxide creates an anion "
                    "surrounded by unreacted cyclohexanone, so aldol self-condensation competes "
                    "immediately. The enolate is also reactive enough to add more than once.</p>"
                    "<p>An enamine sidesteps both problems. It is <em>neutral</em>, yet still "
                    "nucleophilic at the &alpha; carbon because the nitrogen lone pair is "
                    "delocalized into the C=C. That makes it reactive enough for a clean "
                    "conjugate addition to the enone but not reactive enough to attack another "
                    "ketone. After the Michael step, hydrolysis with aqueous acid regenerates the "
                    "ketone, and base then closes the ring by an intramolecular aldol "
                    "condensation.</p>"
                    "<p>The overall sequence is a Robinson annulation performed under mild, "
                    "controlled conditions &mdash; the enamine acts as a tamed enolate "
                    "equivalent.</p>"
                ),
            },
            {
                "title": "Choosing the acceptor for a substituted annulation",
                "source": "McMurry 10e, Problem 23.65(a)",
                "stem": ("<p>The bicyclic enone shown is to be made from cyclohexanone via its "
                         "pyrrolidine enamine, followed by hydrolysis and an intramolecular aldol "
                         "condensation.</p><p>Which Michael acceptor is required?</p>"),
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
                    "<p>The clue is the extra methyl group sitting on the alkene carbon next to "
                    "the new carbonyl. Trace where each carbon comes from in a Robinson "
                    "annulation:</p>"
                    "<ul>"
                    "<li>The acceptor's vinyl carbons become the CH<sub>2</sub>CH<sub>2</sub> "
                    "link created by the Michael addition.</li>"
                    "<li>The acceptor's own carbonyl becomes the new ring's ketone.</li>"
                    "<li>The carbon on the far side of that carbonyl must supply the enolate for "
                    "the ring-closing aldol.</li>"
                    "</ul>"
                    "<p>With methyl vinyl ketone that last carbon is a CH<sub>3</sub>, which "
                    "becomes an unsubstituted ring carbon. With ethyl vinyl ketone it is a "
                    "CH<sub>2</sub> bearing a methyl, and that methyl survives as the substituent "
                    "you see on the product's alkene carbon. Same skeleton, one extra "
                    "carbon &mdash; placed exactly where the target needs it.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch23.md",
              preview_name="PREVIEW_U26_Ch23.html",
              heading="CHEM 8C U26 — Chapter 23 question banks")
