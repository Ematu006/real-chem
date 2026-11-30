"""Unit 2: Alpha Carbon Chemistry."""

from .dsl import maker

Q = maker(2)
AL = "bank_aldol"
CL = "bank_claisen"
CM = "bank_condensation_mech"
ET = "bank_enols_tautomers"
HA = "bank_halogenation_alkylation"
MI = "bank_michael"
EG = "bank_exam1_general"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(AL, "visual_spatial", "heptanedione-ring-size",
      stem=r"""Draw heptane-2,6-dione, \(\ce{CH3C(=O)CH2CH2CH2C(=O)CH3}\), and number the chain C1 to C7. In base, the C1 enolate attacks the C6 carbonyl carbon intramolecularly, and the aldol product then dehydrates. Counting the atoms in the new ring, what is the final product?""",
      answer=r"""3-Methylcyclohex-2-en-1-one, from a six-membered ring (C1 through C6).""",
      wrong=[
          r"""3-Methylcyclopent-2-en-1-one, from a five-membered ring.""",
          r"""3-Methylcyclohept-2-en-1-one, from a seven-membered ring.""",
          r"""2-Methylcyclobutanone, from a four-membered ring made by attack of C3 on C6.""",
      ],
      hints=[
          "Number the ring atoms as the new C1-C6 bond closes. Which atoms are in the ring: C1, C2, ..., up to C6?",
          "After dehydration, the new C=C is conjugated with the remaining ketone, and the former C6 carries the methyl group.",
      ],
      feedback=r"""The enolate carbon C1 bonds to C6, so the ring contains C1, C2, C3, C4, C5 and C6: six atoms. Dehydration forms a double bond between C1 and C6, conjugated with the C2 ketone. Renumbering the ring from the carbonyl gives 3-methylcyclohex-2-en-1-one.

A five-membered ring would come from hexane-2,5-dione, and a four-membered ring (attack from C3 on C6) is strained and kinetically disfavored.""",
      diff="core"),
    Q(ET, "visual_spatial", "which-ketone-racemizes",
      stem=r"""Each of the following ketones is enantiomerically pure, and each is stirred with catalytic \(\ce{NaOH}\) in water. Which one racemizes?""",
      answer=r"""(R)-2-Methylcyclohexanone, because its stereocenter is a carbon alpha to C=O that bears a hydrogen.""",
      wrong=[
          r"""(R)-3-Methylcyclohexanone, because its stereocenter is beta to the carbonyl.""",
          r"""(R)-2-Ethyl-2-methylcyclohexanone, because the alpha carbon carries two alkyl groups.""",
          r"""(R)-3-Methylcyclopentanone, because the ring is smaller and more strained.""",
      ],
      hints=[
          "Racemization requires the stereocenter to become planar. When can a carbon next to a carbonyl become trigonal planar?",
          "Check each stereocenter: is it alpha to the C=O, and does it have an alpha hydrogen to lose?",
      ],
      feedback=r"""Base removes an alpha hydrogen to form a planar enolate, and reprotonation can occur from either face. That only erases a stereocenter that is the alpha carbon and carries a hydrogen, which is true of 2-methylcyclohexanone.

The stereocenters of the 3-methyl ketones are beta carbons, which are not planarized in an enolate. The quaternary alpha carbon in 2-ethyl-2-methylcyclohexanone has no alpha hydrogen, so it cannot enolize toward that carbon.""",
      diff="core"),

    # ---------------- arrow_mechanism ----------------
    Q(AL, "arrow_mechanism", "base-aldol-cc-bond",
      stem=r"""In the base-catalyzed aldol addition of acetaldehyde, hydroxide has already converted one molecule to its enolate, \(\ce{CH2=CH-O^-}\). Which curved-arrow step forms the new carbon-carbon bond?""",
      answer=r"""The enolate's \(\pi\) electrons (the C=C, from the alpha carbon) attack the carbonyl carbon of a second acetaldehyde, pushing the C=O \(\pi\) electrons onto oxygen to give an alkoxide.""",
      wrong=[
          r"""A lone pair on the enolate oxygen attacks the carbonyl carbon of the second acetaldehyde, forming a C-O bond and an acetal-type product.""",
          r"""Hydroxide attacks the carbonyl carbon of the second acetaldehyde, and the enolate acts only as a leaving group.""",
          r"""The enolate's C=C attacks the oxygen of the second acetaldehyde, forming an O-C bond to the alpha carbon.""",
      ],
      hints=[
          "The enolate is the nucleophile and the second aldehyde is the electrophile. Which atom of the enolate carries the nucleophilic character in an aldol reaction?",
          "Start the arrow at the C=C of the enolate and end it on the carbonyl carbon of the second aldehyde. Where does the carbonyl electron pair go?",
      ],
      feedback=r"""An enolate is ambident, but in aldol additions it reacts through carbon. The arrow starts at the C=C \(\pi\) electrons and ends at the electrophilic carbonyl carbon; the C=O \(\pi\) pair is pushed onto oxygen, giving an alkoxide that is protonated to the \(\beta\)-hydroxyaldehyde.

O-attack gives an unstable enol ether product and is reversible, hydroxide has already done its job by making the enolate, and nucleophiles attack carbonyl carbon, not oxygen.""",
      diff="core"),
    Q(CM, "arrow_mechanism", "e1cb-dehydration",
      stem=r"""Heating the aldol addition product 3-hydroxybutanal with \(\ce{NaOH}\) causes dehydration to crotonaldehyde. Which curved-arrow sequence describes the dehydration step?""",
      answer=r"""Hydroxide removes the alpha hydrogen to form an enolate; the enolate's electrons then reform the C=O while a new C=C forms between the alpha and beta carbons, expelling \(\ce{OH-}\) from the beta carbon (E1cB).""",
      wrong=[
          r"""Hydroxide attacks the beta carbon in an \(S_N2\) step, displacing the original OH, and the new alcohol then eliminates.""",
          r"""The beta OH is protonated first and leaves to form a carbocation, and hydroxide then removes a proton from the alpha carbon (E1).""",
          r"""Hydroxide removes the aldehyde C-H, forming an acyl anion that expels the beta OH.""",
      ],
      hints=[
          "The conditions are basic, and the OH on the beta carbon is a poor leaving group by itself. What makes elimination possible without a carbocation?",
          "Which hydrogen is acidic, and what species forms when it is removed?",
      ],
      feedback=r"""The alpha hydrogen next to the carbonyl is acidic. Deprotonation gives an enolate, which can push electrons out to form the C=C while the poor leaving group \(\ce{OH-}\) departs from the beta carbon. This stepwise elimination through a carbanion is E1cB, and the product is stabilized by conjugation with the C=O.

\(S_N2\) at a beta carbon of this kind is not the route, and an E1 carbocation is not formed in base. The aldehyde C-H is not acidic.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(HA, "worked_example", "acetoacetic-ester-benzyl",
      stem=r"""Worked example: ethyl acetoacetate, \(\ce{CH3COCH2CO2Et}\), is treated with \(\ce{NaOEt}\), then \(\ce{CH3I}\), then \(\ce{H3O+}\) and heat. Step 1: ethoxide forms the stabilized enolate at the carbon between the two carbonyls. Step 2: \(S_N2\) alkylation puts a methyl group on that carbon. Step 3: hydrolysis of the ester and loss of \(\ce{CO2}\) from the \(\beta\)-keto acid leaves \(\ce{CH3COCH2CH3}\), butan-2-one.

Apply the same steps with benzyl bromide, \(\ce{PhCH2Br}\), in place of \(\ce{CH3I}\). What is the final product?""",
      answer=r"""4-Phenylbutan-2-one, \(\ce{CH3COCH2CH2Ph}\)""",
      wrong=[
          r"""1-Phenylpropan-2-one, \(\ce{CH3COCH2Ph}\)""",
          r"""3-Phenylbutan-2-one, \(\ce{CH3COCH(CH3)Ph}\)""",
          r"""5-Phenylpentan-2-one, \(\ce{CH3COCH2CH2CH2Ph}\)""",
      ],
      hints=[
          "Mirror the worked example: the alkyl group ends up on the carbon that was between the carbonyls, and that carbon keeps one hydrogen after decarboxylation.",
          "Final structure: acetyl group, then \\(\\ce{CH2}\\), then the new alkyl group. Count the carbons in the chain from the carbonyl.",
      ],
      feedback=r"""In the example, the methyl group ended up on the former central carbon, which becomes the \(\ce{CH2}\) next to the ketone after decarboxylation. Replacing methyl by benzyl gives \(\ce{CH3C(=O)CH2CH2Ph}\): the acetyl group, one \(\ce{CH2}\) from the central carbon, and the benzyl \(\ce{CH2Ph}\).

Phenylacetone would need the phenyl directly on the central carbon, 3-phenylbutan-2-one has a methyl branch that nothing supplies, and 5-phenylpentan-2-one is one carbon too long.""",
      diff="core"),
    Q(MI, "worked_example", "michael-malonate-analog",
      stem=r"""Worked example: diethyl malonate and methyl vinyl ketone with catalytic \(\ce{NaOEt}\). Step 1: ethoxide deprotonates the carbon between the two esters. Step 2: that stabilized enolate adds to the beta carbon of the enone (conjugate addition). Step 3: the resulting enolate is protonated. Product: \(\ce{(EtO2C)2CH-CH2CH2-C(=O)CH3}\).

Apply the same steps to ethyl acetoacetate and methyl acrylate, \(\ce{CH2=CHCO2CH3}\). What is the product?""",
      answer=r"""\(\ce{CH3C(=O)CH(CO2Et)CH2CH2CO2CH3}\)""",
      wrong=[
          r"""\(\ce{CH3C(=O)CH(CO2Et)CH(CH3)CO2CH3}\)""",
          r"""\(\ce{CH3C(OCH2CH2CO2CH3)=CHCO2Et}\)""",
          r"""\(\ce{CH3C(=O)CH2CH2CH2CO2CH3}\)""",
      ],
      hints=[
          "In the example, which carbon of the donor attached to which carbon of the acceptor? Reuse that connection.",
          "The acceptor's beta carbon is the terminal \\(\\ce{CH2}\\), not the carbon next to the ester carbonyl.",
      ],
      feedback=r"""Same pattern: the doubly stabilized carbon of ethyl acetoacetate adds to the beta (terminal) carbon of methyl acrylate, and protonation of the ester enolate finishes the reaction, giving \(\ce{CH3C(=O)CH(CO2Et)CH2CH2CO2CH3}\).

Bonding to the alpha carbon of the acrylate would give the branched isomer, which violates conjugate addition. O-alkylation gives an enol ether that is not formed under these conditions, and no hydrolysis or decarboxylation is called for, so the ester group stays.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(CL, "analogy_intuition", "claisen-full-equivalent",
      stem=r"""The Claisen condensation of ethyl acetate requires a full equivalent of \(\ce{NaOEt}\), not a catalytic amount. Which analogy best explains why?""",
      answer=r"""The product is pulled out of the equilibrium like water going down a drain: the \(\beta\)-keto ester (pKa about 11) is far more acidic than ethanol (pKa about 16), so ethoxide deprotonates it irreversibly and consumes the base.""",
      wrong=[
          r"""Ethoxide is consumed because it adds to the ester carbonyl and stays attached, like a key that breaks off in a lock.""",
          r"""Ethoxide is only a catalyst, but a large amount is needed to speed up the slow first step, like adding more fuel to a slow fire.""",
          r"""Ethoxide must be used in excess because it evaporates with the ethanol solvent, which is lost at the reaction temperature.""",
      ],
      hints=[
          "Ask which species in the flask is the most acidic once the product forms, and what happens when base meets it.",
          "A reaction that makes its own acid sink is driven forward, but the sink uses up the base that fills it.",
      ],
      feedback=r"""The condensation itself is only slightly favorable. Its driving force is the last step: the \(\beta\)-keto ester product has an acidic hydrogen between two carbonyls (pKa about 11), and ethoxide (conjugate acid pKa about 16) removes it essentially completely. The stabilized enolate cannot go backwards, so the equilibrium drains forward, and one full equivalent of base is consumed.

Base is not used up by adding to the carbonyl permanently, more base would not speed up a catalytic cycle that is not turning over, and evaporation is not the reason.""",
      diff="core"),
    Q(AL, "analogy_intuition", "ketone-aldol-crowding",
      stem=r"""Acetaldehyde converts well to its aldol addition product, but acetone gives only a few percent of diacetone alcohol at equilibrium. Which intuition explains this?""",
      answer=r"""The ketone product has a crowded tertiary alkoxide carbon bearing two alkyl groups, and ketones start out more stabilized (less electrophilic) than aldehydes, so the equilibrium favors the starting ketone, like fitting two bulky travelers into one narrow seat.""",
      wrong=[
          r"""Ketones cannot form enolates because they have no alpha hydrogens.""",
          r"""The ketone aldol reaction is irreversible, so it stops once the first molecules react and then cannot continue.""",
          r"""Ketones are more electrophilic than aldehydes, so they react with the solvent in preference to acting as the aldol partner.""",
      ],
      hints=[
          "Compare the sterics around the new carbinol carbon in each product. How many carbon groups sit on it?",
          "Also compare how stable the carbonyl you start with is: does an aldehyde or a ketone have more to lose in adding a nucleophile?",
      ],
      feedback=r"""Aldol addition is an equilibrium, and for ketones that equilibrium lies on the side of starting material. Alkyl groups stabilize the ketone C=O and also crowd the product's quaternary carbinol center, both of which disfavor addition.

Ketones such as acetone do have alpha hydrogens and form enolates; the reaction is reversible rather than irreversible; and ketones are less, not more, electrophilic than aldehydes. Aldol condensations of ketones succeed by removing the equilibrium problem, for example by dehydration.""",
      diff="core"),

    # ---------------- error_spotter ----------------
    Q(AL, "error_spotter", "benzaldehyde-enolate-error",
      stem=r"""A student proposes a crossed aldol between benzaldehyde and acetaldehyde in which benzaldehyde is deprotonated to its enolate, which then attacks acetaldehyde. What is wrong with this mechanism?""",
      answer=r"""Benzaldehyde has no alpha hydrogens, so it cannot form an enolate. Acetaldehyde supplies the enolate and benzaldehyde is the electrophile; dehydration then gives cinnamaldehyde.""",
      wrong=[
          r"""Nothing is wrong, since aromatic aldehydes enolize at the ring carbon next to the carbonyl.""",
          r"""Benzaldehyde does enolize, but the acetaldehyde should be added first to avoid self-condensation, so only the order of addition is wrong.""",
          r"""The reaction cannot occur, since two different aldehydes can never react in an aldol reaction.""",
      ],
      hints=[
          "Which hydrogens would a carbonyl compound lose to form an enolate? Count them on benzaldehyde.",
          "Assign roles: which partner can be the nucleophile, and which is left as the electrophile?",
      ],
      feedback=r"""An enolate forms by removing a hydrogen on the carbon alpha to the carbonyl. Benzaldehyde's alpha carbon is a ring carbon with no removable \(sp^3\) hydrogen, so it cannot be the nucleophile; it is an ideal electrophile because it cannot self-condense.

Acetaldehyde forms the enolate and attacks benzaldehyde, and dehydration gives conjugated cinnamaldehyde. Crossed aldols of two different aldehydes do work when one partner lacks alpha hydrogens.""",
      diff="core"),
    Q(HA, "error_spotter", "aryl-halide-malonate-error",
      stem=r"""A student wants phenylacetic acid, \(\ce{PhCH2CO2H}\), and plans a malonic ester synthesis: deprotonate diethyl malonate with \(\ce{NaOEt}\), react with bromobenzene, then hydrolyze and heat. What is the flaw?""",
      answer=r"""Aryl halides do not undergo \(S_N2\) displacement: the electrophilic carbon is \(sp^2\) in a ring, so back-side attack is impossible. The malonate enolate will not form the \(\ce{C(aryl)-C}\) bond this way.""",
      wrong=[
          r"""Diethyl malonate is not acidic enough to be deprotonated by ethoxide.""",
          r"""Malonic acids cannot lose \(\ce{CO2}\) on heating, so the final decarboxylation will not work.""",
          r"""Ethoxide would add to bromobenzene faster than the malonate enolate, giving phenetole, so the bromide must be replaced by an iodide.""",
      ],
      hints=[
          "Focus on the alkylation step: what mechanism does the enolate use to attack the alkyl halide, and can it work at an aryl carbon?",
          "Ask what alkyl halide would give \\(\\ce{PhCH2-}\\) attached to the malonate carbon.",
      ],
      feedback=r"""Enolate alkylation is an \(S_N2\) reaction. The carbon of an aryl halide is \(sp^2\) and sits in a planar ring, so the nucleophile cannot approach from the back and the \(\pi\) system repels it. Alkylating malonate with benzyl bromide would instead give 3-phenylpropanoic acid, because the new bond forms to the benzylic \(\ce{CH2}\), not to the ring.

Phenylacetic acid is better made from benzyl bromide and \(\ce{NaCN}\), then hydrolysis, or from benzylmagnesium bromide and \(\ce{CO2}\).

Ethoxide easily deprotonates malonate (pKa about 13), and substituted malonic acids decarboxylate readily through a cyclic transition state.""",
      diff="challenge"),

    # ---------------- scaffolded_steps ----------------
    Q(CM, "scaffolded_steps", "hexanedione-steps",
      stem=r"""Work through the base-promoted intramolecular aldol condensation of hexane-2,5-dione, \(\ce{CH3C(=O)CH2CH2C(=O)CH3}\).

Step 1: hydroxide removes a hydrogen from the \(\ce{CH3}\) of one acetyl group to give an enolate.
Step 2: that enolate carbon attacks the other carbonyl carbon, closing a ring.
Step 3: the tertiary alkoxide is protonated.
Step 4: heating with base eliminates water.
What is the final product?""",
      answer=r"""3-Methylcyclopent-2-en-1-one""",
      wrong=[
          r"""3-Methylcyclohex-2-en-1-one""",
          r"""Cyclopentane-1,3-dione""",
          r"""4-Hydroxy-4-methylcyclopentan-1-one, the product that has not lost water.""",
      ],
      hints=[
          "Count the atoms in the ring in step 2: enolate carbon, the first carbonyl carbon, the two \\(\\ce{CH2}\\) carbons, and the second carbonyl carbon.",
          "Step 4 is an E1cB dehydration that forms a C=C conjugated with the remaining ketone.",
      ],
      feedback=r"""The ring contains five atoms (the enolate carbon, \(\ce{C=O}\), two \(\ce{CH2}\), and the attacked carbonyl carbon), which is a favorable five-membered ring. Dehydration puts the C=C between the enolate carbon and the former carbonyl carbon, which now bears the methyl group, in conjugation with the ketone: 3-methylcyclopent-2-en-1-one.

A six-membered ring would need an extra carbon. The hydroxy ketone is the intermediate before step 4, and cyclopentane-1,3-dione would require a different oxidation state.""",
      second="visual_spatial", diff="core"),
    Q(MI, "scaffolded_steps", "robinson-ring-closing-step",
      stem=r"""Follow the first stage of a Robinson annulation. Step 1: 2-methylcyclohexane-1,3-dione is deprotonated, and the stabilized enolate adds to methyl vinyl ketone (Michael addition). The product is 2-methyl-2-(3-oxobutyl)cyclohexane-1,3-dione, a triketone.

Step 2 is an intramolecular aldol. Which description of the ring-forming bond is correct?""",
      answer=r"""The enolate formed at the terminal \(\ce{CH3}\) of the side-chain methyl ketone attacks one of the ring carbonyl carbons, closing a new six-membered ring.""",
      wrong=[
          r"""The enolate formed at the \(\ce{CH2}\) next to the side-chain ketone attacks a ring carbonyl carbon, closing a four-membered ring.""",
          r"""The quaternary ring carbon is deprotonated, and the carbanion attacks the side-chain ketone.""",
          r"""A second Michael addition occurs between the ring and the side chain.""",
      ],
      hints=[
          "Which carbon of the side chain could enolize and also reach a ring carbonyl to make a ring of reasonable size? Count atoms.",
          "The quaternary ring carbon has no hydrogen, so it cannot be the nucleophile.",
      ],
      feedback=r"""The terminal methyl enolate carbon, the side-chain C=O carbon, the two side-chain \(\ce{CH2}\) groups, the quaternary ring carbon and the attacked ring carbonyl carbon make six ring atoms, so the new ring is six-membered. Dehydration afterwards gives the fused enone (the Wieland-Miescher ketone).

The alternative enolate would give a strained four-membered ring. The quaternary carbon has no alpha hydrogen, and the starting enone has already been consumed in the first Michael step.""",
      second="synthesis_strategist", diff="challenge"),

    # ---------------- pattern_recognition ----------------
    Q(HA, "pattern_recognition", "malonic-ester-pattern",
      stem=r"""Diethyl malonate is treated sequentially with \(\ce{NaOEt}\), a primary alkyl bromide \(\ce{RBr}\), and then \(\ce{H3O+}\) with heat. Which general product class does this reagent pattern produce?""",
      answer=r"""A substituted acetic acid, \(\ce{RCH2CO2H}\)""",
      wrong=[
          r"""A methyl ketone, \(\ce{RCH2COCH3}\)""",
          r"""A malonic acid retained as the diacid, \(\ce{RCH(CO2H)2}\)""",
          r"""A secondary alcohol, \(\ce{RCH(OH)CH3}\)""",
      ],
      hints=[
          "Identify the pattern: base, alkyl halide, then acid and heat to hydrolyze the esters. What happens to a substituted malonic acid on heating?",
          "Compare with acetoacetic ester: it gives a ketone because of its acetyl group. What does malonic ester carry instead?",
      ],
      feedback=r"""Pattern: malonic ester + base + RX + \(\ce{H3O+}\), heat gives \(\ce{RCH2CO2H}\). The ester groups are hydrolyzed to a substituted malonic acid, which loses \(\ce{CO2}\) through a cyclic transition state to leave a carboxylic acid with R attached to the alpha carbon.

A methyl ketone is the signature of acetoacetic ester, a substituted malonic acid decarboxylates on heating, and no reduction step is present to make an alcohol.""",
      diff="intro"),
    Q(CM, "pattern_recognition", "knoevenagel-signature",
      stem=r"""Benzaldehyde and diethyl malonate are heated with catalytic piperidine, with removal of water. Which reaction type and product fit this reagent pattern?""",
      answer=r"""Knoevenagel condensation, giving diethyl benzylidenemalonate, \(\ce{PhCH=C(CO2Et)2}\)""",
      wrong=[
          r"""Claisen condensation, giving a \(\beta\)-keto ester""",
          r"""Michael addition, giving a 1,5-dicarbonyl adduct""",
          r"""Simple aldol addition, retaining the OH group as \(\ce{PhCH(OH)CH(CO2Et)2}\)""",
      ],
      hints=[
          "The pattern is an aldehyde, an active methylene compound and an amine base. Is water lost or kept?",
          "Which partner lacks alpha hydrogens, and which acts as the enolate-like nucleophile?",
      ],
      feedback=r"""An aldehyde plus a doubly activated \(\ce{CH2}\) compound and an amine base is the Knoevenagel signature. The malonate carbon adds to the aldehyde, and the resulting hydroxy compound loses water readily because the new C=C is conjugated with the aryl group and both esters.

A Claisen condensation needs two ester molecules, a Michael reaction requires an alkene acceptor, and a simple aldol product would not survive heating with removal of water.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(MI, "synthesis_strategist", "michael-retro-dione",
      stem=r"""Retrosynthesis: the target is 2-methyl-2-(3-oxobutyl)cyclohexane-1,3-dione. Disconnecting the bond from the quaternary ring carbon to the side chain, which pair of starting materials builds it in a single step with base catalysis?""",
      answer=r"""2-Methylcyclohexane-1,3-dione and methyl vinyl ketone (Michael addition)""",
      wrong=[
          r"""Cyclohexane-1,3-dione and methyl vinyl ketone, with no methylation step at all""",
          r"""2-Methylcyclohexane-1,3-dione and acrolein""",
          r"""2-Methylcyclohexanone and methyl vinyl ketone""",
      ],
      hints=[
          "The quaternary carbon is the nucleophilic carbon (between two carbonyls). What electrophile supplies the \\(\\ce{CH2CH2C(=O)CH3}\\) chain?",
          "Check that your pieces keep both ring carbonyls and the methyl group.",
      ],
      feedback=r"""The quaternary carbon is flanked by two carbonyls, so it comes from a stabilized enolate; the 3-oxobutyl chain is the conjugate addition fragment of methyl vinyl ketone. The disconnection therefore gives 2-methylcyclohexane-1,3-dione plus methyl vinyl ketone.

Without the methyl group the product would be missing a substituent; acrolein would install an aldehyde chain, and 2-methylcyclohexanone would give a monoketone lacking the second ring carbonyl.""",
      second="pattern_recognition", diff="core"),
    Q(CL, "synthesis_strategist", "dieckmann-retro",
      stem=r"""Retrosynthesis: the target is ethyl 2-oxocyclohexane-1-carboxylate, a six-membered \(\beta\)-keto ester. Which diester should be treated with \(\ce{NaOEt}\) (Dieckmann condensation) to make it?""",
      answer=r"""Diethyl heptanedioate (diethyl pimelate), \(\ce{EtO2C(CH2)5CO2Et}\)""",
      wrong=[
          r"""Diethyl hexanedioate (diethyl adipate), \(\ce{EtO2C(CH2)4CO2Et}\)""",
          r"""Diethyl pentanedioate (diethyl glutarate), \(\ce{EtO2C(CH2)3CO2Et}\)""",
          r"""Diethyl octanedioate (diethyl suberate), \(\ce{EtO2C(CH2)6CO2Et}\)""",
      ],
      hints=[
          "In the Dieckmann product, the ring contains the alpha carbon, the carbon chain between the esters, and the carbon of the ester that was attacked.",
          "Count: a six-membered ring needs six carbons in the ring, including both carbonyl carbons' attachment points.",
      ],
      feedback=r"""The enolate carbon (alpha to one ester) attacks the carbonyl carbon of the other ester. The ring then contains the alpha carbon, the intervening \(\ce{CH2}\) groups, and the attacked carbonyl carbon. With the pimelate (seven carbons, five \(\ce{CH2}\)), the ring has 1 + 4 + 1 = six atoms, giving the six-membered \(\beta\)-keto ester.

The adipate gives a five-membered ring, the glutarate would need a strained four-membered ring, and the suberate would give a seven-membered ring.""",
      diff="challenge"),

    # ---------------- rule_theory ----------------
    Q(ET, "rule_theory", "dicarbonyl-acidity-rule",
      stem=r"""Approximate pKa values of carbon acids: acetone 19, ethyl acetate 25, pentane-2,4-dione 9, diethyl malonate 13. Which principle accounts for pentane-2,4-dione being the most acidic?""",
      answer=r"""Its conjugate base is stabilized by delocalizing the negative charge onto two ketone oxygens, and a ketone carbonyl stabilizes a carbanion better than an ester carbonyl does.""",
      wrong=[
          r"""A 1,3-dicarbonyl has more hydrogens than a monocarbonyl, so the pKa is lower in proportion to the hydrogen count.""",
          r"""The ester oxygen in diethyl malonate is electron withdrawing and acidifying, which is why it is the most acidic of the four compounds.""",
          r"""Ketones are acidic at the carbonyl carbon, which is why the dione is most acidic.""",
      ],
      hints=[
          "Acidity is set by the stability of the conjugate base. Draw the resonance forms of the pentane-2,4-dione enolate.",
          "Compare a ketone with an ester as an acceptor: in an ester, the OR oxygen donates into the carbonyl and competes with the carbanion.",
      ],
      feedback=r"""The enolate of a 1,3-diketone delocalizes charge over two carbonyl oxygens. Esters are weaker acceptors than ketones because the OR oxygen donates electron density into its own C=O, so diethyl malonate (pKa 13) is less acidic than pentane-2,4-dione (pKa 9), and a single ester (25) is the least acidic.

Acidity is not proportional to the number of hydrogens, and the acidic hydrogens in these compounds are on the alpha carbon, not on the carbonyl carbon.""",
      diff="core"),
    Q(HA, "rule_theory", "kinetic-vs-thermodynamic-enolate",
      stem=r"""2-Methylcyclohexanone can form two different enolates. Which conditions, followed by \(\ce{CH3I}\), deliver 2,6-dimethylcyclohexanone as the major product?""",
      answer=r"""LDA in THF at \(-78\,^\circ\text{C}\) (kinetic control: fast, irreversible removal of the more accessible proton)""",
      wrong=[
          r"""\(\ce{NaOEt}\) in ethanol at room temperature (thermodynamic control: equilibrating, favors the more substituted enolate)""",
          r"""Catalytic \(\ce{H3O+}\), then \(\ce{CH3I}\), because the enol is a good \(S_N2\) nucleophile""",
          r"""\(\ce{CH3MgBr}\), then \(\ce{CH3I}\), because the Grignard reagent forms the enolate""",
      ],
      hints=[
          "2,6-Dimethyl means the new methyl goes on the less substituted alpha carbon. Which enolate is that, kinetic or thermodynamic?",
          "A bulky, strong, non-nucleophilic base used cold and irreversibly gives the kinetic enolate. An alkoxide in alcohol allows equilibration.",
      ],
      feedback=r"""Rule: kinetic enolate = less substituted, formed fast and irreversibly with a bulky strong base at low temperature (LDA, \(-78\,^\circ\text{C}\)). Thermodynamic enolate = more substituted and more stable, formed under equilibrating conditions such as \(\ce{NaOEt}\)/\(\ce{EtOH}\). Alkylating the kinetic enolate with methyl iodide places the second methyl on C6, giving 2,6-dimethylcyclohexanone.

The alkoxide conditions would favor 2,2-dimethylcyclohexanone, enols are too weakly nucleophilic toward \(\ce{CH3I}\), and a Grignard reagent would add to the C=O.""",
      diff="challenge"),

    # ---------------- exam_application ----------------
    Q(EG, "exam_application", "enamine-michael-sequence",
      stem=r"""Cyclohexanone is subjected to this three-step sequence:

1. Pyrrolidine, cat. \(\ce{TsOH}\), toluene, remove water
2. Methyl acrylate, \(\ce{CH2=CHCO2CH3}\) (1 equivalent)
3. \(\ce{H3O+}\), mild workup

What is the final organic product?""",
      answer=r"""Methyl 3-(2-oxocyclohexyl)propanoate""",
      wrong=[
          r"""Methyl 2-(2-oxocyclohexyl)propanoate""",
          r"""Methyl 3-(3-oxocyclohexyl)propanoate""",
          r"""2-(Cyclohex-1-en-1-yl)cyclohexanone, the aldol dimer""",
      ],
      hints=[
          "Name each stage: step 1 makes an enamine, step 2 is a conjugate addition (Stork), step 3 hydrolyzes the iminium back to a ketone.",
          "The enamine's nucleophilic carbon is the alpha carbon, and it bonds to the beta (terminal) carbon of the acrylate.",
      ],
      feedback=r"""The enamine's beta carbon (the former alpha carbon of the ketone) adds to the terminal carbon of methyl acrylate, and the iminium is hydrolyzed under mild workup to give the ketone. The product is methyl 3-(2-oxocyclohexyl)propanoate, a 1,5-dicarbonyl.

Bonding to the acrylate alpha carbon would give the branched isomer and does not follow the conjugate addition rule. The 3-oxo regiochemistry does not follow from an alpha attack, and the aldol dimer is avoided by using the enamine.""",
      second="pattern_recognition", diff="challenge"),
    Q(AL, "exam_application", "chalcone-three-step",
      stem=r"""Benzaldehyde and acetophenone are carried through this sequence:

1. \(\ce{NaOH}\), \(\ce{EtOH}\), heat
2. \(\ce{H2}\) (1 equivalent), Pd/C
3. \(\ce{NaBH4}\), \(\ce{MeOH}\)

Assume step 2 reduces the C=C bond only. What is the final product?""",
      answer=r"""1,3-Diphenylpropan-1-ol""",
      wrong=[
          r"""1,3-Diphenylpropan-1-one""",
          r"""(E)-1,3-Diphenylprop-2-en-1-ol""",
          r"""1,3-Diphenylpropane""",
      ],
      hints=[
          "Step 1: the enolate of acetophenone attacks benzaldehyde, and dehydration follows. What is the conjugated product called?",
          "After step 2, one functional group remains in the molecule. What does \\(\\ce{NaBH4}\\) do to it?",
      ],
      feedback=r"""Step 1 is a crossed (Claisen-Schmidt) aldol condensation giving chalcone, \(\ce{PhCH=CH-C(=O)Ph}\). Step 2 saturates the C=C to give 1,3-diphenylpropan-1-one. Step 3 reduces the ketone to the secondary alcohol, 1,3-diphenylpropan-1-ol.

The saturated ketone is the intermediate, not the final product. The allylic alcohol would require the alkene to survive, which is excluded by step 2, and \(\ce{NaBH4}\) does not remove oxygen completely.""",
      second="scaffolded_steps", diff="challenge"),
]
