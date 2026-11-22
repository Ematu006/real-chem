#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 20 -- Carboxylic Acids HOMEWORK bank.

One Canvas multiple-choice question per assigned textbook problem, using that
problem's own substrates and reagents:

  Carboxylic Acids HW   20.21, 20.23, 20.43, 20.44, 20.46, 20.47, 20.49, 21.52

21.52 is assigned alongside the Chapter 20 problems and asks for conversions of
butanoic acid, so it sits in this bank rather than with Chapter 21.

Each item asks what the textbook problem itself asks, using that problem's own
substrates, reagents and drawn structures -- the question is not reframed into
a different one. Where a problem has several parts, the item is built on the
part carrying its central idea and the feedback walks through the remaining
parts, so the whole problem is covered.

This is what separates the HW banks from the ordinary chapter banks: the items
in build_qti.py are only *similar* to the assigned problems, whereas these
track them as closely as a multiple-choice format allows. Overlap with the
Chapter 20 bank is therefore expected and fine.

"HW" appears in the bank title, in every question title, and at the end of the
zip filename, matching the Chapter 23, 24, 25 and 26 homework banks.

Question data only; packaging lives in qtipack.py.

    python3 build_ch20_hw.py
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch20_HW")

PAIR = (165, 140)
WIDE = (210, 150)

# --- structures ------------------------------------------------------------
BROMOBENZENE = "Brc1ccccc1"
BENZOIC = "OC(=O)c1ccccc1"
BENZALDEHYDE = "O=Cc1ccccc1"
PHENYLACETIC = "OC(=O)Cc1ccccc1"
BENZENE = "c1ccccc1"

MEBUTYRONITRILE = "CCC(C)C#N"            # 2-methylbutanenitrile
MEBUTANOIC = "CCC(C)C(=O)O"              # 2-methylbutanoic acid
MEBUTANAMIDE = "CCC(C)C(N)=O"            # 2-methylbutanamide
MEBUTYLAMINE = "CCC(C)CN"                # 2-methyl-1-butanamine
PENTANOIC = "CCCCC(=O)O"

BUTANOIC = "CCCC(=O)O"
OCTANE = "CCCCCCCC"
BROMOPROPANE = "CCCBr"

PMETHYLBENZOIC = "Cc1ccc(C(=O)O)cc1"
PMETHYLBENZYL_OH = "Cc1ccc(CO)cc1"
PMETHYLBENZALDEHYDE = "Cc1ccc(C=O)cc1"
TEREPHTHALIC = "OC(=O)c1ccc(C(=O)O)cc1"
BROMOMETHYLBENZOIC = "OC(=O)c1ccc(CBr)cc1"

METHYLENECYCLOHEXANE = "C=C1CCCCC1"
CYCLOHEXYLACETIC = "OC(=O)CC1CCCCC1"

PBROMOBENZOIC = "OC(=O)c1ccc(Br)cc1"
BUTYLBENZENE = "CCCCc1ccccc1"

# --- nitriles (Ch. 20 HW bank 2) -------------------------------------------
CYCLOPENTANECARBOXAMIDE = "NC(=O)C1CCCC1"
CYCLOPENTANECARBONITRILE = "N#CC1CCCC1"
CYCLOPENTANECARBONYL_CL = "ClC(=O)C1CCCC1"
CYCLOPENTANECARBOXYLIC = "OC(=O)C1CCCC1"
AMINOMETHYLCYCLOPENTANE = "NCC1CCCC1"

OMETHOXYBENZONITRILE = "COc1ccccc1C#N"
OMETHOXYACETOPHENONE = "COc1ccccc1C(C)=O"
OMETHOXYPHENYLETHANOL = "COc1ccccc1C(C)O"
OMETHOXYBENZALDEHYDE = "COc1ccccc1C=O"
OMETHOXYPHENYLETHYLAMINE = "COc1ccccc1C(C)N"

DIMETHYLBUTANENITRILE = "CC(C)(C)CC#N"
DIMETHYLBUTANOIC = "CC(C)(C)CC(=O)O"
DIMETHYLBUTANAMIDE = "CC(C)(C)CC(N)=O"
DIMETHYLBUTYLAMINE = "CC(C)(C)CCN"
PIVALIC = "CC(C)(C)C(=O)O"

METHYLCYCLOHEXYLACETAMIDE = "CC(=O)NC1(C)CCCCC1"
BUTANENITRILE = "CCCC#N"
BUTANOL_ = "CCCCO"


