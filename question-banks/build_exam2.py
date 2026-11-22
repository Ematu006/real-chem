#!/usr/bin/env python3
"""
CHEM 8C -- exam_2_bank.

Seven instructor-specified multiple-choice items:

  1. Curtius rearrangement: acyl chloride -> primary amine
  2. Sandmeyer: nitrobenzene -> ArN2+ -> ArCN (CuCN)
  3. Diazonium + a thiol -> aryl sulfide
  4. Hofmann elimination of 2-aminobutane (anti-Zaitsev)
  5. pI of a Gly-Glu-Lys-Val tetrapeptide
  6. Hemoglobin: levels of protein structure
  7. Reading a glycine titration curve

Run make_exam2_figures.py first -- items 6 and 7 use figures it generates.

    python3 make_exam2_figures.py
    python3 build_exam2.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, img, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "exam_2_bank")
FIG = os.path.join(HERE, "exam2_figures")

HEME_FIG = os.path.join(FIG, "hemoglobin_schematic.png")
TITR_FIG = os.path.join(FIG, "glycine_titration.png")

PEPTIDE = ("NCC(=O)N[C@@H](CCC(=O)O)C(=O)N[C@@H](CCCCN)C(=O)"
           "N[C@@H](C(C)C)C(=O)O")


BANKS = [
    {
        "id": "bank_exam_2",
        "zip_name": "CHEM8C_exam_2_bank.zip",
        "title": "exam_2_bank",
        "description": "Seven items: Curtius rearrangement, Sandmeyer reaction, diazonium "
                       "plus thiol, Hofmann elimination, peptide pI, protein structure, and "
                       "a glycine titration curve.",
        "questions": [
            {
                "title": "Exam 2 - Curtius rearrangement to a primary amine",
                "source": "Exam 2, item 1",
                "stem": ("<p>Pentanoyl chloride is treated with sodium azide, and the product is "
                         "then heated in aqueous NaOH.</p>"
                         "<p>What is the amine product?</p>"),
                "scheme": [mol("CCCCC(=O)Cl"),
                           arrow(["1. NaN_3", "2. NaOH, H_2O, heat"]), QMARK],
                "scheme_alt": ("Pentanoyl chloride treated with sodium azide, then aqueous sodium "
                               "hydroxide and heat."),
                "choices": [
                    "Butylamine",
                    "Pentylamine",
                    "Pentanamide",
                    "Pentanoic acid",
                ],
                "choice_mols": [
                    ([mol("NCCCC")], "Butylamine, four carbons"),
                    ([mol("NCCCCC")], "Pentylamine, five carbons"),
                    ([mol("NC(=O)CCCC")], "Pentanamide"),
                    ([mol("OC(=O)CCCC")], "Pentanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Butylamine &mdash; one carbon shorter than the acyl "
                    "chloride.</strong></p>"
                    "<p>This is the <strong>Curtius rearrangement</strong>, and it runs in three "
                    "stages:</p>"
                    "<ol>"
                    "<li><strong>Substitution.</strong> Azide displaces chloride at the carbonyl "
                    "carbon (nucleophilic acyl substitution), giving an acyl azide, "
                    "RCON<sub>3</sub>.</li>"
                    "<li><strong>Rearrangement.</strong> On heating, the alkyl group migrates "
                    "from carbon to nitrogen as N<sub>2</sub> leaves. Migration and loss of "
                    "N<sub>2</sub> are <em>concerted</em>, so no free nitrene forms and a "
                    "migrating stereocenter would retain its configuration. The product is an "
                    "<strong>isocyanate</strong>, R&ndash;N=C=O.</li>"
                    "<li><strong>Hydrolysis.</strong> Water adds to the isocyanate to give a "
                    "carbamic acid, which spontaneously loses CO<sub>2</sub>.</li>"
                    "</ol>"
                    "<p>The carbon that was the carbonyl leaves as CO<sub>2</sub>, so a "
                    "C<sub>5</sub> acyl chloride gives a C<sub>4</sub> amine. Choice B keeps all "
                    "five carbons &mdash; that would be the result of reducing pentanamide with "
                    "LiAlH<sub>4</sub> instead.</p>"
                    "<p>The Hofmann rearrangement (RCONH<sub>2</sub> + Br<sub>2</sub>/NaOH) "
                    "reaches the same isocyanate intermediate from a different starting material, "
                    "and shortens the chain in exactly the same way.</p>"
                ),
            },
            {
                "title": "Exam 2 - Sandmeyer reaction with CuCN",
                "source": "Exam 2, item 2",
                "stem": ("<p>Nitrobenzene is carried through the three-step sequence shown.</p>"
                         "<p>What is the final product?</p>"),
                "scheme": [mol("O=[N+]([O-])c1ccccc1"),
                           arrow(["1. Fe, HCl", "2. NaNO_2, HCl, 0 °C", "3. CuCN"]), QMARK],
                "scheme_alt": ("Nitrobenzene treated with iron and HCl, then sodium nitrite and "
                               "HCl, then copper(I) cyanide."),
                "choices": [
                    "Benzonitrile",
                    "Aniline",
                    "Chlorobenzene",
                    "Phenol",
                ],
                "choice_mols": [
                    ([mol("N#Cc1ccccc1")], "Benzonitrile"),
                    ([mol("Nc1ccccc1")], "Aniline"),
                    ([mol("Clc1ccccc1")], "Chlorobenzene"),
                    ([mol("Oc1ccccc1")], "Phenol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Benzonitrile.</strong> Follow the three steps:</p>"
                    "<ol>"
                    "<li><strong>Fe/HCl</strong> reduces the nitro group to an amine, giving "
                    "<em>aniline</em>. (H<sub>2</sub>/Pd or SnCl<sub>2</sub> would do the same "
                    "job.)</li>"
                    "<li><strong>NaNO<sub>2</sub>/HCl at 0&nbsp;&deg;C</strong> is diazotization. "
                    "The acid dehydrates nitrous acid to NO<sup>+</sup>, the aniline nitrogen "
                    "attacks it, and loss of water gives the "
                    "<strong>benzenediazonium</strong> ion. The low temperature matters &mdash; "
                    "diazonium salts decompose on warming.</li>"
                    "<li><strong>CuCN</strong> replaces the N<sub>2</sub><sup>+</sup> group with "
                    "&ndash;CN. This is the <strong>Sandmeyer reaction</strong>, which proceeds "
                    "through radical intermediates rather than by S<sub>N</sub>Ar.</li>"
                    "</ol>"
                    "<p>The driving force throughout step 3 is loss of N<sub>2</sub> gas, which "
                    "makes N<sub>2</sub><sup>+</sup> one of the best leaving groups in organic "
                    "chemistry. Aniline (choice B) is an intermediate, not the product; CuCl "
                    "would give chlorobenzene and warm aqueous acid would give phenol.</p>"
                    "<p>This sequence is worth remembering as a route to substituents that "
                    "cannot be installed by direct electrophilic aromatic substitution &mdash; "
                    "there is no way to attach &ndash;CN to benzene directly.</p>"
                ),
            },
            {
                "title": "Exam 2 - Diazonium salt plus a thiol",
                "source": "Exam 2, item 3",
                "stem": ("<p>Nitrobenzene is carried through the sequence shown, finishing with "
                         "1-propanethiol.</p><p>What is the final product?</p>"),
                "scheme": [mol("O=[N+]([O-])c1ccccc1"),
                           arrow(["1. Fe, HCl", "2. NaNO_2, HCl, 0 °C",
                                  "3. CH_3CH_2CH_2SH"]), QMARK],
                "scheme_alt": ("Nitrobenzene treated with iron and HCl, then sodium nitrite and "
                               "HCl, then 1-propanethiol."),
                "choices": [
                    "Propyl phenyl sulfide",
                    "Benzenethiol (thiophenol)",
                    "Propyl phenyl ether",
                    "Aniline",
                ],
                "choice_mols": [
                    ([mol("CCCSc1ccccc1")], "Propyl phenyl sulfide"),
                    ([mol("Sc1ccccc1")], "Benzenethiol"),
                    ([mol("CCCOc1ccccc1")], "Propyl phenyl ether"),
                    ([mol("Nc1ccccc1")], "Aniline"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An aryl sulfide, C<sub>6</sub>H<sub>5</sub>&ndash;S&ndash;"
                    "CH<sub>2</sub>CH<sub>2</sub>CH<sub>3</sub>.</strong></p>"
                    "<p>The first two steps are identical to the Sandmeyer sequence: Fe/HCl "
                    "reduces nitrobenzene to aniline, and NaNO<sub>2</sub>/HCl at 0&nbsp;&deg;C "
                    "converts it to the benzenediazonium ion.</p>"
                    "<p>In the third step the <strong>thiol sulfur</strong> is the nucleophile. "
                    "Sulfur is large, polarizable, and highly nucleophilic &mdash; considerably "
                    "more so than the corresponding alcohol oxygen &mdash; and it displaces "
                    "N<sub>2</sub> from the ring. The new bond forms at the ring carbon that "
                    "carried the diazonium group, giving the aryl alkyl sulfide.</p>"
                    "<p>Note where each fragment ends up: the <em>aryl</em> group comes from "
                    "nitrobenzene and the <em>alkyl</em> group from the thiol. Choice B would "
                    "require H<sub>2</sub>S or HS<sup>&minus;</sup> as the nucleophile, and "
                    "choice C would require 1-propanol &mdash; a far weaker nucleophile that "
                    "does not compete.</p>"
                    "<p>As in every diazonium replacement, the reaction is driven by the loss of "
                    "N<sub>2</sub> gas.</p>"
                ),
            },
            {
                "title": "Exam 2 - Hofmann elimination of 2-aminobutane",
                "source": "Exam 2, item 4",
                "stem": ("<p>2-Aminobutane (butan-2-amine) is treated with excess "
                         "CH<sub>3</sub>I, then with Ag<sub>2</sub>O in water, and the mixture is "
                         "heated.</p><p>What is the <strong>major</strong> product?</p>"),
                "scheme": [mol("CCC(C)N"),
                           arrow(["1. excess CH_3I", "2. Ag_2O, H_2O", "3. heat"]), QMARK],
                "scheme_alt": ("2-Aminobutane treated with excess methyl iodide, then silver "
                               "oxide and water, then heated."),
                "choices": [
                    "1-Butene",
                    "2-Butene",
                    "2-Butanol",
                    "Butane",
                ],
                "choice_mols": [
                    ([mol("C=CCC")], "1-Butene, the terminal alkene"),
                    ([mol("CC=CC")], "2-Butene, the internal alkene"),
                    ([mol("CCC(C)O")], "2-Butanol"),
                    ([mol("CCCC")], "Butane"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>1-Butene, the <em>less</em> substituted alkene &mdash; Hofmann's "
                    "rule.</strong></p>"
                    "<p>The three steps do distinct jobs. Excess CH<sub>3</sub>I exhaustively "
                    "methylates the nitrogen to a <strong>quaternary ammonium iodide</strong>; "
                    "Ag<sub>2</sub>O in water exchanges iodide for hydroxide (precipitating AgI); "
                    "heating then triggers an E2 elimination in which a neutral trialkylamine is "
                    "the leaving group.</p>"
                    "<p>2-Aminobutane has &beta; hydrogens on <em>two</em> different carbons "
                    "&mdash; the terminal CH<sub>3</sub> and the internal CH<sub>2</sub> &mdash; "
                    "so two alkenes are possible. The terminal one wins, which is the opposite of "
                    "Zaitsev, for two reasons:</p>"
                    "<ul>"
                    "<li>The &ndash;N<sup>+</sup>(CH<sub>3</sub>)<sub>3</sub> group is very bulky, "
                    "so hydroxide reaches the <em>least hindered</em> &beta; hydrogen most "
                    "easily.</li>"
                    "<li>The transition state has substantial carbanion character, which favors "
                    "removing a proton from the least substituted (least stabilized) "
                    "carbon.</li>"
                    "</ul>"
                    "<p><strong>2-Butene (choice B) is the minor product</strong> &mdash; it is "
                    "the more stable alkene, but it is not the one that forms fastest. Whenever "
                    "you see excess CH<sub>3</sub>I / Ag<sub>2</sub>O / heat, expect "
                    "anti-Zaitsev regiochemistry.</p>"
                ),
            },
            {
                "title": "Exam 2 - Isoelectric point of a tetrapeptide",
                "source": "Exam 2, item 5",
                "stem": (
                    "<p>The tetrapeptide <strong>Gly&ndash;Glu&ndash;Lys&ndash;Val</strong> is "
                    "shown. It has four ionizable groups:</p>"
                    "<ul>"
                    "<li>C-terminal &alpha;-CO<sub>2</sub>H (Val): "
                    "pK<sub>a</sub> = <strong>2.3</strong></li>"
                    "<li>Glu side-chain CO<sub>2</sub>H: "
                    "pK<sub>a</sub> = <strong>4.3</strong></li>"
                    "<li>N-terminal &alpha;-NH<sub>3</sub><sup>+</sup> (Gly): "
                    "pK<sub>a</sub> = <strong>9.6</strong></li>"
                    "<li>Lys side-chain &epsilon;-NH<sub>3</sub><sup>+</sup>: "
                    "pK<sub>a</sub> = <strong>10.5</strong></li>"
                    "</ul>"
                    "<p>What is the isoelectric point (pI) of this peptide?</p>"),
                "scheme_mol_size": (620, 300),
                "scheme": [mol(PEPTIDE)],
                "scheme_alt": "The tetrapeptide glycyl-glutamyl-lysyl-valine.",
                "choices": ["6.95", "3.30", "10.05", "6.40"],
                "correct": 0,
                "feedback": (
                    "<p><strong>pI = 6.95</strong></p>"
                    "<p>The pI is the pH at which the molecule carries <em>no net charge</em>. "
                    "Find it by walking up the pH scale and tracking the total charge, then "
                    "average the two pK<sub>a</sub> values that bracket the neutral species.</p>"
                    "<table style='border-collapse:collapse;margin:0.5em 0'>"
                    "<tr><th style='text-align:left;padding:2px 12px 2px 0'>pH range</th>"
                    "<th style='text-align:left;padding:2px 0'>Net charge</th></tr>"
                    "<tr><td style='padding:2px 12px 2px 0'>below 2.3</td>"
                    "<td>+2 &nbsp;(both amines protonated, both acids neutral)</td></tr>"
                    "<tr><td style='padding:2px 12px 2px 0'>2.3 &ndash; 4.3</td>"
                    "<td>+1 &nbsp;(C-terminal CO<sub>2</sub><sup>&minus;</sup>)</td></tr>"
                    "<tr><td style='padding:2px 12px 2px 0'><strong>4.3 &ndash; 9.6</strong></td>"
                    "<td><strong>0</strong> &nbsp;(Glu CO<sub>2</sub><sup>&minus;</sup> too)"
                    "</td></tr>"
                    "<tr><td style='padding:2px 12px 2px 0'>9.6 &ndash; 10.5</td>"
                    "<td>&minus;1 &nbsp;(N-terminus neutral)</td></tr>"
                    "<tr><td style='padding:2px 12px 2px 0'>above 10.5</td>"
                    "<td>&minus;2 &nbsp;(Lys side chain neutral)</td></tr>"
                    "</table>"
                    "<p>The zero-charge species exists between <strong>4.3</strong> and "
                    "<strong>9.6</strong>, so</p>"
                    "<p style='margin-left:1.5em'>pI = (4.3 + 9.6) / 2 = 13.9 / 2 = "
                    "<strong>6.95</strong></p>"
                    "<p>Each distractor comes from averaging the wrong pair: 3.30 averages the "
                    "two acidic groups, 10.05 averages the two basic groups, and 6.40 averages "
                    "the two extremes. The rule is always to bracket the <em>neutral</em> form "
                    "&mdash; which requires counting charges first, not just picking two "
                    "pK<sub>a</sub> values that look central.</p>"
                ),
            },
            {
                "title": "Exam 2 - Levels of protein structure in hemoglobin",
                "source": "Exam 2, item 6",
                "stem": (
                    "<p>Hemoglobin is the oxygen-transport protein of red blood cells. It is "
                    "built from <strong>four separate polypeptide subunits</strong> &mdash; two "
                    "&alpha; and two &beta; chains &mdash; that assemble into a single functional "
                    "molecule. Each subunit is a specific sequence of amino acids that folds "
                    "into a compact globular shape containing several &alpha;-helical segments, "
                    "and each cradles one <strong>heme</strong> group whose iron binds "
                    "O<sub>2</sub>.</p>"
                    "<p>Which levels of protein structure are present in hemoglobin?</p>"),
                "scheme": [img(HEME_FIG, 470)],
                "scheme_alt": ("Schematic of the hemoglobin tetramer: two alpha and two beta "
                               "subunits, each containing a heme group."),
                "choices": [
                    "Primary, secondary, tertiary, <em>and</em> quaternary &mdash; all four",
                    "Primary, secondary, and tertiary only",
                    "Primary and secondary only",
                    "Primary only",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>All four levels.</strong> Each is named explicitly in the "
                    "description:</p>"
                    "<ul>"
                    "<li><strong>Primary</strong> &mdash; &ldquo;a specific sequence of amino "
                    "acids.&rdquo; This is the covalent order of residues joined by peptide "
                    "bonds, and it is what the gene encodes.</li>"
                    "<li><strong>Secondary</strong> &mdash; &ldquo;several &alpha;-helical "
                    "segments.&rdquo; Local, regular backbone conformations (&alpha;-helix, "
                    "&beta;-sheet) held together by hydrogen bonds between backbone N&ndash;H and "
                    "C=O groups.</li>"
                    "<li><strong>Tertiary</strong> &mdash; &ldquo;folds into a compact globular "
                    "shape.&rdquo; The overall three-dimensional fold of <em>one</em> chain, "
                    "stabilized by side-chain interactions: hydrophobic packing, hydrogen bonds, "
                    "salt bridges, and disulfides. The heme-binding pocket is a tertiary-structure "
                    "feature.</li>"
                    "<li><strong>Quaternary</strong> &mdash; &ldquo;four separate polypeptide "
                    "subunits assemble into a single functional molecule.&rdquo; This is the "
                    "level that requires <em>more than one</em> chain, and it is exactly why "
                    "hemoglobin is the standard example.</li>"
                    "</ul>"
                    "<p>The distinction worth holding onto: myoglobin is a single chain that "
                    "binds one O<sub>2</sub> and has only the first three levels. Hemoglobin's "
                    "quaternary structure is what makes it <em>cooperative</em> &mdash; oxygen "
                    "binding at one subunit shifts the others toward a higher-affinity "
                    "conformation, producing the sigmoidal binding curve that lets hemoglobin "
                    "load O<sub>2</sub> in the lungs and unload it in tissue.</p>"
                ),
            },
            {
                "title": "Exam 2 - Reading a glycine titration curve",
                "source": "Exam 2, item 7",
                "stem": ("<p>The titration curve for glycine, which has two ionizable groups, is "
                         "shown. Three pH values are marked with dashed horizontal lines, "
                         "labeled <strong>I</strong>, <strong>II</strong>, and "
                         "<strong>III</strong>.</p>"
                         "<p>Which line corresponds to the <strong>isoelectric point "
                         "(pI)</strong> of glycine?</p>"),
                "scheme": [img(TITR_FIG, 500)],
                "scheme_alt": ("Titration curve of glycine with pH on the vertical axis and "
                               "equivalents of hydroxide on the horizontal axis, with three "
                               "dashed horizontal reference lines labeled I, II, and III."),
                "choices": ["II", "I", "III", "None of the above"],
                "correct": 0,
                "feedback": (
                    "<p><strong>Line II.</strong></p>"
                    "<p>Read the curve by where each line crosses it:</p>"
                    "<ul>"
                    "<li><strong>Line I</strong> crosses at <strong>0.5</strong> equivalents of "
                    "OH<sup>&minus;</sup> &mdash; the midpoint of the first buffering region, "
                    "where the &ndash;CO<sub>2</sub>H group is half neutralized. That is "
                    "<strong>pK<sub>a1</sub></strong> (&asymp; 2.3).</li>"
                    "<li><strong>Line II</strong> crosses at <strong>1.0</strong> equivalent, in "
                    "the middle of the steep vertical rise. At this point the first group is "
                    "fully deprotonated and the second has not yet begun &mdash; every molecule "
                    "is the <strong>zwitterion</strong>, with net charge zero. That is the "
                    "<strong>pI</strong>.</li>"
                    "<li><strong>Line III</strong> crosses at <strong>1.5</strong> equivalents "
                    "&mdash; the midpoint of the second buffering region, where the "
                    "&ndash;NH<sub>3</sub><sup>+</sup> group is half neutralized. That is "
                    "<strong>pK<sub>a2</sub></strong> (&asymp; 9.6).</li>"
                    "</ul>"
                    "<p>Two features identify the pI on any such curve: it sits at the "
                    "<em>steepest</em> part (poorest buffering, because neither group is "
                    "half-titrated there), and it lies exactly midway between the two "
                    "pK<sub>a</sub> values &mdash; here (2.3 + 9.6)/2 = 5.97, which is where "
                    "line II is drawn.</p>"
                    "<p>Note the contrast with the buffering regions: a solution resists pH "
                    "change most effectively at a pK<sub>a</sub> (lines I and III) and least "
                    "effectively at the pI.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    for f in (HEME_FIG, TITR_FIG):
        if not os.path.exists(f):
            raise SystemExit(f"missing figure: {f}\nRun make_exam2_figures.py first.")
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_exam_2_bank.md",
              preview_name="PREVIEW_exam_2_bank.html",
              heading="CHEM 8C — exam_2_bank")
