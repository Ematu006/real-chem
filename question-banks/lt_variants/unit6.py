"""Unit 6: Lipids and Nucleic Acids (the lipid concepts in the Question Bank)."""

from .dsl import maker

Q = maker(6)
FS = "bank_fatty_acids_soap"
LC = "bank_lipid_classes"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(LC, "visual_spatial", "phospholipid-bilayer",
      stem=r"""Phospholipids such as phosphatidylcholine have a charged phosphate-choline head and two long hydrocarbon tails. Picture them in water. Which arrangement forms a stable bilayer?""",
      answer=r"""The polar heads face the water on both outer surfaces, and the hydrocarbon tails of the two layers point toward each other in the interior, away from water.""",
      wrong=[
          r"""The hydrocarbon tails face the water on both surfaces, and the polar heads point toward each other in the interior.""",
          r"""The heads and tails mix randomly on both surfaces, so water penetrates the center of the bilayer.""",
          r"""All heads face one surface and all tails face the other, forming a single sheet.""",
      ],
      hints=[
          "Sketch two rows of lollipops (a round head and a double tail). Which end of each molecule wants contact with water?",
          "A bilayer has two outer faces exposed to water and an inner region that must be water-free.",
      ],
      feedback=r"""Phospholipids are amphipathic: the charged head is hydrophilic and the two fatty acid tails are hydrophobic. In water the heads form the two aqueous surfaces and the tails of the two layers pack together in the middle, forming a hydrophobic core. This arrangement is the basis of cell membranes.

Tails facing water would be unfavorable, random mixing would expose hydrophobic groups to water, and a single sheet would leave one face with exposed tails.""",
      diff="core"),
    Q(LC, "visual_spatial", "steroid-ring-skeleton",
      stem=r"""Picture the skeleton of cholesterol and other steroids. Which description of the ring system is correct?""",
      answer=r"""Four fused rings: three six-membered rings (A, B, C) and one five-membered ring (D).""",
      wrong=[
          r"""Four fused rings, all six-membered.""",
          r"""Three fused rings, all six-membered.""",
          r"""Five fused rings: two six-membered and three five-membered.""",
      ],
      hints=[
          "The steroid nucleus is often called the cyclopentanoperhydrophenanthrene system. Count the rings and their sizes.",
          "Rings A, B and C are the phenanthrene-like part, and ring D is the cyclopentane.",
      ],
      feedback=r"""All steroids share a fused four-ring core with 17 ring carbons: rings A, B and C are six-membered, and ring D is five-membered. In cholesterol the A/B/C/D fusions are mostly trans, which makes the nucleus relatively flat and rigid.

Four six-membered rings would describe a different skeleton, and three rings would miss ring D.""",
      diff="intro"),

    # ---------------- arrow_mechanism ----------------
    Q(FS, "arrow_mechanism", "saponification-leaving-group",
      stem=r"""Hydroxide attacks an ester carbonyl in a triacylglycerol during saponification and forms a tetrahedral intermediate. Which curved-arrow step comes next?""",
      answer=r"""The \(\ce{O-}\) lone pair re-forms the C=O \(\pi\) bond and the C-O bond to glycerol breaks, expelling the glycerol alkoxide; the new fatty acid is then deprotonated to the carboxylate.""",
      wrong=[
          r"""The C=C of the fatty acid chain attacks the carbonyl carbon, forming a ring.""",
          r"""Hydroxide leaves again from the tetrahedral intermediate, regenerating the original ester, and the reaction stops.""",
          r"""The fatty acid chain leaves as a carbanion, giving a shorter carboxylate.""",
      ],
      hints=[
          "Look at the tetrahedral intermediate: which group can leave to reform the carbonyl, and which is the best leaving group?",
          "After the carboxylic acid forms, what happens to it in the presence of excess hydroxide?",
      ],
      feedback=r"""The tetrahedral alkoxide collapses by re-forming the C=O and expelling the glycerol alkoxide (a better leaving group than the carbanion alternative). The resulting carboxylic acid is immediately deprotonated by the alkoxide or hydroxide to the carboxylate, which makes the saponification irreversible.

Hydroxide can leave again, but that is only the reverse of the addition and does not lead to product, and a carbanion is never a viable leaving group here.""",
      diff="core"),
    Q(FS, "arrow_mechanism", "biodiesel-transesterification",
      stem=r"""Biodiesel is made by treating a triacylglycerol with excess methanol and catalytic \(\ce{NaOCH3}\). Which species attacks the ester carbonyl, and what are the products?""",
      answer=r"""Methoxide attacks the carbonyl carbon (addition), the glycerol alkoxide is expelled (elimination), and the products are fatty acid methyl esters and glycerol.""",
      wrong=[
          r"""Methanol, as a neutral molecule, attacks the carbonyl first, and the products are fatty acids and methyl glycerol ethers.""",
          r"""Methoxide attacks the \(\ce{C=C}\) bonds of the fatty chain, and the products are methyl ethers.""",
          r"""Methoxide attacks glycerol's central carbon in an \(S_N2\) reaction, and the products are fatty acid salts.""",
      ],
      hints=[
          "The conditions are basic and use a strong nucleophile. What functional group in a triglyceride is the electrophile?",
          "Replace the glyceryl alkoxy group with methoxy at each of the three carbonyls.",
      ],
      feedback=r"""Base-catalyzed transesterification follows the nucleophilic acyl substitution pattern. Methoxide adds to the ester carbonyl, and the glycerol alkoxide leaves, giving a methyl ester. The glycerol alkoxide is protonated by methanol, regenerating methoxide, so only a catalytic amount of base is needed. Three cycles give three methyl esters and free glycerol.

Neutral methanol is too weak to react under these conditions, and the C=C and glycerol carbon are not attacked.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(FS, "worked_example", "saponify-triolein",
      stem=r"""Worked example: tristearin (glyceryl tristearate) is heated with excess aqueous \(\ce{NaOH}\). Step 1: hydroxide attacks each of the three ester carbonyls. Step 2: glycerol is released. Step 3: each fatty acid is deprotonated. Products: glycerol and three equivalents of sodium stearate (soap).

Apply the same steps to triolein, the triacylglycerol of three oleic acid (cis-\(\Delta^9\)-octadecenoic) units. What are the products?""",
      answer=r"""Glycerol and three equivalents of sodium oleate, with each cis C=C unchanged""",
      wrong=[
          r"""Glycerol and three equivalents of sodium stearate, because the base saturates the double bonds""",
          r"""Glycerol and three equivalents of free oleic acid, because the product is not deprotonated in base""",
          r"""One equivalent of sodium oleate and a diacylglycerol that is not hydrolyzed further""",
      ],
      hints=[
          "Repeat the same three steps; what in the molecule differs from tristearin?",
          "Does hydroxide react with an isolated C=C? Which species is formed with excess base around: acid or carboxylate?",
      ],
      feedback=r"""Saponification only affects the ester groups. The three oleate chains are released as sodium oleate (the carboxylates, since excess hydroxide deprotonates the acids), and the isolated cis double bonds are untouched. Glycerol is the other product.

Hydroxide does not add to a simple C=C, the acids exist as carboxylates in excess base, and all three esters are hydrolyzed with excess NaOH.""",
      diff="core"),
    Q(LC, "worked_example", "hydrogenate-trilinolein",
      stem=r"""Worked example: triolein has one C=C in each of its three fatty acid chains. Complete hydrogenation with \(\ce{H2}\) and a nickel catalyst adds one \(\ce{H2}\) per C=C, so 3 mol \(\ce{H2}\) are consumed per mole of triolein and tristearin is the product.

Apply the same approach to trilinolein, whose three chains are each linoleic acid (18:2, two C=C). How much \(\ce{H2}\) is consumed per mole, and what is the product?""",
      answer=r"""6 mol \(\ce{H2}\); tristearin""",
      wrong=[
          r"""3 mol \(\ce{H2}\); tristearin""",
          r"""6 mol \(\ce{H2}\); triolein""",
          r"""9 mol \(\ce{H2}\); tripalmitin""",
      ],
      hints=[
          "Count the C=C bonds per molecule: chains \\(\\times\\) double bonds per chain.",
          "Full hydrogenation removes all C=C bonds in an 18-carbon chain. Which saturated 18-carbon acid results?",
      ],
      feedback=r"""Each linoleate chain has two C=C, so three chains have six C=C and consume six \(\ce{H2}\). Fully saturating an 18-carbon chain gives stearate, so the product is tristearin.

Using only 3 mol would leave one C=C per chain (triolein), and tripalmitin would have only 16-carbon chains.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(FS, "analogy_intuition", "hard-water-scum",
      stem=r"""Sodium stearate soap works well in soft water but forms an insoluble scum in hard water. Which intuition best explains this?""",
      answer=r"""The \(\ce{Ca^{2+}}\) and \(\ce{Mg^{2+}}\) ions each bind two carboxylate heads, like two dancers pairing off and leaving the floor, giving neutral calcium or magnesium stearate that no longer interacts with water and precipitates.""",
      wrong=[
          r"""Hard water has so much dissolved air that the soap's tails cannot form micelles.""",
          r"""Calcium converts the carboxylate to a long-chain alkane, which is insoluble in water.""",
          r"""Hard water is acidic, and the acid converts all of the soap into hydrocarbon oil.""",
      ],
      hints=[
          "Compare the charges: what does a divalent cation do to two monoanionic carboxylate heads?",
          "A neutral, long-chain salt has no charged head to interact with water.",
      ],
      feedback=r"""Each \(\ce{Ca^{2+}}\) pairs with two \(\ce{RCO2^-}\) groups to form a neutral salt such as calcium stearate, whose long hydrocarbon chains dominate its behavior, so it precipitates as soap scum. Synthetic detergents with sulfonate heads form soluble calcium salts and do not scum.

Dissolved air and acid are not the causes, and no alkane forms.""",
      diff="core"),
    Q(LC, "analogy_intuition", "cholesterol-fluidity-buffer",
      stem=r"""Cholesterol is found in animal cell membranes. Which analogy best captures its effect on membrane fluidity?""",
      answer=r"""A fluidity buffer: at warm temperatures its rigid ring system restrains the nearby fatty acid tails like a stiff rod among loose ropes, while at low temperatures it prevents tight crystalline packing like a spacer, so the membrane stays fluid but not too fluid.""",
      wrong=[
          r"""A glue that locks all lipids permanently in place at every temperature.""",
          r"""A lubricant that only increases fluidity, so more cholesterol always makes the membrane runnier.""",
          r"""A replacement for phospholipids that forms the bilayer without any phospholipid.""",
      ],
      hints=[
          "Think about a rigid, flat molecule sitting among floppy chains: what does it do when the chains are moving a lot, and when they are trying to pack?",
          "Is the effect the same at high and low temperature?",
      ],
      feedback=r"""The rigid steroid nucleus reduces the motion of adjacent tails at physiological temperature, making the membrane less permeable, but its bulky shape also disrupts tight packing of saturated tails at lower temperatures, preventing gel formation. The net effect is a buffer of membrane fluidity.

It does not lock lipids at every temperature, does not only fluidize, and cannot form a bilayer alone because it is only weakly amphipathic.""",
      diff="core"),

    # ---------------- error_spotter ----------------
    Q(FS, "error_spotter", "cis-trans-melting-point-error",
      stem=r"""A student claims that cis-oleic acid should melt higher than trans-elaidic acid because the cis double bond makes the molecule more compact and so it packs better. The actual melting points are about 13 \(^\circ\text{C}\) (cis) and 44 \(^\circ\text{C}\) (trans). What is the error?""",
      answer=r"""A cis double bond puts a rigid bend in the chain, so the molecules cannot pack tightly and the melting point is lower; a trans chain is nearly straight, like a saturated chain, and packs well.""",
      wrong=[
          r"""There is no error: the cis isomer packs better and melts higher.""",
          r"""Cis and trans isomers have identical shapes, so their melting points are equal and the numbers given are wrong.""",
          r"""The trans isomer melts higher only because it has a higher molar mass than the cis isomer.""",
      ],
      hints=[
          "Draw the carbon chain of each isomer. Which one has a kink?",
          "Melting point reflects how efficiently molecules pack into a crystal and how strong the dispersion forces are between them.",
      ],
      feedback=r"""A cis C=C bond forces a roughly 30-degree bend that keeps the chains from lining up, reducing the contact area for London dispersion forces and lowering the melting point. A trans C=C leaves the chain nearly linear, so trans fats pack like saturated fats and melt higher.

The cis and trans isomers have the same molar mass and clearly different shapes.""",
      diff="core"),
    Q(LC, "error_spotter", "cholesterol-saponify-error",
      stem=r"""A student classifies cholesterol as a triacylglycerol and predicts that refluxing it with aqueous \(\ce{NaOH}\) will give soap and glycerol. What is the error?""",
      answer=r"""Cholesterol is a steroid with a hydroxyl group but no ester linkages, so there is nothing to saponify; it is a nonsaponifiable lipid and is unchanged by aqueous \(\ce{NaOH}\).""",
      wrong=[
          r"""Cholesterol is a triacylglycerol, but the \(\ce{NaOH}\) concentration is too low for the reaction.""",
          r"""Cholesterol would give glycerol and soap, but only if an acid catalyst is also added.""",
          r"""Cholesterol saponifies to give a soap and a wax, because it is an ester of a long-chain alcohol and a fatty acid.""",
      ],
      hints=[
          "Saponification cleaves ester bonds. Which functional groups does cholesterol contain?",
          "Compare the structures of a triacylglycerol (glycerol plus three fatty acid esters) and a steroid.",
      ],
      feedback=r"""Saponifiable lipids (triacylglycerols, waxes, phospholipids) contain ester linkages that are hydrolyzed by hydroxide. Cholesterol is a steroid, built from fused carbocyclic rings with an alcohol at C3 and an alkyl side chain, with no ester groups, so it is classified as nonsaponifiable (along with other steroids and terpenes).

It is not a triacylglycerol or a wax, so an acid catalyst or a higher base concentration would not change the outcome.""",
      diff="core"),

    # ---------------- scaffolded_steps ----------------
    Q(FS, "scaffolded_steps", "saponification-stoichiometry",
      stem=r"""Work out how much \(\ce{NaOH}\) is needed to saponify 0.10 mol of triolein completely.

Step 1: count the ester groups in one triacylglycerol.
Step 2: relate the ester groups to the moles of hydroxide needed.
Step 3: convert moles of \(\ce{NaOH}\) to grams (molar mass 40.0 g/mol).
What mass of \(\ce{NaOH}\) is required?""",
      answer=r"""12 g, since each triacylglycerol has 3 esters, so 0.30 mol of \(\ce{NaOH}\) is required.""",
      wrong=[
          r"""4.0 g, as if one hydroxide were enough for each triacylglycerol""",
          r"""8.0 g, as if each triacylglycerol had only two ester groups""",
          r"""24 g, as if each of the three \(\ce{C=C}\) bonds also consumed one hydroxide""",
      ],
      hints=[
          "A triacylglycerol has a glycerol backbone with three fatty acid chains attached. How many ester bonds is that?",
          "Hydroxide is consumed one-for-one with ester groups; the C=C bonds do not react with hydroxide.",
      ],
      feedback=r"""Each triacylglycerol molecule has three ester groups, and each is hydrolyzed by one hydroxide (which ends up as carboxylate). So 0.10 mol of triolein needs 0.30 mol of \(\ce{NaOH}\), which is 0.30 mol \(\times\) 40.0 g/mol = 12 g.

The C=C bonds do not consume base, and counting only one or two esters underestimates the stoichiometry.""",
      diff="core"),
    Q(LC, "scaffolded_steps", "terpene-class-by-carbons",
      stem=r"""Classify farnesol, \(\ce{C15H26O}\), as a terpenoid.

Step 1: terpenoids are built from five-carbon isoprene units.
Step 2: divide the carbon count by five.
Step 3: match the number of units to the class (2 = monoterpene, 3 = sesquiterpene, 4 = diterpene, 6 = triterpene).
What class is farnesol?""",
      answer=r"""Sesquiterpene (three isoprene units)""",
      wrong=[
          r"""Monoterpene (two isoprene units)""",
          r"""Diterpene (four isoprene units)""",
          r"""Triterpene (six isoprene units)""",
      ],
      hints=[
          "Count the isoprene units: carbons divided by five.",
          "Remember the naming: mono = 2 units (C10), sesqui = 3 units (C15), di = 4 units (C20).",
      ],
      feedback=r"""\(15/5 = 3\) isoprene units, and three units is the sesquiterpene class (C15). Geraniol (C10) is a monoterpene, retinol (C20) is a diterpene, and squalene (C30) is a triterpene.""",
      second="pattern_recognition", diff="intro"),

    # ---------------- pattern_recognition ----------------
    Q(FS, "pattern_recognition", "bromine-test-unsaturation",
      stem=r"""A fat rapidly decolorizes a solution of \(\ce{Br2}\) in \(\ce{CCl4}\). What does this reagent pattern indicate about the fat?""",
      answer=r"""It contains carbon-carbon double bonds in its fatty acid chains (it is unsaturated).""",
      wrong=[
          r"""It contains free carboxylic acid groups.""",
          r"""It contains ester groups.""",
          r"""It is a saturated fat, because saturated chains react readily with bromine.""",
      ],
      hints=[
          "Bromine adds across alkenes and loses its red-brown color. Which functional group reacts?",
          "Saturated chains do not react with bromine in the dark.",
      ],
      feedback=r"""Rapid decolorization of \(\ce{Br2}\)/\(\ce{CCl4}\) is the signature of addition to a C=C bond (forming a vicinal dibromide). Esters and carboxylic acids do not react, and saturated chains do not decolorize bromine without light.""",
      diff="intro"),
    Q(LC, "pattern_recognition", "wax-hydrolysis-signature",
      stem=r"""Saponification of a lipid with \(\ce{NaOH}\), followed by acidification, gives only one long-chain carboxylic acid and one long-chain primary alcohol, and no glycerol. Which lipid class is it?""",
      answer=r"""A wax""",
      wrong=[
          r"""A triacylglycerol""",
          r"""A phosphatidylcholine""",
          r"""A steroid such as cholesterol""",
      ],
      hints=[
          "Glycerol is absent, so the ester links a fatty acid to something else.",
          "Which saponifiable lipid is a simple ester of a long-chain alcohol and a long-chain acid?",
      ],
      feedback=r"""Waxes are esters of a long-chain fatty acid with a long-chain alcohol, so hydrolysis gives exactly those two products. Triacylglycerols and phospholipids both give glycerol on hydrolysis, and steroids contain no ester groups.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(FS, "synthesis_strategist", "methyl-oleate-from-triolein",
      stem=r"""Plan: the target is methyl oleate (the methyl ester of cis-9-octadecenoic acid) made from triolein while preserving the cis double bond. Which conditions are best?""",
      answer=r"""Excess \(\ce{CH3OH}\) with catalytic \(\ce{NaOCH3}\) (base-catalyzed transesterification)""",
      wrong=[
          r"""\(\ce{H2}\), Ni, then \(\ce{CH3OH}\), \(\ce{H+}\), which saturates the chain and gives methyl stearate""",
          r"""Aqueous \(\ce{NaOH}\), then \(\ce{HCl}\), which gives free oleic acid""",
          r"""\(\ce{LiAlH4}\), then \(\ce{H3O+}\), which gives the alcohol oleyl alcohol""",
      ],
      hints=[
          "The target keeps the oleate unit and replaces the glycerol part with a methyl group. What type of reaction swaps an alkoxy group?",
          "Rule out any condition that reduces the C=C, converts the acid to an alcohol, or stops at the acid.",
      ],
      feedback=r"""Methoxide-catalyzed transesterification replaces the glyceryl groups with methyl groups and leaves the cis C=C alone, giving methyl oleate and glycerol.

Hydrogenation would convert the chain to stearate, saponification followed by acidification stops at oleic acid, and \(\ce{LiAlH4}\) reduces esters to alcohols.""",
      second="pattern_recognition", diff="core"),
    Q(LC, "synthesis_strategist", "tristearin-to-stearyl-alcohol",
      stem=r"""Plan: the target is 1-octadecanol (stearyl alcohol), and the starting material is tristearin. Which reagent sequence converts the fat directly into the long-chain alcohol, with glycerol as the other product?""",
      answer=r"""\(\ce{LiAlH4}\) in ether, then \(\ce{H3O+}\) workup""",
      wrong=[
          r"""Aqueous \(\ce{NaOH}\), heat, then \(\ce{H3O+}\)""",
          r"""\(\ce{NaBH4}\), \(\ce{MeOH}\)""",
          r"""\(\ce{H2}\), Ni""",
      ],
      hints=[
          "The carboxyl carbon must go from the ester oxidation state to a primary alcohol. Which kind of reagent does that?",
          "Which hydride reagent is strong enough to reduce an ester?",
      ],
      feedback=r"""\(\ce{LiAlH4}\) reduces each ester to a primary alcohol, so the stearoyl carbons become 1-octadecanol and the glycerol part is released as glycerol after workup.

Aqueous base gives stearate (a soap) rather than the alcohol, \(\ce{NaBH4}\) does not reduce esters under ordinary conditions, and \(\ce{H2}\)/Ni reduces C=C bonds but leaves esters alone, and tristearin has none.""",
      diff="challenge"),

    # ---------------- rule_theory ----------------
    Q(FS, "rule_theory", "iodine-number-rule",
      stem=r"""The iodine number measures grams of iodine that add to 100 g of fat. Among tristearin, triolein, trilinolein and trilinolenin, which has the highest iodine number, and what rule decides it?""",
      answer=r"""Trilinolenin (three chains of 18:3): iodine number rises with the number of C=C bonds per gram, and this fat has nine C=C per molecule.""",
      wrong=[
          r"""Tristearin: it has the longest chains, which absorb the most iodine.""",
          r"""Triolein: it has the most common unsaturated acid, so it is the most reactive toward iodine.""",
          r"""Trilinolein: it has the most C=C bonds, since two per chain is the maximum among natural fatty acids.""",
      ],
      hints=[
          "Iodine adds across C=C bonds only. How many double bonds are in each fat per molecule?",
          "Stearic 18:0, oleic 18:1, linoleic 18:2, linolenic 18:3.",
      ],
      feedback=r"""Each C=C adds one \(\ce{I2}\), so the iodine number is proportional to the number of double bonds per unit mass. Trilinolenin has \(3 \times 3 = 9\) double bonds, versus 6 for trilinolein, 3 for triolein and 0 for tristearin, with only slightly different molar masses.

Chain length does not matter for a saturated fat, which absorbs no iodine, and linoleic acid is not the most unsaturated common acid because linolenic acid has three C=C bonds.""",
      diff="core"),
    Q(LC, "rule_theory", "hydrophobic-effect-assembly",
      stem=r"""Phospholipids assemble into bilayers spontaneously in water without any covalent bonds forming between them. Which principle best explains why this is favorable?""",
      answer=r"""The hydrophobic effect: burying the hydrocarbon tails releases the ordered cage of water molecules that surrounded them, increasing the entropy of the water, while the polar heads remain solvated.""",
      wrong=[
          r"""Strong covalent bonds form between the tails of neighboring phospholipids, which lowers the enthalpy.""",
          r"""The tails are strongly attracted to water by ion-dipole forces, and the bilayer maximizes this attraction.""",
          r"""Hydrocarbon tails have such strong mutual hydrogen bonding that they must be removed from water.""",
      ],
      hints=[
          "Think about what happens to the water molecules next to a nonpolar surface when that surface is removed from contact with water.",
          "A spontaneous process needs \\(\\Delta G < 0\\); consider the entropy contribution of the solvent.",
      ],
      feedback=r"""Nonpolar groups in water force nearby water molecules into an ordered, low-entropy arrangement. When the tails cluster together, those water molecules are released, increasing entropy (\(\Delta S > 0\)), which drives assembly. London forces between tails contribute modestly, but no covalent bonds form.

Hydrocarbon tails have no ion-dipole attraction to water and cannot hydrogen bond with each other.""",
      diff="challenge"),

    # ---------------- exam_application ----------------
    Q(FS, "exam_application", "triolein-three-step",
      stem=r"""Triolein is treated with the following sequence:

1. \(\ce{H2}\) (excess), Ni
2. \(\ce{NaOH}\), \(\ce{H2O}\), heat
3. \(\ce{H3O+}\)

What are the organic products?""",
      answer=r"""Stearic acid (octadecanoic acid) and glycerol""",
      wrong=[
          r"""Oleic acid and glycerol""",
          r"""Sodium stearate and glycerol""",
          r"""Stearyl alcohol and glycerol""",
      ],
      hints=[
          "Name the intermediate after each step: a saturated fat, then a soap plus glycerol.",
          "Step 3 is an acidification. What does it do to a carboxylate salt?",
      ],
      feedback=r"""Step 1 saturates all three oleate chains to stearate (tristearin). Step 2 saponifies the esters to sodium stearate and glycerol. Step 3 protonates the carboxylate, giving stearic acid. The organic products are therefore stearic acid and glycerol.

Oleic acid would require skipping hydrogenation, sodium stearate is the intermediate after step 2, and no reduction beyond the acid stage is performed.""",
      second="scaffolded_steps", diff="core"),
    Q(LC, "exam_application", "mixed-triglyceride-hydrogenation",
      stem=r"""A fat is saponified and acidified. It yields glycerol and palmitic acid (16:0), oleic acid (18:1) and linoleic acid (18:2) in a 1 : 1 : 1 : 1 ratio. How many moles of \(\ce{H2}\) will one mole of the original fat consume on complete hydrogenation, and what are its acyl groups afterward?""",
      answer=r"""3 mol \(\ce{H2}\); one palmitoyl and two stearoyl groups""",
      wrong=[
          r"""2 mol \(\ce{H2}\); one palmitoyl and two stearoyl groups""",
          r"""3 mol \(\ce{H2}\); three palmitoyl groups""",
          r"""6 mol \(\ce{H2}\); three stearoyl groups""",
      ],
      hints=[
          "Add up the C=C bonds in the three acyl groups: 0 + 1 + 2.",
          "Complete hydrogenation converts 18:1 and 18:2 to 18:0, and palmitic acid is already saturated.",
      ],
      feedback=r"""The fat is a mixed triacylglycerol with one palmitoyl, one oleoyl and one linoleoyl group, so it has \(0 + 1 + 2 = 3\) C=C bonds and consumes 3 mol \(\ce{H2}\). Oleoyl and linoleoyl both become stearoyl, so the product has one palmitoyl and two stearoyl groups.

Hydrogenation does not shorten chains, so palmitoyl does not become stearoyl, and the fat has only three C=C bonds, not six.""",
      second="pattern_recognition", diff="challenge"),
]
