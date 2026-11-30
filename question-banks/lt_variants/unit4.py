"""Unit 4: Amino Acids."""

from .dsl import maker

Q = maker(4)
MECH = "bank_aa_mechanism"
SYN = "bank_aa_synthesis"
AA = "bank_amino_acids"
EX2 = "bank_exam_2"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(AA, "visual_spatial", "l-alanine-fischer",
      stem=r"""L-Alanine is drawn as a Fischer projection with \(\ce{CO2H}\) at the top and \(\ce{CH3}\) at the bottom. Where is the amino group, and what is the Cahn-Ingold-Prelog configuration of L-alanine?""",
      answer=r"""The amino group is on the left, and L-alanine is (S).""",
      wrong=[
          r"""The amino group is on the right, and L-alanine is (S).""",
          r"""The amino group is on the right, and L-alanine is (R).""",
          r"""The amino group is on the left, and L-alanine is (R).""",
      ],
      hints=[
          "By convention, L means the \\(\\alpha\\)-amino group points to the left in the Fischer projection with the carboxyl group at the top.",
          "Assign priorities: \\(\\ce{NH2}\\) > \\(\\ce{CO2H}\\) > \\(\\ce{CH3}\\) > \\(\\ce{H}\\). Remember that horizontal bonds in a Fischer projection come toward you.",
      ],
      feedback=r"""In a Fischer projection with \(\ce{CO2H}\) at the top, the L-amino acid has \(\ce{NH2}\) on the left. For alanine the priorities are \(\ce{NH2}\) > \(\ce{CO2H}\) > \(\ce{CH3}\) > \(\ce{H}\). With the hydrogen on a horizontal bond (toward the viewer) the apparent direction of \(\ce{NH2}\to\ce{CO2H}\to\ce{CH3}\) must be reversed, which gives (S).

L-Alanine has the amino group on the left, so the options placing it on the right describe D-alanine; L-alanine is (S), not (R).""",
      diff="core"),
    Q(AA, "visual_spatial", "alpha-helix-hydrogen-bonds",
      stem=r"""Picture a right-handed \(\alpha\)-helix. Which description of its hydrogen bonding and side-chain geometry is correct?""",
      answer=r"""The backbone C=O of residue \(n\) hydrogen bonds to the N-H of residue \(n+4\), roughly parallel to the helix axis, and the side chains point outward from the helix.""",
      wrong=[
          r"""The backbone C=O of residue \(n\) hydrogen bonds to the N-H of residue \(n+1\), and the side chains point into the center of the helix.""",
          r"""Hydrogen bonds form between side chains of residues on adjacent turns, perpendicular to the helix axis, and the backbone carries no hydrogen bonds.""",
          r"""The backbone C=O of residue \(n\) hydrogen bonds to the N-H of residue \(n+4\), but the side chains point toward the axis, forming a hydrophobic core in the center of the helix.""",
      ],
      hints=[
          "Imagine looking along the helix axis. Which atoms form the spine, and which stick out like the bristles of a brush?",
          "A helix has about 3.6 residues per turn. Which residue lies directly above residue \\(n\\) on the next turn?",
      ],
      feedback=r"""In an \(\alpha\)-helix every backbone C=O accepts a hydrogen bond from the N-H four residues further along, so the hydrogen bonds run nearly parallel to the axis. The backbone forms a tightly packed spine, and the side chains project outward, which is why the helix is stabilized by backbone hydrogen bonds and not by side-chain contacts.

Bonding to \(n+1\) would not fit the helical geometry, side-chain-only hydrogen bonding misses the backbone pattern, and pointing side chains into the axis is impossible because the interior is too narrow.""",
      diff="core"),

    # ---------------- arrow_mechanism ----------------
    Q(MECH, "arrow_mechanism", "strecker-cyanide-attack",
      stem=r"""In the Strecker synthesis, an aldehyde reacts with \(\ce{NH4Cl}\) to form an iminium ion \(\ce{RCH=NH2+}\). Which curved-arrow step builds the \(\alpha\)-aminonitrile?""",
      answer=r"""Cyanide's lone pair attacks the iminium carbon, and the C=N \(\pi\) electrons move onto nitrogen to give the neutral \(\alpha\)-aminonitrile \(\ce{RCH(NH2)C#N}\).""",
      wrong=[
          r"""Cyanide attacks the iminium nitrogen, and the C=N \(\pi\) electrons move onto carbon to give an N-cyano amine.""",
          r"""Cyanide attacks the aldehyde C=O directly, and the amine then displaces the resulting hydroxyl group.""",
          r"""Ammonia attacks the nitrile carbon of \(\ce{HCN}\), and the resulting amidine rearranges to the \(\alpha\)-aminonitrile.""",
      ],
      hints=[
          "Which atom of the iminium ion is electrophilic, carbon or nitrogen?",
          "Show where the C=N \\(\\pi\\) pair ends up when the nucleophile bonds to the electrophilic atom.",
      ],
      feedback=r"""The iminium ion is an electrophile at carbon (like a protonated carbonyl). Cyanide adds there, pushing the C=N \(\pi\) electrons onto nitrogen, which gives the \(\alpha\)-aminonitrile. Hydrolysis of the nitrile with aqueous acid then gives the amino acid.

Attack at nitrogen would reverse polarity, and forming the cyanohydrin first would give a hydroxy acid rather than the amine pathway the iminium takes in this reaction.""",
      diff="core"),
    Q(MECH, "arrow_mechanism", "dcc-coupling-intermediate",
      stem=r"""In peptide coupling with DCC (dicyclohexylcarbodiimide), the carboxylic acid of one amino acid is activated and then attacked by the amine of another. Which species is the activated acyl electrophile?""",
      answer=r"""The O-acylisourea formed when the carboxylate adds to the central carbon of DCC and is protonated; its leaving group (dicyclohexylurea) is excellent.""",
      wrong=[
          r"""An acid chloride, formed when DCC transfers chloride to the carboxyl group.""",
          r"""A carboxylate anion, which becomes electrophilic once DCC deprotonates it.""",
          r"""A mixed anhydride between the amino acid and dicyclohexylurea.""",
      ],
      hints=[
          "DCC has the cumulated \\(\\ce{N=C=N}\\) functional group. Where do the carboxylate oxygen and the proton go when it reacts?",
          "The activated acid must carry a very good leaving group that is released as a stable, neutral molecule.",
      ],
      feedback=r"""The carboxylate adds to the electrophilic central carbon of DCC, and protonation of nitrogen gives an O-acylisourea, which is an activated ester. The amine adds to the acyl carbon, and dicyclohexylurea departs as a stable, neutral leaving group, forming the amide (peptide) bond.

DCC contains no chloride to make an acid chloride, an unactivated carboxylate is not electrophilic, and the urea is a leaving group, not an acyl partner.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(SYN, "worked_example", "amidomalonate-benzyl",
      stem=r"""Worked example: diethyl acetamidomalonate is deprotonated with \(\ce{NaOEt}\), alkylated with \(\ce{CH3I}\), and then heated with aqueous acid. Step 1: ethoxide forms the stabilized carbanion. Step 2: \(S_N2\) alkylation installs the side chain \(\ce{CH3}\). Step 3: acid hydrolyzes both esters and the amide, and the malonic acid loses \(\ce{CO2}\). Product: racemic alanine.

Apply the same steps with benzyl chloride, \(\ce{PhCH2Cl}\), as the alkylating agent. What is the product?""",
      answer=r"""Racemic phenylalanine""",
      wrong=[
          r"""Racemic tyrosine""",
          r"""Racemic phenylglycine""",
          r"""L-Phenylalanine as a single enantiomer""",
      ],
      hints=[
          "The alkyl halide supplies the side chain. What amino acid has \\(\\ce{CH2Ph}\\) as its side chain?",
          "Think about whether the planar carbanion in step 1 can control the stereochemistry of alkylation.",
      ],
      feedback=r"""Alkylation of the acetamidomalonate carbanion by benzyl chloride installs \(\ce{CH2Ph}\), and hydrolysis plus decarboxylation gives phenylalanine. The carbanion is planar and the alkylation is not stereocontrolled, so the product is racemic.

Tyrosine would need a hydroxylated aromatic ring, phenylglycine would have no \(\ce{CH2}\) in the side chain, and a single enantiomer would need a chiral catalyst or an enzyme.""",
      diff="core"),
    Q(SYN, "worked_example", "strecker-valine",
      stem=r"""Worked example: acetaldehyde reacts with \(\ce{NH4Cl}\) and \(\ce{NaCN}\) to give 2-aminopropanenitrile; heating with aqueous acid hydrolyzes the nitrile to give racemic alanine. The aldehyde carbon becomes the \(\alpha\) carbon and the aldehyde's R group becomes the side chain.

Apply the same sequence to 2-methylpropanal, \(\ce{(CH3)2CHCHO}\). What amino acid is formed?""",
      answer=r"""Racemic valine""",
      wrong=[
          r"""Racemic leucine""",
          r"""Racemic isoleucine""",
          r"""Racemic alanine""",
      ],
      hints=[
          "The aldehyde's R group is the amino acid's side chain. What is R in 2-methylpropanal?",
          "Valine has an isopropyl side chain.",
      ],
      feedback=r"""The carbonyl carbon becomes the \(\alpha\) carbon of the new amino acid and R = isopropyl becomes the side chain, giving valine. As with alanine, the planar iminium gives a racemic mixture.

Leucine needs an isobutyl group (from 3-methylbutanal), isoleucine a sec-butyl group (from 2-methylbutanal), and alanine a methyl group.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(AA, "analogy_intuition", "glycine-internal-salt",
      stem=r"""Glycine melts with decomposition near 233 \(^\circ\text{C}\) and dissolves well in water but not in ether, whereas a neutral molecule of similar size (such as acetic acid) is a low-melting liquid. Which intuition explains this?""",
      answer=r"""Glycine exists as a zwitterion, an internal salt \(\ce{^+H3N-CH2-CO2^-}\), so the solid is held together like a salt crystal by strong ionic attractions and is soluble in water but not in nonpolar ether.""",
      wrong=[
          r"""Glycine forms long covalent chains in the solid, like a polymer, which must be broken to melt it.""",
          r"""Glycine is a larger molecule than acetic acid, so its higher melting point is entirely due to its greater molar mass.""",
          r"""Glycine molecules carry no charge but bind through weak van der Waals forces, which are strongest in small, nonpolar molecules.""",
      ],
      hints=[
          "Compare the charge state of glycine in the solid with that of a neutral carboxylic acid.",
          "Think of ordinary table salt: what property does it have that matches high melting, water-soluble, ether-insoluble?",
      ],
      feedback=r"""The amino group (conjugate acid pKa about 9.6) and carboxyl group (pKa about 2.3) transfer a proton internally, so glycine is a dipolar ion. Its crystal is held together by ionic attractions as strong as those of a salt, giving a high melting point and good water solubility and poor solubility in ether.

Glycine is a small molecule, not a covalent polymer, and its high melting point is not a mass effect. Van der Waals forces alone would not explain it.""",
      diff="intro"),
    Q(AA, "analogy_intuition", "proline-helix-breaker",
      stem=r"""Proline is often called a helix breaker. Which intuition explains why it disrupts an \(\alpha\)-helix?""",
      answer=r"""Proline's side chain loops back onto its own nitrogen, locking the backbone angle like a hinge welded in place, and its nitrogen has no N-H, so it cannot donate the hydrogen bond a helix needs.""",
      wrong=[
          r"""Proline's side chain is so large that it cannot fit in a helix, like a bulky suitcase in a narrow hallway.""",
          r"""Proline carries a permanent positive charge that repels the other residues in the helix.""",
          r"""Proline lacks an alpha carbon, so there is no backbone for the helix to form around.""",
      ],
      hints=[
          "Consider both what the proline ring does to the backbone's freedom to rotate and what is missing on its nitrogen.",
          "A helix needs each residue's N-H to hydrogen bond to a C=O four residues earlier.",
      ],
      feedback=r"""Proline is a cyclic secondary amino acid: its ring fixes the \(\phi\) angle near \(-63^\circ\), which limits the conformations the backbone can adopt, and its amide nitrogen has no hydrogen to donate to the helical hydrogen-bond network. Both effects kink or end helices.

Proline's ring is actually small, it is not permanently charged, and it has an ordinary alpha carbon.""",
      diff="core"),

    # ---------------- error_spotter ----------------
    Q(AA, "error_spotter", "neutral-alanine-at-ph7",
      stem=r"""A student draws alanine at pH 7 as the neutral molecule \(\ce{H2N-CH(CH3)-CO2H}\). The pKa values are 2.34 (carboxyl) and 9.69 (ammonium). What is wrong?""",
      answer=r"""At pH 7 the carboxyl group (pKa 2.3) is deprotonated and the amino group (pKa of its conjugate acid 9.7) is protonated, so alanine is the zwitterion \(\ce{H3N^+-CH(CH3)-CO2^-}\).""",
      wrong=[
          r"""Nothing is wrong, because amino acids are neutral in water at pH 7.""",
          r"""At pH 7 alanine is the anion \(\ce{H2N-CH(CH3)-CO2^-}\), because the pH is above the carboxyl pKa.""",
          r"""At pH 7 alanine is the cation \(\ce{H3N^+-CH(CH3)-CO2H}\), because the pH is below the ammonium pKa.""",
      ],
      hints=[
          "Compare pH 7 with each pKa. Is the pH above or below the pKa of the carboxyl group? Of the ammonium group?",
          "A group is mostly deprotonated when pH > pKa and mostly protonated when pH < pKa.",
      ],
      feedback=r"""For the carboxyl group, pH 7 is far above 2.34, so it exists as \(\ce{CO2^-}\). For the ammonium, pH 7 is below 9.69, so it remains \(\ce{NH3+}\). The result is the zwitterion, with net charge zero. The neutral uncharged form is a negligible species in water.

The anion would need pH well above 9.7, and the cation would need pH below 2.3.""",
      diff="core"),
    Q(SYN, "error_spotter", "unprotected-coupling",
      stem=r"""A student mixes free alanine with free glycine, adds DCC, and expects to isolate only the dipeptide Ala-Gly. What is the flaw?""",
      answer=r"""Each amino acid has both a nucleophilic amine and an acid that DCC can activate, so coupling gives a mixture (Ala-Ala, Gly-Gly, Ala-Gly, Gly-Ala and longer chains). The amine of alanine and the carboxyl of glycine must be protected.""",
      wrong=[
          r"""DCC cannot activate a carboxylic acid, so no coupling would occur.""",
          r"""Only Gly-Ala can form, because glycine is the smaller amino acid and always acts as the nucleophile.""",
          r"""The only side reaction is racemization of glycine, which is a chiral amino acid.""",
      ],
      hints=[
          "List every amine and every carboxylic acid in the flask. How many different bond-forming pairings are possible?",
          "To make one specific dipeptide, which reactive groups must be blocked on each partner?",
      ],
      feedback=r"""Both amino acids carry a free \(\ce{NH2}\) and a \(\ce{CO2H}\). DCC will activate either acid, and either amine can attack, so four dipeptides and oligomers form. Selective synthesis requires protecting the N-terminus of the activated acid (for example Boc-Ala) and the C-terminus of the amine partner (for example Gly-OMe).

DCC does activate carboxylic acids, glycine is not always the nucleophile, and glycine is achiral so it cannot racemize.""",
      diff="core"),

    # ---------------- scaffolded_steps ----------------
    Q(SYN, "scaffolded_steps", "amidomalonate-leucine",
      stem=r"""Work through the synthesis of leucine from diethyl acetamidomalonate.

Step 1: \(\ce{NaOEt}\) forms the carbanion.
Step 2: reaction with \(\ce{(CH3)2CHCH2Br}\) alkylates the carbanion.
Step 3: aqueous acid and heat hydrolyze the esters and amide and decarboxylate the malonic acid.
What is the product?""",
      answer=r"""Racemic leucine, 2-amino-4-methylpentanoic acid""",
      wrong=[
          r"""Racemic valine, 2-amino-3-methylbutanoic acid""",
          r"""Racemic isoleucine, 2-amino-3-methylpentanoic acid""",
          r"""4-Methylpentanoic acid, which lacks the amino group""",
      ],
      hints=[
          "Write the side chain that step 2 attaches: isobutyl, \\(\\ce{CH2CH(CH3)2}\\).",
          "In step 3, the nitrogen is retained (as \\(\\ce{NH3+}\\)) after the amide is hydrolyzed, so the product is an amino acid.",
      ],
      feedback=r"""The isobutyl side chain is what defines leucine: \(\ce{H3N+-CH(CO2^-)-CH2CH(CH3)2}\). Hydrolysis of the amide frees the amino group, and decarboxylation of the malonic acid leaves a single \(\ce{CO2H}\) on the alpha carbon.

An isopropyl bromide would give valine, a sec-butyl bromide isoleucine, and the acetamido nitrogen is not lost in step 3.""",
      second="pattern_recognition", diff="core"),
    Q(MECH, "scaffolded_steps", "fmoc-spps-cycle",
      stem=r"""Work through a short solid-phase peptide synthesis.

Step 1: Fmoc-Ala is anchored to the resin through its carboxyl group.
Step 2: piperidine removes the Fmoc group from alanine's nitrogen.
Step 3: Fmoc-Gly is activated and coupled to the free amine.
Step 4: piperidine removes the second Fmoc, and trifluoroacetic acid cleaves the peptide from the resin.
What peptide is released?""",
      answer=r"""Gly-Ala (glycylalanine), with Gly at the N-terminus and Ala at the C-terminus""",
      wrong=[
          r"""Ala-Gly (alanylglycine), with Ala at the N-terminus""",
          r"""Fmoc-Gly-Ala, because the final Fmoc group is stable to piperidine""",
          r"""Gly-Gly, because the resin substitutes for the second amino acid""",
      ],
      hints=[
          "Which amino acid carries the resin-bound carboxyl group? That residue is the C-terminus.",
          "Peptides are written from the N-terminus to the C-terminus. Which residue was added on top of the first?",
      ],
      feedback=r"""Alanine is anchored through its carboxyl group, so it is the C-terminal residue. Its freed amine attacks activated Fmoc-Gly, adding glycine to the N-terminal end, and the final deprotection and cleavage give H-Gly-Ala-OH.

Fmoc is removed by piperidine, so no Fmoc remains, and the sequence is not reversed. The resin is a support, not an amino acid.""",
      second="arrow_mechanism", diff="core"),

    # ---------------- pattern_recognition ----------------
    Q(AA, "pattern_recognition", "ninhydrin-test",
      stem=r"""Which reagent gives a characteristic deep purple color (Ruhemann's purple) when heated with an \(\alpha\)-amino acid with a free primary amine, and is used to detect amino acids on a chromatogram?""",
      answer=r"""Ninhydrin""",
      wrong=[
          r"""Benedict's reagent""",
          r"""\(\ce{Br2}\) in water""",
          r"""Tollens' reagent""",
      ],
      hints=[
          "The reagent reacts with the \\(\\alpha\\)-amino acid itself, not with a sugar, an aldehyde or an alkene.",
          "Think of the standard detection spray used on paper and TLC plates for amino acids.",
      ],
      feedback=r"""Ninhydrin reacts with the free primary \(\alpha\)-amino group, oxidatively decarboxylating the amino acid and forming a purple diketohydrin-type dye (Ruhemann's purple). Proline, a secondary amine, gives yellow-orange instead.

Benedict's and Tollens' reagents detect reducing sugars and aldehydes, and bromine water tests for alkenes or oxidizes aldoses.""",
      diff="intro"),
    Q(SYN, "pattern_recognition", "boc-removal-signature",
      stem=r"""A protecting group on an amine is removed by trifluoroacetic acid (TFA) but is stable to piperidine and to catalytic hydrogenation. Which group is it?""",
      answer=r"""Boc (tert-butoxycarbonyl)""",
      wrong=[
          r"""Fmoc (fluorenylmethoxycarbonyl), which is removed by piperidine""",
          r"""Cbz (benzyloxycarbonyl), which is removed by \(\ce{H2}\), Pd/C""",
          r"""Acetyl, which can be removed only by refluxing aqueous acid or base""",
      ],
      hints=[
          "Match each protecting group to the condition that removes it: acid, base, or hydrogenolysis.",
          "Which group gives off isobutylene and \\(\\ce{CO2}\\) when treated with strong acid?",
      ],
      feedback=r"""Boc carbamates are cleaved by strong acid (TFA) through the stable tert-butyl cation, leaving \(\ce{CO2}\) and the amine. Fmoc is cleaved by base (piperidine), Cbz is cleaved by hydrogenolysis, and an acetyl amide is much more robust and needs forcing hydrolysis.

Knowing which condition removes which group is what lets you plan orthogonal protection.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(SYN, "synthesis_strategist", "strecker-isoleucine-retro",
      stem=r"""Retrosynthesis: racemic isoleucine, 2-amino-3-methylpentanoic acid, is to be made by a Strecker synthesis. Disconnecting the \(\alpha\)-carbon back to its aldehyde, which aldehyde is required?""",
      answer=r"""2-Methylbutanal, \(\ce{CH3CH2CH(CH3)CHO}\)""",
      wrong=[
          r"""3-Methylbutanal, \(\ce{(CH3)2CHCH2CHO}\)""",
          r"""2-Methylpropanal, \(\ce{(CH3)2CHCHO}\)""",
          r"""Pentanal, \(\ce{CH3(CH2)3CHO}\)""",
      ],
      hints=[
          "In a Strecker synthesis the aldehyde carbon becomes the alpha carbon. What group is attached to the alpha carbon in isoleucine?",
          "The side chain is sec-butyl: \\(\\ce{CH(CH3)CH2CH3}\\). Attach \\(\\ce{CHO}\\) to it.",
      ],
      feedback=r"""The \(\alpha\) carbon of the amino acid comes from the aldehyde carbon, and the side chain is the aldehyde's R group. Isoleucine's side chain is sec-butyl, so the aldehyde is \(\ce{CH3CH2CH(CH3)-CHO}\), 2-methylbutanal.

3-Methylbutanal gives leucine, 2-methylpropanal gives valine, and pentanal gives norvaline.""",
      second="pattern_recognition", diff="core"),
    Q(SYN, "synthesis_strategist", "dipeptide-protection-plan",
      stem=r"""Retrosynthesis: the target is the dipeptide Ala-Gly, with the alanine carboxyl bonded to the glycine nitrogen. Which pair of components should be coupled with DCC to give only this dipeptide (before the protecting groups are removed)?""",
      answer=r"""Boc-alanine (N-protected) and glycine methyl ester (C-protected)""",
      wrong=[
          r"""Free alanine and free glycine""",
          r"""Boc-alanine and free glycine""",
          r"""Alanine methyl ester and Boc-glycine""",
      ],
      hints=[
          "Which residue provides the carboxyl group for the bond? That one must have its amine blocked.",
          "Which residue provides the amine? Its carboxyl group must be blocked so it does not couple.",
      ],
      feedback=r"""To form the Ala C-terminus to Gly N-terminus amide bond, alanine's own amine is blocked (Boc) so that it cannot attack, and glycine's carboxyl is blocked (methyl ester) so that it cannot be activated. Only one coupling pairing remains, giving Boc-Ala-Gly-OMe.

Free glycine could couple through its own carboxyl, giving mixtures. The last option would instead produce Gly-Ala, because alanine would supply the amine.""",
      diff="challenge"),

    # ---------------- rule_theory ----------------
    Q(AA, "rule_theory", "lysine-pi-rule",
      stem=r"""Lysine has \(\text{p}K_a\) values of 2.18 (\(\alpha\)-carboxyl), 8.95 (\(\alpha\)-ammonium) and 10.53 (side-chain ammonium). Which value is its isoelectric point, and which rule gives it?""",
      answer=r"""9.74: average the two \(\text{p}K_a\) values that bracket the net-neutral form, here the two ammonium groups, \((8.95 + 10.53)/2\).""",
      wrong=[
          r"""5.57: average the first two \(\text{p}K_a\) values, \((2.18 + 8.95)/2\).""",
          r"""6.36: average the highest and lowest \(\text{p}K_a\) values, \((2.18 + 10.53)/2\).""",
          r"""10.53: the highest \(\text{p}K_a\) value is always the isoelectric point.""",
      ],
      hints=[
          "Write the net charge of lysine as the pH rises: +2, +1, 0, \\(-1\\). Between which two \\(\\text{p}K_a\\) values is the net charge zero?",
          "The isoelectric point is the average of the \\(\\text{p}K_a\\) values on either side of the neutral species.",
      ],
      feedback=r"""At low pH, lysine carries +2 (both ammoniums protonated, carboxyl neutral). After the carboxyl loses its proton (pKa 2.18) it is +1. The neutral species exists only between the next two deprotonations, 8.95 and 10.53, and the isoelectric point is their average: 9.74.

Averaging the first two values gives the pI of a neutral amino acid, not of a basic one, and the highest pKa is not itself an isoelectric point.""",
      diff="core"),
    Q(AA, "rule_theory", "henderson-hasselbalch-alanine",
      stem=r"""The ammonium group of alanine has \(\text{p}K_a = 9.69\). At pH 10.69, what is the ratio of the anion \(\ce{H2N-CH(CH3)-CO2^-}\) to the zwitterion \(\ce{H3N+-CH(CH3)-CO2^-}\)?""",
      answer=r"""About 10 : 1, because \(\log([\text{A}^-]/[\text{HA}]) = \text{pH} - \text{p}K_a = 1\).""",
      wrong=[
          r"""About 1 : 10, because the pH is above the \(\text{p}K_a\) and the acidic form therefore predominates.""",
          r"""Exactly 1 : 1, because the pH is within one unit of the \(\text{p}K_a\).""",
          r"""About 100 : 1, because the pH is one unit above the \(\text{p}K_a\), and each pH unit means a factor of 100.""",
      ],
      hints=[
          "Use \\(\\text{pH} = \\text{p}K_a + \\log([\\text{base}]/[\\text{acid}])\\). Which species is the acid and which the base for this \\(\\text{p}K_a\\)?",
          "A difference of one pH unit corresponds to a factor of ten in concentration ratio.",
      ],
      feedback=r"""The zwitterion's \(\ce{NH3+}\) is the acid (HA) and the neutral amine of the anion is the base (A). With pH \(-\) pK\(_a\) = 1, \(\log([\text{A}]/[\text{HA}]) = 1\), so the ratio is 10 : 1 in favor of the anion.

At pH = pK\(_a\) the ratio would be 1 : 1, below it the acidic form would dominate, and each unit is a factor of 10, not 100.""",
      diff="challenge"),

    # ---------------- exam_application ----------------
    Q(SYN, "exam_application", "strecker-then-esterify",
      stem=r"""2-Methylpropanal is carried through this sequence:

1. \(\ce{NH4Cl}\), \(\ce{NaCN}\)
2. \(\ce{H3O+}\), heat
3. \(\ce{CH3OH}\), \(\ce{SOCl2}\) (generates \(\ce{HCl}\) in methanol)

What is the final product?""",
      answer=r"""Racemic methyl valinate hydrochloride, \(\ce{(CH3)2CHCH(NH3+Cl-)CO2CH3}\)""",
      wrong=[
          r"""Racemic valine (free amino acid)""",
          r"""Racemic valine amide""",
          r"""Racemic methyl 3-methylbutanoate, which lacks the amino group""",
      ],
      hints=[
          "Step 1 and 2 form an amino acid. Which one? Then think about what methanol with acid does to a carboxylic acid.",
          "Under the strongly acidic conditions of step 3, what happens to the amino group?",
      ],
      feedback=r"""Steps 1 and 2 are the Strecker synthesis of racemic valine. Methanol with \(\ce{HCl}\) (from \(\ce{SOCl2}\)) performs a Fischer esterification and leaves the amino group protonated as its hydrochloride salt: methyl valinate hydrochloride.

The free amino acid is the intermediate, an amide would need an amine nucleophile, and the amino group is not lost in any step.""",
      second="synthesis_strategist", diff="challenge"),
    Q(EX2, "exam_application", "tripeptide-pi-estimate",
      stem=r"""For the tripeptide Gly-Asp-Gly, use these approximate \(\text{p}K_a\) values: C-terminal \(\ce{CO2H}\) 3.6, aspartate side-chain \(\ce{CO2H}\) 3.9, N-terminal \(\ce{NH3+}\) 8.0. Estimate the isoelectric point.""",
      answer=r"""About 3.75, the average of 3.6 and 3.9.""",
      wrong=[
          r"""About 5.8, the average of 3.6 and 8.0.""",
          r"""About 5.95, the average of 3.9 and 8.0.""",
          r"""About 5.2, the average of all three \(\text{p}K_a\) values.""",
      ],
      hints=[
          "Track the net charge as the pH rises from very acidic: start with \\(\\ce{NH3+}\\) as +1 and both acids neutral.",
          "Find the pH range where the net charge is zero, between which two \\(\\text{p}K_a\\) values, and average them.",
      ],
      feedback=r"""At very low pH the peptide is +1. Losing the C-terminal proton (3.6) gives net charge 0, and losing the side-chain proton (3.9) gives \(-1\). The neutral form exists only between 3.6 and 3.9, so the isoelectric point is (3.6 + 3.9)/2, approximately 3.75.

Averaging with the ammonium pKa (8.0) would apply to a species that is not the neutral one, and averaging all three values has no basis.""",
      second="scaffolded_steps", diff="challenge"),
]
