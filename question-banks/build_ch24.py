#!/usr/bin/env python3
"""
CHEM 8C Unit 26, Chapter 24 question banks (McMurry/OpenStax Organic
Chemistry 10e) -- Amines and Heterocycles.

Question data only; packaging lives in qtipack.py.

    python3 build_ch24.py

Bank 1 (synthesis) draws on 24.53, 24.54, 24.57, 24.58.
Bank 2 (mechanism) draws on 24.30, 24.31, 24.32, 24.33, 24.34, 24.44,
24.62, 24.64.
"""

import os

from qtipack import QMARK, PLUS, arrow, build_all, mol, txt

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "U26_Ch24")

PAIR = (165, 140)


BANKS = [
    {
        "id": "bank_amine_synthesis",
        "zip_name": "CHEM8C_U26_Ch24_1_AmineSynthesis.zip",
        "title": "CHEM 8C U26 - Amine Synthesis (Ch. 24)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "24.53, 24.54, 24.57, 24.58.",
        "questions": [
            {
                "title": "Primary amine from an alcohol, same carbon count",
                "source": "McMurry 10e, Problem 24.53(a)",
                "stem": "<p>Which sequence converts 1-butanol into butylamine?</p>",
                "scheme": [mol("OCCCC"), arrow(["?"]), mol("NCCCC")],
                "scheme_alt": "1-Butanol converted to butylamine by unknown reagents.",
                "choices": [
                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaN<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub>, then H<sub>2</sub>O",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaCN &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub>, then H<sub>2</sub>O",

                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 3. 2 NH<sub>3</sub>",

                    "NH<sub>3</sub>, heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Bromide, then azide, then reduce.</strong></p>"
                    "<p>PBr<sub>3</sub> converts the alcohol to 1-bromobutane. Azide ion is an "
                    "excellent, <em>non-basic</em> nucleophile that displaces bromide cleanly by "
                    "S<sub>N</sub>2, and LiAlH<sub>4</sub> then reduces the alkyl azide to the "
                    "primary amine.</p>"
                    "<p>The virtue of azide is that the product, RN<sub>3</sub>, is not "
                    "nucleophilic, so <strong>no over-alkylation is possible</strong>. Contrast "
                    "choice D: treating an alkyl halide with ammonia gives a primary amine that "
                    "is <em>more</em> nucleophilic than ammonia itself, so the reaction runs on "
                    "to secondary, tertiary, and quaternary products &mdash; an unusable mixture. "
                    "Choice B adds a carbon (cyanide) and would give pentylamine.</p>"
                ),
            },
            {
                "title": "Primary amine one carbon longer",
                "source": "McMurry 10e, Problem 24.53(d)",
                "stem": "<p>Which sequence converts 1-butanol into pentylamine?</p>",
                "scheme": [mol("OCCCC"), arrow(["?"]), mol("NCCCCC")],
                "scheme_alt": "1-Butanol converted to pentylamine by unknown reagents.",
                "choices": [
                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaCN &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub>, then H<sub>2</sub>O",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaN<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub>, then H<sub>2</sub>O",

                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 3. 2 NH<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 4. Br<sub>2</sub>, NaOH",

                    "1. Dess&ndash;Martin periodinane &nbsp;&rarr;&nbsp; "
                    "2. NH<sub>3</sub>, NaBH<sub>4</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Cyanide adds the extra carbon.</strong></p>"
                    "<p>The target has five carbons and the starting material has four, so the "
                    "synthesis must <em>lengthen</em> the chain. Displacing bromide with "
                    "<sup>&minus;</sup>CN installs a new carbon as a nitrile; LiAlH<sub>4</sub> "
                    "then reduces C&equiv;N all the way to CH<sub>2</sub>NH<sub>2</sub>.</p>"
                    "<p>Note how closely this parallels the previous question &mdash; the only "
                    "change is NaCN in place of NaN<sub>3</sub>, and that single swap decides "
                    "whether the product has four carbons or five. Choice C is a chain-"
                    "<em>shortening</em> route (Hofmann rearrangement) and choice D is reductive "
                    "amination, which preserves the carbon count.</p>"
                ),
            },
            {
                "title": "Shortening a chain by one carbon",
                "source": "McMurry 10e, Problem 24.53(c)",
                "stem": "<p>Which sequence converts 1-butanol into propylamine?</p>",
                "scheme": [mol("OCCCC"), arrow(["?"]), mol("NCCC")],
                "scheme_alt": "1-Butanol converted to propylamine by unknown reagents.",
                "choices": [
                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 3. 2 NH<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 4. Br<sub>2</sub>, NaOH",

                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 3. 2 NH<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 4. LiAlH<sub>4</sub>",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaN<sub>3</sub> "
                    "&nbsp;&rarr;&nbsp; 3. LiAlH<sub>4</sub>",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaCN &nbsp;&rarr;&nbsp; "
                    "3. H<sub>3</sub>O<sup>+</sup>, heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The Hofmann rearrangement is the chain-shortening step.</strong></p>"
                    "<p>Propylamine has three carbons; 1-butanol has four. The only reaction in "
                    "this chapter that <em>removes</em> a carbon while installing nitrogen is the "
                    "Hofmann rearrangement of a primary amide with Br<sub>2</sub>/NaOH, which "
                    "converts RCONH<sub>2</sub> into RNH<sub>2</sub> and expels the carbonyl "
                    "carbon as CO<sub>2</sub>.</p>"
                    "<p>So: oxidize the alcohol to butanoic acid, activate it as the acid "
                    "chloride, convert to butanamide with ammonia, then rearrange. Choice B is "
                    "identical until the last step &mdash; but LiAlH<sub>4</sub> reduces the amide "
                    "<em>keeping</em> all four carbons, giving butylamine instead. Watch that "
                    "distinction closely; it is the single most common trap in these problems.</p>"
                ),
            },
            {
                "title": "Making a tertiary amine cleanly",
                "source": "McMurry 10e, Problem 24.53(e)",
                "stem": ("<p>Which sequence converts 1-butanol into "
                         "<em>N,N</em>-dimethylbutylamine?</p>"),
                "scheme": [mol("OCCCC"), arrow(["?"]), mol("CN(C)CCCC")],
                "scheme_alt": ("1-Butanol converted to N,N-dimethylbutylamine by unknown "
                               "reagents."),
                "choices": [
                    "1. Dess&ndash;Martin periodinane &nbsp;&rarr;&nbsp; "
                    "2. (CH<sub>3</sub>)<sub>2</sub>NH, NaBH<sub>4</sub>",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. excess CH<sub>3</sub>NH<sub>2</sub>",

                    "1. PBr<sub>3</sub> &nbsp;&rarr;&nbsp; 2. NaN<sub>3</sub> &nbsp;&rarr;&nbsp; "
                    "3. LiAlH<sub>4</sub> &nbsp;&rarr;&nbsp; 4. excess CH<sub>3</sub>I",

                    "1. CrO<sub>3</sub>, H<sub>3</sub>O<sup>+</sup> &nbsp;&rarr;&nbsp; "
                    "2. (CH<sub>3</sub>)<sub>2</sub>NH",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Reductive amination.</strong></p>"
                    "<p>Oxidize the alcohol to butanal, then combine it with dimethylamine in the "
                    "presence of NaBH<sub>4</sub>. The amine and aldehyde condense to an "
                    "<strong>iminium ion</strong> (a secondary amine cannot form a neutral imine), "
                    "and the hydride reduces that iminium to the tertiary amine.</p>"
                    "<p>Reductive amination is the standard way to make a <em>specific</em> amine "
                    "because the carbon&ndash;nitrogen bond count is fixed by the reagents, not by "
                    "how long you let the reaction run. Choice C, in contrast, would not stop at "
                    "the tertiary amine: excess CH<sub>3</sub>I drives alkylation on to the "
                    "quaternary ammonium salt.</p>"
                ),
            },
            {
                "title": "A secondary amine without over-alkylation",
                "source": "McMurry 10e, Problem 24.53(b)",
                "stem": "<p>Which route gives dibutylamine from 1-butanol in good yield?</p>",
                "scheme": [mol("OCCCC"), arrow(["?"]), mol("CCCCNCCCC")],
                "scheme_alt": "1-Butanol converted to dibutylamine by unknown reagents.",
                "choices": [
                    "Oxidize to butanoic acid, convert to the acid chloride, treat with "
                    "butylamine, then reduce the amide with LiAlH<sub>4</sub>",

                    "Convert to 1-bromobutane and treat with excess NH<sub>3</sub>",

                    "Convert to butylamine and treat it with excess CH<sub>3</sub>I",

                    "Oxidize to butanal and reduce with NaBH<sub>4</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Go through the amide.</strong></p>"
                    "<p>The direct approach &mdash; letting butylamine attack 1-bromobutane "
                    "&mdash; does form dibutylamine, but the product is a better nucleophile than "
                    "the starting amine, so alkylation keeps going to the tertiary amine and the "
                    "quaternary salt. Yields of any one component are poor.</p>"
                    "<p>The amide route sidesteps that entirely. Acylation attaches the second "
                    "butyl group through a carbonyl, and an amide nitrogen is <em>not</em> "
                    "nucleophilic (its lone pair is delocalized into the C=O), so the reaction "
                    "stops cleanly at one addition. LiAlH<sub>4</sub> then reduces the C=O to "
                    "CH<sub>2</sub>, revealing exactly the secondary amine you wanted.</p>"
                ),
            },
            {
                "title": "Carboxylic acid to primary amide",
                "source": "McMurry 10e, Problem 24.54(a)",
                "stem": "<p>Which reagents convert pentanoic acid into pentanamide?</p>",
                "scheme": [mol("OC(=O)CCCC"), arrow(["?"]), mol("NC(=O)CCCC")],
                "scheme_alt": "Pentanoic acid converted to pentanamide.",
                "choices": [
                    "1. SOCl<sub>2</sub> &nbsp;&rarr;&nbsp; 2. 2 NH<sub>3</sub>",
                    "1. LiAlH<sub>4</sub> &nbsp;&rarr;&nbsp; 2. NH<sub>3</sub>",
                    "1. Br<sub>2</sub>, NaOH &nbsp;&rarr;&nbsp; 2. NH<sub>3</sub>",
                    "1. NaN<sub>3</sub> &nbsp;&rarr;&nbsp; 2. H<sub>2</sub>O, heat",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Activate first, then add ammonia.</strong></p>"
                    "<p>Ammonia cannot simply substitute the &ndash;OH of a carboxylic acid: "
                    "hydroxide is a poor leaving group, and ammonia is basic enough that its "
                    "first act is to deprotonate the acid, giving an unreactive carboxylate. "
                    "SOCl<sub>2</sub> solves both problems by converting the acid to the far more "
                    "electrophilic acid chloride.</p>"
                    "<p>Two equivalents of ammonia are used because the second one neutralizes "
                    "the HCl generated. This amide is the branch point for the rest of Problem "
                    "24.54: LiAlH<sub>4</sub> takes it to pentylamine, while Br<sub>2</sub>/NaOH "
                    "takes it to butylamine.</p>"
                ),
            },
            {
                "title": "Hofmann rearrangement of an amide",
                "source": "McMurry 10e, Problem 24.54(b)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("NC(=O)CCCC"), arrow(["Br_2, NaOH", "H_2O"]), QMARK],
                "scheme_alt": ("Pentanamide treated with bromine and sodium hydroxide in water."),
                "choices": [
                    "Butylamine",
                    "Pentylamine",
                    "Pentanenitrile",
                    "Pentanoic acid",
                ],
                "choice_mols": [
                    ([mol("NCCCC")], "Butylamine"),
                    ([mol("NCCCCC")], "Pentylamine"),
                    ([mol("N#CCCCC")], "Pentanenitrile"),
                    ([mol("OC(=O)CCCC")], "Pentanoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Butylamine &mdash; one carbon shorter.</strong></p>"
                    "<p>This is the Hofmann rearrangement. Base deprotonates the amide nitrogen, "
                    "which is then brominated; deprotonating again gives an anion that expels "
                    "bromide as the <strong>alkyl group migrates from carbon to nitrogen</strong>. "
                    "The result is an isocyanate, R&ndash;N=C=O.</p>"
                    "<p>Water adds to that isocyanate to give a carbamic acid, which "
                    "spontaneously loses CO<sub>2</sub>. The carbon that was the amide carbonyl "
                    "leaves with that CO<sub>2</sub>, so the amine has one fewer carbon than the "
                    "amide: C<sub>5</sub> amide &rarr; C<sub>4</sub> amine.</p>"
                ),
            },
            {
                "title": "Reduction of an amide",
                "source": "McMurry 10e, Problems 24.54(c), 24.57(a)",
                "stem": "<p>What is the product of the reaction shown?</p>",
                "scheme": [mol("NC(=O)CCCC"), arrow(["1. LiAlH_4", "2. H_2O"]), QMARK],
                "scheme_alt": "Pentanamide treated with lithium aluminum hydride, then water.",
                "choices": [
                    "Pentylamine",
                    "Butylamine",
                    "1-Pentanol",
                    "Pentanal",
                ],
                "choice_mols": [
                    ([mol("NCCCCC")], "Pentylamine"),
                    ([mol("NCCCC")], "Butylamine"),
                    ([mol("OCCCCC")], "1-Pentanol"),
                    ([mol("O=CCCCC")], "Pentanal"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Pentylamine &mdash; all five carbons retained.</strong></p>"
                    "<p>LiAlH<sub>4</sub> reduces the amide C=O to CH<sub>2</sub> without "
                    "breaking the C&ndash;N bond: hydride adds, and the tetrahedral intermediate "
                    "expels oxygen rather than nitrogen, because "
                    "<sup>&minus;</sup>NH<sub>2</sub> is by far the worse leaving group. A second "
                    "hydride then reduces the resulting iminium ion.</p>"
                    "<p>Compare directly with the previous question: the <em>same</em> amide gives "
                    "a C<sub>4</sub> amine with Br<sub>2</sub>/NaOH and a C<sub>5</sub> amine "
                    "with LiAlH<sub>4</sub>. Choosing between them is entirely a question of how "
                    "many carbons the target needs.</p>"
                ),
            },
            {
                "title": "Two-carbon bookkeeping: acid to a longer amine",
                "source": "McMurry 10e, Problems 24.54(e), 24.54(f)",
                "stem": "<p>Which sequence converts pentanoic acid into hexylamine?</p>",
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

                    "1. NaN<sub>3</sub> &nbsp;&rarr;&nbsp; 2. LiAlH<sub>4</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Reduce, brominate, cyanide, reduce.</strong></p>"
                    "<p>Count carbons first: C<sub>5</sub> acid &rarr; C<sub>6</sub> amine, so "
                    "one carbon must be added, and cyanide is the tool for that. But cyanide "
                    "needs an <em>alkyl halide</em> to displace, and you cannot make one directly "
                    "from a carboxylic acid &mdash; so reduce the acid to 1-pentanol first "
                    "(BH<sub>3</sub> is selective for acids), then convert to the bromide with "
                    "PBr<sub>3</sub>.</p>"
                    "<p>NaCN then gives hexanenitrile, and LiAlH<sub>4</sub> reduces it to "
                    "hexylamine. Choices B and C both go through pentanamide and give "
                    "C<sub>5</sub> and C<sub>4</sub> amines respectively &mdash; neither reaches "
                    "six carbons.</p>"
                ),
            },
            {
                "title": "Reductive amination in a drug synthesis",
                "source": "McMurry 10e, Problem 24.58",
                "stem": ("<p>Ephedrine, once widely used to treat bronchial asthma, can be made "
                         "by a single reductive amination.</p>"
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
                    "<p>To plan a reductive amination, look at the carbon bearing the nitrogen in "
                    "the target and mentally replace its C&ndash;N bond with a C=O. In ephedrine "
                    "that carbon carries a methyl and an H, so the precursor is a ketone at that "
                    "position &mdash; and everything else in the molecule, including the benzylic "
                    "&ndash;OH, must already be present.</p>"
                    "<p>The amine partner is whatever ends up on nitrogen: here a single methyl "
                    "group, so methylamine. The reaction proceeds through the iminium ion, which "
                    "NaBH<sub>4</sub> reduces. Choice C is missing the hydroxyl entirely, and "
                    "choice B would need <em>two</em> transformations at adjacent carbons.</p>"
                ),
            },
        ],
    },
    {
        "id": "bank_amine_mechanism",
        "zip_name": "CHEM8C_U26_Ch24_2_AmineMechanism.zip",
        "title": "CHEM 8C U26 - Amine Mechanism (Ch. 24)",
        "description": "Multiple-choice items derived from McMurry 10e assigned problems "
                       "24.30, 24.31, 24.32, 24.33, 24.34, 24.44, 24.62, 24.64.",
        "questions": [
            {
                "title": "The Gabriel synthesis",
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
                    "<p>The Gabriel synthesis runs in two stages. First the phthalimide anion "
                    "&mdash; stabilized by two flanking carbonyls, hence easily formed &mdash; "
                    "does an S<sub>N</sub>2 displacement on the benzylic bromide, giving the "
                    "<em>N</em>-alkylphthalimide (choice B, the isolable intermediate).</p>"
                    "<p>Aqueous hydroxide then hydrolyzes both amide linkages by nucleophilic "
                    "acyl substitution, releasing the free primary amine along with phthalate "
                    "dianion. The nitrogen ends up exactly where the leaving group was, with no "
                    "change in carbon count.</p>"
                ),
            },
            {
                "title": "Why the Gabriel synthesis avoids over-alkylation",
                "source": "McMurry 10e, Problem 24.30",
                "stem": ("<p>Direct alkylation of ammonia with an alkyl halide gives a mixture of "
                         "primary, secondary, tertiary, and quaternary products. The Gabriel "
                         "synthesis does not.</p><p>Why not?</p>"),
                "choices": [
                    "Once alkylated, the phthalimide nitrogen is flanked by two carbonyls and is "
                    "no longer nucleophilic, so it cannot react a second time",

                    "Phthalimide anion is a much stronger base than ammonia",

                    "The alkyl halide is entirely consumed by the first equivalent of phthalimide",

                    "Hydroxide in the second step destroys any over-alkylated material",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>The nitrogen is deactivated after it reacts once.</strong></p>"
                    "<p>The problem with alkylating ammonia is that the product amine is "
                    "<em>more</em> nucleophilic than ammonia itself &mdash; each alkyl group "
                    "donates electron density to nitrogen &mdash; so the reaction accelerates as "
                    "it proceeds and cannot be stopped cleanly.</p>"
                    "<p>Phthalimide inverts that logic. Its nitrogen lone pair is delocalized "
                    "into two carbonyl groups, which is what makes the N&ndash;H acidic "
                    "(pK<sub>a</sub> &asymp; 9) and the anion a usable nucleophile. But once the "
                    "anion is alkylated it becomes a neutral <em>imide</em>, and its remaining "
                    "lone pair is still tied up by both carbonyls &mdash; far too unreactive to "
                    "attack a second alkyl halide. The reaction stops after exactly one "
                    "alkylation, every time.</p>"
                ),
            },
            {
                "title": "Reductive amination with a secondary amine",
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
                    "<p>Dimethylamine adds to the ketone carbonyl to give a carbinolamine, which "
                    "loses water. Because the nitrogen already carries two methyl groups, it has "
                    "no second N&ndash;H to lose &mdash; so instead of a neutral imine it forms an "
                    "<strong>iminium ion</strong>, C=N<sup>+</sup>(CH<sub>3</sub>)<sub>2</sub>.</p>"
                    "<p>That cation is strongly electrophilic and is reduced by NaBH<sub>4</sub> "
                    "to the amine. NaBH<sub>4</sub> is chosen deliberately: it reduces iminium "
                    "ions much faster than it reduces ketones, so the starting ketone survives "
                    "long enough to be converted (choice C would be the outcome if the hydride "
                    "simply attacked the C=O).</p>"
                ),
            },
            {
                "title": "Hofmann rearrangement: what migrates",
                "source": "McMurry 10e, Problem 24.32(a)",
                "stem": ("<p>3-Methylbutanamide is treated with Br<sub>2</sub> and NaOH in "
                         "water, giving an amine and CO<sub>2</sub>.</p>"
                         "<p>What is the key bond-forming step?</p>"),
                "scheme": [mol("NC(=O)CC(C)C"), arrow(["Br_2, NaOH", "H_2O"]),
                           mol("NCC(C)C"), PLUS, txt("CO_2")],
                "scheme_alt": ("3-Methylbutanamide converted to 2-methylpropan-1-amine and carbon "
                               "dioxide by bromine and sodium hydroxide."),
                "choices": [
                    "The alkyl group migrates from the carbonyl carbon to nitrogen as bromide "
                    "leaves, forming an isocyanate",

                    "Bromine migrates from nitrogen to the carbonyl carbon",

                    "The nitrogen is first converted to a free nitrene, which then inserts into "
                    "a C&ndash;H bond",

                    "Hydroxide attacks the carbonyl and expels <sup>&minus;</sup>NH<sub>2</sub>",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Alkyl migration from carbon to nitrogen.</strong></p>"
                    "<p>The sequence is: base removes an N&ndash;H proton; the resulting amide "
                    "anion attacks Br<sub>2</sub> to give an <em>N</em>-bromoamide; base removes "
                    "the second N&ndash;H. That anion now has an excellent leaving group on "
                    "nitrogen, and the R group migrates from carbon to nitrogen with its bonding "
                    "electrons at the same moment bromide departs.</p>"
                    "<p>The migration is <strong>concerted</strong> with loss of bromide &mdash; "
                    "no free nitrene is ever formed, which is why the migrating group retains its "
                    "stereochemistry. The product is an isocyanate, R&ndash;N=C=O; water adds to "
                    "it to give a carbamic acid, which loses CO<sub>2</sub> to leave the amine "
                    "with one fewer carbon.</p>"
                ),
            },
            {
                "title": "The Curtius rearrangement",
                "source": "McMurry 10e, Problem 24.33(b)",
                "stem": "<p>What is the amine product of the sequence shown?</p>",
                "scheme": [mol("C=CCC(=O)Cl"), arrow(["1. NaN_3", "2. H_2O, heat"]), QMARK],
                "scheme_alt": ("3-Butenoyl chloride treated with sodium azide, then water and "
                               "heat."),
                "choices": [
                    "Prop-2-en-1-amine (allylamine)",
                    "But-3-en-1-amine",
                    "But-3-enamide",
                    "But-3-enoic acid",
                ],
                "choice_mols": [
                    ([mol("NCC=C")], "Prop-2-en-1-amine, allylamine"),
                    ([mol("NCCC=C")], "But-3-en-1-amine"),
                    ([mol("NC(=O)CC=C")], "But-3-enamide"),
                    ([mol("OC(=O)CC=C")], "But-3-enoic acid"),
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>A three-carbon amine &mdash; one carbon is lost.</strong></p>"
                    "<p>Azide displaces chloride to give an acyl azide. On heating, the alkyl "
                    "group migrates from carbon to nitrogen exactly as in the Hofmann "
                    "rearrangement, this time expelling N<sub>2</sub> as the leaving group. The "
                    "product is again an <strong>isocyanate</strong>.</p>"
                    "<p>Water then adds, and the carbamic acid decarboxylates. Net result: "
                    "RCOCl &rarr; RNH<sub>2</sub>, with the original carbonyl carbon leaving as "
                    "CO<sub>2</sub>. Hofmann and Curtius are the same rearrangement reached from "
                    "different starting materials &mdash; recognize them by the shared isocyanate "
                    "intermediate and the one-carbon loss.</p>"
                ),
            },
            {
                "title": "The electrophile in diazotization",
                "source": "McMurry 10e, Problem 24.34",
                "stem": ("<p>Aniline is treated with nitrous acid and sulfuric acid to give a "
                         "diazonium salt.</p>"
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
                    "<p>Nitrous acid on its own is not electrophilic enough. Sulfuric acid "
                    "protonates its &ndash;OH and dehydrates it, generating "
                    "<strong>NO<sup>+</sup></strong> &mdash; the same activation logic as "
                    "generating NO<sub>2</sub><sup>+</sup> for aromatic nitration, one oxygen "
                    "removed.</p>"
                    "<p>The aniline nitrogen attacks NO<sup>+</sup> to give an "
                    "<em>N</em>-nitrosoamine. A series of proton transfers and tautomerizations "
                    "then converts it to a diazohydroxide, and loss of water gives the "
                    "diazonium ion, Ar&ndash;N&equiv;N<sup>+</sup>. Aryl diazonium salts are "
                    "stable enough at 0&nbsp;&deg;C to be used synthetically, which is what makes "
                    "them so valuable for installing substituents on a ring.</p>"
                ),
            },
            {
                "title": "Tandem conjugate addition and cyclization",
                "source": "McMurry 10e, Problem 24.44",
                "stem": ("<p>The transformation shown converts an unsaturated keto ester into a "
                         "&gamma;-lactam.</p><p>In what order do the two steps occur?</p>"),
                "scheme": [mol("C=C(C(C)=O)CC(=O)OC"), PLUS, txt("CH_3NH_2"),
                           arrow([]), mol("CC(=O)C1CN(C)C(=O)C1"), PLUS, txt("CH_3OH")],
                "scheme_alt": ("An unsaturated keto ester reacting with methylamine to give a "
                               "five-membered lactam and methanol."),
                "choices": [
                    "Conjugate (1,4) addition of the amine to the enone, then intramolecular "
                    "nucleophilic acyl substitution at the ester to close the ring",

                    "Nucleophilic acyl substitution at the ester first, then conjugate addition "
                    "to close the ring",

                    "Two successive conjugate additions of the amine",

                    "Reductive amination of the ketone, followed by lactonization",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>Michael-type addition first, then ring closure on the "
                    "ester.</strong></p>"
                    "<p>The amine's first move is conjugate addition to the "
                    "&alpha;,&beta;-unsaturated ketone: it adds to the &beta; carbon, and "
                    "tautomerization restores the C=O. This is a fast, reversible reaction with a "
                    "highly reactive acceptor.</p>"
                    "<p>That step tethers the nitrogen to the molecule, and it now sits exactly "
                    "the right distance from the ester carbonyl to attack it in an "
                    "<em>intramolecular</em> nucleophilic acyl substitution. Counting the ring "
                    "atoms gives five, and expelling methoxide (as methanol) delivers the "
                    "&gamma;-lactam.</p>"
                    "<p>The order matters: intramolecular reactions that form five- or "
                    "six-membered rings are enormously faster than the corresponding "
                    "intermolecular ones, so once the nitrogen is tethered, cyclization is "
                    "essentially inevitable.</p>"
                ),
            },
            {
                "title": "Regiochemistry of Hofmann elimination",
                "source": "McMurry 10e, Problem 24.62(b)",
                "stem": "<p>What is the <strong>major</strong> alkene from the sequence shown?</p>",
                "scheme": [mol("CC(N)CCCC"),
                           arrow(["1. excess CH_3I", "2. Ag_2O, H_2O", "3. heat"]), QMARK],
                "scheme_alt": ("2-Hexanamine treated with excess methyl iodide, then silver "
                               "oxide and water, then heated."),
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
                    "elimination in which the neutral trialkylamine is the leaving group.</p>"
                    "<p>This is the opposite of Zaitsev. Two features drive it: the "
                    "&ndash;N<sup>+</sup>R<sub>3</sub> group is very bulky, so hydroxide "
                    "preferentially reaches the <em>least hindered</em> &beta; hydrogen (the "
                    "terminal CH<sub>3</sub>), and the transition state has considerable "
                    "carbanion character, which favors removing a proton from the least "
                    "substituted carbon.</p>"
                    "<p>2-Hexene, the more substituted and more stable alkene, is the minor "
                    "product. Any time you see excess CH<sub>3</sub>I / Ag<sub>2</sub>O / heat, "
                    "expect anti-Zaitsev regiochemistry.</p>"
                ),
            },
            {
                "title": "Building a ring by double alkylation",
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
                    "secondary amine that still has a bromide three carbons away on the same "
                    "molecule. That nitrogen then attacks the second carbon "
                    "<em>intramolecularly</em>.</p>"
                    "<p>Counting the atoms in the new ring &mdash; nitrogen plus the four carbons "
                    "&mdash; gives five, so the product is a pyrrolidine. NaOH is present to "
                    "neutralize the HBr generated and keep the amine unprotonated and "
                    "nucleophilic.</p>"
                    "<p>Over-alkylation, normally the curse of amine alkylations, is not a "
                    "problem here: the second displacement is intramolecular and forms a "
                    "favorable five-membered ring, so it outcompetes any intermolecular reaction "
                    "with another molecule of dibromide.</p>"
                ),
            },
            {
                "title": "Recognizing rearrangements by carbon count",
                "source": "McMurry 10e, Problems 24.32, 24.33, 24.64(b)",
                "stem": ("<p>Benzoyl chloride is treated with NaN<sub>3</sub>, the product is "
                         "heated, and water is then added, giving aniline.</p>"
                         "<p>What is the intermediate formed immediately after heating, before "
                         "water is added?</p>"),
                "scheme": [mol("O=C(Cl)c1ccccc1"),
                           arrow(["1. NaN_3", "2. heat", "3. H_2O"]),
                           mol("Nc1ccccc1"), PLUS, txt("N_2 + CO_2")],
                "scheme_alt": ("Benzoyl chloride converted through azide and heat, then water, to "
                               "aniline plus nitrogen and carbon dioxide."),
                "choices": [
                    "Phenyl isocyanate, C<sub>6</sub>H<sub>5</sub>N=C=O",
                    "Benzamide, C<sub>6</sub>H<sub>5</sub>CONH<sub>2</sub>",
                    "A phenyl nitrene, C<sub>6</sub>H<sub>5</sub>N:",
                    "Benzoic acid, C<sub>6</sub>H<sub>5</sub>CO<sub>2</sub>H",
                ],
                "correct": 0,
                "feedback": (
                    "<p><strong>An isocyanate.</strong></p>"
                    "<p>Heating the acyl azide triggers the Curtius rearrangement: the phenyl "
                    "group migrates from carbon to nitrogen as N<sub>2</sub> departs. Because "
                    "migration and loss of N<sub>2</sub> are concerted, no discrete nitrene is "
                    "formed &mdash; ruling out choice C.</p>"
                    "<p>Phenyl isocyanate is stable enough to isolate if you stop there; adding "
                    "water hydrolyzes it to a carbamic acid, which loses CO<sub>2</sub> to give "
                    "aniline. Both gases in the overall equation are accounted for: "
                    "N<sub>2</sub> from the rearrangement, CO<sub>2</sub> from the "
                    "decarboxylation.</p>"
                    "<p>The isocyanate is the signature intermediate shared by the Hofmann and "
                    "Curtius rearrangements. Spotting it is the quickest way to recognize that a "
                    "problem involves one of them &mdash; and to predict the one-carbon loss.</p>"
                ),
            },
        ],
    },
]


if __name__ == "__main__":
    build_all(BANKS, HERE, OUT_DIR,
              review_name="REVIEW_U26_Ch24.md",
              preview_name="PREVIEW_U26_Ch24.html",
              heading="CHEM 8C U26 — Chapter 24 question banks")
