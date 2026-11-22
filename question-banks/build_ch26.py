#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 26 question banks (McMurry/OpenStax Organic
Chemistry 10e) -- Biomolecules: Amino Acids, Peptides, and Proteins.

Question data only; packaging lives in qtipack.py.

    python3 build_ch26.py

Bank 1 (amino acids)   26.30, 26.32, 26.53, 26.58
Bank 2 (synthesis)     26.36, 26.37, 26.40
Bank 3 (mechanism)     26.26, 26.35, 26.62
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch26")


BANKS = [
    {
        "id": "bank_amino_acids",
        "zip_name": "CHEM8C_U26_Ch26_1_AminoAcids.zip",
        "title": "CHEM 8C U26 - Amino Acids (Ch. 26)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "26.30, 26.32, 26.53, 26.58.",
        "questions": [
            {
                "title": "The zwitterionic form of an amino acid",
                "source": "McMurry 10e, Problem 26.32(c)",
                "stem": ("<p>Which structure shows <strong>cysteine</strong> in its zwitterionic "
                         "form &mdash; the form that predominates at its isoelectric point?</p>"),
                "choices": [
                    "&ndash;NH<sub>3</sub><sup>+</sup> and &ndash;CO<sub>2</sub><sup>&minus;</sup>",
                    "&ndash;NH<sub>2</sub> and &ndash;CO<sub>2</sub>H (fully neutral)",
                    "&ndash;NH<sub>3</sub><sup>+</sup> and &ndash;CO<sub>2</sub>H (cation)",
                    "&ndash;NH<sub>2</sub> and &ndash;CO<sub>2</sub><sup>&minus;</sup> (anion)",
                ],
                "choice_mols": [
                    ([mol("[NH3+][C@@H](CS)C(=O)[O-]")],
                     "Cysteine zwitterion: ammonium and carboxylate"),
                    ([mol("N[C@@H](CS)C(=O)O")], "Cysteine neutral form: amine and carboxylic acid"),
                    ([mol("[NH3+][C@@H](CS)C(=O)O")], "Cysteine cation"),
                    ([mol("N[C@@H](CS)C(=O)[O-]")], "Cysteine anion"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The doubly charged, net-neutral zwitterion.</strong></p>"
                    "<p>An amino acid contains both a basic amine and an acidic carboxyl group in "
                    "the same molecule, and they simply react with each other: the proton moves "
                    "from &ndash;CO<sub>2</sub>H (pK<sub>a</sub> &asymp; 2) to "
                    "&ndash;NH<sub>2</sub> (conjugate acid pK<sub>a</sub> &asymp; 9). The result "
                    "carries a positive and a negative charge but is <em>overall neutral</em>.</p>"
                    "<p>This is why amino acids behave like salts &mdash; high melting points, "
                    "water-soluble, insoluble in nonpolar solvents &mdash; rather than like the "
                    "small neutral organic molecules choice B suggests. Choices C and D are the "
                    "forms that dominate at low and high pH respectively, not at the isoelectric "
                    "point.</p>"
                ),
            },
            {
                "title": "Identifying an amino acid from its side chain",
                "source": "McMurry 10e, Problem 26.32(b)",
                "stem": "<p>Which structure is <strong>isoleucine</strong> (Ile)?</p>",
                "choices": [
                    "The <em>sec</em>-butyl side chain",
                    "The isobutyl side chain",
                    "The isopropyl side chain",
                    "The 1-hydroxyethyl side chain",
                ],
                "choice_mols": [
                    ([mol("CC[C@H](C)[C@@H]([NH3+])C(=O)[O-]")], "Isoleucine"),
                    ([mol("CC(C)C[C@@H]([NH3+])C(=O)[O-]")], "Leucine"),
                    ([mol("CC(C)[C@@H]([NH3+])C(=O)[O-]")], "Valine"),
                    ([mol("C[C@@H](O)[C@@H]([NH3+])C(=O)[O-]")], "Threonine"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Isoleucine has a <em>sec</em>-butyl side chain.</strong></p>"
                    "<p>The three branched aliphatic amino acids are easy to confuse, so anchor "
                    "them by counting:</p>"
                    "<ul>"
                    "<li><strong>Valine</strong> &mdash; isopropyl, three side-chain carbons, "
                    "branch at the &beta; carbon.</li>"
                    "<li><strong>Leucine</strong> &mdash; isobutyl, four side-chain carbons, "
                    "branch at the &gamma; carbon (one CH<sub>2</sub> before the branch).</li>"
                    "<li><strong>Isoleucine</strong> &mdash; <em>sec</em>-butyl, four side-chain "
                    "carbons, branch at the &beta; carbon, directly attached to the "
                    "&alpha; carbon.</li>"
                    "</ul>"
                    "<p>Leucine and isoleucine are constitutional isomers "
                    "(C<sub>6</sub>H<sub>13</sub>NO<sub>2</sub> each); the difference is only "
                    "where the branch sits. Note also that isoleucine's &beta; carbon is a second "
                    "stereocenter &mdash; it and threonine are the only two standard amino acids "
                    "with two.</p>"
                ),
            },
            {
                "title": "Why cysteine is L but R",
                "source": "McMurry 10e, Problem 26.30",
                "stem": ("<p>Nineteen of the twenty standard amino acids are both "
                         "<strong>L</strong> and <strong>S</strong>. Cysteine is L but "
                         "<strong>R</strong>.</p><p>Why?</p>"),
                "choices": [
                    "Its &ndash;CH<sub>2</sub>SH side chain outranks &ndash;CO<sub>2</sub>H in "
                    "Cahn&ndash;Ingold&ndash;Prelog priority, which reverses the descriptor",

                    "Cysteine has two chirality centers, so R/S cannot be assigned the usual way",

                    "Cysteine is actually a D amino acid that is conventionally drawn as L",

                    "The D/L and R/S systems are unrelated, so there is never any connection "
                    "between them",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Sulfur outranks oxygen.</strong></p>"
                    "<p>The two labels answer different questions. <strong>L</strong> is a "
                    "Fischer-projection convention: draw &ndash;CO<sub>2</sub>H at the top, and "
                    "L means the &ndash;NH<sub>3</sub><sup>+</sup> points left. "
                    "<strong>R/S</strong> is assigned by ranking the four groups by atomic "
                    "number.</p>"
                    "<p>For a typical amino acid the ranking is "
                    "N &gt; CO<sub>2</sub>H &gt; R &gt; H, and that ordering makes every L amino "
                    "acid come out S. Cysteine's side chain is &ndash;CH<sub>2</sub>SH, and at "
                    "the first point of difference sulfur (Z = 16) beats the oxygens on the "
                    "carboxyl carbon. So the ranking becomes "
                    "N &gt; CH<sub>2</sub>SH &gt; CO<sub>2</sub>H &gt; H &mdash; priorities 2 and "
                    "3 swap, and the descriptor flips to R.</p>"
                    "<p>Nothing about the three-dimensional structure changed; only the naming "
                    "convention did. That is exactly why the two systems must be assigned "
                    "independently.</p>"
                ),
            },
            {
                "title": "Restricted rotation about an amide bond",
                "source": "McMurry 10e, Problem 26.53",
                "stem": ("<p>At room temperature the <sup>1</sup>H NMR spectrum of "
                         "<em>N,N</em>-dimethylformamide shows <strong>two</strong> methyl "
                         "singlets (2.9 &delta; and 3.0 &delta;, 3H each). At 180&nbsp;&deg;C "
                         "they merge into a single 6H singlet at 2.95 &delta;.</p>"
                         "<p>What explains this?</p>"),
                "scheme": [mol("CN(C)C=O")],
                "scheme_alt": "N,N-dimethylformamide.",
                "choices": [
                    "The C&ndash;N bond has partial double-bond character, so rotation is slow at "
                    "room temperature and the two methyls are in different environments",

                    "The two methyl groups are constitutionally different and can never be "
                    "equivalent",

                    "DMF exists as two separate compounds at room temperature that interconvert "
                    "on heating",

                    "Hydrogen bonding immobilizes one methyl group at room temperature",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Amide resonance restricts rotation.</strong></p>"
                    "<p>The nitrogen lone pair is delocalized into the carbonyl, so the real "
                    "structure is a hybrid with substantial C=N character. A partial double bond "
                    "cannot rotate freely: the barrier in amides is roughly "
                    "75&ndash;85&nbsp;kJ/mol.</p>"
                    "<p>That freezes the two methyls in distinct environments &mdash; one "
                    "<em>cis</em> to the carbonyl oxygen, one <em>trans</em> &mdash; so NMR sees "
                    "two signals. The methyls are <em>constitutionally</em> identical (ruling out "
                    "choice B); they are distinguishable only because rotation is slow on the NMR "
                    "timescale.</p>"
                    "<p>Heating supplies enough energy to spin the bond faster than NMR can "
                    "resolve, and the two signals average into one. This same restricted rotation "
                    "is what makes the peptide bond planar and underpins protein secondary "
                    "structure.</p>"
                ),
            },
            {
                "title": "Which carboxyl of aspartame is esterified",
                "source": "McMurry 10e, Problem 26.58(a)",
                "stem": ("<p>Aspartame is the methyl ester of the dipeptide "
                         "Asp-Phe, written Asp-Phe-OCH<sub>3</sub>.</p>"
                         "<p>Which carboxyl group carries the methyl ester?</p>"),
                "scheme": [mol("COC(=O)[C@@H](Cc1ccccc1)NC(=O)[C@@H](N)CC(=O)O")],
                "scheme_alt": "Aspartame, the methyl ester of the dipeptide aspartyl-phenylalanine.",
                "choices": [
                    "The C-terminal carboxyl of phenylalanine",
                    "The side-chain carboxyl of aspartic acid",
                    "The &alpha;-carboxyl of aspartic acid",
                    "Both carboxyl groups are esterified",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The phenylalanine C-terminus.</strong></p>"
                    "<p>Peptides are written N-terminus first, so in Asp-Phe the aspartic acid "
                    "supplies the amino end and phenylalanine the carboxyl end. Writing "
                    "&ldquo;-OCH<sub>3</sub>&rdquo; after Phe therefore places the ester at the "
                    "C-terminal carboxyl.</p>"
                    "<p>The &alpha;-carboxyl of Asp is not free at all &mdash; it is consumed "
                    "forming the peptide bond to Phe. What remains free is the Asp "
                    "<em>side-chain</em> &ndash;CO<sub>2</sub>H, and that group is what makes "
                    "aspartame acidic and governs its charge state in solution.</p>"
                    "<p>Practical consequence: aspartame has both an amide and an ester, and both "
                    "hydrolyze slowly in aqueous solution &mdash; which is why diet sodas lose "
                    "sweetness over time.</p>"
                ),
            },
            {
                "title": "Charge state at the isoelectric point",
                "source": "McMurry 10e, Problems 26.58(b), 26.58(c)",
                "stem": ("<p>Aspartame has an isoelectric point of 5.9.</p>"
                         "<p>What is the principal form present in aqueous solution at that "
                         "pH &mdash; and at physiological pH 7.3?</p>"),
                "choices": [
                    "A zwitterion at both pH values: the N-terminal amino group protonated and "
                    "the aspartyl side-chain carboxyl deprotonated",

                    "Fully neutral at pH 5.9 (&ndash;NH<sub>2</sub> and "
                    "&ndash;CO<sub>2</sub>H), becoming anionic at pH 7.3",

                    "A cation at both pH values, since the amino group is protonated",

                    "An anion at both pH values, since both carboxyls are deprotonated",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Zwitterionic at both pH values.</strong></p>"
                    "<p>Aspartame has only two ionizable groups: the N-terminal amino group of "
                    "the Asp residue and the Asp side-chain carboxyl. (The C-terminal carboxyl is "
                    "tied up as the methyl ester, and amide N&ndash;H is not ionizable at these "
                    "pH values.)</p>"
                    "<p>At pH 5.9 the solution is well above the carboxyl pK<sub>a</sub> "
                    "(&asymp; 4) and well below the ammonium pK<sub>a</sub> (&asymp; 9), so the "
                    "carboxyl is deprotonated and the amine is protonated &mdash; the zwitterion, "
                    "net charge zero, which is exactly what an isoelectric point means.</p>"
                    "<p>Moving to pH 7.3 changes nothing: 7.3 is still between those two "
                    "pK<sub>a</sub> values, so the same species dominates. You would need to go "
                    "above pH &asymp; 9 to deprotonate the ammonium group and generate a net "
                    "anion.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_aa_synthesis",
        "zip_name": "CHEM8C_U26_Ch26_2_AminoAcidSynthesis.zip",
        "title": "CHEM 8C U26 - Amino Acid Synthesis (Ch. 26)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "26.36, 26.37, 26.40.",
        "questions": [
            {
                "title": "Choosing the alkyl halide for an amidomalonate synthesis",
                "source": "McMurry 10e, Problem 26.36(a)",
                "stem": ("<p>Leucine is to be prepared by the acetamidomalonate method.</p>"
                         "<p>Which alkyl halide is required?</p>"),
                "scheme": [mol("CCOC(=O)C(NC(C)=O)C(=O)OCC"),
                           arrow(["1. Na^+ ‾OEt", "2. R‒X", "3. H_3O^+, heat"]),
                           mol("CC(C)C[C@@H]([NH3+])C(=O)[O-]")],
                "scheme_alt": ("Diethyl acetamidomalonate converted to leucine by alkylation and "
                               "hydrolysis."),
                "choices": [
                    "1-Bromo-2-methylpropane (isobutyl bromide)",
                    "2-Bromopropane (isopropyl bromide)",
                    "1-Bromobutane",
                    "2-Bromo-2-methylpropane (<em>tert</em>-butyl bromide)",
                ],
                "choice_mols": [
                    ([mol("CC(C)CBr")], "1-Bromo-2-methylpropane"),
                    ([mol("CC(C)Br")], "2-Bromopropane"),
                    ([mol("CCCCBr")], "1-Bromobutane"),
                    ([mol("CC(C)(C)Br")], "2-Bromo-2-methylpropane"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Isobutyl bromide.</strong></p>"
                    "<p>The amidomalonate method is an S<sub>N</sub>2 alkylation: the stabilized "
                    "anion of diethyl acetamidomalonate attacks the halide, and everything the "
                    "halide contributes becomes the amino acid's <strong>side chain</strong>. So "
                    "read the side chain off the target and match it.</p>"
                    "<p>Leucine's side chain is &ndash;CH<sub>2</sub>CH(CH<sub>3</sub>)<sub>2</sub>, "
                    "so the halide must be BrCH<sub>2</sub>CH(CH<sub>3</sub>)<sub>2</sub>. Note "
                    "that it is <em>primary</em>, which matters: choice D is tertiary and would "
                    "give E2 elimination instead of substitution.</p>"
                    "<p>Choice B has one carbon too few (it would give valine) and choice C is "
                    "unbranched (it would give norleucine).</p>"
                ),
            },
            {
                "title": "Amidomalonate synthesis of an aromatic amino acid",
                "source": "McMurry 10e, Problem 26.36(b)",
                "stem": ("<p>Which alkyl halide would you use to prepare "
                         "<strong>tryptophan</strong> by the acetamidomalonate method?</p>"),
                "choices": [
                    "3-(Bromomethyl)indole",
                    "Benzyl bromide",
                    "2-(Bromomethyl)pyridine",
                    "4-(Bromomethyl)phenol",
                ],
                "choice_mols": [
                    ([mol("BrCc1c[nH]c2ccccc12")], "3-(Bromomethyl)indole"),
                    ([mol("BrCc1ccccc1")], "Benzyl bromide"),
                    ([mol("BrCc1ccccn1")], "2-(Bromomethyl)pyridine"),
                    ([mol("BrCc1ccc(O)cc1")], "4-(Bromomethyl)phenol"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>3-(Bromomethyl)indole.</strong></p>"
                    "<p>Same logic as before: the halide supplies the side chain. Tryptophan's "
                    "side chain is a methylene bridge to the <strong>3-position of an indole</strong> "
                    "&mdash; a bicyclic system with a benzene ring fused to a pyrrole.</p>"
                    "<p>The distractors map onto other amino acids you should be able to name: "
                    "benzyl bromide would give phenylalanine, and 4-(bromomethyl)phenol would "
                    "give tyrosine. Recognizing which heterocycle belongs to which residue "
                    "&mdash; indole for Trp, imidazole for His, phenol for Tyr &mdash; is worth "
                    "committing to memory.</p>"
                ),
            },
            {
                "title": "The final step of an amidomalonate synthesis",
                "source": "McMurry 10e, Problem 26.36",
                "stem": ("<p>After the alkylation step of an acetamidomalonate synthesis, the "
                         "product is heated with aqueous H<sub>3</sub>O<sup>+</sup>.</p>"
                         "<p>What does that step accomplish?</p>"),
                "choices": [
                    "It hydrolyzes both esters and the acetamido group, then decarboxylates the "
                    "resulting malonic acid",

                    "It removes only the acetyl group, leaving the diester intact",

                    "It reduces the two esters to primary alcohols",

                    "It forms the peptide bond between two amino acid units",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Everything comes off at once.</strong></p>"
                    "<p>Hot aqueous acid does three jobs in the same pot:</p>"
                    "<ol>"
                    "<li>Hydrolyzes both ethyl esters to carboxylic acids (releasing 2 EtOH).</li>"
                    "<li>Hydrolyzes the acetamido group to unmask the free "
                    "&ndash;NH<sub>3</sub><sup>+</sup> (releasing acetic acid).</li>"
                    "<li>Leaves a substituted malonic acid, which decarboxylates on heating "
                    "&mdash; a &beta;-dicarboxylic acid loses CO<sub>2</sub> readily through a "
                    "cyclic transition state.</li>"
                    "</ol>"
                    "<p>What remains is the &alpha;-amino acid. The acetamido group was there "
                    "precisely so that the nitrogen could be carried through the alkylation in "
                    "protected, non-nucleophilic form and then revealed at the end.</p>"
                ),
            },
            {
                "title": "Reductive amination: choosing the keto acid",
                "source": "McMurry 10e, Problem 26.37(a)",
                "stem": ("<p>Methionine is to be made by reductive amination.</p>"
                         "<p>Which &alpha;-keto acid is the correct starting material?</p>"),
                "scheme": [QMARK, arrow(["NH_3", "NaBH_4"]),
                           mol("CSCC[C@@H]([NH3+])C(=O)[O-]")],
                "scheme_alt": "An unknown keto acid converted to methionine by reductive amination.",
                "choices": [
                    "4-(Methylthio)-2-oxobutanoic acid",
                    "3-(Methylthio)propanoic acid",
                    "3-(Methylthio)-2-oxopropanoic acid",
                    "4-(Ethylthio)-2-oxobutanoic acid",
                ],
                "choice_mols": [
                    ([mol("CSCCC(=O)C(=O)O")], "4-(Methylthio)-2-oxobutanoic acid"),
                    ([mol("CSCCC(=O)O")], "3-(Methylthio)propanoic acid"),
                    ([mol("CSCC(=O)C(=O)O")], "3-(Methylthio)-2-oxopropanoic acid"),
                    ([mol("CCSCCC(=O)C(=O)O")], "4-(Ethylthio)-2-oxobutanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The &alpha;-keto acid with methionine's exact skeleton.</strong></p>"
                    "<p>To plan a reductive amination, take the target amino acid and replace the "
                    "&alpha;-C&ndash;NH<sub>2</sub> bond with a C=O. Everything else &mdash; "
                    "chain length, the thioether, the carboxyl &mdash; must already be in "
                    "place.</p>"
                    "<p>Methionine is "
                    "CH<sub>3</sub>SCH<sub>2</sub>CH<sub>2</sub>CH(NH<sub>2</sub>)CO<sub>2</sub>H, "
                    "so the precursor is "
                    "CH<sub>3</sub>SCH<sub>2</sub>CH<sub>2</sub>COCO<sub>2</sub>H. Ammonia "
                    "condenses with that ketone to give an imine, and NaBH<sub>4</sub> reduces "
                    "it.</p>"
                    "<p>Choice B has no ketone at all; choice C is one CH<sub>2</sub> short; "
                    "choice D has an ethyl rather than methyl thioether. Note that this route "
                    "gives <em>racemic</em> methionine &mdash; hydride adds to either face of the "
                    "flat imine &mdash; which is why enantioselective hydrogenation is used when "
                    "a single enantiomer is needed.</p>"
                ),
            },
            {
                "title": "Reductive amination with a branched side chain",
                "source": "McMurry 10e, Problem 26.37(b)",
                "stem": ("<p>Which &alpha;-keto acid gives <strong>isoleucine</strong> on "
                         "reductive amination with NH<sub>3</sub>/NaBH<sub>4</sub>?</p>"),
                "choices": [
                    "3-Methyl-2-oxopentanoic acid",
                    "4-Methyl-2-oxopentanoic acid",
                    "3-Methyl-2-oxobutanoic acid",
                    "2-Oxopentanoic acid",
                ],
                "choice_mols": [
                    ([mol("CCC(C)C(=O)C(=O)O")], "3-Methyl-2-oxopentanoic acid"),
                    ([mol("CC(C)CC(=O)C(=O)O")], "4-Methyl-2-oxopentanoic acid"),
                    ([mol("CC(C)C(=O)C(=O)O")], "3-Methyl-2-oxobutanoic acid"),
                    ([mol("CCCC(=O)C(=O)O")], "2-Oxopentanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>3-Methyl-2-oxopentanoic acid.</strong></p>"
                    "<p>Isoleucine has a <em>sec</em>-butyl side chain, so the carbon next to the "
                    "ketone must carry both a methyl group and an ethyl group. That is exactly "
                    "3-methyl-2-oxopentanoic acid.</p>"
                    "<p>The distractors are the keto acids for the neighbouring amino acids, "
                    "which makes this a useful check on side-chain recognition: choice B (branch "
                    "one carbon further out) gives <strong>leucine</strong>, and choice C (one "
                    "carbon shorter) gives <strong>valine</strong>. Choice D is unbranched and "
                    "would give norvaline.</p>"
                    "<p>All three of these keto acids are real metabolic intermediates &mdash; "
                    "the body interconverts them with their amino acids by transamination, which "
                    "is the biological counterpart of this reaction.</p>"
                ),
            },
            {
                "title": "Protecting an amino group with Boc",
                "source": "McMurry 10e, Problem 26.40(b)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CC(C)[C@@H]([NH3+])C(=O)[O-]"), PLUS,
                           mol("CC(C)(C)OC(=O)OC(=O)OC(C)(C)C"),
                           arrow(["Et_3N"]), QMARK],
                "scheme_alt": ("Valine treated with di-tert-butyl dicarbonate and "
                               "triethylamine."),
                "choices": [
                    "<em>N</em>-(<em>tert</em>-Butoxycarbonyl)valine",
                    "<em>tert</em>-Butyl valinate (the ester)",
                    "<em>N</em>-Acetylvaline",
                    "Valine, unchanged",
                ],
                "choice_mols": [
                    ([mol("CC(C)[C@@H](NC(=O)OC(C)(C)C)C(=O)O")], "N-Boc-valine"),
                    ([mol("CC(C)[C@@H](N)C(=O)OC(C)(C)C")], "tert-Butyl valinate"),
                    ([mol("CC(=O)N[C@@H](C(C)C)C(=O)O")], "N-Acetylvaline"),
                    ([mol("CC(C)[C@@H]([NH3+])C(=O)[O-]")], "Valine, unchanged"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The nitrogen is acylated, not the carboxyl.</strong></p>"
                    "<p>Di-<em>tert</em>-butyl dicarbonate (Boc<sub>2</sub>O) is an anhydride, so "
                    "it undergoes nucleophilic acyl substitution &mdash; and the nucleophile "
                    "available here is the amino group. The product is a "
                    "<strong>carbamate</strong>, and the by-products are "
                    "<em>tert</em>-butanol and CO<sub>2</sub>.</p>"
                    "<p>Boc protection matters because it makes the nitrogen non-nucleophilic, "
                    "which is what allows controlled peptide bond formation &mdash; without it, "
                    "an amino acid's own amine would attack its own activated carboxyl. The group "
                    "comes off cleanly with trifluoroacetic acid, conditions mild enough to leave "
                    "peptide bonds untouched.</p>"
                    "<p>Choice B is what you would get from "
                    "<em>tert</em>-butanol under acid catalysis &mdash; esterifying the carboxyl "
                    "instead, which is the complementary protection.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_aa_mechanism",
        "zip_name": "CHEM8C_U26_Ch26_3_AminoAcidMechanism.zip",
        "title": "CHEM 8C U26 - Amino Acid Mechanism (Ch. 26)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "26.26, 26.35, 26.62.",
        "questions": [
            {
                "title": "Why the Fmoc proton is acidic",
                "source": "McMurry 10e, Problem 26.26",
                "stem": ("<p>The Fmoc protecting group is removed by treatment with the amine "
                         "base piperidine, which begins by removing the single hydrogen on the "
                         "fluorene C9 position.</p>"
                         "<p>Why is that hydrogen unusually acidic for a C&ndash;H?</p>"),
                "scheme": [mol("OC(=O)CNC(=O)OCC1c2ccccc2-c2ccccc21")],
                "scheme_alt": "An Fmoc-protected amino acid.",
                "choices": [
                    "Deprotonation gives a cyclopentadienyl-type anion that is aromatic and "
                    "resonance-stabilized",

                    "The hydrogen is attached directly to a carbonyl carbon",

                    "Piperidine is such a strong base that it removes any C&ndash;H",

                    "The fluorene ring system is antiaromatic until the proton is removed",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The conjugate base is an aromatic anion.</strong></p>"
                    "<p>Fluorene's five-membered ring is a cyclopentadiene fused to two benzene "
                    "rings. Removing the C9 proton generates a carbanion whose lone pair "
                    "completes a 6 &pi;-electron cyclic system &mdash; the same aromatic "
                    "stabilization that makes cyclopentadiene itself remarkably acidic "
                    "(pK<sub>a</sub> &asymp; 16).</p>"
                    "<p>The two fused benzene rings delocalize the charge further still. That "
                    "combination is why a mild amine base like piperidine suffices, and why Fmoc "
                    "can be removed under <em>basic</em> conditions &mdash; orthogonal to Boc, "
                    "which requires acid. Being able to remove one protecting group without "
                    "touching the other is the foundation of solid-phase peptide synthesis.</p>"
                ),
            },
            {
                "title": "The mechanism of Fmoc deprotection",
                "source": "McMurry 10e, Problem 26.26",
                "stem": ("<p>After the fluorene C9 proton is removed, how is the protected amine "
                         "released?</p>"),
                "choices": [
                    "E1cB elimination expels the carbamate and forms dibenzofulvene; the "
                    "carbamate then loses CO<sub>2</sub> to give the free amine",

                    "The carbamate carbonyl undergoes nucleophilic acyl substitution by "
                    "piperidine",

                    "Piperidine displaces the amine by S<sub>N</sub>2 at the fluorenylmethyl "
                    "carbon",

                    "The amide bond of the peptide is hydrolyzed",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Elimination, then decarboxylation.</strong></p>"
                    "<p>This is a textbook <strong>E1cB</strong>: the carbanion formed in the "
                    "first step pushes electrons down to form a C=C while the carbamate oxygen "
                    "leaves. The alkene produced is <em>dibenzofulvene</em>.</p>"
                    "<p>The departed fragment is a carbamate anion, R&ndash;NH&ndash;CO<sub>2</sub>"
                    "<sup>&minus;</sup>, which is unstable and spontaneously loses CO<sub>2</sub> "
                    "to give the free amine &mdash; the same decarboxylation seen after Hofmann "
                    "and Curtius rearrangements.</p>"
                    "<p>Piperidine plays two roles: it is the base in step 1, and it then adds to "
                    "the electrophilic dibenzofulvene, scavenging it so it cannot react with the "
                    "newly freed amine. Note that nothing touches the peptide bonds &mdash; which "
                    "is precisely the point of a protecting group.</p>"
                ),
            },
            {
                "title": "Why no aldehyde or ketone side chains",
                "source": "McMurry 10e, Problem 26.35",
                "stem": ("<p>None of the twenty standard amino acids has an aldehyde or ketone "
                         "carbonyl group in its side chain.</p>"
                         "<p>What is the most likely chemical reason?</p>"),
                "choices": [
                    "Such carbonyls would react with amino groups to form imines and enamines, "
                    "competing with peptide bond formation",

                    "Aldehyde and ketone side chains would be too acidic to survive in cells",

                    "They would be too large to pack into a folded protein",

                    "They would be unable to participate in hydrogen bonding",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>They would react with the amino groups.</strong></p>"
                    "<p>Aldehydes and ketones are excellent electrophiles toward nitrogen "
                    "nucleophiles. A protein is full of amino groups &mdash; every N-terminus, "
                    "every lysine side chain &mdash; so a ketone or aldehyde side chain would "
                    "condense with them to give imines (Schiff bases) or enamines.</p>"
                    "<p>Those reactions would compete directly with the amide bonds that hold the "
                    "protein together, and would cross-link chains unpredictably. Amide "
                    "carbonyls, by contrast, are heavily deactivated by nitrogen lone-pair "
                    "donation and are effectively inert to further nucleophilic addition &mdash; "
                    "which is exactly why asparagine and glutamine <em>are</em> allowed.</p>"
                    "<p>Where biology does need a reactive carbonyl, it is installed as a "
                    "cofactor under tight control &mdash; pyridoxal phosphate being the classic "
                    "example.</p>"
                ),
            },
            {
                "title": "Which amino group reacts in lysine degradation",
                "source": "McMurry 10e, Problem 26.62 (step 1)",
                "stem": ("<p>The first step in the biological degradation of lysine is a "
                         "reductive amination with &alpha;-ketoglutarate, giving saccharopine.</p>"
                         "<p>What happens in the first mechanistic step?</p>"),
                "scheme": [mol("[NH3+][C@@H](CCCCN)C(=O)[O-]"), PLUS,
                           mol("[O-]C(=O)CCC(=O)C(=O)[O-]"),
                           arrow(["NADPH"]),
                           mol("[O-]C(=O)CC[C@H](C(=O)[O-])NCCCC[C@H]([NH3+])C(=O)[O-]")],
                "scheme_alt": ("Lysine and alpha-ketoglutarate combining with NADPH to give "
                               "saccharopine."),
                "choices": [
                    "The lysine <strong>side-chain</strong> (&epsilon;) amino group adds to the "
                    "ketone carbonyl of &alpha;-ketoglutarate",

                    "The lysine <strong>&alpha;</strong>-amino group adds to the ketone carbonyl "
                    "of &alpha;-ketoglutarate",

                    "NADPH reduces &alpha;-ketoglutarate to an alcohol before any C&ndash;N bond "
                    "forms",

                    "&alpha;-Ketoglutarate loses CO<sub>2</sub> to generate the electrophile",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The &epsilon;-amino group of the side chain.</strong></p>"
                    "<p>Lysine has two amino groups, and the product tells you which one reacted. "
                    "In saccharopine the lysine &alpha;-amino group and &alpha;-carboxyl are both "
                    "still intact and free &mdash; the new C&ndash;N bond is at the far end of "
                    "the side chain.</p>"
                    "<p>That group is a plain primary alkylamine, unencumbered by an adjacent "
                    "carboxylate, and it attacks the ketone carbonyl of &alpha;-ketoglutarate in "
                    "an ordinary nucleophilic addition to give a carbinolamine.</p>"
                    "<p>Note the order of events: C&ndash;N bond formation comes <em>first</em>. "
                    "NADPH is not involved until the third step &mdash; reduction before "
                    "condensation (choice C) would destroy the electrophile the amine needs.</p>"
                ),
            },
            {
                "title": "The second step: forming the imine",
                "source": "McMurry 10e, Problem 26.62 (step 2)",
                "stem": ("<p>In the same reductive amination, the amine has added to the ketone "
                         "to give a carbinolamine.</p><p>What happens next?</p>"),
                "choices": [
                    "Loss of water to give an imine (C=N)",
                    "Loss of CO<sub>2</sub> from the adjacent carboxylate",
                    "Addition of a second amine to the same carbon",
                    "Tautomerization to an enol",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Dehydration to the imine.</strong></p>"
                    "<p>The carbinolamine has an &ndash;OH and an &ndash;NH on the same carbon. "
                    "Protonating the hydroxyl turns it into water, and the nitrogen lone pair "
                    "pushes in to expel it, forming the C=N double bond.</p>"
                    "<p>This is the same three-part sequence you have seen for every reductive "
                    "amination: <strong>add, dehydrate, reduce</strong>. It is also why the "
                    "reaction needs a carbonyl in the first place &mdash; the C=N is the species "
                    "that hydride can actually reduce.</p>"
                    "<p>Enzymes accelerate this step by positioning acidic and basic residues to "
                    "handle the proton transfers, but the chemistry is identical to the "
                    "NaBH<sub>4</sub> reactions you would run in a flask.</p>"
                ),
            },
            {
                "title": "The role of NADPH",
                "source": "McMurry 10e, Problem 26.62 (step 3)",
                "stem": "<p>What does NADPH do in the final step of saccharopine formation?</p>",
                "choices": [
                    "It delivers a hydride to the C=N carbon, reducing the imine to a secondary "
                    "amine",

                    "It oxidizes the secondary amine back to an imine",

                    "It supplies the nitrogen atom that ends up in saccharopine",

                    "It catalyzes the loss of water from the carbinolamine",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>NADPH is a biological hydride donor.</strong></p>"
                    "<p>NADPH carries a hydrogen with both electrons on C4 of its dihydropyridine "
                    "ring. That hydride transfers to the electrophilic carbon of the protonated "
                    "imine, and the ring is left as the aromatic pyridinium NADP<sup>+</sup> "
                    "&mdash; the driving force for the transfer.</p>"
                    "<p>Functionally it is nature's NaBH<sub>4</sub>: same hydride chemistry, "
                    "delivered with complete stereochemical control because the enzyme binds the "
                    "cofactor and substrate in a fixed geometry.</p>"
                    "<p>The nitrogen came from lysine (choice C is wrong), and the reduction is "
                    "the last step, after the imine has already formed. Reversing the direction "
                    "&mdash; oxidizing an amine with NADP<sup>+</sup> &mdash; is exactly how this "
                    "pathway runs backwards during lysine biosynthesis.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch26.md",
              preview_name="PREVIEW_U26_Ch26.html",
              heading="CHEM 8C U26 — Chapter 26 question banks")
