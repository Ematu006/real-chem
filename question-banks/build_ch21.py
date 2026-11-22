#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 21 question banks (McMurry/OpenStax Organic
Chemistry 10e) -- Carboxylic Acid Derivatives: Nucleophilic Acyl Substitution.

Question data only; packaging lives in qtipack.py. Run this file to rebuild
the zips, the review sheet, and the preview page.

    python3 build_ch21.py

Drawn from assigned problems 21.34, 21.39, 21.44, 21.48, 21.50, 21.51,
21.53, 21.54, 21.55, 21.58.
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch21")


# --------------------------------------------------------------------------
# Question data
# --------------------------------------------------------------------------

BANKS = [
    {
        "id": "bank_nas_mechanism",
        "zip_name": "CHEM8C_U26_Ch21_1_NAS_Mechanism.zip",
        "title": "CHEM 8C U26 - Nucleophilic Acyl Substitution: Mechanism and Reactivity (Ch. 21)",
        "description": "Multiple-choice items derived from McMurry 10e assigned "
                       "problems 21.39, 21.44, 21.54, 21.55, 21.58.",
        "questions": [
            {
                "title": "Acid-catalyzed transesterification",
                "source": "McMurry 10e, Problem 21.58",
                "stem": ("<p>Ethyl benzoate is heated in methanol containing a small amount "
                         "of HCl.</p><p>What is the major organic product?</p>"),
                "scheme": [mol("CCOC(=O)c1ccccc1"), PLUS, txt("CH_3OH"),
                           arrow(["HCl (cat.)"]), QMARK],
                "scheme_alt": ("Ethyl benzoate heated with methanol and catalytic hydrogen "
                               "chloride, giving an unknown product."),
                "choices": [
                    "Methyl benzoate",
                    "Benzoic acid",
                    "Benzaldehyde",
                    "No reaction; ethyl benzoate is recovered",
                ],
                "choice_mols": [
                    ([mol("COC(=O)c1ccccc1")], "Methyl benzoate"),
                    ([mol("OC(=O)c1ccccc1")], "Benzoic acid"),
                    ([mol("O=Cc1ccccc1")], "Benzaldehyde"),
                    ([mol("CCOC(=O)c1ccccc1")], "Ethyl benzoate, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Methyl benzoate</strong>, by transesterification.</p>"
                    "<p>The five steps are: (1) protonation of the carbonyl oxygen, "
                    "(2) addition of methanol to the activated carbonyl, (3) proton transfer, "
                    "(4) loss of ethanol from the tetrahedral intermediate, and "
                    "(5) deprotonation.</p>"
                    "<p>This is an ordinary nucleophilic acyl substitution in which one alkoxide "
                    "replaces another, so the equilibrium constant is near 1. The reaction is "
                    "driven to the methyl ester only because methanol is present in large "
                    "excess as the solvent &mdash; a point worth remembering, since it is the same "
                    "principle used in reverse to hydrolyze esters in excess water.</p>"
                ),
            },
            {
                "title": "Anhydride plus ammonia: cyclic imide formation",
                "source": "McMurry 10e, Problem 21.39",
                "stem": ("<p>Succinic anhydride is heated with ammonium chloride at "
                         "200&nbsp;&deg;C.</p><p>What is the product?</p>"),
                "scheme": [mol("O=C1CCC(=O)O1"), PLUS, txt("NH_4Cl"),
                           arrow(["200 °C"]), QMARK],
                "scheme_alt": ("Succinic anhydride heated with ammonium chloride at 200 degrees "
                               "Celsius, giving an unknown product."),
                "choices": [
                    "Succinimide (a cyclic imide)",
                    "Succinamic acid (4-amino-4-oxobutanoic acid)",
                    "Succinic acid",
                    "Succinamide (the diamide)",
                ],
                "choice_mols": [
                    ([mol("O=C1CCC(=O)N1")], "Succinimide, a five-membered cyclic imide"),
                    ([mol("NC(=O)CCC(=O)O")], "Succinamic acid"),
                    ([mol("OC(=O)CCC(=O)O")], "Succinic acid"),
                    ([mol("NC(=O)CCC(=O)N")], "Succinamide, the diamide"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Succinimide.</strong></p>"
                    "<p>Ammonia first opens the anhydride by ordinary nucleophilic acyl "
                    "substitution, giving succinamic acid &mdash; an amide at one end, a carboxylic "
                    "acid at the other. That intermediate then closes onto the remaining "
                    "carbonyl and loses water to form the five-membered imide.</p>"
                    "<p><strong>Why 200&nbsp;&deg;C is needed:</strong> the second ring-closing "
                    "step is the hard one. The amide nitrogen is a poor nucleophile because its "
                    "lone pair is delocalized into its own carbonyl, and the carboxylic acid "
                    "carbonyl it must attack is itself unreactive toward nucleophilic acyl "
                    "substitution (&ndash;OH is a bad leaving group). The first step alone would "
                    "proceed near room temperature.</p>"
                ),
            },
            {
                "title": "Steric effects on saponification rate",
                "source": "McMurry 10e, Problem 21.54",
                "stem": ("<p>Which of these acetate esters is <strong>saponified fastest</strong> "
                         "by aqueous NaOH?</p>"),
                "choices": [
                    "Methyl acetate",
                    "Ethyl acetate",
                    "Isopropyl acetate",
                    "<em>tert</em>-Butyl acetate",
                ],
                "choice_mols": [
                    ([mol("COC(C)=O")], "Methyl acetate"),
                    ([mol("CCOC(C)=O")], "Ethyl acetate"),
                    ([mol("CC(C)OC(C)=O")], "Isopropyl acetate"),
                    ([mol("CC(C)(C)OC(C)=O")], "tert-Butyl acetate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p>The observed order is methyl &gt; ethyl &gt; isopropyl &gt; "
                    "<em>tert</em>-butyl &mdash; <strong>less branching, faster saponification</strong>.</p>"
                    "<p>Saponification begins with hydroxide adding to the carbonyl carbon, "
                    "converting a flat sp<sup>2</sup> center into a crowded sp<sup>3</sup> "
                    "tetrahedral intermediate. Anything that increases congestion around that "
                    "carbon raises the barrier, so bulkier groups react more slowly.</p>"
                    "<p>Note that here the branching is in the <em>alkyl</em> (alkoxy) portion, "
                    "one atom further from the site of attack than branching in the acyl portion "
                    "would be. The effect is therefore weaker than acyl branching &mdash; but as "
                    "the data show, still clearly significant.</p>"
                ),
            },
            {
                "title": "Why Fischer esterification fails on a hindered acid",
                "source": "McMurry 10e, Problem 21.55",
                "stem": ("<p>Attempted Fischer esterification of 2,4,6-trimethylbenzoic acid with "
                         "methanol and HCl gives <strong>no ester</strong>; the acid is recovered "
                         "unchanged.</p><p>What is the best explanation?</p>"),
                "scheme": [mol("OC(=O)c1c(C)cc(C)cc1C"), PLUS, txt("CH_3OH"),
                           arrow(["HCl"]), txt("no ester", 16)],
                "scheme_alt": ("2,4,6-Trimethylbenzoic acid treated with methanol and hydrogen "
                               "chloride, giving no ester."),
                "choices": [
                    "The two <em>ortho</em> methyl groups sterically block nucleophilic addition "
                    "to the carbonyl carbon",

                    "The carboxylic acid is too weakly basic to be protonated by HCl",

                    "The three methyl groups deactivate the ring toward electrophilic aromatic "
                    "substitution",

                    "Methanol is too weak a nucleophile to react with any carboxylic acid",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Steric blocking by the two <em>ortho</em> methyls.</strong></p>"
                    "<p>Fischer esterification requires methanol to add to the protonated "
                    "carbonyl, converting a planar sp<sup>2</sup> carbon into a tetrahedral "
                    "sp<sup>3</sup> one. The flanking methyl groups at C2 and C6 sit directly "
                    "over the trajectory the nucleophile must take, so that tetrahedral "
                    "intermediate cannot form at a useful rate.</p>"
                    "<p><strong>What does work:</strong> deprotonate the acid with NaOH and treat "
                    "the carboxylate with CH<sub>3</sub>I. That is an S<sub>N</sub>2 reaction at "
                    "the methyl carbon of the iodide &mdash; far from the hindered ring &mdash; so "
                    "the crowding never matters. Alternatively, form the acid chloride and treat "
                    "it with methanol and pyridine.</p>"
                ),
            },
            {
                "title": "An unusual leaving group in the iodoform reaction",
                "source": "McMurry 10e, Problem 21.44",
                "stem": ("<p>In the iodoform reaction, a triiodomethyl ketone reacts with aqueous "
                         "NaOH to give a carboxylate and iodoform (CHI<sub>3</sub>). Hydroxide "
                         "adds to the ketone carbonyl to give a tetrahedral intermediate.</p>"
                         "<p>Which species is expelled when that intermediate collapses?</p>"),
                "scheme": [mol("O=C(c1ccccc1)C(I)(I)I"), arrow(["NaOH", "H_2O"]),
                           mol("[O-]C(=O)c1ccccc1"), PLUS, mol("C(I)(I)I")],
                "scheme_alt": ("Phenyl triiodomethyl ketone reacting with aqueous sodium "
                               "hydroxide to give benzoate ion and iodoform."),
                "choices": [
                    "The triiodomethyl carbanion, <sup>&minus;</sup>CI<sub>3</sub>",
                    "Iodide, I<sup>&minus;</sup>",
                    "Hydroxide, <sup>&minus;</sup>OH",
                    "The benzoyl anion, C<sub>6</sub>H<sub>5</sub>CO<sup>&minus;</sup>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong><sup>&minus;</sup>CI<sub>3</sub></strong> leaves.</p>"
                    "<p>This is an ordinary addition&ndash;elimination sequence: hydroxide adds, "
                    "then the tetrahedral intermediate expels the group that gives the more "
                    "stable anion. Normally a carbanion is a terrible leaving group, which is "
                    "exactly why ketones do <em>not</em> undergo nucleophilic acyl substitution.</p>"
                    "<p>Here the three highly electronegative iodine atoms withdraw electron "
                    "density inductively and stabilize the resulting carbanion enough to make it "
                    "viable. A final acid&ndash;base step &mdash; <sup>&minus;</sup>CI<sub>3</sub> "
                    "takes the acidic proton from the carboxylic acid &mdash; delivers benzoate "
                    "plus CHI<sub>3</sub>.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_derivative_reactions",
        "zip_name": "CHEM8C_U26_Ch21_2_Reactions.zip",
        "title": "CHEM 8C U26 - Acid Derivatives: Reactions and Synthesis (Ch. 21)",
        "description": "Multiple-choice items derived from McMurry 10e assigned "
                       "problems 21.34, 21.48, 21.50, 21.51, 21.53.",
        "questions": [
            {
                "title": "Acid chloride plus a diorganocopper reagent",
                "source": "McMurry 10e, Problem 21.48(a)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CCC(=O)Cl"), arrow(["(C_6H_5)_2CuLi", "ether"]), QMARK],
                "scheme_alt": ("Propanoyl chloride treated with lithium diphenylcuprate in "
                               "ether, giving an unknown product."),
                "choices": [
                    "1-Phenyl-1-propanone (propiophenone)",
                    "1-Phenyl-1-propanol",
                    "2-Phenyl-2-butanol",
                    "Propanoic acid",
                ],
                "choice_mols": [
                    ([mol("CCC(=O)c1ccccc1")], "1-Phenyl-1-propanone, propiophenone"),
                    ([mol("CCC(O)c1ccccc1")], "1-Phenyl-1-propanol"),
                    ([mol("CCC(C)(O)c1ccccc1")], "2-Phenyl-2-butanol"),
                    ([mol("CCC(=O)O")], "Propanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A ketone.</strong></p>"
                    "<p>Lithium diorganocopper (Gilman) reagents are much less reactive than "
                    "Grignard or organolithium reagents. They substitute the chloride of an acid "
                    "chloride to give a ketone and then <em>stop</em> &mdash; the ketone product "
                    "survives because the cuprate is not nucleophilic enough to attack it.</p>"
                    "<p>That selectivity is the whole point of the reagent. Treating the same acid "
                    "chloride with C<sub>6</sub>H<sub>5</sub>MgBr would give the tertiary alcohol "
                    "from two successive additions. Compare the other reagents in this problem: "
                    "LiAlH<sub>4</sub> gives 1-propanol, CH<sub>3</sub>MgBr gives "
                    "2-methyl-2-butanol, and H<sub>3</sub>O<sup>+</sup> gives propanoic acid.</p>"
                ),
            },
            {
                "title": "Grignard addition to a strained lactone",
                "source": "McMurry 10e, Problem 21.34(b)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("O=C1CCO1"), PLUS, txt("2 CH_3CH_2MgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("beta-Propiolactone treated with two equivalents of "
                               "ethylmagnesium bromide, then aqueous acid."),
                "choices": [
                    "3-Ethyl-1,3-pentanediol",
                    "1-Hydroxy-3-pentanone",
                    "3-Ethyl-3-pentanol",
                    "3-Pentanol",
                ],
                "choice_mols": [
                    ([mol("OCCC(O)(CC)CC")], "3-Ethylpentane-1,3-diol"),
                    ([mol("OCCC(=O)CC")], "1-Hydroxy-3-pentanone"),
                    ([mol("CCC(O)(CC)CC")], "3-Ethyl-3-pentanol"),
                    ([mol("CCC(O)CC")], "3-Pentanol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A 1,3-diol.</strong></p>"
                    "<p>A lactone is just a cyclic ester, so it reacts with Grignard reagents the "
                    "same way an open-chain ester does &mdash; twice. The first equivalent adds to "
                    "the acyl carbon and the tetrahedral intermediate collapses by expelling the "
                    "alkoxide leaving group. Because that alkoxide is part of the ring, it does "
                    "not float away: ring-opening leaves it tethered to the same molecule, "
                    "destined to become a primary alcohol on workup.</p>"
                    "<p>The ketone produced is still electrophilic, so the second equivalent adds "
                    "to give a tertiary alkoxide. Aqueous acid then protonates both oxygens, "
                    "giving 3-ethylpentane-1,3-diol. Stopping at 1-hydroxy-3-pentanone would "
                    "require the ketone to be unreactive, which it is not.</p>"
                ),
            },
            {
                "title": "Partial reduction of an ester with DIBAH",
                "source": "McMurry 10e, Problem 21.53(b)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("COC(=O)CCC(C)C"), arrow(["1. DIBAH", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Methyl 4-methylpentanoate treated with DIBAH, then aqueous "
                               "acid, giving an unknown product."),
                "choices": [
                    "4-Methylpentanal",
                    "4-Methyl-1-pentanol",
                    "4-Methylpentanoic acid",
                    "4-Methyl-2-pentanone",
                ],
                "choice_mols": [
                    ([mol("O=CCCC(C)C")], "4-Methylpentanal"),
                    ([mol("OCCCC(C)C")], "4-Methyl-1-pentanol"),
                    ([mol("OC(=O)CCC(C)C")], "4-Methylpentanoic acid"),
                    ([mol("CC(=O)CC(C)C")], "4-Methyl-2-pentanone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aldehyde.</strong></p>"
                    "<p>Diisobutylaluminum hydride (DIBAH) delivers a single hydride to the ester "
                    "carbonyl. Run at low temperature (typically &minus;78&nbsp;&deg;C), the "
                    "tetrahedral intermediate is stable and does not collapse until aqueous "
                    "workup, so methoxide is lost only at the end &mdash; and the aldehyde is "
                    "never exposed to more hydride.</p>"
                    "<p>This is the standard way to stop an ester at the aldehyde stage. "
                    "LiAlH<sub>4</sub>, by contrast, reduces straight through to the primary "
                    "alcohol (choice B), because the aldehyde formed in situ is more reactive "
                    "than the ester it came from.</p>"
                ),
            },
            {
                "title": "Reduction of an amide",
                "source": "McMurry 10e, Problem 21.50(b)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CCC(=O)N"), arrow(["1. LiAlH_4", "2. H_2O"]), QMARK],
                "scheme_alt": ("Propanamide treated with lithium aluminum hydride, then water, "
                               "giving an unknown product."),
                "choices": [
                    "Propylamine",
                    "1-Propanol",
                    "Propanoic acid",
                    "Propanal",
                ],
                "choice_mols": [
                    ([mol("CCCN")], "Propylamine"),
                    ([mol("CCCO")], "1-Propanol"),
                    ([mol("CCC(=O)O")], "Propanoic acid"),
                    ([mol("CCC=O")], "Propanal"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An amine, not an alcohol.</strong></p>"
                    "<p>Amides are the one carboxylic acid derivative whose LiAlH<sub>4</sub> "
                    "reduction does <em>not</em> cleave the C&ndash;X bond. Hydride adds, and the "
                    "resulting alkoxide expels oxygen (as an aluminum alkoxide) rather than "
                    "nitrogen, because <sup>&minus;</sup>NH<sub>2</sub> is the far worse leaving "
                    "group. That gives an iminium ion, which a second hydride reduces to the "
                    "amine.</p>"
                    "<p>Net result: the C=O becomes CH<sub>2</sub> and the C&ndash;N bond survives "
                    "&mdash; the standard amide-to-amine conversion. Contrast esters and acid "
                    "chlorides, which give primary alcohols. Note also that propanamide is inert "
                    "to cuprates, alcohols, amines, and carboxylates; CH<sub>3</sub>MgBr merely "
                    "deprotonates the N&ndash;H to release methane.</p>"
                ),
            },
            {
                "title": "Excess Grignard reagent with a carbonate diester",
                "source": "McMurry 10e, Problem 21.51",
                "stem": ("<p>Dimethyl carbonate, CH<sub>3</sub>OCO<sub>2</sub>CH<sub>3</sub>, is "
                         "treated with an excess of phenylmagnesium bromide, then with aqueous "
                         "acid.</p><p>What is the product?</p>"),
                "scheme": [mol("COC(=O)OC"), PLUS, txt("excess C_6H_5MgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": ("Dimethyl carbonate treated with excess phenylmagnesium bromide, "
                               "then aqueous acid, giving an unknown product."),
                "choice_mol_size": (250, 210),
                "choices": [
                    "Triphenylmethanol",
                    "Benzophenone",
                    "Diphenylmethanol",
                    "Methyl benzoate",
                ],
                "choice_mols": [
                    ([mol("OC(c1ccccc1)(c1ccccc1)c1ccccc1")], "Triphenylmethanol"),
                    ([mol("O=C(c1ccccc1)c1ccccc1")], "Benzophenone"),
                    ([mol("OC(c1ccccc1)c1ccccc1")], "Diphenylmethanol"),
                    ([mol("COC(=O)c1ccccc1")], "Methyl benzoate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Triphenylmethanol.</strong></p>"
                    "<p>Dimethyl carbonate is a <em>diester</em> &mdash; one carbonyl carbon "
                    "carrying two OCH<sub>3</sub> leaving groups &mdash; so it can accept three "
                    "phenyl groups in all:</p>"
                    "<ol>"
                    "<li>Addition of PhMgBr, then elimination of "
                    "<sup>&minus;</sup>OCH<sub>3</sub>, gives methyl benzoate.</li>"
                    "<li>Addition of a second PhMgBr, then elimination of the second "
                    "<sup>&minus;</sup>OCH<sub>3</sub>, gives benzophenone.</li>"
                    "<li>Addition of a third PhMgBr to that ketone gives an alkoxide, which is "
                    "protonated on workup.</li>"
                    "</ol>"
                    "<p>Three additions, two eliminations, one protonation. Methyl benzoate and "
                    "benzophenone are both genuine intermediates, but neither survives when the "
                    "Grignard reagent is in excess.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch21.md",
              preview_name="PREVIEW_U26_Ch21.html",
              heading="CHEM 8C U26 — Chapter 21 question banks")
