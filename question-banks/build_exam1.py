#!/usr/bin/env python3
"""
CHEM 8C -- Exam_1_general question bank.

Four instructor-specified items, not tied to a textbook problem set:
  1. Frontier molecular orbital theory: HOMO -> nucleophile, LUMO -> electrophile
  2. Ranking relative acidity across four proton types
  3. Basic transesterification
  4. Carboxylic acid -> acid chloride (SOCl2)

Question data only; packaging lives in qtipack.py.

    python3 build_exam1.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "Exam_1_general")


BANKS = [
    {
        "id": "bank_exam1_general",
        "zip_name": "CHEM8C_Exam_1_general.zip",
        "title": "Exam_1_general",
        "description": "Four general items: frontier molecular orbital theory, relative "
                       "acidity ranking, transesterification, and acid chloride formation.",
        "questions": [
            {
                "title": "Frontier molecular orbital analysis of a polar reaction",
                "source": "Exam 1 -- FMO theory",
                "stem": (
                    "<p>Fragment molecular orbital (FMO) theory treats a polar reaction as the "
                    "interaction of one <strong>filled</strong> orbital on one reactant with one "
                    "<strong>empty</strong> orbital on the other.</p>"
                    "<p>A nucleophile reacts with an electrophile. Which statement correctly "
                    "describes the controlling orbital interaction and where the new bond "
                    "forms?</p>"
                ),
                "choices": [
                    "The <strong>nucleophile</strong> donates electron density from its "
                    "<strong>HOMO</strong> into the <strong>LUMO</strong> of the "
                    "<strong>electrophile</strong>; bonding is best at the atoms where those two "
                    "orbitals have their <em>largest</em> lobes",

                    "The <strong>nucleophile</strong> accepts electron density into its "
                    "<strong>LUMO</strong> from the <strong>HOMO</strong> of the "
                    "<strong>electrophile</strong>; bonding is best at the atoms where those two "
                    "orbitals have their <em>largest</em> lobes",

                    "The <strong>nucleophile</strong> donates from its <strong>HOMO</strong> into "
                    "the <strong>LUMO</strong> of the <strong>electrophile</strong>, but bonding "
                    "is best where the lobes are <em>smallest</em>, which minimizes electron "
                    "repulsion",

                    "Both reactants interact through their <strong>HOMOs</strong>, because "
                    "overlap of two filled orbitals is strongly stabilizing",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Nucleophile HOMO &rarr; electrophile LUMO, largest lobe to "
                    "largest lobe.</strong></p>"
                    "<p><em>Which orbital belongs to which reactant.</em> A nucleophile is by "
                    "definition an electron <em>donor</em>, so the electrons it donates must come "
                    "from a filled orbital &mdash; and the most reactive filled orbital is the "
                    "highest occupied one, the <strong>HOMO</strong>. An electrophile is an "
                    "electron <em>acceptor</em>, so it must receive that density into an empty "
                    "orbital &mdash; the lowest unoccupied one, the <strong>LUMO</strong>. "
                    "Getting this mapping backwards (choice B) reverses the roles of the two "
                    "reactants entirely.</p>"
                    "<p><em>Why HOMO&ndash;LUMO and not HOMO&ndash;HOMO.</em> Two filled orbitals "
                    "overlapping produce a filled bonding <em>and</em> a filled antibonding "
                    "combination. The antibonding one is raised more than the bonding one is "
                    "lowered, so filled&ndash;filled overlap is net "
                    "<strong>destabilizing</strong> &mdash; this is steric repulsion in orbital "
                    "language, and it rules out choice D. Only a filled&ndash;empty interaction "
                    "puts electrons into a bonding combination with nothing in the antibonding "
                    "one.</p>"
                    "<p><em>Where the bond forms.</em> The stabilization from a "
                    "HOMO&ndash;LUMO interaction scales with the overlap integral, which is "
                    "largest when the two orbitals meet where each has its biggest atomic-orbital "
                    "coefficient. So the reaction occurs at the atom carrying the largest lobe of "
                    "the nucleophile's HOMO and the atom carrying the largest lobe of the "
                    "electrophile's LUMO &mdash; not the smallest (choice C).</p>"
                    "<p>Worked example: for a ketone the LUMO is the C=O &pi;*, whose larger lobe "
                    "sits on <strong>carbon</strong>, not oxygen. That is precisely why "
                    "nucleophiles attack the carbonyl carbon. A smaller HOMO&ndash;LUMO gap also "
                    "means a stronger interaction, which is why soft, high-HOMO nucleophiles are "
                    "so reactive toward soft, low-LUMO electrophiles.</p>"
                ),
            },
            {
                "title": "Ranking relative acidity",
                "source": "Exam 1 -- relative acidity",
                "stem": (
                    "<p>Consider these four protons:</p>"
                    "<ul>"
                    "<li><strong>A</strong> &mdash; the O&ndash;H of ethanol</li>"
                    "<li><strong>B</strong> &mdash; an &alpha; C&ndash;H of acetone</li>"
                    "<li><strong>C</strong> &mdash; the central (C3) C&ndash;H of "
                    "2,4-pentanedione</li>"
                    "<li><strong>D</strong> &mdash; the O&ndash;H of acetic acid</li>"
                    "</ul>"
                    "<p>Rank them from <strong>most acidic to least acidic</strong>.</p>"
                ),
                "scheme_mol_size": (150, 135),
                "scheme": [txt("A", 17), mol("CCO"),
                           txt("B", 17), mol("CC(C)=O"),
                           txt("C", 17), mol("CC(=O)CC(C)=O"),
                           txt("D", 17), mol("CC(=O)O")],
                "scheme_alt": ("A, ethanol; B, acetone; C, 2,4-pentanedione; D, acetic acid."),
                "choices": [
                    "D &gt; C &gt; A &gt; B",
                    "D &gt; C &gt; B &gt; A",
                    "C &gt; D &gt; A &gt; B",
                    "D &gt; A &gt; C &gt; B",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>D &gt; C &gt; A &gt; B</strong> &mdash; approximate "
                    "pK<sub>a</sub> values 5, 9, 16, 20.</p>"
                    "<p>Acidity is decided by how well the <em>conjugate base</em> is stabilized. "
                    "Take them in order:</p>"
                    "<ul>"
                    "<li><strong>D, acetic acid (pK<sub>a</sub> &asymp; 4.8).</strong> The "
                    "carboxylate charge is delocalized over two <em>equivalent</em> oxygens by "
                    "resonance, and oxygen is electronegative. Strongest acid here.</li>"
                    "<li><strong>C, 2,4-pentanedione C3&ndash;H (pK<sub>a</sub> &asymp; 9).</strong> "
                    "This carbon sits between two carbonyls, so its enolate delocalizes onto "
                    "<em>two</em> oxygens. Remarkably acidic for a C&ndash;H &mdash; about ten "
                    "orders of magnitude more than an ordinary ketone, and acidic enough that "
                    "alkoxide bases deprotonate it completely.</li>"
                    "<li><strong>A, ethanol O&ndash;H (pK<sub>a</sub> &asymp; 16).</strong> "
                    "Ethoxide has its charge on electronegative oxygen, but with "
                    "<em>no</em> resonance stabilization at all.</li>"
                    "<li><strong>B, acetone &alpha; C&ndash;H (pK<sub>a</sub> &asymp; 19&ndash;20).</strong> "
                    "The enolate is resonance-stabilized onto one oxygen, but it starts from a "
                    "much less electronegative carbon. Weakest acid here.</li>"
                    "</ul>"
                    "<p>The comparison worth remembering is <strong>A vs. B</strong>: a simple "
                    "alcohol is <em>more</em> acidic than a simple ketone's &alpha; C&ndash;H, "
                    "because electronegativity outweighs the single resonance interaction. "
                    "Adding a <em>second</em> carbonyl (C) flips that and pushes the carbon acid "
                    "well past the alcohol &mdash; which is exactly why malonic and acetoacetic "
                    "ester chemistry works with NaOEt while a plain ketone needs LDA.</p>"
                ),
            },
            {
                "title": "Transesterification",
                "source": "Exam 1 -- transesterification",
                "stem": ("<p>Methyl benzoate is heated in a large excess of ethanol containing a "
                         "catalytic amount of H<sub>2</sub>SO<sub>4</sub>.</p>"
                         "<p>What is the major organic product?</p>"),
                "scheme": [mol("COC(=O)c1ccccc1"), PLUS, txt("CH_3CH_2OH (excess)"),
                           arrow(["H_2SO_4 (cat.)", "heat"]), QMARK],
                "scheme_alt": ("Methyl benzoate heated with excess ethanol and catalytic sulfuric "
                               "acid."),
                "choices": [
                    "Ethyl benzoate",
                    "Benzoic acid",
                    "Benzyl alcohol",
                    "No reaction; methyl benzoate is recovered",
                ],
                "choice_mols": [
                    ([mol("CCOC(=O)c1ccccc1")], "Ethyl benzoate"),
                    ([mol("OC(=O)c1ccccc1")], "Benzoic acid"),
                    ([mol("OCc1ccccc1")], "Benzyl alcohol"),
                    ([mol("COC(=O)c1ccccc1")], "Methyl benzoate, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Ethyl benzoate &mdash; one alkoxy group swaps for another.</strong></p>"
                    "<p>This is a nucleophilic acyl substitution run under acid catalysis:</p>"
                    "<ol>"
                    "<li>The carbonyl oxygen is protonated, making the carbonyl carbon far more "
                    "electrophilic.</li>"
                    "<li>Ethanol adds to that carbon, giving a tetrahedral intermediate.</li>"
                    "<li>Proton transfer converts the methoxy group into a good leaving group "
                    "(methanol).</li>"
                    "<li>Methanol is expelled, and loss of a proton restores the C=O.</li>"
                    "</ol>"
                    "<p>Because an alkoxide is exchanged for an alkoxide of similar basicity, "
                    "K &asymp; 1 and every step is reversible. The reaction is driven to the "
                    "ethyl ester purely by <strong>Le Ch&acirc;telier's principle</strong> "
                    "&mdash; ethanol is the solvent and is present in vast excess. (Distilling "
                    "off the methanol works too.)</p>"
                    "<p>Choice B would require water rather than ethanol; choice C would require "
                    "a reducing agent such as LiAlH<sub>4</sub>. And an ester is <em>not</em> "
                    "inert to alcohols under acid catalysis, which rules out choice D.</p>"
                ),
            },
            {
                "title": "Converting a carboxylic acid to an acid chloride",
                "source": "Exam 1 -- acid chloride formation",
                "stem": ("<p>Which reagent converts acetic acid into acetyl chloride?</p>"),
                "scheme": [mol("CC(=O)O"), arrow(["?"]), mol("CC(=O)Cl")],
                "scheme_alt": "Acetic acid converted to acetyl chloride by an unknown reagent.",
                "choices": [
                    "SOCl<sub>2</sub>",
                    "Concentrated aqueous HCl",
                    "Cl<sub>2</sub>, <em>hv</em>",
                    "NaCl in water",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Thionyl chloride, SOCl<sub>2</sub>.</strong></p>"
                    "<p>The obstacle is that &ndash;OH is a terrible leaving group, so chloride "
                    "cannot simply displace it. SOCl<sub>2</sub> solves this by converting the "
                    "hydroxyl into an excellent leaving group first: the carboxyl oxygen attacks "
                    "sulfur to give a chlorosulfite intermediate. Chloride then adds to the "
                    "carbonyl carbon, and the tetrahedral intermediate collapses by expelling "
                    "&ndash;OSOCl.</p>"
                    "<p>Two practical advantages make this the standard method: the by-products "
                    "are <strong>SO<sub>2</sub> and HCl</strong>, both gases that simply leave the "
                    "flask (driving the equilibrium forward and simplifying purification), and "
                    "the reaction is fast at or near room temperature.</p>"
                    "<p>Why the others fail:</p>"
                    "<ul>"
                    "<li><strong>Aqueous HCl</strong> merely protonates the acid. Even if chloride "
                    "did add, water would immediately hydrolyze any acid chloride formed &mdash; "
                    "acid chlorides are the <em>most</em> reactive acyl derivatives toward "
                    "water.</li>"
                    "<li><strong>Cl<sub>2</sub>/<em>hv</em></strong> initiates free-radical "
                    "halogenation at a C&ndash;H bond; it does not touch the carboxyl "
                    "group.</li>"
                    "<li><strong>NaCl in water</strong> supplies chloride, but a weak nucleophile "
                    "cannot displace hydroxide, and water would destroy the product.</li>"
                    "</ul>"
                    "<p>Oxalyl chloride, (COCl)<sub>2</sub>, and PCl<sub>5</sub> accomplish the "
                    "same conversion and are acceptable alternatives in synthesis.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_Exam_1_general.md",
              preview_name="PREVIEW_Exam_1_general.html",
              heading="CHEM 8C — Exam_1_general")
