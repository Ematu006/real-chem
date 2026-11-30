"""Unit 5: Carbohydrates."""

from .dsl import maker

Q = maker(5)
C = "bank_carbohydrates"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(C, "visual_spatial", "beta-glucose-chair",
      stem=r"""Picture \(\beta\)-D-glucopyranose in its preferred \(^4C_1\) chair. Which description of the substituents is correct?""",
      answer=r"""All five non-hydrogen substituents (the four OH groups and the \(\ce{CH2OH}\)) are equatorial, so there are no 1,3-diaxial interactions.""",
      wrong=[
          r"""The anomeric OH is axial and the other four substituents are equatorial.""",
          r"""The \(\ce{CH2OH}\) group is axial to keep it away from the ring oxygen, and the OH groups are equatorial.""",
          r"""All four OH groups are axial, and only the \(\ce{CH2OH}\) is equatorial.""",
      ],
      hints=[
          "Sketch the chair and place a substituent on each carbon. In the \\(\\beta\\)-anomer, is the anomeric OH axial or equatorial?",
          "D-Glucose's hydroxyls alternate up and down around the ring. Equatorial positions on adjacent carbons also alternate up and down.",
      ],
      feedback=r"""In \(\beta\)-D-glucopyranose, the pattern of up and down hydroxyls matches the equatorial positions on every ring carbon, so all substituents including the anomeric OH are equatorial. This all-equatorial arrangement is why glucose is the most abundant and most stable aldohexose.

An axial anomeric OH describes the \(\alpha\)-anomer, and an axial \(\ce{CH2OH}\) or axial hydroxyls would introduce strong 1,3-diaxial strain.""",
      diff="core"),
    Q(C, "visual_spatial", "haworth-beta-d",
      stem=r"""D-Glucose is drawn as a Haworth projection of its pyranose form, with the ring oxygen at the back right. Which description of \(\beta\)-D-glucopyranose is correct?""",
      answer=r"""The \(\ce{CH2OH}\) at C5 points up, and the anomeric OH at C1 also points up, cis to the \(\ce{CH2OH}\).""",
      wrong=[
          r"""The \(\ce{CH2OH}\) points up, and the anomeric OH points down.""",
          r"""The \(\ce{CH2OH}\) points down, and the anomeric OH points up.""",
          r"""The \(\ce{CH2OH}\) points down, and the anomeric OH also points down.""",
      ],
      hints=[
          "In D-sugars, the terminal \\(\\ce{CH2OH}\\) is drawn up in the Haworth projection.",
          "The \\(\\beta\\)-anomer has its anomeric OH on the same side of the ring as the \\(\\ce{CH2OH}\\) group (cis).",
      ],
      feedback=r"""For a D-sugar the \(\ce{CH2OH}\) sits above the ring plane. The anomeric designation compares the anomeric OH with the reference \(\ce{CH2OH}\): \(\beta\) is cis (same face, up), \(\alpha\) is trans (opposite face, down). The \(\beta\)-D-glucopyranose therefore has both groups up.

The \(\alpha\)-anomer has the anomeric OH down, and a downward \(\ce{CH2OH}\) would represent an L-sugar.""",
      diff="core"),

    # ---------------- arrow_mechanism ----------------
    Q(C, "arrow_mechanism", "glycoside-oxocarbenium",
      stem=r"""D-Glucopyranose is heated with methanol and catalytic \(\ce{HCl}\) to form methyl glucosides. After the anomeric OH is protonated, which curved-arrow step produces the electrophile that methanol attacks?""",
      answer=r"""A ring-oxygen lone pair pushes in to form a C=O\(^+\) double bond at C1 as water leaves, giving a resonance-stabilized oxocarbenium ion.""",
      wrong=[
          r"""Methanol attacks the protonated OH directly in a concerted \(S_N2\) reaction, with inversion at C1.""",
          r"""The ring opens first to the free aldehyde, and methanol adds to the carbonyl to give a hemiacetal.""",
          r"""The C1-H bond breaks to give a carbanion that attacks methanol.""",
      ],
      hints=[
          "Water is a good leaving group once the OH is protonated. What stabilizes the positive charge that develops on the anomeric carbon?",
          "Look at the atom next to C1 in the ring: which lone pair can donate into the empty orbital?",
      ],
      feedback=r"""Loss of water from the protonated hemiacetal gives a carbocation at C1 that is strongly stabilized by the adjacent ring oxygen's lone pair (the oxocarbenium ion). Methanol adds to either face, and loss of a proton gives a mixture of \(\alpha\) and \(\beta\) methyl glycosides (the acetal).

\(S_N2\) at the anomeric carbon is not the usual path, the free aldehyde is not needed for glycoside formation, and C1-H is not acidic.""",
      diff="core"),
    Q(C, "arrow_mechanism", "mutarotation-open-chain",
      stem=r"""Pure \(\alpha\)-D-glucopyranose dissolves in water, and its optical rotation slowly drifts to an equilibrium value. Which curved-arrow description accounts for the interconversion of anomers?""",
      answer=r"""The hemiacetal O-H loses its proton as the C1-O(ring) bond breaks and the C=O forms, giving the open-chain aldehyde; rotation about C1-C2 then lets the ring re-close on either face.""",
      wrong=[
          r"""The C1-H bond breaks in base and the anomeric center is inverted by an \(S_N2\) reaction at C1.""",
          r"""The ring oxygen attacks a second glucose molecule, forming an intermolecular glycosidic bond that later hydrolyzes to the other anomer.""",
          r"""The C5-C6 bond rotates and flips the \(\ce{CH2OH}\) from up to down, converting \(\alpha\) into \(\beta\).""",
      ],
      hints=[
          "The anomeric carbon is part of a hemiacetal. What does a hemiacetal do in the reverse of its formation?",
          "Once the ring is opened, which bond must rotate, and which oxygen re-attacks the carbonyl?",
      ],
      feedback=r"""Mutarotation proceeds through the open-chain hydroxyaldehyde: a lone pair on the OH pushes toward carbon as the ring C-O bond breaks, forming the aldehyde. The C5-OH can then re-attack either face of the C=O, giving the \(\alpha\)- or \(\beta\)-pyranose. At equilibrium glucose is about 36% \(\alpha\) and 64% \(\beta\), with a trace of open chain.

No \(S_N2\) at C1 or intermolecular glycoside formation is involved, and the \(\ce{CH2OH}\) at C5 does not change face.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(C, "worked_example", "kiliani-fischer-erythrose",
      stem=r"""Worked example: D-glyceraldehyde is treated with \(\ce{HCN}\) (Kiliani-Fischer chain extension). Step 1: cyanide adds to C=O, giving two epimeric cyanohydrins that differ at the new C2. Step 2: the nitrile is reduced to an aldehyde (\(\ce{H2}\), Pd/\(\ce{BaSO4}\), then hydrolysis). Product: the two aldotetroses D-erythrose and D-threose; the old stereocenter keeps its configuration.

Apply the same steps to D-erythrose. Which pair of aldopentoses forms?""",
      answer=r"""D-Ribose and D-arabinose""",
      wrong=[
          r"""D-Xylose and D-lyxose""",
          r"""D-Ribose and D-xylose""",
          r"""D-Arabinose and D-lyxose""",
      ],
      hints=[
          "The new carbon is C1; the old stereocenters become C3 and C4, unchanged. Which two pentoses share the C3 and C4 configuration of D-erythrose?",
          "D-Erythrose has both OH groups (C2 and C3) on the same side, and D-ribose and D-arabinose are the pentoses with C3 and C4 on the same side.",
      ],
      feedback=r"""Chain extension keeps the old stereocenters and creates a new C2 as a pair of epimers. D-Erythrose has the C2 and C3 hydroxyls on the same side, and those become C3 and C4 in the pentoses, so the products are the C2 epimers D-ribose and D-arabinose.

D-Xylose and D-lyxose come from D-threose, and the other pairings mix products of two different tetroses.""",
      diff="core"),
    Q(C, "worked_example", "ruff-ribose",
      stem=r"""Worked example: the Ruff degradation shortens an aldose by one carbon. D-Glucose is oxidized to D-gluconic acid, then treated with \(\ce{H2O2}\) and \(\ce{Fe^{3+}}\), which decarboxylates C1 and oxidizes the next carbon to a new aldehyde. Product: D-arabinose, with the old C2 as the new C1.

Apply the same sequence to D-ribose. What aldose results?""",
      answer=r"""D-Erythrose""",
      wrong=[
          r"""D-Threose""",
          r"""D-Glyceraldehyde""",
          r"""D-Xylose""",
      ],
      hints=[
          "Ruff degradation removes C1. How many carbons remain, and what is the stereochemistry of the old C3 and C4?",
          "Compare the C3 and C4 hydroxyls of D-ribose: are they on the same side or on opposite sides?",
      ],
      feedback=r"""Ribose is a pentose, so removing C1 gives a tetrose. The remaining stereocenters (old C3 and C4 of ribose, all hydroxyls on the right) become C2 and C3 of a tetrose with both hydroxyls on the right: D-erythrose.

D-Threose has the hydroxyls on opposite sides, D-glyceraldehyde is a triose (two carbons removed), and D-xylose is a pentose.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(C, "analogy_intuition", "sucrose-locked-anomerics",
      stem=r"""Maltose is a reducing sugar, but sucrose is not. Which analogy best captures why?""",
      answer=r"""In sucrose both anomeric carbons are tied up in the glycosidic bond, like two people each holding the other's hand so neither has a free hand; with no hemiacetal, no ring can open to a free aldehyde or ketone.""",
      wrong=[
          r"""Sucrose is too large to approach the oxidant, like a bus that cannot fit through a narrow door.""",
          r"""Sucrose has no hydroxyl groups, so it has nothing that can be oxidized.""",
          r"""Sucrose is a ketose and ketones can never be oxidized by Benedict's reagent, even after isomerization to an aldose.""",
      ],
      hints=[
          "A sugar is reducing only if it has a hemiacetal that can open to a free carbonyl. Which carbons bear hemiacetal groups in each disaccharide?",
          "In sucrose, which carbon of glucose and which carbon of fructose form the linkage?",
      ],
      feedback=r"""Sucrose's \(\alpha\)-1,\(\beta\)-2 linkage connects C1 of glucose to C2 of fructose, which are both anomeric carbons. Both are acetals, so neither ring can open to give the aldehyde or ketone that reduces Benedict's reagent. Maltose has one free anomeric hydroxyl (a hemiacetal) and mutarotates.

Sucrose has many hydroxyl groups, and size is not the reason; ketoses isomerize via an enediol and are reducing, but only when a hemiacetal can open.""",
      diff="core"),
    Q(C, "analogy_intuition", "cellulose-planks-vs-amylose-spring",
      stem=r"""Cellulose forms rigid, strong fibers, while amylose (in starch) forms a loose helix. Both are glucose polymers linked 1,4. Which analogy best explains the difference?""",
      answer=r"""The \(\beta\)-1,4 links of cellulose alternate direction and keep each chain straight, like planks that hydrogen bond side by side into fibers; the \(\alpha\)-1,4 links of amylose bend the chain so it coils like a spring.""",
      wrong=[
          r"""Cellulose is built from a different monosaccharide than amylose, like bricks versus wood.""",
          r"""Cellulose branches at every sixth residue, like a tree, which interlocks the chains into fibers.""",
          r"""Amylose is cross-linked by disulfide bonds, like a vulcanized rubber spring.""",
      ],
      hints=[
          "Both polymers contain only glucose. What differs is the configuration of the glycosidic bond at C1.",
          "Think about how the chain direction changes from one residue to the next with an \\(\\alpha\\) versus \\(\\beta\\) link.",
      ],
      feedback=r"""The configuration of the glycosidic link controls shape. With \(\beta\)-1,4 links, every other residue is flipped so the chain stays extended and flat, and parallel chains hydrogen bond into strong fibers. With \(\alpha\)-1,4 links, each residue turns relative to the last, so amylose curls into a helix that can be digested and stored.

Both polymers are glucose only; amylose is unbranched (branching is amylopectin and glycogen), and sugars do not form disulfide cross-links.""",
      diff="core"),

    # ---------------- error_spotter ----------------
    Q(C, "error_spotter", "fructose-reducing-error",
      stem=r"""A student argues that D-fructose gives a negative Benedict's test because it is a ketone, not an aldehyde. What is the error?""",
      answer=r"""In basic Benedict's solution a ketose isomerizes through an enediol to an aldose, which is oxidized, so fructose gives a positive test. Its hemiketal anomeric carbon can also ring-open.""",
      wrong=[
          r"""There is no error: ketones are never oxidized under any conditions, so fructose is nonreducing.""",
          r"""The student is right about the test, but wrong that fructose is a ketone, because fructose is an aldose.""",
          r"""Fructose is a reducing sugar only in acid, and Benedict's solution is basic, so it would be negative for a different reason.""",
      ],
      hints=[
          "Benedict's reagent is basic. What can an \\(\\alpha\\)-hydroxy ketone do in base?",
          "The enediol intermediate connects ketoses and aldoses: which functional groups can it collapse into?",
      ],
      feedback=r"""\(\alpha\)-Hydroxy ketones tautomerize in base through an enediol to \(\alpha\)-hydroxy aldehydes. Fructose therefore interconverts with glucose and mannose under Benedict conditions and reduces \(\ce{Cu^{2+}}\) to \(\ce{Cu2O}\). Bromine water, which is acidic, is the reagent that distinguishes aldoses from ketoses.

Fructose is a ketose, so the second distractor misidentifies it, and basic conditions are what make the test work.""",
      diff="core"),
    Q(C, "error_spotter", "glycoside-mutarotation-error",
      stem=r"""A student states that pure methyl \(\beta\)-D-glucopyranoside will mutarotate in water to give an equilibrium mixture with the \(\alpha\)-anomer, just like glucose. What is the error?""",
      answer=r"""A glycoside is an acetal, not a hemiacetal. It cannot ring-open to an aldehyde in neutral or basic water, so it does not mutarotate (and it is nonreducing).""",
      wrong=[
          r"""Glycosides are more stable in water than glucose, so the equilibrium lies completely on the \(\beta\) side, though they would mutarotate if the equilibrium were less lopsided.""",
          r"""Methyl glycosides mutarotate faster than glucose because the methoxy group is a better leaving group than hydroxyl.""",
          r"""The student is correct, but mutarotation of a glycoside gives the open-chain methyl ether and not the \(\alpha\)-anomer.""",
      ],
      hints=[
          "What did the anomeric OH become when the glycoside was formed, and what do acetals need before they can open?",
          "Mutarotation requires ring opening to the free carbonyl. Is that possible without a free hemiacetal OH?",
      ],
      feedback=r"""Mutarotation of a free sugar passes through the open-chain aldehyde, which requires the anomeric O-H of the hemiacetal. In a glycoside that oxygen carries a methyl group, so the acetal is stable to base and to neutral water; the anomers can only interconvert under acid catalysis through an oxocarbenium ion (and would also hydrolyze).

The glycoside's rate is not enhanced by a better leaving group, and no open-chain methyl ether forms.""",
      diff="core"),

    # ---------------- scaffolded_steps ----------------
    Q(C, "scaffolded_steps", "osazone-steps",
      stem=r"""D-Glucose, D-mannose and D-fructose all give the same osazone with excess phenylhydrazine. Work through why.

Step 1: the aldehyde (or ketone) carbonyl forms a phenylhydrazone.
Step 2: the neighboring CHOH is oxidized to a carbonyl by a second equivalent of phenylhydrazine.
Step 3: that new carbonyl forms a second hydrazone.
Which statement completes the explanation?""",
      answer=r"""Both C1 and C2 end up as \(\ce{C=N-NHPh}\) groups, so the C2 stereocenter is destroyed. Glucose and mannose differ only at C2, and fructose has the same C3-C6 configuration as glucose, so the three give an identical osazone.""",
      wrong=[
          r"""The osazone forms only at C1, so D-glucose and D-mannose give the same product because they have the same C1 carbon.""",
          r"""The reaction cleaves the carbon chain between C2 and C3, so all three compounds yield the same small fragment.""",
          r"""Phenylhydrazine reduces C1 and C2 to \(\ce{CH2}\) groups, giving the same alditol-like derivative for all three sugars.""",
      ],
      hints=[
          "After step 3, which carbons carry the \\(\\ce{C=N-NHPh}\\) groups? Does C2 remain a stereocenter?",
          "Compare the configuration of C3, C4 and C5 in glucose, mannose and fructose.",
      ],
      feedback=r"""Osazone formation converts C1 and C2 both into \(\ce{C=N-NHPh}\), erasing the C2 stereocenter. D-Glucose and D-mannose are C2 epimers and fructose is the ketose with identical C3-C5 stereochemistry, so all three lead to the same osazone.

The reaction is not limited to C1, it does not cleave the carbon chain, and it does not reduce the sugar.""",
      second="rule_theory", diff="challenge"),
    Q(C, "scaffolded_steps", "galactose-aldaric-acid",
      stem=r"""Work through the oxidation of D-galactose with hot nitric acid.

Step 1: the aldehyde \(\ce{C1}\) is oxidized to a carboxylic acid.
Step 2: the terminal \(\ce{CH2OH}\) (\(\ce{C6}\)) is also oxidized to a carboxylic acid.
Step 3: examine the stereochemistry of the resulting aldaric acid.
Which statement is correct?""",
      answer=r"""The product is galactaric acid, which has a mirror plane through the center of the C3-C4 bond; it is a meso compound and is optically inactive.""",
      wrong=[
          r"""The product is galactaric acid, which is chiral and optically active, like glucaric acid.""",
          r"""The product is galactonic acid, because only C1 is oxidized by nitric acid.""",
          r"""The product is galactitol, because nitric acid reduces the aldehyde to an alcohol.""",
      ],
      hints=[
          "Write the aldaric acid with a \\(\\ce{CO2H}\\) at each end and compare the hydroxyl pattern on C2-C3 with the pattern on C5-C4.",
          "D-Galactose has OH groups right, left, left, right on C2-C5. Is that pattern symmetric when read from the other end?",
      ],
      feedback=r"""Nitric acid oxidizes both ends of an aldose, giving an aldaric acid. For D-galactose, C2 and C5 have their OH on the right and C3 and C4 on the left, so the molecule has an internal mirror plane through the C3-C4 bond. The product (mucic acid) is meso and optically inactive. D-Glucaric acid has no such symmetry and is optically active.

Galactonic acid would come from bromine water, which oxidizes only C1, and nitric acid is an oxidant, so no alditol forms.""",
      second="visual_spatial", diff="challenge"),

    # ---------------- pattern_recognition ----------------
    Q(C, "pattern_recognition", "aldose-selective-oxidant",
      stem=r"""Which reagent oxidizes an aldose to its aldonic acid but leaves a ketose alone?""",
      answer=r"""\(\ce{Br2}\) in water (slightly acidic, pH about 6)""",
      wrong=[
          r"""Hot \(\ce{HNO3}\), which oxidizes both ends of an aldose to an aldaric acid""",
          r"""Tollens' reagent (\(\ce{Ag(NH3)2+}\), \(\ce{OH-}\)), which oxidizes aldoses and, via the enediol, ketoses""",
          r"""\(\ce{NaBH4}\), which reduces aldoses to alditols""",
      ],
      hints=[
          "Match each reagent to its signature: oxidize one end, oxidize both ends, or reduce.",
          "To avoid oxidizing a ketose, the reagent must not be basic enough to allow enediol isomerization.",
      ],
      feedback=r"""Bromine water at about pH 6 oxidizes only the aldehyde carbon, giving an aldonic acid. Because the medium is not basic, ketoses do not isomerize to aldoses and stay unreacted, so it distinguishes aldoses from ketoses.

Nitric acid gives aldaric acids from aldoses, Tollens' and Benedict's oxidize both aldoses and ketoses (basic), and \(\ce{NaBH4}\) is a reductant.""",
      diff="intro"),
    Q(C, "pattern_recognition", "lactose-identification",
      stem=r"""Which disaccharide consists of D-galactose joined to D-glucose through a \(\beta\)-1,4-glycosidic bond and is a reducing sugar?""",
      answer=r"""Lactose""",
      wrong=[
          r"""Maltose""",
          r"""Sucrose""",
          r"""Cellobiose""",
      ],
      hints=[
          "Two different monosaccharides are present. Which common disaccharides contain only glucose?",
          "Which disaccharide is the sugar of milk?",
      ],
      feedback=r"""Lactose is 4-O-(\(\beta\)-D-galactopyranosyl)-D-glucose, with a free anomeric hydroxyl on the glucose unit, so it is reducing and mutarotates. Maltose and cellobiose contain two glucose units (\(\alpha\)-1,4 and \(\beta\)-1,4 respectively), and sucrose is glucose plus fructose with both anomeric carbons tied up.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(C, "synthesis_strategist", "maltose-to-glucaric-acid",
      stem=r"""Plan: the target is D-glucaric acid, starting from the disaccharide maltose (two glucose units joined \(\alpha\)-1,4). Which sequence accomplishes this most directly?""",
      answer=r"""First \(\ce{H3O+}\), heat, to hydrolyze the glycosidic bond to glucose; then hot \(\ce{HNO3}\) to oxidize both C1 and C6.""",
      wrong=[
          r"""First \(\ce{Br2}\), \(\ce{H2O}\); then \(\ce{NaBH4}\)""",
          r"""First \(\ce{NaBH4}\); then \(\ce{H3O+}\), heat""",
          r"""First \(\ce{CH3OH}\), \(\ce{HCl}\); then \(\ce{HNO3}\)""",
      ],
      hints=[
          "Work backward: an aldaric acid comes from an aldose by oxidizing both ends. What must the starting aldose be, and how do you get it from maltose?",
          "Which step breaks the acetal link between the two glucose units?",
      ],
      feedback=r"""Maltose's \(\alpha\)-1,4 glycosidic bond is an acetal that acid hydrolyzes to two glucose units. Nitric acid then oxidizes the aldehyde (C1) and the primary alcohol (C6) to carboxylic acids, giving D-glucaric acid.

Bromine water gives only an aldonic acid, \(\ce{NaBH4}\) gives alditols, and converting to a methyl glycoside protects the anomeric carbon from oxidation but does not give glucaric acid with \(\ce{HNO3}\).""",
      second="pattern_recognition", diff="core"),
    Q(C, "synthesis_strategist", "lyxose-kiliani-retro",
      stem=r"""Retrosynthesis: a chemist wants a mixture of D-galactose and D-talose by a Kiliani-Fischer chain extension. D-Galactose has the Fischer hydroxyl pattern (right, left, left, right) from C2 to C5. Which aldopentose should be used as the starting material?""",
      answer=r"""D-Lyxose""",
      wrong=[
          r"""D-Xylose""",
          r"""D-Ribose""",
          r"""D-Arabinose""",
      ],
      hints=[
          "Remove the new C2 (which only differs between the two epimeric products). What C3, C4 and C5 configuration is shared by galactose and talose?",
          "Compare the C3-C5 pattern with the C2-C4 pattern of each aldopentose.",
      ],
      feedback=r"""Chain extension adds a new C1 and C2 and leaves the old stereocenters unchanged, shifted by one position. Galactose and talose both have the pattern left, left, right at C3, C4 and C5, which corresponds to the C2, C3 and C4 pattern of D-lyxose.

D-Xylose gives D-gulose and D-idose, D-ribose gives D-allose and D-altrose, and D-arabinose gives D-glucose and D-mannose.""",
      diff="challenge"),

    # ---------------- rule_theory ----------------
    Q(C, "rule_theory", "anomeric-effect",
      stem=r"""In the methyl glycoside of a pyranose, an electronegative OMe group at C1 often prefers the axial position even though axial substituents are normally less stable. Which principle explains this?""",
      answer=r"""The anomeric effect: a lone pair on the ring oxygen donates into the antibonding \(\sigma^*\) orbital of the axial C1-O bond, which requires an anti-periplanar alignment that only an axial substituent can achieve.""",
      wrong=[
          r"""Axial substituents at C1 have fewer 1,3-diaxial interactions because the ring oxygen has no substituents.""",
          r"""The OMe group is hydrogen-bonded to the C5 \(\ce{CH2OH}\) only when it is axial.""",
          r"""Axial OMe groups reduce the ring oxygen's dipole moment by adding a second dipole in the same direction.""",
      ],
      hints=[
          "Think about orbital overlap: a lone pair is a donor and a \\(\\sigma^*\\) orbital is an acceptor. What geometric arrangement allows the best overlap?",
          "This is a stereoelectronic effect that competes against steric strain.",
      ],
      feedback=r"""The anomeric effect is a stabilizing \(n \to \sigma^*\) interaction between a ring-oxygen lone pair and the \(\sigma^*\) orbital of the C1-X bond, which is maximized when that bond is axial (anti-periplanar to the lone pair). It partly offsets the steric cost of an axial substituent, which is why \(\alpha\)-anomers are more populated than steric arguments alone predict.

The absence of 1,3-diaxial interactions on the ring oxygen side, hydrogen bonding to \(\ce{CH2OH}\) and dipole cancellation are not the root cause. Dipole minimization is a secondary contributor in some solvents.""",
      diff="challenge"),
    Q(C, "rule_theory", "sucrose-inversion",
      stem=r"""Sucrose has a specific rotation of \(+66.5^\circ\). After acid hydrolysis, the mixture rotates plane-polarized light in the negative direction. Given \([\alpha]\) = \(+52.7^\circ\) for equilibrated D-glucose and \(-92^\circ\) for D-fructose, which explanation is correct?""",
      answer=r"""Hydrolysis gives an equimolar mixture of glucose and fructose, whose average rotation is about \((+52.7 - 92)/2 \approx -20^\circ\), so the sign inverts ("invert sugar").""",
      wrong=[
          r"""Hydrolysis converts D-sugars into L-sugars, which rotate in the opposite direction.""",
          r"""Hydrolysis destroys all chirality, so a mixture of racemic sugars would give zero rotation, and the negative reading is due to instrument error.""",
          r"""Fructose is formed in large excess over glucose, so the strongly negative rotation of fructose alone determines the sign.""",
      ],
      hints=[
          "Hydrolysis of one mole of sucrose gives one mole of each monosaccharide. How would you average their specific rotations?",
          "Compare the magnitude of the two values: which one is larger?",
      ],
      feedback=r"""Sucrose hydrolyzes to equal amounts of D-glucose (\(+52.7^\circ\)) and D-fructose (\(-92^\circ\)). The more strongly negative fructose dominates, giving a net rotation of about \(-20^\circ\). The sign change from positive to negative gives the name invert sugar.

Hydrolysis does not change D into L configuration, the stereocenters remain, and the two sugars are produced in a 1:1 ratio.""",
      diff="core"),

    # ---------------- exam_application ----------------
    Q(C, "exam_application", "methylate-then-hydrolyze",
      stem=r"""D-Glucose is treated sequentially with:

1. \(\ce{CH3OH}\), \(\ce{HCl}\) (cat.)
2. Excess \(\ce{CH3I}\), \(\ce{Ag2O}\)
3. Dilute \(\ce{H3O+}\), mild heating

What is the major final product?""",
      answer=r"""2,3,4,6-Tetra-O-methyl-D-glucopyranose""",
      wrong=[
          r"""Methyl 2,3,4,6-tetra-O-methyl-D-glucopyranoside""",
          r"""D-Glucose again, because all methyl groups are removed in step 3""",
          r"""2,3,4,6-Tetra-O-methyl-D-glucitol""",
      ],
      hints=[
          "Step 1 makes a glycoside, step 2 methylates every remaining OH. Which linkage does dilute acid break: the acetal or the ethers?",
          "Ethers are stable to dilute aqueous acid, but acetals hydrolyze under those conditions.",
      ],
      feedback=r"""Step 1 converts the anomeric position into a methyl acetal. Step 2 methylates the four remaining hydroxyls (C2, C3, C4 and C6) as methyl ethers. Mild aqueous acid cleaves only the acetal, restoring the free anomeric hydroxyl and giving 2,3,4,6-tetra-O-methyl-D-glucopyranose.

The methyl ethers are stable and are not removed, so glucose is not regenerated; the glycoside would persist only without step 3; and no reducing agent is present to form an alditol.""",
      second="pattern_recognition", diff="challenge"),
    Q(C, "exam_application", "glucitol-periodate",
      stem=r"""D-Glucose is reduced with \(\ce{NaBH4}\) and the product is treated with an excess of periodic acid, \(\ce{HIO4}\). Which products form?""",
      answer=r"""Two molecules of formaldehyde and four molecules of formic acid""",
      wrong=[
          r"""Six molecules of formaldehyde""",
          r"""Four molecules of formaldehyde and two molecules of formic acid""",
          r"""Six molecules of formic acid""",
      ],
      hints=[
          "\\(\\ce{NaBH4}\\) converts glucose into glucitol, \\(\\ce{HOCH2(CHOH)4CH2OH}\\). Count the vicinal diol \\(\\ce{C-C}\\) bonds that periodate can cleave.",
          "Terminal \\(\\ce{CH2OH}\\) carbons become formaldehyde, and interior carbons that have two cleaved neighbors become formic acid.",
      ],
      feedback=r"""Reduction gives glucitol, a six-carbon polyol with an OH on every carbon, so periodate cleaves all five C-C bonds. The two terminal \(\ce{CH2OH}\) carbons are each cleaved once and become formaldehyde; the four interior \(\ce{CHOH}\) carbons are each cleaved twice and become formic acid.

Six formaldehydes would need every carbon to be terminal, and the other two options misassign which carbons are terminal and interior.""",
      second="scaffolded_steps", diff="challenge"),
]
