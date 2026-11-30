"""Unit 7: Pericyclic Reactions."""

from .dsl import maker

Q = maker(7)
CC = "bank_cope_claisen_practice"
EC = "bank_electrocyclic_practice"
EG = "bank_exam1_general"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(EC, "visual_spatial", "trans-cyclobutene-opening",
      stem=r"""trans-3,4-Dimethylcyclobut-1-ene is heated, and the ring opens by a thermal \(4\pi\) electrocyclic reaction. Picture the two \(\text{C3}\) and \(\text{C4}\) termini rotating in the same direction (conrotatory), with the methyl groups preferring to turn outward. What is the major product?""",
      answer=r"""(2E,4E)-Hexa-2,4-diene""",
      wrong=[
          r"""(2Z,4Z)-Hexa-2,4-diene""",
          r"""(2E,4Z)-Hexa-2,4-diene""",
          r"""trans-3,4-Dimethylcyclobutane""",
      ],
      hints=[
          "Draw the cyclobutene with the two methyls on opposite faces. In a conrotatory motion, both termini turn clockwise (or both counterclockwise). Where does each methyl end up?",
          "A methyl rotating outward becomes an E substituent; a methyl rotating inward becomes Z. Inward rotation is sterically congested.",
      ],
      feedback=r"""Thermal \(4\pi\) ring opening is conrotatory. For the trans isomer, one methyl is up and one is down, so a conrotatory turn can send both outward, giving the (E,E)-diene, or both inward, giving the very congested (Z,Z)-diene. Outward rotation is strongly favored, so (2E,4E)-hexa-2,4-diene is the major product.

The cis isomer would open conrotatorily to (E,Z), not (E,E), and the ring opening does not give a saturated ring product.""",
      diff="challenge"),
    Q(CC, "visual_spatial", "meso-cope-chair",
      stem=r"""meso-3,4-Dimethylhexa-1,5-diene undergoes a Cope rearrangement through a chair transition state, in which each methyl prefers the equatorial position when it can. In the chair TS of the meso isomer, one methyl is equatorial and the other axial. Which product predominates?""",
      answer=r"""(2E,6Z)-Octa-2,6-diene""",
      wrong=[
          r"""(2E,6E)-Octa-2,6-diene""",
          r"""(2Z,6Z)-Octa-2,6-diene""",
          r"""Octa-1,7-diene""",
      ],
      hints=[
          "In the chair TS, a substituent that is equatorial leads to an E double bond, and an axial one leads to a Z double bond in the product.",
          "Count how many methyl groups are equatorial and how many are axial in the meso chair.",
      ],
      feedback=r"""In the chair TS of the Cope rearrangement, a substituent that is equatorial becomes an E-alkene substituent, and an axial one becomes Z. In the meso diastereomer, the two methyls cannot both be equatorial (one is equatorial and one is axial), so the product has one E and one Z double bond: (2E,6Z)-octa-2,6-diene. The racemic (dl) isomer instead places both methyls equatorial and gives mainly the (E,E) product.

The (Z,Z) product would need both methyls axial, which is the most strained chair, and the octa-1,7-diene is a constitutional isomer that would need a different bond reorganization.""",
      diff="challenge"),

    # ---------------- arrow_mechanism ----------------
    Q(CC, "arrow_mechanism", "claisen-allyl-vinyl-ether-arrows",
      stem=r"""Number allyl vinyl ether \(\ce{CH2=CH-O-CH2-CH=CH2}\) as C1=C2-O3-C4-C5=C6. The thermal Claisen rearrangement moves three electron pairs in a single cyclic step. Which bonds break and form, and what is the product?""",
      answer=r"""The O3-C4 \(\sigma\) bond breaks, a new C1-C6 \(\sigma\) bond forms, the C2=O3 double bond appears, and C4=C5 forms; the product is pent-4-enal.""",
      wrong=[
          r"""The C2-O3 bond breaks and a new O3-C6 bond forms; the product is allyl vinyl ether again.""",
          r"""The C1-C2 \(\pi\) bond is lost and a bond forms between C1 and C4; the product is pent-3-enal.""",
          r"""The O3-C4 bond breaks, and a new C2-C5 bond forms; the product is hex-5-enal.""",
      ],
      hints=[
          "Label the six atoms in the cyclic array and identify the single \\(\\sigma\\) bond that sits in the middle (the one between atoms 3 and 4).",
          "The termini of the two \\(\\pi\\) systems, C1 and C6, are the atoms that form the new bond.",
      ],
      feedback=r"""A [3,3] sigmatropic shift breaks the \(\sigma\) bond between atoms 3 and 4 (here O-C) and forms a new \(\sigma\) bond between atoms 1 and 6. The \(\pi\) bonds shift: C1=C2 becomes a C2=O3 carbonyl and C5=C6 becomes C4=C5. The product is \(\ce{OHC-CH2-CH2-CH=CH2}\), pent-4-enal.

The other options either break the wrong bond or connect the wrong pair of atoms.""",
      diff="core"),
    Q(CC, "arrow_mechanism", "cope-bond-count",
      stem=r"""In the Cope rearrangement of hexa-1,5-diene, numbered C1=C2-C3-C4-C5=C6, which \(\sigma\) bond breaks, which forms, and where do the new double bonds end up?""",
      answer=r"""The C3-C4 \(\sigma\) bond breaks, a new C1-C6 \(\sigma\) bond forms, and the new double bonds are C2=C3 and C4=C5.""",
      wrong=[
          r"""The C2-C3 bond breaks, a new C2-C5 bond forms, and the new double bonds are C1=C2 and C5=C6.""",
          r"""The C3-C4 bond breaks, a new C2-C5 bond forms, and the new double bonds are C1=C6 and C3=C4.""",
          r"""The C1-C2 \(\pi\) bond breaks, a new C1-C6 bond forms, and the C3-C4 bond stays intact.""",
      ],
      hints=[
          "In a [3,3] shift, the central \\(\\sigma\\) bond moves between the two allyl fragments. Which bond is that in a 1,5-diene?",
          "The termini C1 and C6 form the new \\(\\sigma\\) bond, and each \\(\\pi\\) bond shifts one position inward.",
      ],
      feedback=r"""The 1,5-diene is two allyl fragments (C1-C2-C3 and C4-C5-C6) joined by the C3-C4 \(\sigma\) bond. In the cyclic six-electron array, that bond breaks and the termini C1 and C6 bond to each other, shifting the \(\pi\) bonds to C2=C3 and C4=C5. For the unsubstituted diene the product is degenerate (the same molecule).

The other options connect or break the wrong atoms and so are not a [3,3] shift.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(CC, "worked_example", "crotyl-vinyl-ether-analog",
      stem=r"""Worked example: allyl vinyl ether, \(\ce{CH2=CH-O-CH2-CH=CH2}\), heats to pent-4-enal. The new \(\sigma\) bond forms between the vinyl terminus and the far end of the allyl group (the \(\gamma\) carbon), the O-CH\(_2\) bond breaks, and the allyl group is transposed.

Apply the same steps to crotyl vinyl ether, \(\ce{CH2=CH-O-CH2-CH=CH-CH3}\). What is the product?""",
      answer=r"""3-Methylpent-4-enal, \(\ce{OHC-CH2-CH(CH3)-CH=CH2}\)""",
      wrong=[
          r"""2-Methylpent-4-enal, \(\ce{OHC-CH(CH3)-CH2-CH=CH2}\)""",
          r"""Hex-5-enal, \(\ce{OHC-CH2-CH2-CH2-CH=CH2}\)""",
          r"""4-Methylpent-4-enal, \(\ce{OHC-CH2-CH2-C(CH3)=CH2}\)""",
      ],
      hints=[
          "Number the six atoms: C1=C2-O3-C4-C5=C6(CH3). The new bond joins C1 and C6.",
          "The methyl-bearing carbon C6 becomes the carbon that bonds to C1, so it ends up as a stereocenter bearing the vinyl group.",
      ],
      feedback=r"""As in the analog, the new C-C bond forms between the vinyl terminus (C1) and the allyl terminus (C6), which here carries the methyl group. The carbon chain is \(\ce{OHC-C1H2-C6H(CH3)-C5H=C4H2}\): 3-methylpent-4-enal. The allyl fragment is inverted (allyl transposition), so the methyl ends up as a branch at C3, not at the end of the chain.

Putting the methyl at C2 would mean the new bond formed at the wrong carbon, hex-5-enal results from bonding at the wrong terminus without branching, and a methyl at C4 would not match the transposition.""",
      diff="core"),
    Q(EC, "worked_example", "triene-ezz-analog",
      stem=r"""Worked example: (2E,4Z,6E)-octa-2,4,6-triene is heated. Step 1: it has 6 \(\pi\) electrons, a \(4n+2\) system, so the thermal closure is disrotatory. Step 2: in a disrotatory closure the two terminal methyls, both E, rotate in opposite directions and end up cis. Product: cis-5,6-dimethylcyclohexa-1,3-diene.

Apply the same steps to (2E,4Z,6Z)-octa-2,4,6-triene (thermal). What is the product?""",
      answer=r"""trans-5,6-Dimethylcyclohexa-1,3-diene""",
      wrong=[
          r"""cis-5,6-Dimethylcyclohexa-1,3-diene""",
          r"""cis-3,4-Dimethylcyclobutene""",
          r"""1,2-Dimethylbenzene (o-xylene)""",
      ],
      hints=[
          "The electron count and the mode of rotation (disrotatory, thermal) are the same. What is different is the geometry of one terminal alkene.",
          "An E terminus and a Z terminus close disrotatorily to put the two methyls on opposite faces of the new ring.",
      ],
      feedback=r"""Six electrons and thermal conditions give disrotatory closure. With one E and one Z terminal alkene (rather than E,E), the disrotatory motion places the two methyl groups on opposite faces of the new ring, so the product is trans-5,6-dimethylcyclohexa-1,3-diene.

The cis isomer is the product from the (E,Z,E) triene, a cyclobutene would form from a diene (4\(\pi\)), and aromatization to o-xylene requires an oxidation.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(CC, "analogy_intuition", "claisen-carbonyl-driving-force",
      stem=r"""A Cope rearrangement of an unsymmetrical 1,5-diene is an equilibrium, but the Claisen rearrangement of an allyl vinyl ether goes essentially to completion. Which analogy best explains the difference?""",
      answer=r"""The Claisen product contains a strong C=O bond, like a ball rolling into a deep well from which it does not climb back out, while a Cope equilibrium only trades one C=C bond for another.""",
      wrong=[
          r"""The Claisen uses a catalyst and the Cope does not, like a ramp that carries the molecule over a wall.""",
          r"""The Claisen is a stepwise ionic reaction, like a sequence of doors that each lock behind the reactant, while the Cope is concerted.""",
          r"""The Claisen releases a gas, like a bubble leaving a solution, and the Cope does not.""",
      ],
      hints=[
          "Compare the bonds that are broken and formed in each reaction. Which reaction ends up with a notably stronger new bond?",
          "A strong C=O bond (about 175 kcal/mol in a carbonyl) replaces a C-O single bond plus a C=C in the Claisen.",
      ],
      feedback=r"""Both reactions are concerted [3,3] shifts, but in the Claisen rearrangement the product contains a carbonyl group, whose \(\pi\) bond and resonance stabilization make the product much lower in energy than the starting enol ether, by roughly 15-20 kcal/mol. The reaction is therefore effectively irreversible. In a Cope rearrangement the bond types are the same on both sides, so the position of equilibrium depends only on small substituent effects.

The Claisen is thermal and needs no catalyst, is concerted rather than ionic, and does not release a gas.""",
      diff="core"),
    Q(EC, "analogy_intuition", "matching-phases-conrotatory",
      stem=r"""The thermal ring closure of a 4\(\pi\) diene is conrotatory. Which intuitive picture explains why the two ends must rotate in the same sense?""",
      answer=r"""The two end lobes of the diene's HOMO have opposite phases on the same face, so they only form a bonding overlap if one end is flipped relative to the other by rotating both ends the same way, like turning two paddles so that matching colors meet.""",
      wrong=[
          r"""The two end lobes have the same phase, so they overlap well when both rotate in opposite directions (like gears).""",
          r"""The carbons rotate in the same direction so that the methyl substituents do not collide, a purely steric preference.""",
          r"""The diene must rotate the same way because that is the only direction in which the hydrogens can be pushed out of the plane.""",
      ],
      hints=[
          "The HOMO of butadiene has four lobes. Compare the phase of the lobe on C1 with the one on C4 on the same face.",
          "Bonds form where lobes of the same sign meet. What motion brings same-sign lobes together?",
      ],
      feedback=r"""For butadiene's HOMO (\(\psi_2\)) the terminal p lobes on one face have opposite signs. Rotating both termini in the same direction (conrotatory) brings a plus lobe next to a plus lobe, giving a bonding \(\sigma\) overlap. A disrotatory motion would bring opposite signs together, which is antibonding. The preference is electronic (orbital symmetry), not just steric.

For a 6\(\pi\) system the HOMO's terminal lobes have the same sign, which is why thermal closure is disrotatory.""",
      diff="core"),

    # ---------------- error_spotter ----------------
    Q(CC, "error_spotter", "ionic-claisen-error",
      stem=r"""A student writes the thermal Claisen rearrangement of an allyl vinyl ether as ionization into an allyl cation and an enolate that recombine. Which observation is evidence against this ionic mechanism?""",
      answer=r"""The rearrangement transfers stereochemistry with high fidelity and responds only modestly to solvent polarity, consistent with a concerted, cyclic chair-like transition state; free ions would scramble stereochemistry and respond strongly to solvent polarity.""",
      wrong=[
          r"""The reaction needs heat, and heat always indicates a radical chain mechanism.""",
          r"""The product contains a carbonyl group, which cannot form from an enolate.""",
          r"""Allyl cations are never formed from ethers under any conditions, even in the presence of Lewis acids.""",
      ],
      hints=[
          "What would happen to the stereochemistry if a free allyl cation and an enolate were formed and recombined?",
          "Ionic mechanisms are accelerated in polar solvents because the charged intermediates are stabilized.",
      ],
      feedback=r"""The Claisen rearrangement is a concerted, suprafacial \(\pi^2_s + \pi^2_s + \sigma^2_s\) process through a chair-like six-membered transition state: it transfers chirality with high fidelity and shows only a modest solvent effect compared with ionic reactions. An ion pair would racemize or scramble and respond strongly to polar solvents.

Heat alone does not imply radicals, enolates do form carbonyl products when protonated or via the neutral rearrangement, and the argument does not depend on cations being impossible in all circumstances.""",
      diff="core"),
    Q(EC, "error_spotter", "triene-conrotatory-error",
      stem=r"""A student says that hexa-1,3,5-triene closes thermally in a conrotatory fashion, "just like butadiene, since both are conjugated polyenes". What is the error?""",
      answer=r"""The mode depends on the electron count: the triene has 6 \(\pi\) electrons (\(4n+2\)), so thermal closure is disrotatory; conrotatory is for \(4n\) systems such as butadiene thermally.""",
      wrong=[
          r"""The student is right, since all conjugated polyenes close conrotatorily on heating.""",
          r"""The triene closes disrotatorily only in the presence of light, and thermally it does not react at all.""",
          r"""Butadiene closes disrotatorily and the triene conrotatorily, since a longer chain reverses the rotation.""",
      ],
      hints=[
          "Count the \\(\\pi\\) electrons in each polyene and apply the \\(4n\\) versus \\(4n+2\\) rule.",
          "The HOMO symmetry changes with each added double bond, so the allowed rotation changes too.",
      ],
      feedback=r"""The Woodward-Hoffmann rules: \(4n\) electrons are conrotatory thermally and disrotatory photochemically; \(4n+2\) electrons are disrotatory thermally and conrotatory photochemically. Hexatriene (6 electrons) closes disrotatorily on heating to cyclohexa-1,3-diene, while butadiene (4 electrons) closes conrotatorily.

Thermal closure of a triene does happen without light, and the rotation sense depends on electron count, not on chain length per se.""",
      diff="core"),

    # ---------------- scaffolded_steps ----------------
    Q(CC, "scaffolded_steps", "methylhexadiene-cope-steps",
      stem=r"""Predict the Cope rearrangement of 3-methylhexa-1,5-diene, \(\ce{CH2=CH-CH(CH3)-CH2-CH=CH2}\).

Step 1: number the chain C1=C2-C3(CH3)-C4-C5=C6.
Step 2: the C3-C4 \(\sigma\) bond breaks and a new C1-C6 \(\sigma\) bond forms.
Step 3: the \(\pi\) bonds shift to C2=C3 and C4=C5.
What is the product (major stereoisomer aside)?""",
      answer=r"""Hepta-1,5-diene, \(\ce{CH2=CH-CH2-CH2-CH=CH-CH3}\)""",
      wrong=[
          r"""2-Methylhexa-1,5-diene, \(\ce{CH2=C(CH3)-CH2-CH2-CH=CH2}\)""",
          r"""Hepta-1,6-diene, \(\ce{CH2=CH-(CH2)3-CH=CH2}\)""",
          r"""Hexa-1,5-diene, with the methyl group lost""",
      ],
      hints=[
          "Write the atoms in order after step 3: C4=C5, then C6-C1, then C2=C3 with its methyl.",
          "The methyl stays on C3, which is now doubly bonded to C2 at the end of the new chain.",
      ],
      feedback=r"""After the shift the connectivity is C4=C5-C6-C1-C2=C3(CH3): \(\ce{CH2=CH-CH2-CH2-CH=CH-CH3}\). Counting from the other end gives hepta-1,5-diene (the 5-ene is mainly E). Carbon count and substituents are conserved in a sigmatropic shift.

The methyl does not move to C2, the chain cannot become a hepta-1,6-diene with no methyl on an alkene carbon in this pattern, and no carbon is lost.""",
      second="visual_spatial", diff="core"),
    Q(EC, "scaffolded_steps", "photochemical-ezz-triene",
      stem=r"""Work through the photochemical ring closure of (2E,4Z,6Z)-octa-2,4,6-triene.

Step 1: count the \(\pi\) electrons (six, \(4n+2\)).
Step 2: for \(4n+2\) electrons under light, the closure is conrotatory.
Step 3: apply a conrotatory motion to the termini (one E methyl terminus and one Z methyl terminus).
What is the product?""",
      answer=r"""cis-5,6-Dimethylcyclohexa-1,3-diene""",
      wrong=[
          r"""trans-5,6-Dimethylcyclohexa-1,3-diene""",
          r"""cis-3,4-Dimethylcyclobutene""",
          r"""No reaction, because photochemical closures need an odd number of double bonds""",
      ],
      hints=[
          "The thermal closure of this triene gives the trans product by a disrotatory motion. Photochemistry reverses the rotation sense.",
          "A conrotatory closure of an E,Z pair of termini places the methyls on the same face.",
      ],
      feedback=r"""Photochemical \(4n+2\) closures are conrotatory. Thermally, the (E,Z) arrangement closes disrotatorily to the trans isomer; with conrotatory motion the stereochemical outcome is reversed, giving the cis isomer.

A cyclobutene would come from a diene, and photochemical closure of a triene is allowed (just with the opposite rotation sense from thermal).""",
      second="rule_theory", diff="challenge"),

    # ---------------- pattern_recognition ----------------
    Q(CC, "pattern_recognition", "sigmatropic-label-3-3",
      stem=r"""A 1,5-diene isomerizes by a concerted reorganization in which a \(\sigma\) bond between atoms 3 and 3' of two allyl fragments is replaced by a new \(\sigma\) bond between atoms 1 and 1'. How is this pericyclic reaction classified?""",
      answer=r"""A [3,3] sigmatropic rearrangement (the Cope rearrangement, or Claisen when an oxygen is part of the array)""",
      wrong=[
          r"""A [1,5] sigmatropic hydrogen shift""",
          r"""A [4+2] cycloaddition""",
          r"""A \(4\pi\) electrocyclic reaction""",
      ],
      hints=[
          "In sigmatropic notation [i,j], the numbers say how far each end of the migrating \\(\\sigma\\) bond has moved, counted from the original bond.",
          "Here the \\(\\sigma\\) bond ends up three atoms away from where it began at each end.",
      ],
      feedback=r"""Each end of the breaking \(\sigma\) bond moves three atoms along its allyl fragment, so the shift is [3,3]. The all-carbon case is the Cope rearrangement, and the allyl vinyl ether case (oxygen in the array) is the Claisen.

A [1,5] H shift moves one end by one atom and the other by five, a [4+2] cycloaddition joins two separate molecules, and an electrocyclic reaction forms a ring from a single polyene.""",
      diff="intro"),
    Q(EG, "pattern_recognition", "diels-alder-signature",
      stem=r"""Which pericyclic reaction class converts a 1,3-diene and an alkene into a cyclohexene in one concerted step?""",
      answer=r"""A [4+2] cycloaddition (the Diels-Alder reaction)""",
      wrong=[
          r"""A [2+2] thermal cycloaddition""",
          r"""A [3,3] sigmatropic rearrangement""",
          r"""A \(6\pi\) electrocyclic ring closure""",
      ],
      hints=[
          "Count the electrons contributed by each reacting partner: 4 from the diene and 2 from the alkene.",
          "The product is a new six-membered ring built from two separate molecules.",
      ],
      feedback=r"""A diene (4 \(\pi\) electrons) plus a dienophile (2 \(\pi\) electrons) combine in a [4+2] cycloaddition to give a cyclohexene. The thermal suprafacial [4+2] is allowed (6 electrons); a thermal [2+2] is forbidden.

A [3,3] shift and an electrocyclic closure are intramolecular reactions of a single molecule.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(EC, "synthesis_strategist", "trans-dimethylcyclohexadiene-retro",
      stem=r"""Retrosynthesis: the target is trans-5,6-dimethylcyclohexa-1,3-diene, which can be made by an electrocyclic closure of an octa-2,4,6-triene. Which triene and conditions give it?""",
      answer=r"""(2E,4Z,6Z)-Octa-2,4,6-triene, heated (thermal, disrotatory)""",
      wrong=[
          r"""(2E,4Z,6E)-Octa-2,4,6-triene, heated""",
          r"""(2E,4Z,6Z)-Octa-2,4,6-triene, irradiated with light""",
          r"""(2E,4E,6E)-Octa-2,4,6-triene, heated""",
      ],
      hints=[
          "Work backward: which mode of closure (disrotatory thermal or conrotatory photochemical) gives the trans product from which triene geometry?",
          "A triene with a trans (E) central double bond cannot close to a six-membered ring.",
      ],
      feedback=r"""For a thermal (disrotatory) 6\(\pi\) closure, an E,Z,E triene gives the cis isomer, whereas an E,Z,Z triene gives the trans isomer. Photochemical closure of the E,Z,Z triene (conrotatory) would instead give the cis isomer.

The (2E,4E,6E) triene has a trans central double bond, which cannot be incorporated into a six-membered ring, so it cannot close.""",
      second="rule_theory", diff="challenge"),
    Q(CC, "synthesis_strategist", "o-allylphenol-route",
      stem=r"""Retrosynthesis: the target is 2-allylphenol, starting from phenol. Direct Friedel-Crafts allylation gives mixtures. Which route uses a Claisen rearrangement in a clean, two-step sequence?""",
      answer=r"""Phenol with \(\ce{NaOH}\) and allyl bromide to make allyl phenyl ether, then heat the ether to about 200 \(^\circ\text{C}\).""",
      wrong=[
          r"""Phenol with allyl bromide and \(\ce{AlCl3}\), then \(\ce{H2O}\)""",
          r"""Phenol with \(\ce{NaOH}\) and allyl bromide, then irradiation with light at room temperature""",
          r"""Phenol with allyl alcohol and a strong acid, then heat to reflux in water""",
      ],
      hints=[
          "The Claisen precursor is an allyl aryl ether. How would you build the \\(\\ce{C-O}\\) bond from phenol?",
          "A [3,3] sigmatropic shift needs heat; it is a thermal reaction.",
      ],
      feedback=r"""A Williamson ether synthesis (phenoxide + allyl bromide) gives allyl phenyl ether. Heating it triggers the aromatic Claisen rearrangement: the allyl group migrates to the ortho carbon (giving a dienone), which tautomerizes to 2-allylphenol.

Friedel-Crafts conditions would give mixtures of ortho/para and polyallylated products, the Claisen is thermal and not photochemical, and acid with allyl alcohol gives complex ether/alkylation mixtures.""",
      second="scaffolded_steps", diff="core"),

    # ---------------- rule_theory ----------------
    Q(CC, "rule_theory", "thermal-sigmatropic-allowed",
      stem=r"""Applying the Woodward-Hoffmann rules to suprafacial thermal sigmatropic shifts, which pair of rearrangements is allowed?""",
      answer=r"""A [1,5] hydrogen shift and a [3,3] shift, because each involves 6 electrons (\(4n+2\)) in the cyclic transition state.""",
      wrong=[
          r"""A [1,3] hydrogen shift and a [3,3] shift, because both involve an odd number of atoms.""",
          r"""A [1,3] hydrogen shift and a [1,5] hydrogen shift, because both involve a hydrogen atom.""",
          r"""A [3,3] shift only, because [1,5] shifts have never been observed.""",
      ],
      hints=[
          "Count the electrons in each transition state: a [1,5] H shift involves two \\(\\pi\\) bonds plus the migrating \\(\\sigma\\) bond; a [1,3] shift involves one \\(\\pi\\) bond plus the \\(\\sigma\\) bond.",
          "Thermal suprafacial reactions are allowed with \\(4n+2\\) electrons.",
      ],
      feedback=r"""A thermal suprafacial pericyclic reaction is allowed when the number of electrons in the cyclic array is \(4n+2\). A [1,5] shift has 6 electrons (two \(\pi\) bonds and one \(\sigma\) bond) and a [3,3] shift has 6, so both are allowed. A [1,3] suprafacial H shift has 4 electrons and is forbidden thermally (it is allowed photochemically).

[1,5] hydrogen shifts are well documented, for example in cyclopentadienes.""",
      diff="core"),
    Q(EG, "rule_theory", "diels-alder-fmo-gap",
      stem=r"""In the Diels-Alder reaction of butadiene with acrolein (\(\ce{CH2=CH-CHO}\)), which frontier-orbital interaction dominates, and why does the electron-withdrawing group on the dienophile speed up the reaction?""",
      answer=r"""The HOMO of the diene overlaps with the LUMO of the dienophile; the aldehyde lowers the energy of the dienophile's LUMO, shrinking the HOMO-LUMO gap.""",
      wrong=[
          r"""The LUMO of the diene overlaps with the HOMO of the dienophile; the aldehyde raises the dienophile's HOMO.""",
          r"""The HOMO of the diene overlaps with the HOMO of the dienophile, giving a net stabilization.""",
          r"""The LUMO of the diene overlaps with the LUMO of the dienophile, since both are electron-poor.""",
      ],
      hints=[
          "Electrons flow from a filled orbital to an empty one. Which orbital of the electron-rich diene is filled, and which orbital of the dienophile is empty?",
          "A smaller energy gap between the interacting orbitals gives a larger stabilization.",
      ],
      feedback=r"""The interaction between a filled and an empty orbital stabilizes the transition state, and a small energy gap makes it stronger. In the normal electron-demand Diels-Alder reaction, the diene HOMO interacts with the dienophile LUMO. A conjugated electron-withdrawing group (CHO) lowers the dienophile's LUMO, shrinking the gap and speeding the reaction.

Interaction of two filled orbitals is net repulsive, and the diene is not the electron-poor partner here.""",
      diff="challenge"),

    # ---------------- exam_application ----------------
    Q(EG, "exam_application", "claisen-then-hydrogenate",
      stem=r"""Phenol is carried through this sequence:

1. \(\ce{NaOH}\), then \(\ce{CH2=CHCH2Br}\)
2. Heat, about 200 \(^\circ\text{C}\)
3. \(\ce{H2}\) (1 equivalent), Pd/C, room temperature

What is the final product?""",
      answer=r"""2-Propylphenol""",
      wrong=[
          r"""2-Allylphenol""",
          r"""Propyl phenyl ether""",
          r"""2-Propylcyclohexanol""",
      ],
      hints=[
          "Name the intermediates: an allyl ether, then the Claisen product after tautomerization.",
          "Step 3 uses one equivalent of hydrogen at room temperature with Pd/C. What does that reduce, and what does it leave alone?",
      ],
      feedback=r"""Step 1 forms allyl phenyl ether, step 2 is the aromatic Claisen rearrangement to 2-allylphenol (after tautomerization of the dienone), and step 3 hydrogenates the alkene of the allyl group to a propyl group. The aromatic ring is not reduced under these mild conditions.

2-Allylphenol is the intermediate, propyl phenyl ether would require different connectivity, and ring reduction needs forcing conditions.""",
      second="synthesis_strategist", diff="challenge"),
    Q(CC, "exam_application", "cope-then-hydrogenate-trick",
      stem=r"""meso-3,4-Dimethylhexa-1,5-diene is heated, and the product is then hydrogenated with excess \(\ce{H2}\) over Pd/C. What is the final product?""",
      answer=r"""Octane""",
      wrong=[
          r"""3,4-Dimethylhexane""",
          r"""(2E,6Z)-Octa-2,6-diene""",
          r"""2,5-Dimethylhexane""",
      ],
      hints=[
          "Step 1 is a Cope rearrangement, which changes which carbons are bonded. Write the skeleton of the product before hydrogenating it.",
          "After excess hydrogenation, only the carbon skeleton remains. What skeleton does the Cope product have?",
      ],
      feedback=r"""The Cope rearrangement gives octa-2,6-diene, an unbranched eight-carbon chain with two C=C bonds. Excess \(\ce{H2}\)/Pd saturates both, giving octane regardless of E/Z geometry. Hydrogenating the starting diene without the Cope step would have given the branched 3,4-dimethylhexane, which is why the order of the steps matters.

The diene is the intermediate, and 2,5-dimethylhexane has a skeleton that neither the diene nor its Cope product has.""",
      second="pattern_recognition", diff="challenge"),
]
