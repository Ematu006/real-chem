#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 24 -- HOMEWORK banks.

One Canvas multiple-choice question per assigned textbook problem, using that
problem's own substrates and reagents:

  Amine Synthesis HW   24.53, 24.54, 24.57, 24.58
  Amine Mechanism HW   24.30, 24.31, 24.32, 24.33, 24.34, 24.44, 24.62, 24.64

Where a textbook problem has several parts, the item is built on the part that
carries the problem's central idea, and the feedback walks through the
remaining parts so the whole problem is covered.

"HW" appears in the bank title, in every question title, and at the end of each
zip filename, so the instructor can tell these apart from the sampler banks.

Question data only; packaging lives in qtipack.py.

    python3 build_ch24_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch24_HW")

PAIR = (165, 140)


BANKS = [
    {
        "id": "bank_amine_synthesis_hw",
        "zip_name": "CHEM8C_U26_Ch24_1_AmineSynthesis_HW.zip",
        "title": "CHEM 8C U26 HW - Amine Synthesis (Ch. 24)",
        "description": "Homework bank: one item per assigned problem -- 24.53, 24.54, "
                       "24.57, 24.58.",
        "questions": [
            {
                "title": "HW 24.53 - Amines from 1-butanol",
                "source": "McMurry 10e, Problem 24.53(a)",
                "stem": ("<p>Problem 24.53 asks you to prepare several substances from "
                         "<strong>1-butanol</strong>.</p>"
                         "<p>Which sequence gives <strong>butylamine</strong>?</p>"),
                "scheme": [mol("OCCCC"), arrow(["?"]), mol("NCCCC")],
                "scheme_alt": "1-Butanol converted to butylamine by unknown reagents.",
                "choices": [
                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaN<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub>, then H<sub>2</sub>O",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaCN &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub>, then H<sub>2</sub>O",

                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 3. 2 NH<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 4. Br<sub>2</sub>, NaOH",

                    "NH<sub>3</sub>, heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Bromide, then azide, then reduce.</strong></p>"
                    "<p>PBr<sub>3</sub> gives 1-bromobutane; azide displaces bromide by "
                    "S<sub>N</sub>2; LiAlH<sub>4</sub> reduces the alkyl azide to the primary "
                    "amine. Azide is the right nucleophile here because RN<sub>3</sub> is "
                    "<em>not</em> nucleophilic, so no over-alkylation is possible &mdash; unlike "
                    "choice D, where ammonia gives a mixture of 1&deg;, 2&deg;, 3&deg;, and "
                    "quaternary products.</p>"
                    "<p><strong>The rest of Problem 24.53, all from 1-butanol:</strong></p>"
                    "<ul>"
                    "<li><strong>(b) Dibutylamine</strong> &mdash; oxidize to butanoic acid "
                    "(CrO<sub>3</sub>), form the acid chloride (SOCl<sub>2</sub>), acylate with "
                    "the butylamine from part (a), then reduce the amide with "
                    "LiAlH<sub>4</sub>.</li>"
                    "<li><strong>(c) Propylamine</strong> (one carbon shorter) &mdash; oxidize, "
                    "SOCl<sub>2</sub>, NH<sub>3</sub> to the amide, then Hofmann rearrangement "
                    "with Br<sub>2</sub>/NaOH. That is choice C above.</li>"
                    "<li><strong>(d) Pentylamine</strong> (one carbon longer) &mdash; PBr<sub>3</sub>, "
                    "then NaCN, then LiAlH<sub>4</sub>. That is choice B.</li>"
                    "<li><strong>(e) <em>N,N</em>-Dimethylbutylamine</strong> &mdash; oxidize to "
                    "butanal with the Dess&ndash;Martin periodinane, then reductive amination with "
                    "(CH<sub>3</sub>)<sub>2</sub>NH/NaBH<sub>4</sub>.</li>"
                    "<li><strong>(f) Propene</strong> &mdash; take the propylamine from (c), "
                    "exhaustively methylate with excess CH<sub>3</sub>I, then Ag<sub>2</sub>O/"
                    "H<sub>2</sub>O and heat for a Hofmann elimination.</li>"
                    "</ul>"
                    "<p>Notice that three of the six answers differ only in one reagent "
                    "&mdash; N<sub>3</sub><sup>&minus;</sup> keeps the carbon count, "
                    "CN<sup>&minus;</sup> adds one, and Br<sub>2</sub>/NaOH removes one.</p>"
                ),
            },
            {
                "title": "HW 24.54 - Products from pentanoic acid",
                "source": "McMurry 10e, Problem 24.54(f)",
                "stem": ("<p>Problem 24.54 asks you to prepare several substances from "
                         "<strong>pentanoic acid</strong>.</p>"
                         "<p>Which sequence gives <strong>hexylamine</strong>?</p>"),
                "scheme": [mol("OC(=O)CCCC"), arrow(["?"]), mol("NCCCCCC")],
                "scheme_alt": "Pentanoic acid converted to hexylamine by unknown reagents.",
                "choices": [
                    "1. BH<sub>3</sub>, then H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 3. NaCN &nbsp;&rarr;&nbsp; "
                    "4. LiAlH<sub>4</sub>",

                    "1. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 2. 2 NH<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 3. LiAlH<sub>4</sub>",

                    "1. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 2. 2 NH<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 3. Br<sub>2</sub>, NaOH",

                    "1. Br<sub>2</sub>, PBr<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "2. H<sub>2</sub>O &nbsp;&rarr;&nbsp; 3. NH<sub>3</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Reduce, brominate, cyanide, reduce.</strong></p>"
                    "<p>C<sub>5</sub> acid &rarr; C<sub>6</sub> amine means one carbon must be "
                    "added, and only cyanide does that. But cyanide needs an alkyl halide, which "
                    "you cannot make directly from an acid &mdash; so reduce to 1-pentanol with "
                    "BH<sub>3</sub> first, then PBr<sub>3</sub>, then NaCN to hexanenitrile, then "
                    "LiAlH<sub>4</sub>.</p>"
                    "<p><strong>The rest of Problem 24.54, all from pentanoic acid:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) Pentanamide</strong> &mdash; SOCl<sub>2</sub>, then "
                    "2 NH<sub>3</sub>. This amide is the branch point for (b) and (c).</li>"
                    "<li><strong>(b) Butylamine</strong> (C<sub>4</sub>) &mdash; from the amide, "
                    "Br<sub>2</sub>/NaOH (Hofmann rearrangement, loses the carbonyl carbon as "
                    "CO<sub>2</sub>). Choice C.</li>"
                    "<li><strong>(c) Pentylamine</strong> (C<sub>5</sub>) &mdash; from the same "
                    "amide, LiAlH<sub>4</sub>, which keeps every carbon. Choice B.</li>"
                    "<li><strong>(d) 2-Bromopentanoic acid</strong> &mdash; "
                    "Hell&ndash;Volhard&ndash;Zelinskii: Br<sub>2</sub>/PBr<sub>3</sub>, then "
                    "H<sub>2</sub>O.</li>"
                    "<li><strong>(e) Hexanenitrile</strong> &mdash; the first three steps of the "
                    "correct answer, stopping before the reduction.</li>"
                    "</ul>"
                    "<p>Parts (b), (c), and (f) give C<sub>4</sub>, C<sub>5</sub>, and "
                    "C<sub>6</sub> amines from the same C<sub>5</sub> acid &mdash; counting "
                    "carbons before choosing reagents is the whole skill here.</p>"
                ),
            },
            {
                "title": "HW 24.57 - Routes to pentylamine",
                "source": "McMurry 10e, Problem 24.57(d)",
                "stem": ("<p>Problem 24.57 asks how to prepare <strong>pentylamine</strong> from "
                         "seven different starting materials.</p>"
                         "<p>Which of these requires a <strong>Hofmann rearrangement</strong> "
                         "(Br<sub>2</sub>, NaOH) to reach pentylamine?</p>"),
                "scheme": [QMARK, arrow(["Br_2, NaOH", "H_2O"]), mol("NCCCCC")],
                "scheme_alt": ("An unknown starting material converted to pentylamine by bromine "
                               "and sodium hydroxide."),
                "choices": [
                    "Hexanamide",
                    "Pentanamide",
                    "Pentanenitrile",
                    "Pentanoic acid",
                ],
                "choice_mols": [
                    ([mol("NC(=O)CCCCC")], "Hexanamide, six carbons"),
                    ([mol("NC(=O)CCCC")], "Pentanamide, five carbons"),
                    ([mol("N#CCCCC")], "Pentanenitrile, five carbons"),
                    ([mol("OC(=O)CCCC")], "Pentanoic acid, five carbons"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Hexanamide &mdash; the only C<sub>6</sub> option.</strong></p>"
                    "<p>The Hofmann rearrangement converts RCONH<sub>2</sub> to RNH<sub>2</sub> "
                    "and expels the carbonyl carbon as CO<sub>2</sub>, so the amine always has "
                    "<em>one fewer carbon</em> than the amide. To land on a five-carbon amine you "
                    "must start from a six-carbon amide.</p>"
                    "<p>Pentanamide (choice B) also gives an amine with Br<sub>2</sub>/NaOH "
                    "&mdash; but butylamine, not pentylamine.</p>"
                    "<p><strong>The rest of Problem 24.57, all to pentylamine:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) Pentanamide</strong> &mdash; LiAlH<sub>4</sub> (keeps all "
                    "five carbons).</li>"
                    "<li><strong>(b) Pentanenitrile</strong> &mdash; LiAlH<sub>4</sub>.</li>"
                    "<li><strong>(c) 1-Butene</strong> &mdash; hydroboration&ndash;oxidation to "
                    "1-butanol, PBr<sub>3</sub>, NaCN (adds the fifth carbon), "
                    "LiAlH<sub>4</sub>.</li>"
                    "<li><strong>(e) 1-Butanol</strong> &mdash; PBr<sub>3</sub>, NaCN, "
                    "LiAlH<sub>4</sub>.</li>"
                    "<li><strong>(f) 5-Decene</strong> &mdash; ozonolysis (O<sub>3</sub>; then "
                    "Zn, H<sub>3</sub>O<sup>+</sup>) cleaves it into two pentanals, then "
                    "reductive amination with NH<sub>3</sub>/NaBH<sub>4</sub>.</li>"
                    "<li><strong>(g) Pentanoic acid</strong> &mdash; SOCl<sub>2</sub>, "
                    "2 NH<sub>3</sub> to the amide, then LiAlH<sub>4</sub>.</li>"
                    "</ul>"
                ),
            },
            {
                "title": "HW 24.58 - Ephedrine by reductive amination",
                "source": "McMurry 10e, Problem 24.58",
                "stem": ("<p>Ephedrine, once widely used to treat bronchial asthma, can be made "
                         "by a single <strong>reductive amination</strong>.</p>"
                         "<p>Which pair of starting materials would you use?</p>"),
                "scheme": [QMARK, arrow(["NaBH_4", "CH_3OH"]),
                           mol("CNC(C)C(O)c1ccccc1")],
                "scheme_alt": ("An unknown carbonyl compound and amine combining under reductive "
                               "amination conditions to give ephedrine."),
                "choice_mol_size": PAIR,
                "choices": [
                    "1-Hydroxy-1-phenyl-2-propanone + methylamine",
                    "1-Phenyl-1,2-propanedione + methylamine",
                    "1-Phenyl-2-propanone + methylamine",
                    "Benzaldehyde + methylamine",
                ],
                "choice_mols": [
                    ([mol("CC(=O)C(O)c1ccccc1"), PLUS, mol("CN")],
                     "1-Hydroxy-1-phenyl-2-propanone plus methylamine"),
                    ([mol("CC(=O)C(=O)c1ccccc1"), PLUS, mol("CN")],
                     "1-Phenyl-1,2-propanedione plus methylamine"),
                    ([mol("CC(=O)Cc1ccccc1"), PLUS, mol("CN")],
                     "1-Phenyl-2-propanone plus methylamine"),
                    ([mol("O=Cc1ccccc1"), PLUS, mol("CN")], "Benzaldehyde plus methylamine"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The &alpha;-hydroxy ketone plus methylamine.</strong></p>"
                    "<p>To plan a reductive amination, find the carbon bearing nitrogen in the "
                    "target and mentally replace its C&ndash;N bond with a C=O. In ephedrine that "
                    "carbon carries a methyl and an H, so the precursor is a ketone at that "
                    "position &mdash; and every other feature, including the benzylic "
                    "&ndash;OH, must already be present in the starting material.</p>"
                    "<p>The amine partner is whatever ends up on nitrogen: a single methyl group, "
                    "so methylamine. Condensation gives an iminium ion, which NaBH<sub>4</sub> "
                    "reduces to the secondary amine.</p>"
                    "<p>Choice C is missing the hydroxyl group entirely; choice B would require "
                    "reactions at two adjacent carbons; choice D has the wrong carbon "
                    "skeleton.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_amine_mechanism_hw",
        "zip_name": "CHEM8C_U26_Ch24_2_AmineMechanism_HW.zip",
        "title": "CHEM 8C U26 HW - Amine Mechanism (Ch. 24)",
        "description": "Homework bank: one item per assigned problem -- 24.30, 24.31, 24.32, "
                       "24.33, 24.34, 24.44, 24.62, 24.64.",
        "questions": [
            {
                "title": "HW 24.30 - Gabriel synthesis",
                "source": "McMurry 10e, Problem 24.30(a)",
                "stem": "<p>What is the organic product of the sequence shown?</p>",
                "scheme": [mol("Cc1ccccc1CBr"),
                           arrow(["1. sodium phthalimide", "2. ‾OH, H_2O"]), QMARK],
                "scheme_alt": ("2-Methylbenzyl bromide treated with sodium phthalimide, then "
                               "aqueous hydroxide."),
                "choices": [
                    "(2-Methylphenyl)methanamine",
                    "<em>N</em>-(2-Methylbenzyl)phthalimide",
                    "2-Methylbenzyl alcohol",
                    "2-Methylbenzoic acid",
                ],
                "choice_mols": [
                    ([mol("Cc1ccccc1CN")], "(2-Methylphenyl)methanamine"),
                    ([mol("Cc1ccccc1CN1C(=O)c2ccccc2C1=O")],
                     "N-(2-methylbenzyl)phthalimide, the intermediate"),
                    ([mol("OCc1ccccc1C")], "2-Methylbenzyl alcohol"),
                    ([mol("OC(=O)c1ccccc1C")], "2-Methylbenzoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A primary amine.</strong></p>"
                    "<p>The phthalimide anion &mdash; stabilized by two flanking carbonyls, so "
                    "easily formed &mdash; does an S<sub>N</sub>2 displacement on the benzylic "
                    "bromide, giving the <em>N</em>-alkylphthalimide (choice B, an isolable "
                    "intermediate). Aqueous hydroxide then hydrolyzes both amide linkages, "
                    "releasing the free primary amine plus phthalate.</p>"
                    "<p>The nitrogen ends up exactly where the leaving group was, with no change "
                    "in carbon count. Part (b) of this problem is the same chemistry on "
                    "1-chloro-3-methylbutane, giving 3-methylbutan-1-amine.</p>"
                    "<p><strong>Why no over-alkylation:</strong> once alkylated, the imide "
                    "nitrogen still has its lone pair delocalized into both carbonyls, so it is "
                    "far too unreactive to attack a second alkyl halide. Contrast direct "
                    "alkylation of ammonia, where each product is <em>more</em> nucleophilic than "
                    "the last.</p>"
                ),
            },
            {
                "title": "HW 24.31 - Reductive amination",
                "source": "McMurry 10e, Problem 24.31(a)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("CC(C)C(=O)c1ccccc1"), PLUS, txt("(CH_3)_2NH"),
                           arrow(["NaBH_4", "CH_3CH_2OH"]), QMARK],
                "scheme_alt": ("2-Methyl-1-phenyl-1-propanone with dimethylamine and sodium "
                               "borohydride in ethanol."),
                "choices": [
                    "<em>N,N</em>-Dimethyl-2-methyl-1-phenylpropan-1-amine",
                    "2-Methyl-1-phenylpropan-1-amine",
                    "2-Methyl-1-phenyl-1-propanol",
                    "2-Methyl-1-phenyl-1-propanone (no reaction)",
                ],
                "choice_mols": [
                    ([mol("CC(C)C(N(C)C)c1ccccc1")],
                     "N,N-dimethyl-2-methyl-1-phenylpropan-1-amine"),
                    ([mol("CC(C)C(N)c1ccccc1")], "2-Methyl-1-phenylpropan-1-amine"),
                    ([mol("CC(C)C(O)c1ccccc1")], "2-Methyl-1-phenyl-1-propanol"),
                    ([mol("CC(C)C(=O)c1ccccc1")], "The unchanged ketone"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A tertiary amine.</strong></p>"
                    "<p>Dimethylamine adds to the ketone to give a carbinolamine, which loses "
                    "water. Because the nitrogen already bears two methyls it has no second "
                    "N&ndash;H to lose, so it forms an <strong>iminium ion</strong> rather than a "
                    "neutral imine. NaBH<sub>4</sub> then reduces that cation to the amine.</p>"
                    "<p>NaBH<sub>4</sub> is chosen deliberately: it reduces iminium ions much "
                    "faster than ketones, so the starting material survives long enough to be "
                    "converted. Simple hydride attack on the C=O would give choice C.</p>"
                    "<p>Part (b) of this problem runs the same reaction on norbornan-2-one with "
                    "pyrrolidine, and gives <em>both</em> diastereomers &mdash; hydride can "
                    "approach the flat iminium from either face of the bicyclic framework.</p>"
                ),
            },
            {
                "title": "HW 24.32 - Hofmann rearrangement of an amide",
                "source": "McMurry 10e, Problem 24.32(a)",
                "stem": "<p>What is the amine product of the reaction shown?</p>",
                "scheme": [mol("NC(=O)CC(C)C"), arrow(["Br_2, NaOH", "H_2O"]), QMARK],
                "scheme_alt": ("3-Methylbutanamide treated with bromine and sodium hydroxide in "
                               "water."),
                "choices": [
                    "2-Methylpropan-1-amine",
                    "3-Methylbutan-1-amine",
                    "3-Methylbutanoic acid",
                    "3-Methylbutanenitrile",
                ],
                "choice_mols": [
                    ([mol("NCC(C)C")], "2-Methylpropan-1-amine, four carbons"),
                    ([mol("NCCC(C)C")], "3-Methylbutan-1-amine, five carbons"),
                    ([mol("OC(=O)CC(C)C")], "3-Methylbutanoic acid"),
                    ([mol("N#CCC(C)C")], "3-Methylbutanenitrile"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>One carbon shorter: C<sub>5</sub> amide &rarr; C<sub>4</sub> "
                    "amine.</strong></p>"
                    "<p>Base removes an N&ndash;H proton; the amide anion attacks Br<sub>2</sub> "
                    "to give an <em>N</em>-bromoamide; base removes the second N&ndash;H. That "
                    "anion now carries an excellent leaving group on nitrogen, and the alkyl "
                    "group <strong>migrates from carbon to nitrogen</strong> at the same moment "
                    "bromide departs.</p>"
                    "<p>Because migration and loss of bromide are concerted, no free nitrene "
                    "forms and the migrating group keeps its stereochemistry. The product is an "
                    "isocyanate, R&ndash;N=C=O; water adds to give a carbamic acid, which loses "
                    "CO<sub>2</sub>.</p>"
                    "<p>Part (d) of this problem applies the same reaction to "
                    "indane-2-carboxamide, giving 2-aminoindane and CO<sub>2</sub>.</p>"
                ),
            },
            {
                "title": "HW 24.33 - Curtius rearrangement",
                "source": "McMurry 10e, Problem 24.33(a)",
                "stem": "<p>What is the amine product of the sequence shown?</p>",
                "scheme": [mol("O=C(Cl)C12CCCCC1CCCC2"),
                           arrow(["1. NaN_3", "2. H_2O, heat"]), QMARK],
                "scheme_alt": ("A decalin-4a-carbonyl chloride treated with sodium azide, then "
                               "water and heat."),
                "choices": [
                    "The amine at the ring-fusion carbon, plus N<sub>2</sub> and CO<sub>2</sub>",
                    "The primary amide, with no loss of carbon",
                    "The carboxylic acid",
                    "The aminomethyl compound, with the nitrogen one carbon further out",
                ],
                "choice_mols": [
                    ([mol("NC12CCCCC1CCCC2")], "The ring-fusion amine, one carbon shorter"),
                    ([mol("NC(=O)C12CCCCC1CCCC2")], "The primary amide"),
                    ([mol("OC(=O)C12CCCCC1CCCC2")], "The carboxylic acid"),
                    ([mol("NCC12CCCCC1CCCC2")], "The aminomethyl compound"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The nitrogen ends up directly on the ring-fusion carbon.</strong></p>"
                    "<p>Azide displaces chloride to give an acyl azide. Heating triggers the "
                    "<strong>Curtius rearrangement</strong>: the alkyl group migrates from carbon "
                    "to nitrogen as N<sub>2</sub> leaves, giving an isocyanate. Water then adds, "
                    "and the carbamic acid loses CO<sub>2</sub>.</p>"
                    "<p>Net result: RCOCl &rarr; RNH<sub>2</sub>, with the original carbonyl "
                    "carbon departing as CO<sub>2</sub>. That is why choice D is wrong &mdash; the "
                    "nitrogen replaces the carbonyl carbon rather than sitting beyond it.</p>"
                    "<p>Curtius and Hofmann (Problem 24.32) are the same rearrangement reached "
                    "from different starting materials: both proceed through an isocyanate and "
                    "both shorten the chain by one carbon. Part (b) of this problem runs the "
                    "Curtius on 3-butenoyl chloride to give allylamine.</p>"
                ),
            },
            {
                "title": "HW 24.34 - Diazotization of aniline",
                "source": "McMurry 10e, Problem 24.34",
                "stem": ("<p>Diazotization of aniline begins with formation of NO<sup>+</sup> by "
                         "dehydration of nitrous acid with sulfuric acid. The aniline nitrogen "
                         "then acts as the nucleophile.</p>"
                         "<p>What electrophile does the aniline nitrogen attack?</p>"),
                "scheme": [mol("Nc1ccccc1"), arrow(["HNO_2", "H_2SO_4"]),
                           mol("N#[N+]c1ccccc1")],
                "scheme_alt": ("Aniline treated with nitrous acid and sulfuric acid to give the "
                               "benzenediazonium ion."),
                "choices": [
                    "The nitrosonium ion, NO<sup>+</sup>",
                    "Nitrous acid itself, HNO<sub>2</sub>",
                    "The nitronium ion, NO<sub>2</sub><sup>+</sup>",
                    "Molecular nitrogen, N<sub>2</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The nitrosonium ion.</strong></p>"
                    "<p>Nitrous acid alone is not electrophilic enough. Sulfuric acid protonates "
                    "its &ndash;OH and dehydrates it to give "
                    "<strong>NO<sup>+</sup></strong> &mdash; the same activation logic used to "
                    "generate NO<sub>2</sub><sup>+</sup> for aromatic nitration, one oxygen "
                    "removed.</p>"
                    "<p>Aniline's nitrogen attacks NO<sup>+</sup> to give an "
                    "<em>N</em>-nitrosoamine. Proton transfers and tautomerization convert that "
                    "to a diazohydroxide, and loss of water gives the diazonium ion, "
                    "Ar&ndash;N&equiv;N<sup>+</sup>.</p>"
                    "<p>Aryl diazonium salts are stable enough at 0&nbsp;&deg;C to be used "
                    "synthetically &mdash; the N<sub>2</sub><sup>+</sup> group can then be "
                    "replaced by Cl, Br, CN, OH, or H, which makes it one of the most versatile "
                    "handles in aromatic chemistry.</p>"
                ),
            },
            {
                "title": "HW 24.44 - Conjugate addition then cyclization",
                "source": "McMurry 10e, Problem 24.44",
                "stem": ("<p>The transformation shown involves a conjugate nucleophilic addition "
                         "followed by an intramolecular nucleophilic acyl substitution.</p>"
                         "<p>In what order do the two steps occur?</p>"),
                "scheme": [mol("C=C(C(C)=O)CC(=O)OC"), PLUS, txt("CH_3NH_2"),
                           arrow([]), mol("CC(=O)C1CN(C)C(=O)C1"), PLUS, txt("CH_3OH")],
                "scheme_alt": ("An unsaturated keto ester reacting with methylamine to give a "
                               "five-membered lactam and methanol."),
                "choices": [
                    "Conjugate (1,4) addition of the amine to the enone, then intramolecular "
                    "attack on the ester to close the ring",

                    "Nucleophilic acyl substitution at the ester first, then conjugate addition "
                    "to close the ring",

                    "Two successive conjugate additions of the amine",

                    "Reductive amination of the ketone, then lactonization",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Michael-type addition first, then ring closure on the "
                    "ester.</strong></p>"
                    "<p>The amine's first move is conjugate addition to the "
                    "&alpha;,&beta;-unsaturated ketone: it adds at the &beta; carbon, and "
                    "tautomerization restores the C=O. This is fast, because an enone is a highly "
                    "reactive acceptor and the amine is a good nucleophile.</p>"
                    "<p>That step <em>tethers</em> the nitrogen to the molecule, placing it "
                    "exactly the right distance from the ester carbonyl. It then attacks "
                    "intramolecularly, and expelling methoxide (as methanol) delivers a "
                    "five-membered &gamma;-lactam.</p>"
                    "<p>The order matters: reactions that close five- or six-membered rings are "
                    "enormously faster than the corresponding intermolecular reactions, so once "
                    "the nitrogen is tethered, cyclization is essentially inevitable. The five "
                    "mechanistic steps are conjugate addition, proton transfer, nucleophilic "
                    "addition to the ester, proton transfer, and elimination of methanol.</p>"
                ),
            },
            {
                "title": "HW 24.62 - Hofmann elimination",
                "source": "McMurry 10e, Problem 24.62(b)",
                "stem": ("<p>What is the <strong>major</strong> alkene from the sequence "
                         "shown?</p>"),
                "scheme": [mol("CC(N)CCCC"),
                           arrow(["1. excess CH_3I", "2. Ag_2O, H_2O", "3. heat"]), QMARK],
                "scheme_alt": ("2-Hexanamine treated with excess methyl iodide, then silver oxide "
                               "and water, then heated."),
                "choices": [
                    "1-Hexene",
                    "2-Hexene",
                    "2-Methyl-2-pentene",
                    "Hexane",
                ],
                "choice_mols": [
                    ([mol("C=CCCCC")], "1-Hexene"),
                    ([mol("CC=CCCC")], "2-Hexene"),
                    ([mol("CC=C(C)CC")], "2-Methyl-2-pentene"),
                    ([mol("CCCCCC")], "Hexane"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The <em>less</em> substituted alkene &mdash; Hofmann's "
                    "rule.</strong></p>"
                    "<p>Excess CH<sub>3</sub>I converts the amine to a quaternary ammonium salt; "
                    "Ag<sub>2</sub>O exchanges iodide for hydroxide; heating triggers E2 "
                    "elimination with a neutral trialkylamine as the leaving group.</p>"
                    "<p>This is the opposite of Zaitsev, for two reasons. The "
                    "&ndash;N<sup>+</sup>R<sub>3</sub> group is very bulky, so base reaches the "
                    "<em>least hindered</em> &beta; hydrogen most easily; and the transition state "
                    "has considerable carbanion character, favoring removal of a proton from the "
                    "least substituted carbon.</p>"
                    "<p>2-Hexene, the more stable alkene, is the minor product. Part (a) of this "
                    "problem eliminates <em>N</em>-methylcyclopentylamine to cyclopentene. Any "
                    "time you see excess CH<sub>3</sub>I / Ag<sub>2</sub>O / heat, expect "
                    "anti-Zaitsev regiochemistry.</p>"
                ),
            },
            {
                "title": "HW 24.64 - Ring formation by double alkylation",
                "source": "McMurry 10e, Problem 24.64(d)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("BrCCCCBr"), PLUS, txt("CH_3NH_2 (1 equiv)"),
                           arrow(["NaOH", "H_2O"]), QMARK],
                "scheme_alt": ("1,4-Dibromobutane treated with one equivalent of methylamine and "
                               "sodium hydroxide in water."),
                "choices": [
                    "1-Methylpyrrolidine",
                    "1-Methylpiperidine",
                    "<em>N</em>-Methylbutan-1-amine",
                    "<em>N,N</em>'-Dimethylbutane-1,4-diamine",
                ],
                "choice_mols": [
                    ([mol("CN1CCCC1")], "1-Methylpyrrolidine"),
                    ([mol("CN1CCCCC1")], "1-Methylpiperidine"),
                    ([mol("CNCCCC")], "N-methylbutan-1-amine"),
                    ([mol("CNCCCCNC")], "N,N-prime-dimethylbutane-1,4-diamine"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A five-membered ring.</strong></p>"
                    "<p>Methylamine displaces the first bromide by S<sub>N</sub>2, giving a "
                    "secondary amine that still carries a bromide three carbons away on the same "
                    "molecule. That nitrogen then attacks the second carbon "
                    "<em>intramolecularly</em>. Counting nitrogen plus the four carbons gives a "
                    "five-membered ring, so the product is a pyrrolidine. NaOH neutralizes the "
                    "HBr and keeps the amine unprotonated.</p>"
                    "<p>Over-alkylation, normally the curse of amine alkylations, is not a "
                    "problem here: the second displacement is intramolecular and forms a "
                    "favorable ring, so it easily outcompetes reaction with another molecule of "
                    "dibromide.</p>"
                    "<p><strong>The other parts of Problem 24.64:</strong> (a) is a Hofmann "
                    "elimination of a bicyclic amine, giving mainly the terminal alkene; (b) is a "
                    "Curtius sequence taking benzoyl chloride through the acyl azide and phenyl "
                    "isocyanate to aniline; (c) is a Gabriel synthesis of benzylamine from "
                    "phthalimide and benzyl bromide.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch24_HW.md",
              preview_name="PREVIEW_U26_Ch24_HW.html",
              heading="CHEM 8C U26 — Chapter 24 HW banks")
