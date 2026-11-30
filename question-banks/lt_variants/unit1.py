"""Unit 1: Carboxylic Acids and Derivatives."""

from .dsl import maker

Q = maker(1)
CA = "bank_carboxylic_acids"
DR = "bank_derivative_reactions"
NM = "bank_nas_mechanism"
NI = "bank_nitriles"
EG = "bank_exam1_general"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(NM, "visual_spatial", "burgi-dunitz-approach",
      stem=r"""Picture methoxide attacking the carbonyl carbon of methyl acetate. The carbonyl carbon and its three substituents lie in one plane. Which description of the attack and of the tetrahedral intermediate is correct?""",
      answer=r"""The nucleophile approaches one face of the planar carbonyl at roughly 107° to the C=O bond, into the \(\pi^*\) lobe, and the carbon becomes \(sp^3\) in the intermediate.""",
      wrong=[
          r"""The nucleophile approaches in the plane of the carbonyl, from the side of the oxygen, and the carbon stays \(sp^2\).""",
          r"""The nucleophile approaches head-on, exactly 180° from the C=O bond, and the carbon becomes \(sp\).""",
          r"""The nucleophile approaches the carbon through the plane of the molecule, edge-on, and the carbon stays trigonal planar.""",
      ],
      hints=[
          "Sketch the carbonyl carbon with its three substituents in the plane of the paper. Where is the empty \\(\\pi^*\\) orbital relative to that plane?",
          "A nucleophile must overlap with the \\(\\pi^*\\) lobe. Lobes sit above and below the plane, and the carbon has four substituents once it has been attacked.",
      ],
      feedback=r"""The \(\pi^*\) orbital of C=O has its lobes above and below the molecular plane, so the nucleophile attacks one face at about 107° (the Bürgi-Dunitz angle). That angle balances good overlap with the \(\pi^*\) lobe against repulsion from the oxygen lone pairs.

Attack converts the trigonal planar \(sp^2\) carbon into a tetrahedral \(sp^3\) carbon with four substituents. In-plane or 180° approaches cannot overlap with the \(\pi^*\) orbital.""",
      diff="intro"),
    Q(CA, "visual_spatial", "acetic-acid-dimer",
      stem=r"""In a nonpolar solvent such as benzene, acetic acid exists mostly as a hydrogen-bonded dimer. Which picture of the dimer is correct?""",
      answer=r"""A cyclic, eight-membered ring: the O-H of each molecule hydrogen bonds to the carbonyl oxygen of the other, giving two O-H···O=C hydrogen bonds.""",
      wrong=[
          r"""Two hydrogen bonds between the two hydroxyl oxygens only (O-H···O-H), leaving both carbonyl oxygens free.""",
          r"""One linear hydrogen bond between the O-H of one molecule and the carbonyl oxygen of the other, giving an open chain end.""",
          r"""An ion pair, a carboxylate anion held to a protonated carboxylic acid by a full ionic bond, with no hydrogen bonds.""",
      ],
      hints=[
          "Draw two acetic acids facing each other, one flipped over. Each has an O-H donor and a C=O acceptor, so how can both be used at once?",
          "Count the atoms around the ring: C, O, H, then across to O, C, O, H and back.",
      ],
      feedback=r"""Each carboxylic acid group has one hydrogen-bond donor (O-H) and one acceptor (C=O). Two molecules can use both pairs at the same time, producing two hydrogen bonds and a cyclic eight-membered arrangement (C, O, H, O, C, O, H, O). This doubling is why carboxylic acids boil higher than alcohols of similar mass.

Hydroxyl-to-hydroxyl bonding leaves the better acceptor, the carbonyl oxygen, unused, and the molecules are not ions in a nonpolar solvent.""",
      diff="intro"),

    # ---------------- arrow_mechanism ----------------
    Q(NM, "arrow_mechanism", "fischer-first-arrow",
      stem=r"""Benzoic acid and methanol react with a catalytic amount of \(\ce{H2SO4}\) to give methyl benzoate. Which curved-arrow event begins the mechanism?""",
      answer=r"""A lone pair on the carbonyl oxygen takes a proton from the acid catalyst, giving a resonance-stabilized protonated carbonyl that is much more electrophilic.""",
      wrong=[
          r"""Methanol is deprotonated by the catalyst to give methoxide, which then attacks the neutral carbonyl carbon.""",
          r"""The O-H bond of the carboxylic acid breaks and hydroxide leaves from the carbonyl carbon, forming an acylium ion directly.""",
          r"""The \(\pi\) bond of the C=O attacks the proton of methanol, so methanol becomes the leaving group before any nucleophile adds.""",
      ],
      hints=[
          "The conditions are acidic and methanol is a weak nucleophile. What must happen to the carbonyl before methanol can add?",
          "Which atom on the acid has the lone pair that picks up a proton most readily, and what does that do to the electrophilicity of carbon?",
      ],
      feedback=r"""Under acid catalysis the first arrow goes from a carbonyl oxygen lone pair to \(\ce{H+}\). The protonated carbonyl has a resonance form with a full positive charge on carbon, so neutral methanol (a weak nucleophile) can add in step 2.

Methoxide cannot exist in meaningful amounts in acid, and hydroxide is a poor leaving group that must first be protonated to leave. The C=O does not attack methanol's proton.""",
      diff="core"),
    Q(DR, "arrow_mechanism", "lah-ester-collapse",
      stem=r"""In the \(\ce{LiAlH4}\) reduction of ethyl acetate, hydride first adds to the carbonyl carbon to give a tetrahedral alkoxide. Which curved-arrow step then converts it toward an aldehyde?""",
      answer=r"""A lone pair on the negatively charged oxygen reforms the C=O \(\pi\) bond while the C-OEt bond breaks, expelling ethoxide and giving acetaldehyde.""",
      wrong=[
          r"""The newly added hydride is expelled again from carbon, which regenerates ethyl acetate.""",
          r"""The C-C bond to the methyl group breaks, expelling a methyl anion to give ethyl formate.""",
          r"""The alkoxide oxygen attacks aluminum and the C=O \(\pi\) bond forms to Al, so the carbon keeps all four substituents.""",
      ],
      hints=[
          "The tetrahedral intermediate has an \\(\\ce{O-}\\) and two possible leaving groups besides the new H. Which leaving group is best?",
          "Think about the reverse of the addition step, but expelling the group that is a better leaving group than hydride.",
      ],
      feedback=r"""The tetrahedral intermediate collapses by pushing a lone pair from \(\ce{O-}\) back onto carbon to reform the C=O bond. Ethoxide is a far better leaving group than hydride or methyl anion, so \(\ce{EtO-}\) leaves and acetaldehyde forms.

Because aldehydes are more reactive than esters, the aldehyde is reduced again immediately by \(\ce{LiAlH4}\), which is why the isolated product is ethanol, not acetaldehyde.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(DR, "worked_example", "ester-two-grignards-analog",
      stem=r"""Worked example: ethyl benzoate, \(\ce{PhCO2Et}\), reacts with excess \(\ce{CH3MgBr}\) and then \(\ce{H3O+}\). Step 1: the Grignard adds and ethoxide leaves, giving the ketone acetophenone. Step 2: the ketone is more reactive than the ester, so a second \(\ce{CH3MgBr}\) adds to it. Step 3: workup protonates the alkoxide. Product: 2-phenylpropan-2-ol, \(\ce{PhC(CH3)2OH}\), with two identical groups from the Grignard.

Apply the same steps to methyl cyclohexanecarboxylate with excess ethylmagnesium bromide, then \(\ce{H3O+}\). What is the product?""",
      answer=r"""3-Cyclohexylpentan-3-ol, a tertiary alcohol carrying two ethyl groups on the carbinol carbon.""",
      wrong=[
          r"""1-Cyclohexylpropan-1-one, the ketone, because the reaction stops after one addition.""",
          r"""Cyclohexylmethanol, because the Grignard acts as a hydride source.""",
          r"""1-Cyclohexylpropan-1-ol, a secondary alcohol containing a single ethyl group.""",
      ],
      hints=[
          "Mirror the worked example: first addition-elimination (lose methoxide), then a second addition to the ketone. What do the ketone's two substituents become?",
          "Count the groups on the final carbinol carbon: the ring from the ester plus two groups from the Grignard.",
      ],
      feedback=r"""Same moves as the analog. First addition-elimination loses \(\ce{MeO-}\) and gives cyclohexyl ethyl ketone. That ketone is more electrophilic than the starting ester, so a second \(\ce{EtMgBr}\) adds immediately and workup gives the tertiary alcohol: cyclohexyl plus two ethyl groups on one carbon, 3-cyclohexylpentan-3-ol.

The ketone cannot be isolated with a Grignard reagent, and the Grignard does not act as a hydride donor.""",
      diff="core"),
    Q(NI, "worked_example", "nitrile-grignard-analog",
      stem=r"""Worked example: propanenitrile, \(\ce{CH3CH2C#N}\), is treated with \(\ce{CH3MgBr}\) and then aqueous acid. Step 1: the carbanion adds once to the nitrile carbon to give an imine salt (\(\ce{CH3CH2C(CH3)=N^-}\) as the magnesium salt). Step 2: the imine salt cannot add a second Grignard because the anionic nitrogen is not electrophilic. Step 3: aqueous acid hydrolyzes the imine to a ketone. Product: butan-2-one.

Apply the same steps to benzonitrile and ethylmagnesium bromide, then \(\ce{H3O+}\). What is the product?""",
      answer=r"""Propiophenone (1-phenylpropan-1-one), \(\ce{PhC(=O)CH2CH3}\).""",
      wrong=[
          r"""3-Phenylpentan-3-ol, from two additions of the Grignard reagent.""",
          r"""Benzoic acid, because acid hydrolysis converts the nitrile carbon to a carboxylic acid.""",
          r"""1-Phenylpropan-1-amine, because the nitrogen stays and the \(\ce{C#N}\) is reduced.""",
      ],
      hints=[
          "Follow the same three steps: one addition, imine salt, hydrolysis. Which atoms end up on the carbonyl carbon?",
          "The nitrile carbon is attached to phenyl already; the Grignard supplies the second carbon substituent.",
      ],
      feedback=r"""Same logic as the analog: one ethyl group adds to the nitrile carbon, the anionic imine salt resists a second attack, and aqueous acid hydrolyzes the \(\ce{C=N}\) to \(\ce{C=O}\). The carbonyl carbon carries the phenyl from the nitrile and the ethyl from the Grignard: propiophenone.

A tertiary alcohol would require two additions, which the imine salt prevents. The nitrile nitrogen is lost as \(\ce{NH4+}\) in the workup; the reagent is not a reducing agent, so no amine forms.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(NM, "analogy_intuition", "saponification-trapdoor",
      stem=r"""Fischer esterification is an equilibrium that must be pushed, but saponification of an ester with \(\ce{NaOH}\) runs essentially to completion. Which analogy best explains the difference?""",
      answer=r"""Saponification ends with a one-way trapdoor: the carboxylic acid product is deprotonated to a stable carboxylate, which is not electrophilic and cannot be attacked by alkoxide to run the reaction backwards.""",
      wrong=[
          r"""Saponification is like a downhill slope with no friction; both reactions have the same final step, but base makes every step faster, so equilibrium no longer applies.""",
          r"""Saponification is irreversible because hydroxide is a better leaving group than methoxide, so the ester can never reform.""",
          r"""Saponification is irreversible because water is removed by the \(\ce{NaOH}\) as it forms, exactly as in a Dean-Stark trap.""",
      ],
      hints=[
          "Think of the last step. After the carboxylic acid forms in basic solution, is anything still able to take a proton from it?",
          "A reaction that ends in a species that cannot go back is like a revolving door that only turns one way.",
      ],
      feedback=r"""Hydroxide adds, alkoxide leaves, and the resulting carboxylic acid (pKa about 5) is immediately deprotonated by alkoxide or hydroxide (conjugate acid pKa about 16). The carboxylate is resonance stabilized and not electrophilic, so the reverse reaction is shut. That deprotonation acts like a trapdoor that removes the product from the equilibrium.

Speeding up the steps does not change where an equilibrium lies, hydroxide is not a better leaving group than methoxide, and no water is being removed.""",
      diff="core"),
    Q(CA, "analogy_intuition", "carboxylate-shared-charge",
      stem=r"""Carboxylic acids (pKa about 5) are about \(10^{11}\) times more acidic than alcohols (pKa about 16). Which intuitive picture explains this?""",
      answer=r"""The carboxylate's negative charge is shared equally between two oxygens by resonance, like two people carrying one heavy load; the alkoxide's charge is stuck on one oxygen.""",
      wrong=[
          r"""The negative charge in a carboxylate is pushed out onto the alkyl group, like a hot potato passed away from oxygen.""",
          r"""The O-H bond in a carboxylic acid is much longer and so is weak, like a bolt stretched thin; bond length alone explains the difference.""",
          r"""A carboxylate has two oxygens, so it can accept two protons and is therefore a stronger base than an alkoxide.""",
      ],
      hints=[
          "Compare what happens to the negative charge after \\(\\ce{H+}\\) leaves in each case: can it spread out in an alkoxide?",
          "Stability of the conjugate base controls acidity. A charge shared over two atoms is lower in energy than a charge on one.",
      ],
      feedback=r"""After deprotonation the carboxylate has two equivalent resonance forms; each oxygen bears half of the negative charge. Delocalization lowers the energy of the conjugate base, which makes the acid stronger. An alkoxide has nowhere to spread its charge, so it is higher in energy and a stronger base.

Alkyl groups donate rather than accept charge, bond length is not the main factor, and a carboxylate is a weaker base than an alkoxide.""",
      diff="intro"),

    # ---------------- error_spotter ----------------
    Q(NM, "error_spotter", "sn2-at-carbonyl-error",
      stem=r"""A student writes the saponification of methyl benzoate as a single concerted step: hydroxide attacks the carbonyl carbon from the back side while methoxide leaves, with no intermediate. What is the error?""",
      answer=r"""The carbonyl carbon is \(sp^2\) and planar; hydroxide adds to it first (addition) to give a tetrahedral intermediate, and only then does methoxide leave (elimination). The mechanism is addition-elimination, not a one-step \(S_N2\).""",
      wrong=[
          r"""The step is correct, but methoxide should leave first to form an acylium ion, so the mechanism is \(S_N1\).""",
          r"""Hydroxide cannot be a nucleophile toward esters, so the reaction really needs an acid catalyst.""",
          r"""Methoxide can never leave from a tetrahedral intermediate, so the actual product is a hemiketal, not a carboxylic acid.""",
      ],
      hints=[
          "Check the geometry of the carbonyl carbon and the orbital a nucleophile must attack. Is a back-side approach available?",
          "Ask whether a tetrahedral intermediate is drawn. What bonds must form and break, and in what order?",
      ],
      feedback=r"""Nucleophilic acyl substitution at an ester proceeds in two stages: the nucleophile adds to the \(\pi^*\) of the C=O (the carbon becomes tetrahedral), then the C=O reforms and the leaving group departs. Back-side \(S_N2\) displacement at a trigonal \(sp^2\) carbon is blocked by the \(\pi\) system.

An acylium \(S_N1\) pathway is not how esters react with base, hydroxide is a fine nucleophile, and methoxide does leave from the intermediate (the final product is the carboxylate).""",
      diff="core"),
    Q(DR, "error_spotter", "gilman-vs-grignard",
      stem=r"""A student states: "An acid chloride gives a ketone with \(\ce{R2CuLi}\) and with \(\ce{RMgBr}\), because both are carbon nucleophiles." Which correction is accurate?""",
      answer=r"""The Gilman reagent is milder and adds only to the acid chloride, so the ketone survives; a Grignard reagent is reactive enough to add again to the ketone, so excess Grignard gives a tertiary alcohol.""",
      wrong=[
          r"""Both reagents give tertiary alcohols, because every organometallic reagent adds twice to an acid chloride.""",
          r"""The Grignard reagent gives the ketone and the Gilman reagent gives the tertiary alcohol, because copper is more reactive than magnesium.""",
          r"""Neither reagent reacts with an acid chloride; both require an ester.""",
      ],
      hints=[
          "Decide what the product is after the first addition. Is it more or less reactive than the reagent can attack?",
          "The key difference is how reactive each carbon nucleophile is toward a ketone.",
      ],
      feedback=r"""Both reagents add to the acid chloride and expel chloride to give a ketone. The difference is what happens next. \(\ce{R2CuLi}\) is a soft, less reactive nucleophile that does not add to the ketone, so the reaction stops at the ketone. \(\ce{RMgBr}\) is strongly nucleophilic and adds to the ketone, and aqueous workup gives a tertiary alcohol.

The reactivity order is the reverse of the incorrect options, and acid chlorides are the most reactive acyl derivatives.""",
      diff="core"),

    # ---------------- scaffolded_steps ----------------
    Q(NI, "scaffolded_steps", "nitrile-acid-hydrolysis-steps",
      stem=r"""Work through the acid hydrolysis of benzonitrile, heated with aqueous \(\ce{H2SO4}\).

Step 1: the nitrogen is protonated, making the nitrile carbon more electrophilic.
Step 2: water attacks the nitrile carbon.
Step 3: proton transfers and tautomerization give benzamide, \(\ce{PhCONH2}\).
Step 4: what happens to the amide under the same hot, aqueous acid, and what is the final organic product?""",
      answer=r"""The amide is protonated and hydrolyzed (water adds, ammonia leaves as \(\ce{NH4+}\)), giving benzoic acid.""",
      wrong=[
          r"""The reaction stops at benzamide, because amides are inert to hot aqueous acid.""",
          r"""The amide is reduced to benzylamine by the aqueous acid.""",
          r"""The amide is dehydrated back to benzonitrile.""",
      ],
      hints=[
          "Amides are the least reactive acyl derivatives, but they are not inert to hot aqueous acid. What does water do to a protonated amide?",
          "Which nitrogen-containing species leaves, and why does it not return in acid?",
      ],
      feedback=r"""With hot aqueous acid, the amide hydrolyzes just like any acyl derivative: carbonyl protonation, water addition, and loss of \(\ce{NH3}\). In acid the ammonia is immediately protonated to \(\ce{NH4+}\), which cannot re-attack, so the reaction is driven to benzoic acid.

No reducing agent is present to give an amine, and dehydration of an amide needs a dehydrating agent such as \(\ce{SOCl2}\) in the absence of water.""",
      second="arrow_mechanism", diff="core"),
    Q(NM, "scaffolded_steps", "anhydride-aniline-steps",
      stem=r"""Follow acetic anhydride reacting with aniline.

Step 1: the lone pair on nitrogen attacks one carbonyl carbon, giving a tetrahedral intermediate.
Step 2: the carbonyl re-forms and one acyl group leaves as a carboxylate.
Step 3: the resulting N-acylammonium loses a proton.
What are the two final products?""",
      answer=r"""N-Phenylacetamide (acetanilide) and acetic acid (as acetate or acetic acid).""",
      wrong=[
          r"""N-Phenylacetamide and acetaldehyde.""",
          r"""Two equivalents of N-phenylacetamide, because both acyl groups transfer to nitrogen.""",
          r"""Phenyl acetate and acetamide, because oxygen ends up attached to the ring.""",
      ],
      hints=[
          "Step 2 tells you which group leaves. What carbon-containing leaving group comes from an anhydride after one acyl group is transferred?",
          "Only one acyl group is transferred to nitrogen; the other leaves with the oxygen that bridged the two carbonyls.",
      ],
      feedback=r"""The bridging oxygen leaves with the second acyl group as acetate, which becomes acetic acid. Nitrogen keeps one acetyl group, giving N-phenylacetamide, and loses a proton to a base. One anhydride yields one amide and one carboxylic acid (a second equivalent of amine is often used to take up that acid).

Acetaldehyde cannot form, a second amide would need a second nitrogen to receive the other acyl group, and aniline reacts through nitrogen, so no ester forms on the ring.""",
      second="arrow_mechanism", diff="core"),

    # ---------------- pattern_recognition ----------------
    Q(DR, "pattern_recognition", "ester-to-aldehyde-reagent",
      stem=r"""Which reagent combination converts ethyl benzoate into benzaldehyde?""",
      answer=r"""DIBAL-H in toluene at \(-78\,^\circ\text{C}\), then \(\ce{H3O+}\) workup""",
      wrong=[
          r"""\(\ce{LiAlH4}\) in ether, then \(\ce{H3O+}\)""",
          r"""\(\ce{NaBH4}\) in methanol, room temperature""",
          r"""\(\ce{H2}\), Pd/C, room temperature""",
      ],
      hints=[
          "Look for the reagent that stops at the aldehyde stage instead of reducing all the way to the alcohol.",
          "Bulky, single-hydride reagents at low temperature stop at the aldehyde.",
      ],
      feedback=r"""Reagent signature: ester to aldehyde means a single hydride delivered by a bulky reagent at low temperature. DIBAL-H at \(-78\,^\circ\text{C}\) forms a stable tetrahedral intermediate that survives until workup, which then collapses to the aldehyde.

\(\ce{LiAlH4}\) reduces esters through the aldehyde all the way to benzyl alcohol. \(\ce{NaBH4}\) does not reduce esters under ordinary conditions. \(\ce{H2}\), Pd/C leaves the ester alone.""",
      diff="intro"),
    Q(NI, "pattern_recognition", "amide-to-nitrile-reagent",
      stem=r"""A primary amide, \(\ce{RCONH2}\), must be converted into the nitrile \(\ce{RC#N}\). Which reagent matches this transformation?""",
      answer=r"""\(\ce{SOCl2}\) with heat (or \(\ce{POCl3}\) or \(\ce{P2O5}\)), a dehydrating agent""",
      wrong=[
          r"""\(\ce{LiAlH4}\), then water, which gives the amine.""",
          r"""\(\ce{Br2}\), \(\ce{NaOH}\), which gives a primary amine with one fewer carbon (Hofmann).""",
          r"""\(\ce{H3O+}\), heat, which gives the carboxylic acid.""",
      ],
      hints=[
          "Compare the formulas: \\(\\ce{RCONH2}\\) to \\(\\ce{RC#N}\\) is a loss of one molecule of water. Which reagents remove water?",
          "Match each reagent to the transformation it signals: reduction, rearrangement, hydrolysis, dehydration.",
      ],
      feedback=r"""Amide to nitrile is a dehydration (\(\ce{-H2O}\)). Reagents such as \(\ce{SOCl2}\), \(\ce{POCl3}\) and \(\ce{P2O5}\) activate the amide oxygen as a leaving group and then eliminate it.

Each wrong option is a real, but different, transformation: \(\ce{LiAlH4}\) reduces amides to amines, \(\ce{Br2}\)/\(\ce{NaOH}\) is the Hofmann rearrangement, and aqueous acid and heat hydrolyze the amide.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(CA, "synthesis_strategist", "cyclohexanecarboxylic-acid-retro",
      stem=r"""Retrosynthesis: the target is cyclohexanecarboxylic acid. Disconnecting the ring-to-\(\ce{CO2H}\) bond gives a cyclohexyl anion synthon and \(\ce{CO2}\). Which forward sequence best matches that disconnection?""",
      answer=r"""Bromocyclohexane + Mg in ether to give cyclohexylmagnesium bromide; add \(\ce{CO2}\) (dry ice), then \(\ce{H3O+}\).""",
      wrong=[
          r"""Bromocyclohexane + \(\ce{NaCN}\), then \(\ce{H3O+}\), heat, because cyanide is a better carbon nucleophile than a Grignard.""",
          r"""Cyclohexanone + HCN, then \(\ce{H3O+}\), heat.""",
          r"""Bromocyclohexane + \(\ce{CO2}\) directly, with no metal, followed by \(\ce{H3O+}\).""",
      ],
      hints=[
          "Which reagent supplies a cyclohexyl carbanion equivalent? Remember that carbon dioxide is the electrophile.",
          "Secondary halides with a basic nucleophile such as cyanide tend to give elimination. Which route avoids \\(S_N2\\)?",
      ],
      feedback=r"""The carbanion synthon is realized as the Grignard reagent from bromocyclohexane; it adds to \(\ce{CO2}\) to make the carboxylate, and acid workup gives the acid with one more carbon.

The cyanide route needs \(S_N2\) at a secondary carbon, where \(E2\) elimination to cyclohexene competes badly. Cyclohexanone plus HCN adds a cyanohydrin and gives a hydroxy acid, which is not the target. Alkyl halides do not react with \(\ce{CO2}\) without a metal.""",
      second="pattern_recognition", diff="core"),
    Q(DR, "synthesis_strategist", "triethylcarbinol-retro",
      stem=r"""Retrosynthesis: 3-ethylpentan-3-ol, \(\ce{(CH3CH2)3COH}\), has three identical ethyl groups on the carbinol carbon. Which one-pot forward synthesis from a carboxylic acid derivative is the most efficient?""",
      answer=r"""Ethyl propanoate treated with at least two equivalents of ethylmagnesium bromide, then \(\ce{H3O+}\).""",
      wrong=[
          r"""Ethyl propanoate with exactly one equivalent of \(\ce{EtMgBr}\), then \(\ce{H3O+}\), which cleanly gives pentan-3-one.""",
          r"""Propanoic acid with \(\ce{EtMgBr}\), then \(\ce{H3O+}\), which gives the tertiary alcohol directly.""",
          r"""Pentan-3-one with \(\ce{NaBH4}\), then \(\ce{H3O+}\).""",
      ],
      hints=[
          "Disconnect one \\(\\ce{C-C}\\) bond to the carbinol carbon and see what carbonyl you would need if two ethyl groups were added together.",
          "An ester adds two equivalents of Grignard reagent; one propanoyl-derived carbon supplies the third ethyl-bearing carbon.",
      ],
      feedback=r"""An ester undergoes two additions with a Grignard reagent, so two identical groups on the carbinol carbon are installed in one operation. The propanoate fragment already contains one ethyl group, and two \(\ce{EtMgBr}\) add the other two.

With one equivalent of \(\ce{EtMgBr}\), the ketone intermediate is more reactive than the ester and competes, so a mixture results. A carboxylic acid just deprotonates the Grignard reagent. \(\ce{NaBH4}\) would only make a secondary alcohol.""",
      diff="core"),

    # ---------------- rule_theory ----------------
    Q(CA, "rule_theory", "acidity-and-inductive-effect",
      stem=r"""The pKa values are acetic acid 4.76, chloroacetic acid 2.87, dichloroacetic acid 1.35 and trichloroacetic acid 0.65. Which principle explains the trend?""",
      answer=r"""Electronegative chlorines withdraw electron density through the \(\sigma\) bonds (inductive effect), stabilizing the carboxylate and making the acid stronger as more Cl atoms are added.""",
      wrong=[
          r"""Chlorine atoms donate electron density by resonance into the carboxylate, which stabilizes the anion.""",
          r"""Chlorine makes the O-H bond longer through steric strain, so the acid gives up its proton more easily.""",
          r"""Chlorine is a better leaving group than hydrogen, so the \(\ce{O-H}\) hydrogen leaves more readily.""",
      ],
      hints=[
          "Think about what the substituent does to the stability of the conjugate base, the carboxylate.",
          "The chlorine atoms are on the carbon next to the carboxyl carbon, with no \\(\\pi\\) overlap to the carboxylate.",
      ],
      feedback=r"""The principle: stabilizing the conjugate base strengthens the acid. Each electronegative chlorine pulls electron density through the \(\sigma\) framework, spreading and dispersing the negative charge of the carboxylate. Three chlorines give the largest effect and the lowest pKa.

Chlorine is not conjugated to the carboxylate, so resonance donation does not apply; sterics and 'leaving group ability' do not control proton loss from O-H.""",
      diff="core"),
    Q(NM, "rule_theory", "acyl-derivative-reactivity-order",
      stem=r"""Which ordering of the carboxylic acid derivatives, from most to least reactive toward nucleophilic acyl substitution, follows from leaving-group ability and resonance donation to the carbonyl?""",
      answer=r"""acid chloride > anhydride > ester (approximately equal to carboxylic acid) > amide""",
      wrong=[
          r"""amide > ester > anhydride > acid chloride""",
          r"""anhydride > acid chloride > amide > ester""",
          r"""ester > acid chloride > amide > anhydride""",
      ],
      hints=[
          "Rank the leaving groups: chloride, carboxylate, alkoxide, amide anion. Which is the weakest base?",
          "Also consider how strongly the substituent donates electron density into the carbonyl by resonance. Nitrogen is best at this.",
      ],
      feedback=r"""Reactivity is governed by two linked rules: a weaker base is a better leaving group (\(\ce{Cl-}\) is the best), and a substituent that donates strongly into the C=O by resonance deactivates the carbonyl (nitrogen donates best, chlorine least). The ordering is acid chloride > anhydride > ester > amide.

The distractors either invert the whole ordering or misplace the amide, which is the least reactive derivative because \(\ce{NR2-}\) is a terrible leaving group and strongly resonance donating.""",
      diff="challenge"),

    # ---------------- exam_application ----------------
    Q(EG, "exam_application", "acid-chloride-amide-reduction",
      stem=r"""Benzoic acid is converted into a final product by this sequence:

1. \(\ce{SOCl2}\)
2. \(\ce{CH3NH2}\) (2 equivalents)
3. \(\ce{LiAlH4}\), then \(\ce{H2O}\)

What is the final product?""",
      answer=r"""N-Methylbenzylamine, \(\ce{PhCH2NHCH3}\)""",
      wrong=[
          r"""Benzyl alcohol, \(\ce{PhCH2OH}\)""",
          r"""N-Methylbenzamide, \(\ce{PhCONHCH3}\)""",
          r"""Benzylamine, \(\ce{PhCH2NH2}\)""",
      ],
      hints=[
          "Write the intermediate after each step: acid chloride, then amide. What does \\(\\ce{LiAlH4}\\) do to an amide?",
          "Amides reduce to amines with the same number of carbons, replacing C=O with \\(\\ce{CH2}\\), and the N-substituent is kept.",
      ],
      feedback=r"""Step 1 makes benzoyl chloride; step 2 gives N-methylbenzamide (the second equivalent of amine neutralizes the HCl); step 3 reduces the amide \(\ce{C=O}\) to \(\ce{CH2}\), giving N-methylbenzylamine.

Benzyl alcohol would arise from reducing the acid chloride or an ester, not an amide. N-Methylbenzamide is the unreduced intermediate. Benzylamine would need a primary amide.""",
      second="pattern_recognition", diff="core"),
    Q(NI, "exam_application", "nitrile-grignard-reduction",
      stem=r"""1-Bromopropane is subjected to this sequence:

1. \(\ce{NaCN}\), DMSO
2. \(\ce{CH3CH2MgBr}\), then \(\ce{H3O+}\)
3. \(\ce{NaBH4}\), methanol

What is the final product?""",
      answer=r"""Hexan-3-ol""",
      wrong=[
          r"""Hexan-3-one""",
          r"""3-Ethylhexan-3-ol""",
          r"""Butanoic acid""",
      ],
      hints=[
          "Track carbons: bromopropane has three, cyanide adds one. Then ethyl is added to the nitrile carbon.",
          "Step 2 ends at a ketone after hydrolysis. What does \\(\\ce{NaBH4}\\) do to a ketone?",
      ],
      feedback=r"""\(S_N2\) gives butanenitrile (four carbons). The Grignard adds once to the nitrile and hydrolysis gives hexan-3-one, \(\ce{CH3CH2CH2C(=O)CH2CH3}\). Sodium borohydride then reduces the ketone to the secondary alcohol hexan-3-ol.

Hexan-3-one is the intermediate, not the final product. A tertiary alcohol (3-ethylhexan-3-ol) would need a second Grignard addition, and butanoic acid would come from nitrile hydrolysis.""",
      second="synthesis_strategist", diff="challenge"),
]
