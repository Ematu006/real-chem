#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 26 -- HOMEWORK banks.

One Canvas multiple-choice question per assigned textbook problem, using that
problem's own substrates and reagents:

  Amino Acids HW            26.30, 26.32, 26.53, 26.58
  Amino Acid Synthesis HW   26.36, 26.37, 26.40
  Amino Acid Mechanism HW   26.26, 26.35, 26.62

Where a textbook problem has several parts, the item is built on the part that
carries the problem's central idea, and the feedback walks through the
remaining parts so the whole problem is covered.

"HW" appears in the bank title, in every question title, and at the end of each
zip filename, matching the Chapter 24 homework banks.

Question data only; packaging lives in qtipack.py.

    python3 build_ch26_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch26_HW")

BIG = (250, 210)


BANKS = [
    {
        "id": "bank_amino_acids_hw",
        "zip_name": "CHEM8C_U26_Ch26_1_AminoAcids_HW.zip",
        "title": "CHEM 8C U26 HW - Amino Acids (Ch. 26)",
        "description": "Homework bank: one item per assigned problem -- 26.30, 26.32, "
                       "26.53, 26.58.",
        "questions": [
            {
                "title": "HW 26.30 - An invented L amino acid with R configuration",
                "source": "McMurry 10e, Problem 26.30",
                "stem": ("<p>Cysteine is the only standard amino acid that has "
                         "<strong>L</strong> stereochemistry but an <strong>R</strong> "
                         "configuration.</p>"
                         "<p>Problem 26.30 asks you to invent another one. Each structure below "
                         "is drawn with the same L arrangement as L-alanine. Which side chain "
                         "makes the &alpha; carbon <strong>R</strong>?</p>"),
                "choices": [
                    "&ndash;CH<sub>2</sub>Br",
                    "&ndash;CH<sub>3</sub>",
                    "&ndash;CH<sub>2</sub>OH",
                    "&ndash;CH<sub>2</sub>CH<sub>3</sub>",
                ],
                "choice_mols": [
                    ([mol("[NH3+][C@@H](CBr)C(=O)[O-]")], "L-Bromoalanine, R configuration"),
                    ([mol("[NH3+][C@@H](C)C(=O)[O-]")], "L-Alanine, S configuration"),
                    ([mol("[NH3+][C@@H](CO)C(=O)[O-]")], "L-Serine, S configuration"),
                    ([mol("[NH3+][C@@H](CC)C(=O)[O-]")],
                     "L-2-Aminobutanoate, S configuration"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>&ndash;CH<sub>2</sub>Br gives L-bromoalanine, which is R.</strong></p>"
                    "<p>All four structures have the <em>same</em> three-dimensional arrangement "
                    "&mdash; they are all L. What changes is the Cahn&ndash;Ingold&ndash;Prelog "
                    "<em>ranking</em>, and therefore the descriptor.</p>"
                    "<p>For a typical amino acid the priorities are "
                    "N &gt; CO<sub>2</sub>H &gt; R &gt; H, and that ordering makes every L amino "
                    "acid come out <strong>S</strong>. To flip it, the side chain has to "
                    "outrank the carboxyl group.</p>"
                    "<p>Compare the first atoms attached to each candidate side-chain carbon "
                    "against the carboxyl carbon's (O, O, O):</p>"
                    "<ul>"
                    "<li><strong>&ndash;CH<sub>3</sub></strong> gives (H, H, H) &mdash; loses.</li>"
                    "<li><strong>&ndash;CH<sub>2</sub>CH<sub>3</sub></strong> gives (C, H, H) "
                    "&mdash; loses.</li>"
                    "<li><strong>&ndash;CH<sub>2</sub>OH</strong> gives (O, H, H). Oxygen ties "
                    "oxygen at the first point of comparison, but then H beats nothing &mdash; "
                    "(O,O,O) still wins. Serine is S.</li>"
                    "<li><strong>&ndash;CH<sub>2</sub>Br</strong> gives (Br, H, H). Bromine "
                    "(Z = 35) outranks oxygen (Z = 8) outright, so this side chain wins and "
                    "priorities 2 and 3 swap &mdash; the descriptor becomes "
                    "<strong>R</strong>.</li>"
                    "</ul>"
                    "<p>This is exactly why cysteine (&ndash;CH<sub>2</sub>SH, sulfur Z = 16) is "
                    "R while the other nineteen are S. Any side chain whose first atom is heavier "
                    "than oxygen would work.</p>"
                ),
            },
            {
                "title": "HW 26.32 - Zwitterionic forms of amino acids",
                "source": "McMurry 10e, Problem 26.32(a)",
                "stem": ("<p>Problem 26.32 asks for the zwitterionic forms of Trp, Ile, Cys, and "
                         "His.</p>"
                         "<p>Which structure correctly shows <strong>tryptophan</strong> as its "
                         "zwitterion?</p>"),
                "choice_mol_size": BIG,
                "choices": [
                    "Tryptophan, &ndash;NH<sub>3</sub><sup>+</sup> and "
                    "&ndash;CO<sub>2</sub><sup>&minus;</sup>",

                    "Tryptophan, &ndash;NH<sub>2</sub> and &ndash;CO<sub>2</sub>H "
                    "(the neutral form)",

                    "Histidine as its zwitterion",

                    "Isoleucine as its zwitterion",
                ],
                "choice_mols": [
                    ([mol("[NH3+][C@@H](Cc1c[nH]c2ccccc12)C(=O)[O-]")],
                     "Tryptophan zwitterion, indole side chain"),
                    ([mol("N[C@@H](Cc1c[nH]c2ccccc12)C(=O)O")],
                     "Tryptophan neutral form"),
                    ([mol("[NH3+][C@@H](Cc1c[nH]cn1)C(=O)[O-]")],
                     "Histidine zwitterion, imidazole side chain"),
                    ([mol("CC[C@H](C)[C@@H]([NH3+])C(=O)[O-]")],
                     "Isoleucine zwitterion"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The indole side chain, with the amine protonated and the carboxyl "
                    "deprotonated.</strong></p>"
                    "<p>Two things must both be right. First the <em>side chain</em>: tryptophan "
                    "carries a bicyclic <strong>indole</strong> (benzene fused to pyrrole), which "
                    "distinguishes it from histidine's five-membered "
                    "<strong>imidazole</strong> (two nitrogens) and from isoleucine's "
                    "<em>sec</em>-butyl group.</p>"
                    "<p>Second the <em>charge state</em>: an amino acid has an acidic carboxyl "
                    "(pK<sub>a</sub> &asymp; 2) and a basic amine (conjugate acid "
                    "pK<sub>a</sub> &asymp; 9) in the same molecule, so the proton simply moves "
                    "from one to the other. The result carries both charges but is overall "
                    "neutral &mdash; and that salt-like character is why amino acids melt high "
                    "and dissolve in water. Choice B, the fully neutral form, is essentially "
                    "never the major species.</p>"
                    "<p><strong>All four parts of Problem 26.32,</strong> each drawn with "
                    "&ndash;NH<sub>3</sub><sup>+</sup> and &ndash;CO<sub>2</sub><sup>&minus;</sup>: "
                    "(a) <strong>Trp</strong>, indole-3-ylmethyl side chain; "
                    "(b) <strong>Ile</strong>, <em>sec</em>-butyl; "
                    "(c) <strong>Cys</strong>, &ndash;CH<sub>2</sub>SH; "
                    "(d) <strong>His</strong>, imidazol-4-ylmethyl.</p>"
                ),
            },
            {
                "title": "HW 26.53 - Restricted rotation about an amide bond",
                "source": "McMurry 10e, Problem 26.53",
                "stem": ("<p>At room temperature the <sup>1</sup>H NMR spectrum of "
                         "<em>N,N</em>-dimethylformamide shows three peaks: 2.9 &delta; "
                         "(singlet, 3H), 3.0 &delta; (singlet, 3H), and 8.0 &delta; (singlet, "
                         "1H). At 180&nbsp;&deg;C the spectrum shows only two peaks: 2.95 &delta; "
                         "(singlet, 6H) and 8.0 &delta; (singlet, 1H).</p>"
                         "<p>What explains this temperature dependence?</p>"),
                "scheme": [mol("CN(C)C=O")],
                "scheme_alt": "N,N-dimethylformamide.",
                "choices": [
                    "The C&ndash;N bond has partial double-bond character, so rotation is slow at "
                    "room temperature and the two methyls occupy different environments; heating "
                    "makes rotation fast and the signals average",

                    "The two methyl groups are constitutionally different and can never become "
                    "equivalent",

                    "DMF exists as two separate compounds at room temperature that interconvert "
                    "only on heating",

                    "Hydrogen bonding immobilizes one methyl group at room temperature and is "
                    "broken by heating",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Amide resonance restricts rotation.</strong></p>"
                    "<p>The nitrogen lone pair is delocalized into the carbonyl, so the real "
                    "structure is a hybrid with substantial C=N character. A partial double bond "
                    "cannot spin freely &mdash; the barrier in amides is roughly "
                    "75&ndash;85&nbsp;kJ/mol.</p>"
                    "<p>That freezes the two methyls into distinct environments: one lies "
                    "<em>cis</em> to the carbonyl oxygen, the other <em>trans</em>. They are "
                    "constitutionally identical (ruling out choice B) and become equivalent as "
                    "soon as rotation is fast &mdash; they are distinguishable only because "
                    "rotation is slow <em>on the NMR timescale</em>.</p>"
                    "<p>Heating to 180&nbsp;&deg;C supplies enough energy to rotate faster than "
                    "NMR can resolve, so the two 3H singlets coalesce into one 6H singlet. Note "
                    "the formyl H at 8.0 &delta; is unaffected throughout.</p>"
                    "<p>This same restricted rotation makes the peptide bond planar, which is the "
                    "structural basis of protein secondary structure.</p>"
                ),
            },
            {
                "title": "HW 26.58 - Aspartame structure and charge state",
                "source": "McMurry 10e, Problem 26.58",
                "stem": ("<p>Aspartame is the methyl ester of the dipeptide Asp-Phe, written "
                         "Asp-Phe-OCH<sub>3</sub>. Its isoelectric point is 5.9.</p>"
                         "<p>Which structure is the principal form in aqueous solution at "
                         "pH 5.9 &mdash; and also at physiological pH 7.3?</p>"),
                "choice_mol_size": BIG,
                "choices": [
                    "The zwitterion: N-terminal &ndash;NH<sub>3</sub><sup>+</sup> and aspartyl "
                    "side-chain &ndash;CO<sub>2</sub><sup>&minus;</sup>",

                    "The fully neutral form: &ndash;NH<sub>2</sub> and &ndash;CO<sub>2</sub>H",

                    "The cation: &ndash;NH<sub>3</sub><sup>+</sup> and &ndash;CO<sub>2</sub>H",

                    "The anion: &ndash;NH<sub>2</sub> and &ndash;CO<sub>2</sub><sup>&minus;</sup>",
                ],
                "choice_mols": [
                    ([mol("COC(=O)[C@@H](Cc1ccccc1)NC(=O)[C@@H]([NH3+])CC(=O)[O-]")],
                     "Aspartame zwitterion"),
                    ([mol("COC(=O)[C@@H](Cc1ccccc1)NC(=O)[C@@H](N)CC(=O)O")],
                     "Aspartame neutral form"),
                    ([mol("COC(=O)[C@@H](Cc1ccccc1)NC(=O)[C@@H]([NH3+])CC(=O)O")],
                     "Aspartame cation"),
                    ([mol("COC(=O)[C@@H](Cc1ccccc1)NC(=O)[C@@H](N)CC(=O)[O-]")],
                     "Aspartame anion"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Zwitterionic at both pH values.</strong></p>"
                    "<p><em>Part (a), the structure.</em> Peptides are written N-terminus first, "
                    "so aspartic acid supplies the amino end and phenylalanine the carboxyl end. "
                    "The &ldquo;-OCH<sub>3</sub>&rdquo; therefore sits on the "
                    "<strong>Phe C-terminal carboxyl</strong>. The Asp &alpha;-carboxyl is "
                    "consumed forming the peptide bond, which leaves the Asp "
                    "<em>side-chain</em> &ndash;CO<sub>2</sub>H as the only free acid.</p>"
                    "<p><em>Parts (b) and (c), the charge state.</em> Aspartame has just two "
                    "ionizable groups: the N-terminal amino group (conjugate acid "
                    "pK<sub>a</sub> &asymp; 9) and that side-chain carboxyl "
                    "(pK<sub>a</sub> &asymp; 4). Both pH 5.9 and pH 7.3 fall <em>between</em> "
                    "those values, so in both cases the carboxyl is deprotonated and the amine is "
                    "protonated &mdash; the same zwitterion, net charge zero. That is precisely "
                    "what an isoelectric point means.</p>"
                    "<p>You would have to go below pH &asymp; 4 to reach the cation or above "
                    "pH &asymp; 9 to reach the anion. Practical note: both the amide and the "
                    "ester hydrolyze slowly in water, which is why aspartame-sweetened drinks "
                    "lose sweetness over time.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_aa_synthesis_hw",
        "zip_name": "CHEM8C_U26_Ch26_2_AminoAcidSynthesis_HW.zip",
        "title": "CHEM 8C U26 HW - Amino Acid Synthesis (Ch. 26)",
        "description": "Homework bank: one item per assigned problem -- 26.36, 26.37, 26.40.",
        "questions": [
            {
                "title": "HW 26.36 - Acetamidomalonate synthesis",
                "source": "McMurry 10e, Problem 26.36(a)",
                "stem": ("<p>Problem 26.36 asks you to prepare leucine and tryptophan by the "
                         "<strong>acetamidomalonate</strong> method.</p>"
                         "<p>Which alkyl halide is required for <strong>leucine</strong>?</p>"),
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
                    "<p>Treating diethyl acetamidomalonate with sodium ethoxide gives a doubly "
                    "stabilized anion, which then does an S<sub>N</sub>2 alkylation. Everything "
                    "the halide contributes becomes the amino acid's <strong>side chain</strong>, "
                    "so read the side chain off the target and match it.</p>"
                    "<p>Leucine's side chain is "
                    "&ndash;CH<sub>2</sub>CH(CH<sub>3</sub>)<sub>2</sub>, so the halide is "
                    "BrCH<sub>2</sub>CH(CH<sub>3</sub>)<sub>2</sub>. It is primary, which matters "
                    "&mdash; the tertiary halide in choice D would give E2 elimination instead. "
                    "Choice B is one carbon short (that gives valine) and choice C is unbranched "
                    "(norleucine).</p>"
                    "<p><strong>Part (b), tryptophan:</strong> use "
                    "<strong>3-(bromomethyl)indole</strong>, since Trp's side chain is a "
                    "methylene bridge to the 3-position of indole.</p>"
                    "<p><strong>The final step in both cases</strong> is hot aqueous "
                    "H<sub>3</sub>O<sup>+</sup>, which does three jobs at once: hydrolyzes both "
                    "ethyl esters (releasing 2 EtOH), hydrolyzes the acetamido group to unmask "
                    "the free amine (releasing acetic acid), and decarboxylates the resulting "
                    "malonic acid (releasing CO<sub>2</sub>).</p>"
                ),
            },
            {
                "title": "HW 26.37 - Reductive amination",
                "source": "McMurry 10e, Problem 26.37(a)",
                "stem": ("<p>Problem 26.37 asks you to prepare methionine and isoleucine by "
                         "<strong>reductive amination</strong>.</p>"
                         "<p>Which &alpha;-keto acid gives <strong>methionine</strong>?</p>"),
                "scheme": [QMARK, arrow(["NH_3", "NaBH_4"]),
                           mol("CSCC[C@@H]([NH3+])C(=O)[O-]")],
                "scheme_alt": ("An unknown keto acid converted to methionine by reductive "
                               "amination."),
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
                    "<p>To plan a reductive amination, take the target and replace the "
                    "&alpha;-C&ndash;NH<sub>2</sub> bond with a C=O. Everything else &mdash; chain "
                    "length, the thioether, the carboxyl &mdash; must already be present.</p>"
                    "<p>Methionine is "
                    "CH<sub>3</sub>SCH<sub>2</sub>CH<sub>2</sub>CH(NH<sub>2</sub>)CO<sub>2</sub>H, "
                    "so the precursor is "
                    "CH<sub>3</sub>SCH<sub>2</sub>CH<sub>2</sub>COCO<sub>2</sub>H. Ammonia "
                    "condenses with that ketone to give an imine, which NaBH<sub>4</sub> "
                    "reduces. Choice B has no ketone; choice C is one CH<sub>2</sub> short; "
                    "choice D has the wrong thioether.</p>"
                    "<p><strong>Part (b), isoleucine:</strong> use "
                    "<strong>3-methyl-2-oxopentanoic acid</strong>, whose &alpha; carbon carries "
                    "both a methyl and an ethyl group, matching Ile's <em>sec</em>-butyl side "
                    "chain. (Branching one carbon further out would give leucine; one carbon "
                    "shorter would give valine.)</p>"
                    "<p>Both routes give <em>racemic</em> amino acid, since hydride adds to "
                    "either face of the planar imine &mdash; which is why enantioselective "
                    "hydrogenation is used when a single enantiomer is needed.</p>"
                ),
            },
            {
                "title": "HW 26.40 - Reactions of valine",
                "source": "McMurry 10e, Problem 26.40(b)",
                "stem": ("<p>Problem 26.40 asks you to predict the products of valine with four "
                         "different reagents.</p>"
                         "<p>What is the product with <strong>di-<em>tert</em>-butyl "
                         "dicarbonate</strong>?</p>"),
                "scheme": [mol("CC(C)[C@@H]([NH3+])C(=O)[O-]"), PLUS,
                           mol("CC(C)(C)OC(=O)OC(=O)OC(C)(C)C"),
                           arrow(["Et_3N"]), QMARK],
                "scheme_alt": ("Valine treated with di-tert-butyl dicarbonate and "
                               "triethylamine."),
                "choices": [
                    "<em>N</em>-(<em>tert</em>-Butoxycarbonyl)valine",
                    "<em>tert</em>-Butyl valinate (the ester)",
                    "<em>N</em>-Acetylvaline",
                    "Ethyl valinate",
                ],
                "choice_mols": [
                    ([mol("CC(C)[C@@H](NC(=O)OC(C)(C)C)C(=O)O")], "N-Boc-valine"),
                    ([mol("CC(C)[C@@H](N)C(=O)OC(C)(C)C")], "tert-Butyl valinate"),
                    ([mol("CC(=O)N[C@@H](C(C)C)C(=O)O")], "N-Acetylvaline"),
                    ([mol("CCOC(=O)[C@@H](N)C(C)C")], "Ethyl valinate"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The nitrogen is acylated, not the carboxyl.</strong></p>"
                    "<p>Boc<sub>2</sub>O is an anhydride, so it undergoes nucleophilic acyl "
                    "substitution &mdash; and the nucleophile available on valine is the amino "
                    "group. The product is a <strong>carbamate</strong>; the by-products are "
                    "<em>tert</em>-butanol and CO<sub>2</sub>. Boc protection makes the nitrogen "
                    "non-nucleophilic, which is what allows controlled peptide coupling, and it "
                    "comes off with trifluoroacetic acid under conditions mild enough to leave "
                    "peptide bonds intact.</p>"
                    "<p><strong>The other parts of Problem 26.40:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) CH<sub>3</sub>CH<sub>2</sub>OH, acid</strong> &mdash; "
                    "Fischer esterification of the <em>carboxyl</em>, giving ethyl valinate "
                    "(choice D). Note this protects the opposite end from Boc.</li>"
                    "<li><strong>(c) KOH, H<sub>2</sub>O</strong> &mdash; an acid&ndash;base "
                    "reaction. The base removes the proton from "
                    "&ndash;NH<sub>3</sub><sup>+</sup>, giving the potassium carboxylate salt "
                    "with a free &ndash;NH<sub>2</sub>.</li>"
                    "<li><strong>(d) CH<sub>3</sub>COCl, pyridine; then H<sub>2</sub>O</strong> "
                    "&mdash; acylation of the nitrogen by an acid chloride, giving "
                    "<em>N</em>-acetylvaline (choice C).</li>"
                    "</ul>"
                ),
            },
        ],
    },
    {
        "id": "bank_aa_mechanism_hw",
        "zip_name": "CHEM8C_U26_Ch26_3_AminoAcidMechanism_HW.zip",
        "title": "CHEM 8C U26 HW - Amino Acid Mechanism (Ch. 26)",
        "description": "Homework bank: one item per assigned problem -- 26.26, 26.35, 26.62.",
        "questions": [
            {
                "title": "HW 26.26 - Fmoc removal by piperidine",
                "source": "McMurry 10e, Problem 26.26",
                "stem": ("<p>An Fmoc protecting group is removed from an amino acid by treatment "
                         "with the amine base <strong>piperidine</strong>.</p>"
                         "<p>Which mechanism accounts for this?</p>"),
                "scheme": [mol("OC(=O)CNC(=O)OCC1c2ccccc2-c2ccccc21")],
                "scheme_alt": "An Fmoc-protected amino acid.",
                "choices": [
                    "Piperidine removes the fluorene C9 proton; E1cB elimination expels the "
                    "carbamate and forms dibenzofulvene; the carbamate then loses CO<sub>2</sub> "
                    "to release the free amine",

                    "Piperidine attacks the carbamate carbonyl in a nucleophilic acyl "
                    "substitution, displacing the amine directly",

                    "Piperidine displaces the amine by S<sub>N</sub>2 at the fluorenylmethyl "
                    "carbon",

                    "Piperidine hydrolyzes the peptide's amide bonds, releasing the amino acid",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Deprotonation, E1cB elimination, then decarboxylation.</strong></p>"
                    "<p><em>Why that proton comes off so easily.</em> Fluorene's five-membered "
                    "ring is a cyclopentadiene fused to two benzene rings. Removing the C9 "
                    "hydrogen leaves a carbanion whose lone pair completes a 6 &pi;-electron "
                    "cyclic system &mdash; the anion is <strong>aromatic</strong>, the same "
                    "stabilization that makes cyclopentadiene remarkably acidic. That is why a "
                    "mild amine base suffices.</p>"
                    "<p><em>The elimination.</em> That carbanion pushes electrons down to form a "
                    "C=C while the carbamate oxygen leaves &mdash; a textbook E1cB. The alkene "
                    "produced is <strong>dibenzofulvene</strong>.</p>"
                    "<p><em>The release.</em> The departing fragment is a carbamate anion, "
                    "R&ndash;NH&ndash;CO<sub>2</sub><sup>&minus;</sup>, which spontaneously loses "
                    "CO<sub>2</sub> to give the free amine &mdash; the same decarboxylation seen "
                    "after Hofmann and Curtius rearrangements.</p>"
                    "<p>Piperidine plays two roles: base in the first step, then nucleophile that "
                    "scavenges the electrophilic dibenzofulvene so it cannot react with the newly "
                    "freed amine. Crucially, nothing touches the peptide bonds (ruling out choice "
                    "D) &mdash; and because Fmoc comes off with <em>base</em> while Boc requires "
                    "<em>acid</em>, the two are orthogonal, which is the foundation of "
                    "solid-phase peptide synthesis.</p>"
                ),
            },
            {
                "title": "HW 26.35 - Why no aldehyde or ketone side chains",
                "source": "McMurry 10e, Problem 26.35",
                "stem": ("<p>Looking at the side chains of the twenty standard amino acids, none "
                         "contains an aldehyde or ketone carbonyl group.</p>"
                         "<p>Is this an accident, or is there a chemical reason?</p>"),
                "choices": [
                    "A chemical reason: such carbonyls would react with amino groups to form "
                    "imines and enamines, competing with peptide bond formation and cross-linking "
                    "chains",

                    "A chemical reason: aldehyde and ketone side chains would be too acidic to "
                    "survive at physiological pH",

                    "A steric reason: they would be too bulky to pack into a folded protein",

                    "It is an accident of evolution; there is no chemical barrier",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>They would react with the amino groups.</strong></p>"
                    "<p>Aldehydes and ketones are excellent electrophiles toward nitrogen "
                    "nucleophiles, and a protein is full of amino groups &mdash; every "
                    "N-terminus, every lysine side chain. A ketone or aldehyde side chain would "
                    "condense with them to form imines (Schiff bases), and with secondary amines "
                    "to form enamines.</p>"
                    "<p>Those reactions would compete directly with the amide bonds holding the "
                    "protein together, and would cross-link chains unpredictably. So this is not "
                    "an oversight &mdash; a reactive carbonyl in a side chain is chemically "
                    "incompatible with a polymer built from amines and carboxyls.</p>"
                    "<p>Amide carbonyls, by contrast, are heavily deactivated by nitrogen "
                    "lone-pair donation and are effectively inert to nucleophilic addition, which "
                    "is exactly why asparagine and glutamine <em>are</em> permitted. Where "
                    "biology genuinely needs a reactive carbonyl, it installs one as a tightly "
                    "controlled cofactor &mdash; pyridoxal phosphate being the classic "
                    "example.</p>"
                ),
            },
            {
                "title": "HW 26.62 - Reductive amination of lysine",
                "source": "McMurry 10e, Problem 26.62",
                "stem": ("<p>The first step in the biological degradation of lysine is a "
                         "reductive amination with &alpha;-ketoglutarate to give saccharopine, "
                         "using NADPH as the reducing agent.</p>"
                         "<p>Which sequence of steps is correct?</p>"),
                "scheme": [mol("[NH3+][C@@H](CCCCN)C(=O)[O-]"), PLUS,
                           mol("[O-]C(=O)CCC(=O)C(=O)[O-]"),
                           arrow(["NADPH"]),
                           mol("[O-]C(=O)CC[C@H](C(=O)[O-])NCCCC[C@H]([NH3+])C(=O)[O-]")],
                "scheme_alt": ("Lysine and alpha-ketoglutarate combining with NADPH to give "
                               "saccharopine."),
                "choices": [
                    "The lysine <strong>side-chain</strong> amino group adds to the ketone; loss "
                    "of water gives an imine; NADPH delivers hydride to reduce it",

                    "NADPH first reduces &alpha;-ketoglutarate to an alcohol, which the amino "
                    "group then displaces by S<sub>N</sub>2",

                    "The lysine <strong>&alpha;</strong>-amino group adds to the ketone; the "
                    "adduct then decarboxylates and is reduced",

                    "The amino and keto groups swap directly by transamination, with no reduction "
                    "step",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Add, dehydrate, reduce &mdash; the standard reductive amination "
                    "sequence.</strong></p>"
                    "<p><em>Step 1, which nitrogen.</em> Lysine has two amino groups, and the "
                    "product tells you which reacted: in saccharopine the lysine &alpha;-amino "
                    "group and &alpha;-carboxyl are both still free, and the new C&ndash;N bond "
                    "sits at the far end of the side chain. So it is the "
                    "<strong>&epsilon;-amino</strong> group &mdash; an ordinary primary "
                    "alkylamine, unencumbered by an adjacent carboxylate &mdash; that adds to the "
                    "ketone carbonyl of &alpha;-ketoglutarate, giving a carbinolamine.</p>"
                    "<p><em>Step 2.</em> Protonation of that &ndash;OH and loss of water gives "
                    "the C=N imine. This is the species hydride can actually reduce, which is why "
                    "dehydration must precede reduction &mdash; reducing the ketone first "
                    "(choice B) would destroy the electrophile the amine needs.</p>"
                    "<p><em>Step 3.</em> NADPH carries a hydrogen with both electrons on C4 of "
                    "its dihydropyridine ring and transfers it as a <strong>hydride</strong> to "
                    "the imine carbon; the cofactor is left as aromatic NADP<sup>+</sup>, which "
                    "is the driving force. Functionally NADPH is nature's NaBH<sub>4</sub>, but "
                    "with complete stereochemical control because the enzyme fixes the "
                    "geometry.</p>"
                    "<p>Note this is <em>not</em> a transamination (choice D): the nitrogen is "
                    "not transferred away, and both fragments remain covalently joined in the "
                    "product.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch26_HW.md",
              preview_name="PREVIEW_U26_Ch26_HW.html",
              heading="CHEM 8C U26 — Chapter 26 HW banks")