BANKS = [
    {
        "id": "bank_carboxylic_acids_hw",
        "zip_name": "CHEM8C_U26_Ch20_1_CarboxylicAcids_HW.zip",
        "title": "CHEM 8C U26 HW - Carboxylic Acids (Ch. 20)",
        "description": "Homework bank: one item per assigned problem -- 20.21, 20.23, "
                       "20.43, 20.44, 20.46, 20.47, 20.49, 21.52.",
        "questions": [
            # ---------------------------------------------------------- 20.21
            {
                "title": "HW 20.21 - Grignard carboxylation of an aryl halide",
                "source": "McMurry 10e, Problem 20.21(a)",
                "stem": ("<p>Problem 20.21 asks you to predict the product of each reaction and "
                         "write its mechanism.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(BROMOBENZENE),
                           arrow(["1. Mg", "2. CO_2", "3. H_3O^+"]),
                           QMARK],
                "scheme_alt": "Bromobenzene treated with magnesium, then carbon dioxide, "
                              "then aqueous acid.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Benzoic acid",
                    "Phenylacetic acid",
                    "Benzaldehyde",
                    "Benzene",
                ],
                "choice_mols": [
                    ([mol(BENZOIC)], "Benzoic acid"),
                    ([mol(PHENYLACETIC)], "Phenylacetic acid"),
                    ([mol(BENZALDEHYDE)], "Benzaldehyde"),
                    ([mol(BENZENE)], "Benzene"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Benzoic acid.</strong></p>"
                    "<p>The three steps are one standard sequence &mdash; <em>Grignard "
                    "carboxylation</em> &mdash; and each does exactly one thing:</p>"
                    "<ol>"
                    "<li><strong>Mg, ether.</strong> Magnesium inserts into the C&ndash;Br bond "
                    "to give phenylmagnesium bromide. The carbon that carried bromine is now "
                    "<em>nucleophilic</em>: the polarity of that bond has been reversed.</li>"
                    "<li><strong>CO<sub>2</sub>.</strong> The aryl carbanion adds to the "
                    "electrophilic carbon of carbon dioxide &mdash; nucleophilic addition to a "
                    "C=O &mdash; giving a magnesium carboxylate.</li>"
                    "<li><strong>H<sub>3</sub>O<sup>+</sup>.</strong> Protonation of the "
                    "carboxylate gives the free acid.</li>"
                    "</ol>"
                    "<p>Exactly <strong>one</strong> carbon is added, and it is added at the "
                    "carbon that bore the halogen. Phenylacetic acid would require a "
                    "CH<sub>2</sub> as well, so it cannot come from bromobenzene this way; "
                    "benzene is what you would isolate if the Grignard reagent were quenched by "
                    "a proton source (water, an alcohol, or a carboxylic acid) before "
                    "CO<sub>2</sub> was added &mdash; which is why the glassware must be dry.</p>"
                    "<p><strong>Part (b)</strong> runs the same three steps on "
                    "<strong>2-bromobutane</strong>. The halogen sits on C2, so that is where "
                    "the new carboxyl carbon attaches, giving "
                    "<strong>2-methylbutanoic acid</strong> &mdash; not pentanoic acid. "
                    "Grignard carboxylation works on secondary halides, and on aryl and vinyl "
                    "halides that will not do S<sub>N</sub>2 at all, which is its main advantage "
                    "over the nitrile route.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.23
            {
                "title": "HW 20.23 - Base-promoted nitrile hydrolysis",
                "source": "McMurry 10e, Problem 20.23(a)",
                "stem": ("<p>Problem 20.23 asks you to predict the product of each reaction and "
                         "write its mechanism.</p>"
                         "<p>What organic product is isolated from part (a) after the basic "
                         "hydrolysis is followed by an acidic workup?</p>"),
                "scheme": [mol(MEBUTYRONITRILE),
                           arrow(["NaOH", "H_2O"], ["then H_3O^+"]),
                           QMARK],
                "scheme_alt": "2-Methylbutanenitrile heated with aqueous sodium hydroxide, "
                              "followed by acidic workup.",
                "choice_mol_size": PAIR,
                "choices": [
                    "2-Methylbutanoic acid",
                    "2-Methylbutanamide",
                    "2-Methyl-1-butanamine",
                    "Pentanoic acid",
                ],
                "choice_mols": [
                    ([mol(MEBUTANOIC)], "2-Methylbutanoic acid"),
                    ([mol(MEBUTANAMIDE)], "2-Methylbutanamide"),
                    ([mol(MEBUTYLAMINE)], "2-Methyl-1-butanamine"),
                    ([mol(PENTANOIC)], "Pentanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>2-Methylbutanoic acid.</strong></p>"
                    "<p>Hydroxide adds to the electrophilic nitrile carbon to give an imine "
                    "anion, which is protonated by water to an <em>imidic acid</em>. That "
                    "tautomerizes to the <strong>amide</strong>, and the amide is then hydrolyzed "
                    "further: hydroxide adds to its carbonyl, and the tetrahedral intermediate "
                    "expels &minus;NH<sub>2</sub>. The result is the carboxylate salt; the "
                    "H<sub>3</sub>O<sup>+</sup> workup gives the free acid.</p>"
                    "<p><strong>Why the amide is not the answer.</strong> The amide is a genuine "
                    "intermediate, but under the hot aqueous base of a nitrile hydrolysis it "
                    "keeps reacting. Stopping cleanly at the amide takes deliberately milder "
                    "conditions.</p>"
                    "<p><strong>Count the carbons.</strong> The nitrile carbon becomes the "
                    "carboxyl carbon &mdash; no carbons are gained or lost, and the branch stays "
                    "put. C&#8801;N becomes CO<sub>2</sub>H on the <em>same</em> carbon, so the "
                    "branched skeleton of 2-methylbutanenitrile gives branched "
                    "2-methylbutanoic acid, never straight-chain pentanoic acid. (Reduction "
                    "with LiAlH<sub>4</sub>, not hydrolysis, is what would give the amine.)</p>"
                    "<p><strong>Part (b)</strong> hydrolyzes <strong>m-methylbenzonitrile</strong> "
                    "the same way, giving <strong>m-methylbenzoic acid</strong>. Note that this "
                    "is a route to an aryl carboxylic acid that Grignard carboxylation could also "
                    "reach &mdash; but the nitrile itself had to come from an S<sub>N</sub>2 or "
                    "from a diazonium salt, since aryl halides do not react with cyanide.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.43
            {
                "title": "HW 20.43 - Butanoic acid to octane",
                "source": "McMurry 10e, Problem 20.43(e)",
                "stem": ("<p>Problem 20.43 asks how to convert <strong>butanoic acid</strong> "
                         "into five different compounds, writing every step and reagent.</p>"
                         "<p>Which sequence converts butanoic acid into <strong>octane</strong>, "
                         "part (e)?</p>"),
                "scheme": [mol(BUTANOIC), arrow(["?"]), mol(OCTANE)],
                "scheme_alt": "Butanoic acid converted in unspecified steps to octane.",
                "choices": [
                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. PBr<sub>3</sub> &rarr; 3. Li (2 equiv), then CuI &rarr; "
                    "4. 1-bromobutane",

                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. PBr<sub>3</sub> &rarr; 3. Mg, ether &rarr; "
                    "4. CO<sub>2</sub>, then H<sub>3</sub>O<sup>+</sup>",

                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. PBr<sub>3</sub> &rarr; 3. NaCN &rarr; "
                    "4. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. H<sub>2</sub>SO<sub>4</sub>, heat &rarr; 3. H<sub>2</sub>, Pd/C",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Reduce, brominate, then couple two butyl units.</strong></p>"
                    "<p>Octane has <strong>eight</strong> carbons and butanoic acid has four, so "
                    "the only way there is to join two four-carbon pieces. That is a "
                    "<em>diorganocopper</em> (Gilman) coupling:</p>"
                    "<ol>"
                    "<li><strong>LiAlH<sub>4</sub></strong> reduces the carboxylic acid all the "
                    "way to <strong>1-butanol</strong>.</li>"
                    "<li><strong>PBr<sub>3</sub></strong> converts the alcohol to "
                    "<strong>1-bromobutane</strong>.</li>"
                    "<li><strong>Li</strong> then <strong>CuI</strong> makes lithium "
                    "dibutylcopper, Bu<sub>2</sub>CuLi.</li>"
                    "<li>That Gilman reagent displaces bromide from a second equivalent of "
                    "1-bromobutane, joining C4 to C4 to give <strong>octane</strong>.</li>"
                    "</ol>"
                    "<p><strong>Why the others stop short.</strong> The second and third options "
                    "are both <em>chain-extension</em> sequences &mdash; Grignard carboxylation "
                    "and nitrile hydrolysis &mdash; and each adds a single carbon, landing on "
                    "pentanoic acid rather than an alkane. The last option dehydrates the alcohol "
                    "to 1-butene and hydrogenates it back to <strong>butane</strong>: four "
                    "carbons in, four carbons out.</p>"
                    "<p><strong>The other parts of Problem 20.43</strong>, all starting from "
                    "butanoic acid:</p>"
                    "<ul>"
                    "<li><strong>(a) 1-Butanol</strong> &mdash; LiAlH<sub>4</sub>, then "
                    "H<sub>3</sub>O<sup>+</sup>. (NaBH<sub>4</sub> is too weak to reduce a "
                    "carboxylic acid.)</li>"
                    "<li><strong>(b) 1-Bromobutane</strong> &mdash; add PBr<sub>3</sub> to "
                    "that alcohol.</li>"
                    "<li><strong>(c) Pentanoic acid</strong> &mdash; carry on to the bromide, "
                    "then either NaCN followed by H<sub>3</sub>O<sup>+</sup>/heat, or Mg then "
                    "CO<sub>2</sub>/H<sub>3</sub>O<sup>+</sup>. Both add exactly one carbon.</li>"
                    "<li><strong>(d) 1-Butene</strong> &mdash; from 1-bromobutane by E2 with a "
                    "bulky strong base such as potassium <em>tert</em>-butoxide.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 20.44
            {
                "title": "HW 20.44 - 1-Bromopropane to butanoic acid",
                "source": "McMurry 10e, Problem 20.44(d)",
                "stem": ("<p>Problem 20.44 asks how you could convert each of five compounds "
                         "into <strong>butanoic acid</strong>, writing each step and showing all "
                         "reagents: (a) 1-butanol, (b) 1-bromobutane, (c) 1-butene, "
                         "(d) 1-bromopropane, (e) 4-octene.</p>"
                         "<p>Which sequence converts <strong>1-bromopropane</strong>, part (d), "
                         "into butanoic acid?</p>"),
                "scheme": [mol(BROMOPROPANE), arrow(["?"]), mol(BUTANOIC)],
                "scheme_alt": "1-Bromopropane converted in unspecified steps to butanoic acid.",
                "choices": [
                    "1. NaCN &rarr; 2. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. NaOH, H<sub>2</sub>O &rarr; 2. CrO<sub>3</sub>, "
                    "H<sub>3</sub>O<sup>+</sup>",

                    "1. Mg, ether &rarr; 2. H<sub>3</sub>O<sup>+</sup>",

                    "1. NaCN &rarr; 2. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Displace with cyanide, then hydrolyze the nitrile.</strong></p>"
                    "<p>Count carbons first. 1-Bromopropane has <strong>three</strong>; butanoic "
                    "acid has <strong>four</strong>. Alone among the five starting materials in "
                    "this problem, part (d) is a carbon short, so it needs a step that "
                    "<em>builds</em> the skeleton rather than merely oxidizing it.</p>"
                    "<p>Cyanide displaces bromide by S<sub>N</sub>2 &mdash; fast and clean at an "
                    "unhindered primary carbon &mdash; to give butanenitrile. Hot aqueous acid "
                    "then hydrolyzes C&#8801;N to CO<sub>2</sub>H, and the nitrile carbon "
                    "becomes the carboxyl carbon.</p>"
                    "<p><strong>An equally good answer</strong> that simply is not offered here: "
                    "Mg in ether, then CO<sub>2</sub>, then H<sub>3</sub>O<sup>+</sup>. Grignard "
                    "carboxylation adds one carbon to the same position, and either route is "
                    "acceptable for a primary halide.</p>"
                    "<p><strong>Why the others fail.</strong> Hydrolysis followed by oxidation "
                    "never adds a carbon, so it stops at <em>propanoic</em> acid. Making the "
                    "Grignard reagent and then quenching it with acid just replaces bromine with "
                    "hydrogen, giving propane. And LiAlH<sub>4</sub> reduces the nitrile instead "
                    "of hydrolyzing it, giving butylamine.</p>"
                    "<p><strong>The other four parts:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) 1-Butanol</strong> &mdash; already four carbons; oxidize "
                    "directly with CrO<sub>3</sub> in aqueous acid (Jones) or KMnO<sub>4</sub>. "
                    "A primary alcohol runs all the way to the acid under these conditions.</li>"
                    "<li><strong>(b) 1-Bromobutane</strong> &mdash; hydrolyze to 1-butanol, then "
                    "oxidize. Do <em>not</em> reach for Mg and CO<sub>2</sub> here: the skeleton "
                    "is already complete, so carboxylation would overshoot to pentanoic "
                    "acid.</li>"
                    "<li><strong>(c) 1-Butene</strong> &mdash; hydroborate with BH<sub>3</sub> "
                    "and oxidize with H<sub>2</sub>O<sub>2</sub>/&minus;OH to reach "
                    "<em>1</em>-butanol, then oxidize again. Markovnikov hydration would give "
                    "2-butanol, and that oxidizes to 2-butanone, a ketone that goes no "
                    "further.</li>"
                    "<li><strong>(e) 4-Octene</strong> &mdash; oxidative cleavage with hot "
                    "acidic KMnO<sub>4</sub> (or O<sub>3</sub>, then "
                    "H<sub>2</sub>O<sub>2</sub>) snaps the double bond in the middle. The alkene "
                    "is symmetrical, so both halves emerge as butanoic acid rather than "
                    "splitting the yield between two products.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 20.46
            {
                "title": "HW 20.46 - p-Bromobenzoic acid from benzene",
                "source": "McMurry 10e, Problem 20.46(b)",
                "stem": ("<p>Problem 20.46 asks you to prepare three substituted benzoic acids "
                         "from benzene, each in more than one step.</p>"
                         "<p>Which sequence gives <strong>p-bromobenzoic acid</strong>, "
                         "part (b)?</p>"),
                "scheme": [mol(BENZENE), arrow(["?"]), mol(PBROMOBENZOIC)],
                "scheme_alt": "Benzene converted in unspecified steps to "
                              "para-bromobenzoic acid.",
                "choices": [
                    "1. CH<sub>3</sub>Cl, AlCl<sub>3</sub> &rarr; 2. Br<sub>2</sub>, "
                    "FeBr<sub>3</sub> (separate the para isomer) &rarr; 3. KMnO<sub>4</sub>, "
                    "H<sub>3</sub>O<sup>+</sup>",

                    "1. CH<sub>3</sub>Cl, AlCl<sub>3</sub> &rarr; 2. KMnO<sub>4</sub>, "
                    "H<sub>3</sub>O<sup>+</sup> &rarr; 3. Br<sub>2</sub>, FeBr<sub>3</sub>",

                    "1. Br<sub>2</sub>, FeBr<sub>3</sub> &rarr; 2. KMnO<sub>4</sub>, "
                    "H<sub>3</sub>O<sup>+</sup>",

                    "1. KMnO<sub>4</sub>, H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. Br<sub>2</sub>, FeBr<sub>3</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Alkylate, brominate, and oxidize last.</strong></p>"
                    "<p>The whole problem turns on <em>which group is on the ring when the "
                    "second substituent goes on</em>, because that group decides where it "
                    "lands:</p>"
                    "<ul>"
                    "<li>&ndash;CH<sub>3</sub> is an activating <strong>ortho, para</strong> "
                    "director.</li>"
                    "<li>&ndash;CO<sub>2</sub>H is a deactivating <strong>meta</strong> "
                    "director.</li>"
                    "</ul>"
                    "<p>For a <strong>para</strong> product you must brominate while the ring "
                    "still carries the methyl group. Friedel&ndash;Crafts methylation gives "
                    "toluene; bromination then gives a mixture of <em>o</em>- and "
                    "<em>p</em>-bromotoluene, from which the para isomer is separated; "
                    "KMnO<sub>4</sub> finally oxidizes the methyl group to "
                    "&ndash;CO<sub>2</sub>H. Oxidizing last is essential.</p>"
                    "<p><strong>Why the others fail.</strong> The second option oxidizes before "
                    "brominating, so bromine is directed by &ndash;CO<sub>2</sub>H and you get "
                    "<em>m</em>-bromobenzoic acid &mdash; the right formula, the wrong isomer. "
                    "The third and fourth options never install a methyl group at all, and "
                    "KMnO<sub>4</sub> cannot oxidize a bare benzene ring or a C&ndash;Br bond "
                    "into a carboxyl group; a benzylic C&ndash;H is what it needs.</p>"
                    "<p><strong>The other parts:</strong></p>"
                    "<ul>"
                    "<li><strong>(a) m-Chlorobenzoic acid</strong> &mdash; the mirror-image "
                    "strategy: methylate, then <em>oxidize</em>, then chlorinate, so that the "
                    "meta-directing &ndash;CO<sub>2</sub>H is in place before "
                    "Cl<sub>2</sub>/FeCl<sub>3</sub>.</li>"
                    "<li><strong>(c) Phenylacetic acid</strong> &mdash; the carboxyl is one "
                    "carbon off the ring, so electrophilic substitution cannot put it there. "
                    "Methylate to toluene, brominate the <em>benzylic</em> position with NBS "
                    "(radical conditions, not FeBr<sub>3</sub>), displace with NaCN, and "
                    "hydrolyze the nitrile.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 20.47
            {
                "title": "HW 20.47 - Reducing p-methylbenzoic acid",
                "source": "McMurry 10e, Problem 20.47(a)",
                "stem": ("<p>Problem 20.47 asks for the product of the reaction of "
                         "<strong>p-methylbenzoic acid</strong> with each of four reagents.</p>"
                         "<p>What is the product with <strong>LiAlH<sub>4</sub>, then "
                         "H<sub>3</sub>O<sup>+</sup></strong> &mdash; part (a)?</p>"),
                "scheme": [mol(PMETHYLBENZOIC),
                           arrow(["1. LiAlH_4", "2. H_3O^+"]),
                           QMARK],
                "scheme_alt": "para-Methylbenzoic acid treated with lithium aluminum hydride, "
                              "then aqueous acid.",
                "choice_mol_size": WIDE,
                "choices": [
                    "p-Methylbenzyl alcohol",
                    "p-Methylbenzaldehyde",
                    "Terephthalic acid",
                    "4-(Bromomethyl)benzoic acid",
                ],
                "choice_mols": [
                    ([mol(PMETHYLBENZYL_OH)], "para-Methylbenzyl alcohol"),
                    ([mol(PMETHYLBENZALDEHYDE)], "para-Methylbenzaldehyde"),
                    ([mol(TEREPHTHALIC)], "Terephthalic acid, benzene-1,4-dicarboxylic acid"),
                    ([mol(BROMOMETHYLBENZOIC)], "4-(Bromomethyl)benzoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>p-Methylbenzyl alcohol.</strong></p>"
                    "<p>LiAlH<sub>4</sub> reduces a carboxylic acid all the way to a "
                    "<strong>primary alcohol</strong>. It will not stop at the aldehyde: the "
                    "aldehyde is more electrophilic than the carboxylate it comes from, so it is "
                    "consumed as fast as it appears. (Getting an aldehyde from an acid requires "
                    "going down to the acid chloride or ester and using a deliberately "
                    "attenuated hydride such as DIBAH at low temperature.) The aromatic ring and "
                    "the ring methyl group are untouched &mdash; hydride reagents do not reduce "
                    "benzene rings.</p>"
                    "<p><strong>The other three parts each attack a different site:</strong></p>"
                    "<ul>"
                    "<li><strong>(b) NBS in CCl<sub>4</sub></strong> &mdash; radical "
                    "<em>benzylic</em> bromination of the methyl group, giving "
                    "<strong>4-(bromomethyl)benzoic acid</strong>. The carboxyl group is "
                    "untouched, and no bromine enters the ring itself.</li>"
                    "<li><strong>(c) CH<sub>3</sub>MgBr, then H<sub>3</sub>O<sup>+</sup></strong> "
                    "&mdash; nothing useful. A Grignard reagent is a powerful base, and the "
                    "carboxylic acid proton (pK<sub>a</sub> &asymp; 5) quenches it instantly. "
                    "Methane bubbles off, and the workup returns the "
                    "<strong>starting acid unchanged</strong>. This is why Grignard reagents "
                    "cannot be used on substrates bearing &ndash;CO<sub>2</sub>H, &ndash;OH, or "
                    "&ndash;NH<sub>2</sub>.</li>"
                    "<li><strong>(d) KMnO<sub>4</sub>, H<sub>3</sub>O<sup>+</sup></strong> "
                    "&mdash; oxidizes the benzylic methyl group to a second carboxyl, giving "
                    "<strong>terephthalic acid</strong>, the diacid used to make PET "
                    "polyester.</li>"
                    "</ul>"
                ),
            },
            # ---------------------------------------------------------- 20.49
            {
                "title": "HW 20.49 - Methylenecyclohexane to cyclohexylacetic acid",
                "source": "McMurry 10e, Problem 20.49 (upper transformation)",
                "stem": ("<p>Problem 20.49 shows <strong>methylenecyclohexane</strong> being "
                         "converted into two different acids and asks how to carry out each "
                         "transformation.</p>"
                         "<p>Which sequence gives <strong>cyclohexylacetic acid</strong>, in "
                         "which the carboxyl group sits on a CH<sub>2</sub> outside the "
                         "ring?</p>"),
                "scheme": [mol(METHYLENECYCLOHEXANE), arrow(["?"]), mol(CYCLOHEXYLACETIC)],
                "scheme_alt": "Methylenecyclohexane converted in unspecified steps to "
                              "cyclohexylacetic acid.",
                "choices": [
                    "1. BH<sub>3</sub>, THF; then H<sub>2</sub>O<sub>2</sub>, "
                    "&minus;OH &rarr; 2. PBr<sub>3</sub> &rarr; 3. NaCN &rarr; "
                    "4. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. HBr &rarr; 2. Mg, ether &rarr; 3. CO<sub>2</sub> &rarr; "
                    "4. H<sub>3</sub>O<sup>+</sup>",

                    "1. HBr &rarr; 2. NaCN &rarr; 3. H<sub>3</sub>O<sup>+</sup>, heat",

                    "1. BH<sub>3</sub>, THF; then H<sub>2</sub>O<sub>2</sub>, "
                    "&minus;OH &rarr; 2. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Hydroborate first, then extend the chain.</strong></p>"
                    "<p>Compare the two targets before choosing reagents. Cyclohexylacetic acid "
                    "has <strong>eight</strong> carbons and its carboxyl group hangs off a "
                    "CH<sub>2</sub>, so a carbon must be added at the "
                    "<em>terminal</em> (=CH<sub>2</sub>) end of the alkene.</p>"
                    "<ol>"
                    "<li><strong>BH<sub>3</sub>, then H<sub>2</sub>O<sub>2</sub>/&minus;OH.</strong> "
                    "Hydroboration&ndash;oxidation adds water with "
                    "<strong>anti-Markovnikov</strong> regiochemistry, putting &ndash;OH on the "
                    "less substituted carbon: <em>cyclohexylmethanol</em>, a primary alcohol.</li>"
                    "<li><strong>PBr<sub>3</sub></strong> gives the primary bromide, "
                    "(bromomethyl)cyclohexane.</li>"
                    "<li><strong>NaCN</strong> displaces bromide by S<sub>N</sub>2 &mdash; "
                    "unhindered and fast at a primary carbon.</li>"
                    "<li><strong>H<sub>3</sub>O<sup>+</sup>, heat</strong> hydrolyzes the nitrile "
                    "to the acid. (Mg then CO<sub>2</sub> in place of steps 3 and 4 works "
                    "equally well.)</li>"
                    "</ol>"
                    "<p><strong>Why the others miss.</strong> Both HBr routes begin with "
                    "<em>Markovnikov</em> addition, which puts bromine on the more substituted "
                    "carbon &mdash; a <strong>tertiary</strong> halide at the ring junction. "
                    "That is the wrong carbon for this target, and it is also why option 3 fails "
                    "outright: cyanide is a strong base as well as a nucleophile, so with a "
                    "tertiary halide it gives E2 elimination, not substitution. The last option "
                    "reaches the right alcohol but then merely oxidizes it, giving "
                    "cyclohexanecarboxylic acid with <strong>no</strong> chain extension &mdash; "
                    "seven carbons instead of eight.</p>"
                    "<p><strong>The lower transformation</strong> in the figure wants "
                    "<strong>1-methylcyclohexanecarboxylic acid</strong>, where the carboxyl is "
                    "<em>on</em> the ring carbon. There the Markovnikov tertiary bromide is "
                    "exactly what you want: HBr, then Mg, then CO<sub>2</sub> and "
                    "H<sub>3</sub>O<sup>+</sup>. Grignard carboxylation is the only choice, since "
                    "the nitrile route cannot survive a tertiary center &mdash; the point "
                    "Problem 20.50 goes on to make.</p>"
                ),
            },
            # ---------------------------------------------------------- 21.52
            {
                "title": "HW 21.52 - Butanoic acid to butylbenzene",
                "source": "McMurry 10e, Problem 21.52(h)",
                "stem": ("<p>Problem 21.52 asks how to prepare nine compounds from "
                         "<strong>butanoic acid</strong>.</p>"
                         "<p>Which sequence gives <strong>butylbenzene</strong>, part (h), with "
                         "an unrearranged straight-chain butyl group?</p>"),
                "scheme": [mol(BUTANOIC), arrow(["?"]), mol(BUTYLBENZENE)],
                "scheme_alt": "Butanoic acid converted in unspecified steps to butylbenzene.",
                "choices": [
                    "1. SOCl<sub>2</sub> &rarr; 2. benzene, AlCl<sub>3</sub> &rarr; "
                    "3. Zn(Hg), HCl",

                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. PBr<sub>3</sub> &rarr; 3. benzene, AlCl<sub>3</sub>",

                    "1. SOCl<sub>2</sub> &rarr; 2. benzene, AlCl<sub>3</sub> &rarr; "
                    "3. NaBH<sub>4</sub>",

                    "1. SOCl<sub>2</sub> &rarr; 2. C<sub>6</sub>H<sub>5</sub>MgBr &rarr; "
                    "3. H<sub>3</sub>O<sup>+</sup>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Acylate, then reduce the ketone &mdash; never alkylate "
                    "directly.</strong></p>"
                    "<p>This is the classic two-step workaround for a "
                    "Friedel&ndash;Crafts problem:</p>"
                    "<ol>"
                    "<li><strong>SOCl<sub>2</sub></strong> converts butanoic acid to butanoyl "
                    "chloride.</li>"
                    "<li><strong>Benzene, AlCl<sub>3</sub></strong> &mdash; "
                    "Friedel&ndash;Crafts <em>acylation</em> gives butyrophenone. The "
                    "electrophile is a resonance-stabilized <strong>acylium</strong> ion, which "
                    "cannot rearrange, so the straight chain is preserved. Acylation also stops "
                    "cleanly at one substitution, because the ketone deactivates the ring toward "
                    "a second attack.</li>"
                    "<li><strong>Zn(Hg), HCl</strong> &mdash; Clemmensen reduction removes the "
                    "carbonyl oxygen entirely, converting C=O to CH<sub>2</sub> and leaving "
                    "<strong>butylbenzene</strong>. Wolff&ndash;Kishner "
                    "(H<sub>2</sub>NNH<sub>2</sub>, KOH) does the same job under basic "
                    "conditions.</li>"
                    "</ol>"
                    "<p><strong>Why direct alkylation fails.</strong> The second option looks "
                    "shorter, but Friedel&ndash;Crafts alkylation with 1-bromobutane generates a "
                    "primary carbocation that immediately undergoes a <strong>hydride "
                    "shift</strong> to the more stable secondary cation. The product is "
                    "<em>sec</em>-butylbenzene, not butylbenzene. (Alkylation also tends to "
                    "over-substitute, since an alkyl group activates the ring.)</p>"
                    "<p><strong>The other two</strong> stop at the wrong oxidation level: "
                    "NaBH<sub>4</sub> reduces the ketone only as far as the secondary "
                    "<em>alcohol</em> 1-phenyl-1-butanol, and phenylmagnesium bromide adds twice "
                    "to an acid chloride, giving the tertiary alcohol "
                    "1,1-diphenyl-1-butanol.</p>"
                    "<p><strong>A sampling of the other parts</strong>, all from butanoic "
                    "acid:</p>"
                    "<ul>"
                    "<li><strong>(a) 1-Butanol</strong> &mdash; LiAlH<sub>4</sub>, then "
                    "H<sub>3</sub>O<sup>+</sup>.</li>"
                    "<li><strong>(b) Butanal</strong> &mdash; reduce to 1-butanol, then reoxidize "
                    "gently with PCC (which halts at the aldehyde).</li>"
                    "<li><strong>(c) 1-Bromobutane</strong> &mdash; PBr<sub>3</sub> on "
                    "1-butanol.</li>"
                    "<li><strong>(i) Butanenitrile</strong> &mdash; SOCl<sub>2</sub>, then "
                    "NH<sub>3</sub> to the amide, then dehydrate with "
                    "SOCl<sub>2</sub> or POCl<sub>3</sub>.</li>"
                    "<li><strong>(d) Pentanenitrile</strong> &mdash; NaCN on 1-bromobutane "
                    "(note this is the <em>chain-extended</em> nitrile, unlike part (i)).</li>"
                    "<li><strong>(g) 2-Hexanone</strong> &mdash; treat that pentanenitrile with "
                    "CH<sub>3</sub>MgBr, then hydrolyze the imine intermediate with "
                    "H<sub>3</sub>O<sup>+</sup>.</li>"
                    "</ul>"
                ),
            },
        ],
    },
    {
        "id": "bank_nitriles_hw",
        "zip_name": "CHEM8C_U26_Ch20_2_Nitriles_HW.zip",
        "title": "CHEM 8C U26 HW - Nitriles (Ch. 20)",
        "description": "Homework bank: one item per assigned problem -- 20.22, 20.24, 20.25, "
                       "20.26, 20.30, 20.45.",
        "questions": [
            # ---------------------------------------------------------- 20.22
            {
                "title": "HW 20.22 - Dehydrating a primary amide",
                "source": "McMurry 10e, Problem 20.22(a)",
                "stem": ("<p>Problem 20.22 asks you to predict the product of each reaction and "
                         "write its mechanism.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(CYCLOPENTANECARBOXAMIDE), arrow(["SOCl_2"]), QMARK],
                "scheme_alt": "Cyclopentanecarboxamide treated with thionyl chloride.",
                "choice_mol_size": PAIR,
                "choices": [
                    "Cyclopentanecarbonitrile",
                    "Cyclopentanecarbonyl chloride",
                    "Cyclopentanecarboxylic acid",
                    "(Aminomethyl)cyclopentane",
                ],
                "choice_mols": [
                    ([mol(CYCLOPENTANECARBONITRILE)], "Cyclopentanecarbonitrile"),
                    ([mol(CYCLOPENTANECARBONYL_CL)], "Cyclopentanecarbonyl chloride"),
                    ([mol(CYCLOPENTANECARBOXYLIC)], "Cyclopentanecarboxylic acid"),
                    ([mol(AMINOMETHYLCYCLOPENTANE)], "(Aminomethyl)cyclopentane"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Cyclopentanecarbonitrile &mdash; SOCl<sub>2</sub> dehydrates a "
                    "primary amide to a nitrile.</strong></p>"
                    "<p>It is easy to see SOCl<sub>2</sub> and reach for &ldquo;acid "
                    "chloride,&rdquo; but that is what SOCl<sub>2</sub> does to a carboxylic "
                    "<em>acid</em>. With a primary amide, RCONH<sub>2</sub>, it removes the "
                    "elements of water instead:</p>"
                    "<ol>"
                    "<li>The amide <strong>oxygen</strong> &mdash; not the nitrogen &mdash; "
                    "attacks sulfur, displacing chloride and converting the oxygen into an "
                    "excellent chlorosulfite leaving group.</li>"
                    "<li>Chloride then removes an N&ndash;H proton while that leaving group "
                    "departs, in an E2-like step. Two &pi; bonds' worth of electrons flow onto "
                    "C&ndash;N, giving the C&#8801;N triple bond, along with "
                    "SO<sub>2</sub> and HCl.</li>"
                    "</ol>"
                    "<p>Both by-products are gases, which is part of why the reaction runs to "
                    "completion. The carbon count never changes: the amide carbon becomes the "
                    "nitrile carbon.</p>"
                    "<p><strong>Part (b)</strong> does the same thing to "
                    "<strong>2-butenamide</strong> (crotonamide), giving "
                    "<strong>2-butenenitrile</strong>. The carbon&ndash;carbon double bond is "
                    "untouched and stays conjugated with the new C&#8801;N, since "
                    "SOCl<sub>2</sub> reacts only at the amide group.</p>"
                    "<p>POCl<sub>3</sub> and P<sub>2</sub>O<sub>5</sub> accomplish the same "
                    "dehydration. This is the standard way to make a nitrile when "
                    "S<sub>N</sub>2 with cyanide is not an option &mdash; for instance on an "
                    "aryl or a hindered skeleton.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.24
            {
                "title": "HW 20.24 - Nitrile plus a Grignard reagent",
                "source": "McMurry 10e, Problem 20.24(a)",
                "stem": ("<p>Problem 20.24 asks you to predict the product of each reaction and "
                         "write the complete mechanism.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(OMETHOXYBENZONITRILE), PLUS, txt("CH_3MgBr"),
                           arrow(["1. ether", "2. H_3O^+"]), QMARK],
                "scheme_alt": "ortho-Methoxybenzonitrile treated with methylmagnesium bromide "
                              "in ether, then aqueous acid.",
                "choice_mol_size": WIDE,
                "choices": [
                    "1-(2-Methoxyphenyl)ethanone",
                    "1-(2-Methoxyphenyl)ethanol",
                    "2-Methoxybenzaldehyde",
                    "1-(2-Methoxyphenyl)ethanamine",
                ],
                "choice_mols": [
                    ([mol(OMETHOXYACETOPHENONE)],
                     "1-(2-Methoxyphenyl)ethanone, a methyl aryl ketone"),
                    ([mol(OMETHOXYPHENYLETHANOL)],
                     "1-(2-Methoxyphenyl)ethanol, a secondary alcohol"),
                    ([mol(OMETHOXYBENZALDEHYDE)], "2-Methoxybenzaldehyde"),
                    ([mol(OMETHOXYPHENYLETHYLAMINE)],
                     "1-(2-Methoxyphenyl)ethanamine, a primary amine"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A ketone: 1-(2-methoxyphenyl)ethanone.</strong></p>"
                    "<p>The Grignard carbon adds to the electrophilic nitrile carbon, giving a "
                    "magnesium <strong>imine anion</strong>. The H<sub>3</sub>O<sup>+</sup> "
                    "workup protonates that to a neutral imine, which hydrolyzes on the spot "
                    "&mdash; water adds, and the resulting hemiaminal collapses with loss of "
                    "ammonia to leave the C=O.</p>"
                    "<p><strong>Why it stops after one addition.</strong> This is the key "
                    "contrast with an ester, where a second equivalent gives a tertiary alcohol. "
                    "Here the intermediate is an <em>anion</em>: once the first R group has "
                    "added, the negative charge on nitrogen repels a second, equally anionic "
                    "Grignard reagent, so addition halts cleanly at the imine stage. The ketone "
                    "itself never exists until the workup, by which time no Grignard reagent "
                    "remains to attack it. That is exactly why nitriles are such a reliable "
                    "route to ketones.</p>"
                    "<p>The methoxy group is a spectator &mdash; an ether survives both the "
                    "Grignard reagent and the mild acidic workup untouched.</p>"
                    "<p><strong>Part (b)</strong> treats <strong>cyclopropanecarbonitrile</strong> "
                    "with phenylmagnesium bromide, giving <strong>cyclopropyl phenyl "
                    "ketone</strong> by the same one-addition-then-hydrolysis sequence. The "
                    "strained cyclopropane ring survives intact.</p>"
                    "<p>The secondary alcohol and the amine are the traps: an alcohol would "
                    "require adding to a C=O that is not there yet, and the amine would require "
                    "a <em>reducing</em> agent such as LiAlH<sub>4</sub> rather than a "
                    "Grignard reagent.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.25
            {
                "title": "HW 20.25 - Acid-catalyzed nitrile hydrolysis",
                "source": "McMurry 10e, Problem 20.25(a)",
                "stem": ("<p>Problem 20.25 explains that acid-catalyzed hydrolysis of a nitrile "
                         "begins with protonation of the nitrogen, followed by nucleophilic "
                         "addition of water, and asks you to predict the products and write the "
                         "steps.</p>"
                         "<p>What is the product of part (a)?</p>"),
                "scheme": [mol(DIMETHYLBUTANENITRILE), arrow(["HCl"], ["H_2O"]), QMARK],
                "scheme_alt": "3,3-Dimethylbutanenitrile heated with aqueous hydrochloric acid.",
                "choice_mol_size": PAIR,
                "choices": [
                    "3,3-Dimethylbutanoic acid",
                    "3,3-Dimethylbutanamide",
                    "3,3-Dimethylbutan-1-amine",
                    "2,2-Dimethylpropanoic acid",
                ],
                "choice_mols": [
                    ([mol(DIMETHYLBUTANOIC)], "3,3-Dimethylbutanoic acid"),
                    ([mol(DIMETHYLBUTANAMIDE)], "3,3-Dimethylbutanamide"),
                    ([mol(DIMETHYLBUTYLAMINE)], "3,3-Dimethylbutan-1-amine"),
                    ([mol(PIVALIC)], "2,2-Dimethylpropanoic acid, pivalic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>3,3-Dimethylbutanoic acid.</strong></p>"
                    "<p>Under acid catalysis the roles are the reverse of the base-promoted "
                    "case: the substrate is <em>activated</em> first, then a neutral nucleophile "
                    "adds.</p>"
                    "<ol>"
                    "<li><strong>Protonation of the nitrile nitrogen</strong> gives a "
                    "nitrilium ion and makes the nitrile carbon far more electrophilic.</li>"
                    "<li><strong>Water adds</strong> to that carbon, and loss of a proton gives "
                    "an <em>imidic acid</em>, which tautomerizes to the "
                    "<strong>amide</strong>.</li>"
                    "<li>The amide is then hydrolyzed in turn: protonation of its carbonyl, "
                    "addition of water, and loss of ammonia (as NH<sub>4</sub><sup>+</sup>, "
                    "which is why the acid is used in excess rather than catalytically) gives "
                    "the carboxylic acid.</li>"
                    "</ol>"
                    "<p>Compare this with the base-promoted version in Problem 20.23: there "
                    "hydroxide, an anion, attacks the neutral nitrile directly. Either way the "
                    "amide is a real intermediate that keeps reacting under the reaction "
                    "conditions, so it is not the isolated product.</p>"
                    "<p><strong>Count the carbons.</strong> The nitrile carbon becomes the "
                    "carboxyl carbon, so all six carbons are retained and the "
                    "<em>tert</em>-butyl group stays one carbon away from the "
                    "&ndash;CO<sub>2</sub>H. Pivalic acid would require losing a carbon "
                    "entirely.</p>"
                    "<p><strong>Part (b)</strong> hydrolyzes <strong>p-methylbenzonitrile</strong> "
                    "to <strong>p-methylbenzoic acid</strong> by the identical sequence.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.26
            {
                "title": "HW 20.26 - Mechanism of the Pinner reaction",
                "source": "McMurry 10e, Problem 20.26",
                "stem": ("<p>Problem 20.26: nitriles can be converted directly to esters by the "
                         "<strong>Pinner reaction</strong>, which first produces an iminoester "
                         "salt that is isolated and then treated with water to give the final "
                         "product. You are asked to propose a mechanism using curved arrows.</p>"
                         "<p>Which pair of steps forms the <strong>iminoester salt</strong>?</p>"),
                "choices": [
                    "Protonation of the nitrile nitrogen by HCl, then addition of the alcohol "
                    "oxygen to the nitrile carbon",

                    "Deprotonation of the alcohol by chloride, then addition of the resulting "
                    "alkoxide to the nitrile nitrogen",

                    "Addition of the alcohol oxygen to the nitrile nitrogen, then protonation of "
                    "the nitrile carbon",

                    "Addition of chloride to the nitrile carbon, then displacement of that "
                    "chloride by the alcohol",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Activate the nitrile with acid, then let the alcohol add to "
                    "carbon.</strong></p>"
                    "<p>The Pinner reaction is nucleophilic addition to a nitrile run under "
                    "anhydrous acidic conditions, and it follows the same logic as the "
                    "acid-catalyzed hydrolysis in Problem 20.25 &mdash; only with an alcohol in "
                    "place of water.</p>"
                    "<ol>"
                    "<li><strong>HCl protonates the nitrogen.</strong> Nitrogen carries the lone "
                    "pair, and protonating it makes the adjacent carbon much more "
                    "electrophilic.</li>"
                    "<li><strong>The alcohol oxygen adds to that carbon.</strong> Loss of a "
                    "proton from oxygen gives the iminoester (an imino ether), isolated as its "
                    "hydrochloride salt &mdash; a stable, storable solid.</li>"
                    "</ol>"
                    "<p><strong>Then, in the second stage,</strong> water is added: it attacks "
                    "the iminoester carbon to give a tetrahedral intermediate bearing both "
                    "&ndash;OR and &ndash;NH<sub>2</sub>. That intermediate expels the nitrogen "
                    "&mdash; the protonated &ndash;NH<sub>2</sub> is by far the better leaving "
                    "group &mdash; leaving the <strong>ester</strong>.</p>"
                    "<p><strong>Why the alternatives fail.</strong> Chloride is far too weak a "
                    "base to deprotonate an alcohol, and an alkoxide could not survive in "
                    "strongly acidic solution anyway. Nucleophiles add to the electrophilic "
                    "<em>carbon</em> of a C&#8801;N, never to the nitrogen, which is the site "
                    "that bears electron density.</p>"
                    "<p>The practical value: it converts a nitrile to an ester without ever going "
                    "through the free carboxylic acid, which matters for substrates that will "
                    "not survive prolonged aqueous acid.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.30
            {
                "title": "HW 20.30 - Mechanism of the Ritter reaction",
                "source": "McMurry 10e, Problem 20.30",
                "stem": ("<p>Problem 20.30: in the <strong>Ritter reaction</strong>, an alkene "
                         "reacts with a nitrile in the presence of strong aqueous sulfuric acid "
                         "to yield an amide. You are asked to propose a mechanism.</p>"
                         "<p>Which sequence is correct?</p>"),
                "scheme": [mol(METHYLENECYCLOHEXANE), PLUS, txt("CH_3C≡N"),
                           arrow(["H_2SO_4"], ["H_2O"]),
                           mol(METHYLCYCLOHEXYLACETAMIDE)],
                "scheme_alt": "Methylenecyclohexane and acetonitrile in aqueous sulfuric acid "
                              "giving N-(1-methylcyclohexyl)acetamide.",
                "choices": [
                    "Protonation of the alkene to give the more stable carbocation; the nitrile "
                    "nitrogen captures it to give a nitrilium ion; water adds and tautomerizes "
                    "to the amide",

                    "Markovnikov hydration of the alkene to an alcohol, which then displaces "
                    "nitrogen from the nitrile",

                    "Hydrolysis of the nitrile to a carboxylic acid, which then adds across the "
                    "double bond",

                    "Deprotonation of the nitrile by sulfuric acid to a carbanion, which then "
                    "adds to the alkene",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A carbocation, trapped by the nitrile nitrogen.</strong></p>"
                    "<ol>"
                    "<li><strong>Protonation of the alkene</strong> follows Markovnikov's rule, "
                    "giving the more stable carbocation &mdash; here the "
                    "<strong>tertiary</strong> one at the ring carbon.</li>"
                    "<li><strong>The nitrile acts as the nucleophile</strong>, using the lone "
                    "pair on <em>nitrogen</em> to capture that cation. This is the step worth "
                    "remembering: a nitrile is a weak nucleophile, but a carbocation is "
                    "electrophilic enough that it does not need a strong one. The result is a "
                    "<strong>nitrilium ion</strong>, R&ndash;C&#8801;N<sup>+</sup>&ndash;R'.</li>"
                    "<li><strong>Water adds</strong> to the nitrilium carbon, and loss of a "
                    "proton gives an imidic acid that <strong>tautomerizes</strong> to the "
                    "amide.</li>"
                    "</ol>"
                    "<p><strong>Why this matters synthetically.</strong> The nitrogen ends up on "
                    "the <em>more substituted</em> carbon, because that is where the cation was. "
                    "That gives clean access to amides &mdash; and after hydrolysis, to amines "
                    "&mdash; bearing nitrogen on a tertiary carbon, which an S<sub>N</sub>2 "
                    "reaction could never deliver: a tertiary substrate would eliminate "
                    "instead.</p>"
                    "<p><strong>Why the alternatives fail.</strong> If the alkene were merely "
                    "hydrated, the product would be an alcohol and the nitrile would be left as "
                    "a bystander &mdash; and an alcohol does not displace nitrogen from a "
                    "nitrile. Hydrolyzing the nitrile first would give a carboxylic acid, whose "
                    "addition to an alkene gives an <em>ester</em>, not an amide. And sulfuric "
                    "acid is an acid: it protonates, it does not deprotonate anything to make a "
                    "carbanion.</p>"
                ),
            },
            # ---------------------------------------------------------- 20.45
            {
                "title": "HW 20.45 - Butanenitrile to 1-butanol",
                "source": "McMurry 10e, Problem 20.45(a)",
                "stem": ("<p>Problem 20.45 asks how to convert <strong>butanenitrile</strong> "
                         "into three compounds, writing each step and the reagents needed: "
                         "(a) 1-butanol, (b) butylamine, (c) 2-methyl-3-hexanone.</p>"
                         "<p>Which sequence gives <strong>1-butanol</strong>, part (a)?</p>"),
                "scheme": [mol(BUTANENITRILE), arrow(["?"]), mol(BUTANOL_)],
                "scheme_alt": "Butanenitrile converted in unspecified steps to 1-butanol.",
                "choices": [
                    "1. H<sub>3</sub>O<sup>+</sup>, heat &rarr; 2. LiAlH<sub>4</sub>, then "
                    "H<sub>3</sub>O<sup>+</sup>",

                    "1. LiAlH<sub>4</sub>, then H<sub>3</sub>O<sup>+</sup>",

                    "1. DIBAH, then H<sub>3</sub>O<sup>+</sup> &rarr; 2. H<sub>3</sub>O<sup>+</sup>, "
                    "heat",

                    "1. CH<sub>3</sub>MgBr, then H<sub>3</sub>O<sup>+</sup> &rarr; "
                    "2. NaBH<sub>4</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Hydrolyze to the acid, then reduce it.</strong></p>"
                    "<p>The trap here is that the obvious single step gives the wrong "
                    "<em>element</em> at the end of the chain. Watch where the nitrogen goes:</p>"
                    "<ul>"
                    "<li><strong>Hydrolysis</strong> (H<sub>3</sub>O<sup>+</sup>, heat) replaces "
                    "nitrogen with oxygen, giving butanoic acid.</li>"
                    "<li><strong>LiAlH<sub>4</sub></strong> then reduces that acid all the way "
                    "to the primary alcohol, <strong>1-butanol</strong>.</li>"
                    "</ul>"
                    "<p><strong>Why not LiAlH<sub>4</sub> alone?</strong> Reducing the nitrile "
                    "directly <em>keeps</em> the nitrogen: hydride adds twice to the C&#8801;N "
                    "and the product is <strong>butylamine</strong>. That is a perfectly good "
                    "answer &mdash; to <strong>part (b)</strong>, not part (a).</p>"
                    "<p><strong>An equally valid route to part (a)</strong> that is not offered "
                    "here: DIBAH at low temperature reduces the nitrile only as far as the "
                    "<em>imine</em>, which hydrolyzes on workup to <strong>butanal</strong>; "
                    "NaBH<sub>4</sub> would then take that aldehyde to 1-butanol. The third "
                    "option starts correctly but then calls for aqueous acid, which does nothing "
                    "useful to an aldehyde.</p>"
                    "<p><strong>Part (c), 2-methyl-3-hexanone</strong>, uses the "
                    "nitrile-to-ketone chemistry of Problem 20.24: treat butanenitrile with "
                    "<strong>isopropylmagnesium bromide</strong>, then hydrolyze the imine "
                    "intermediate with H<sub>3</sub>O<sup>+</sup>. The Grignard reagent supplies "
                    "the isopropyl group and the nitrile carbon becomes the carbonyl "
                    "carbon.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch20_HW.md",
              preview_name="PREVIEW_U26_Ch20_HW.html",
              heading="CHEM 8C U26 — Chapter 20 HW banks")
