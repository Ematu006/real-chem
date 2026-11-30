"""Unit 3: Amines."""

from .dsl import maker

Q = maker(3)
MECH = "bank_amine_mechanism"
SYN = "bank_amine_synthesis"
EX2 = "bank_exam_2"

QUESTIONS = [
    # ---------------- visual_spatial ----------------
    Q(MECH, "visual_spatial", "pyramidal-inversion",
      stem=r"""N-Ethyl-N-methylpropan-1-amine has three different groups on nitrogen plus a lone pair, yet it cannot be separated into enantiomers at room temperature. Which picture explains this?""",
      answer=r"""The nitrogen pyramid rapidly inverts through a planar, \(sp^2\)-like transition state (barrier about 25 kJ/mol), so the two mirror-image pyramids interconvert faster than they can be separated.""",
      wrong=[
          r"""The nitrogen is permanently planar and \(sp^2\) hybridized, so it is never a stereocenter.""",
          r"""The lone pair does not count as a group, so the nitrogen has only three substituents and is achiral by definition, even if its shape were fixed.""",
          r"""The C-N bonds rotate freely, which exchanges the groups on nitrogen and averages the two enantiomers.""",
      ],
      hints=[
          "Picture the nitrogen as a pyramid with the lone pair as the fourth corner. What would happen to the pyramid if the lone pair flipped to the other side?",
          "Compare the barrier for inversion at nitrogen with the barrier for inversion at a carbon stereocenter.",
      ],
      feedback=r"""An amine nitrogen is a trigonal pyramid (\(sp^3\) with a lone pair). It flips through a planar transition state with a small barrier, interconverting the enantiomeric pyramids millions of times per second at room temperature, so such amines are not resolvable. A quaternary ammonium ion with four different groups has no lone pair, cannot invert, and can be resolved.

The nitrogen is not permanently planar, the lone pair does act as a fourth corner of the tetrahedron, and rotation about bonds does not interconvert the enantiomers.""",
      diff="core"),
    Q(MECH, "visual_spatial", "hofmann-anti-periplanar",
      stem=r"""Butan-2-yl-trimethylammonium hydroxide is heated (Hofmann elimination). Which picture of the elimination transition state is correct?""",
      answer=r"""The proton being removed and the \(\ce{N(CH3)3+}\) group lie anti-periplanar (180° dihedral); the accessible \(\ce{CH3}\) hydrogens are removed, giving mainly but-1-ene.""",
      wrong=[
          r"""The proton and the leaving group lie syn-periplanar (0° dihedral), and the more substituted C3 hydrogen is removed to give mainly but-2-ene.""",
          r"""The \(\ce{NMe3+}\) group leaves first to form a secondary carbocation, which then loses the most substituted proton.""",
          r"""The proton and the leaving group are gauche (60° dihedral), which allows either proton equally and gives equal amounts of the two alkenes.""",
      ],
      hints=[
          "Draw a Newman projection looking down the C2-C3 bond. Where must the \\(\\ce{H}\\) be relative to the \\(\\ce{NMe3+}\\) for a concerted E2?",
          "The leaving group is very bulky. Which protons are easiest for the base to reach?",
      ],
      feedback=r"""Hofmann elimination is an E2 reaction, so the hydrogen and the leaving group must be anti-periplanar. The very large \(\ce{NMe3+}\) group makes the interior \(\ce{CH2}\) hydrogens hard to reach, and the base removes the more accessible, more acidic \(\ce{CH3}\) hydrogens, giving the less substituted alkene (the Hofmann product), but-1-ene.

Syn elimination and gauche arrangements are not stereoelectronically favored for E2, and no carbocation forms because the leaving group is not departing alone.""",
      diff="core"),

    # ---------------- arrow_mechanism ----------------
    Q(MECH, "arrow_mechanism", "reductive-amination-hydride-target",
      stem=r"""Cyclohexanone reacts with methylamine and \(\ce{NaBH3CN}\) at pH about 6 to give N-methylcyclohexanamine. At the hydride-transfer step, which species does the hydride attack?""",
      answer=r"""The iminium ion (the protonated C=N), whose carbon is more electrophilic than the carbon of the ketone C=O.""",
      wrong=[
          r"""The ketone C=O of cyclohexanone, giving cyclohexanol, which then reacts with the amine.""",
          r"""The nitrogen lone pair of methylamine, giving an N-hydride intermediate.""",
          r"""The hydroxyl oxygen of the carbinolamine, displacing it directly in an \(S_N2\) reaction.""",
      ],
      hints=[
          "Before the hydride arrives, the ketone and amine have combined and lost water. What C=N species is present at pH 6?",
          "\\(\\ce{NaBH3CN}\\) is a mild hydride donor that reacts with protonated imines much faster than with ketones.",
      ],
      feedback=r"""Under mildly acidic conditions the carbinolamine loses water to form an iminium ion. The electron-poor iminium carbon is the best electrophile in the flask, and \(\ce{BH3CN-}\) delivers a hydride to it, giving the secondary amine.

\(\ce{NaBH3CN}\) is deliberately too weak to reduce the ketone appreciably at this pH, so cyclohexanol does not form. Hydride does not attack a nitrogen lone pair, and the hydroxyl is lost as water before reduction, not displaced by hydride.""",
      diff="core"),
    Q(MECH, "arrow_mechanism", "carbamic-acid-decarboxylation",
      stem=r"""In the Curtius rearrangement, the isocyanate \(\ce{R-N=C=O}\) is hydrolyzed with water to give the amine. After water adds to the isocyanate carbon to form the carbamic acid \(\ce{R-NH-CO2H}\), which curved-arrow event completes the conversion to the amine?""",
      answer=r"""The carbamic acid loses \(\ce{CO2}\): the C-N bond breaks as the O-H proton transfers to nitrogen, releasing \(\ce{CO2}\) gas and leaving \(\ce{R-NH2}\).""",
      wrong=[
          r"""Hydroxide leaves from the carbamic acid carbon, regenerating the isocyanate.""",
          r"""The N-H proton is lost and the resulting anion expels \(\ce{R^-}\), giving \(\ce{HOCN}\).""",
          r"""A second molecule of water adds to the carbonyl, forming an orthocarbonate that releases methanol.""",
      ],
      hints=[
          "Carbamic acids are unstable. Which small, stable molecule can a \\(\\ce{CO2H}\\) group leave as?",
          "Move a proton to nitrogen, break the \\(\\ce{C-N}\\) bond, and form the second \\(\\ce{C=O}\\) on carbon.",
      ],
      feedback=r"""Carbamic acids \(\ce{R-NH-CO2H}\) readily decarboxylate: the acidic O-H proton is transferred to nitrogen as the C-N bond breaks and the carbon becomes carbon dioxide. Gas evolution drives the reaction, and the amine retains the R group's carbon count minus the carbonyl carbon that originated in the acyl group.

Regenerating the isocyanate is the reverse of the previous step, and \(\ce{R^-}\) is a terrible leaving group.""",
      diff="core"),

    # ---------------- worked_example ----------------
    Q(SYN, "worked_example", "reductive-amination-dimethylamine",
      stem=r"""Worked example: cyclohexanone, methylamine and \(\ce{NaBH3CN}\) give N-methylcyclohexanamine. Step 1: the amine adds to the C=O and loses water to give an iminium ion. Step 2: hydride adds to the iminium carbon. The new C-N bond forms at the old carbonyl carbon, and the amine nitrogen keeps its own substituents.

Apply the same steps to acetophenone, \(\ce{PhC(=O)CH3}\), and dimethylamine, \(\ce{(CH3)2NH}\), with \(\ce{NaBH3CN}\). What is the product?""",
      answer=r"""N,N-Dimethyl-1-phenylethanamine, \(\ce{PhCH(CH3)N(CH3)2}\)""",
      wrong=[
          r"""1-Phenylethanol, \(\ce{PhCH(OH)CH3}\)""",
          r"""N-Methyl-1-phenylethanamine, \(\ce{PhCH(CH3)NHCH3}\)""",
          r"""N,N-Dimethylbenzylamine, \(\ce{PhCH2N(CH3)2}\)""",
      ],
      hints=[
          "Follow the worked example: the carbonyl carbon ends up bonded to nitrogen and to one new hydrogen. Which groups stay on nitrogen?",
          "A secondary amine reacts through an iminium ion and gives a tertiary amine.",
      ],
      feedback=r"""Same pathway: dimethylamine adds to the ketone, loses water to form the iminium \(\ce{PhC(CH3)=N+(CH3)2}\), and hydride adds to the carbon. The carbon (bearing phenyl and methyl) gains an H and the nitrogen keeps both methyls: \(\ce{PhCH(CH3)N(CH3)2}\).

1-Phenylethanol would form by direct ketone reduction, the NHCH3 product would have lost one methyl, and N,N-dimethylbenzylamine has one carbon too few.""",
      diff="core"),
    Q(MECH, "worked_example", "curtius-hexanoyl",
      stem=r"""Worked example: benzoyl chloride reacts with \(\ce{NaN3}\) to give benzoyl azide, which on heating loses \(\ce{N2}\) and rearranges to phenyl isocyanate. Water converts the isocyanate to aniline, and the carbonyl carbon is lost as \(\ce{CO2}\). The R group (phenyl) ends up on nitrogen.

Apply the same sequence to hexanoyl chloride, \(\ce{CH3(CH2)4COCl}\). What is the final amine?""",
      answer=r"""Pentan-1-amine, \(\ce{CH3(CH2)4NH2}\)""",
      wrong=[
          r"""Hexan-1-amine, \(\ce{CH3(CH2)5NH2}\)""",
          r"""Hexanamide, \(\ce{CH3(CH2)4CONH2}\)""",
          r"""Pentanoic acid, \(\ce{CH3(CH2)3CO2H}\)""",
      ],
      hints=[
          "In the example, the carbonyl carbon is lost. How many carbons does the amine's R group retain?",
          "The pentyl chain attaches directly to nitrogen after the migration.",
      ],
      feedback=r"""The pentyl group migrates from the acyl carbon to nitrogen, and the former carbonyl carbon departs as \(\ce{CO2}\). The five-carbon chain therefore carries the \(\ce{NH2}\): pentan-1-amine, one carbon fewer than the acid chloride.

A six-carbon amine would need a reduction route instead of rearrangement, and neither the amide nor the acid is the Curtius product.""",
      diff="core"),

    # ---------------- analogy_intuition ----------------
    Q(MECH, "analogy_intuition", "aniline-lone-pair-shared",
      stem=r"""The conjugate acid of cyclohexylamine has pKa about 10.6, but the conjugate acid of aniline has pKa about 4.6. Which intuition explains why aniline is so much weaker as a base?""",
      answer=r"""Aniline's lone pair is already partly shared with the aromatic ring by resonance, like a hand already holding something, so it is less available for a proton and protonation costs that resonance stabilization.""",
      wrong=[
          r"""Aniline's nitrogen is bigger than an alkylamine nitrogen, so its lone pair is spread over more volume and is easier to protonate.""",
          r"""The phenyl ring pushes electron density onto nitrogen by induction, making the lone pair too crowded to accept a proton.""",
          r"""Aniline is a primary amine and cyclohexylamine is a secondary amine, and secondary amines are always stronger bases.""",
      ],
      hints=[
          "Draw the resonance structures of aniline. Where does the nitrogen lone pair go?",
          "Then ask what happens to that delocalization when nitrogen is protonated.",
      ],
      feedback=r"""In aniline the nitrogen lone pair overlaps with the ring \(\pi\) system and delocalizes into the ortho and para carbons. That resonance stabilizes the neutral molecule, and once nitrogen is protonated its lone pair is no longer available for delocalization. Protonation is therefore less favorable than for an alkylamine, and the pKa of the conjugate acid drops by about six units.

Phenyl is an electron-withdrawing group by induction (not donating), and both amines in this comparison are primary.""",
      diff="core"),
    Q(SYN, "analogy_intuition", "ammonia-alkylation-snowball",
      stem=r"""Treating ammonia with one equivalent of bromoethane gives a mixture of ethylamine, diethylamine, triethylamine and the ammonium salt. Which analogy best captures why?""",
      answer=r"""Each alkylation makes the nitrogen more electron rich and more nucleophilic, like a snowball that gets bigger and picks up even more snow as it rolls, so the product competes with ammonia for the remaining alkyl halide.""",
      wrong=[
          r"""Each alkylation makes the nitrogen less nucleophilic, like a battery losing charge, so the first alkylation is the fastest and the others slow to a stop.""",
          r"""The alkyl halide is consumed in the first step, like a candle burning out, so only ethylamine can ever form.""",
          r"""The ammonia is consumed in the first step, so extra product comes from \(\ce{HBr}\) acting as a second alkylating agent.""",
      ],
      hints=[
          "Compare the nucleophilicity of ammonia with that of ethylamine. Do alkyl groups push electron density onto nitrogen?",
          "What does that imply about which species reacts with the next molecule of bromoethane?",
      ],
      feedback=r"""Alkyl groups donate electron density, so ethylamine is a stronger nucleophile than ammonia and diethylamine stronger still. The product competes successfully for the alkyl halide, and the reaction runs on to a mixture. This is why chemists use the Gabriel synthesis, azide reduction or reductive amination for clean primary and secondary amines.

Alkylation does not reduce nucleophilicity, and the product mixture is not caused by exhausting the alkyl halide in a single step.""",
      diff="core"),

    # ---------------- error_spotter ----------------
    Q(MECH, "error_spotter", "hofmann-vs-reduction-carbon-count",
      stem=r"""A student predicts that treating benzamide with \(\ce{Br2}\), \(\ce{NaOH}\) and water gives benzylamine, \(\ce{PhCH2NH2}\). What is the error?""",
      answer=r"""The Hofmann rearrangement removes the carbonyl carbon as carbonate: phenyl migrates from carbon to nitrogen, giving aniline, \(\ce{PhNH2}\). Benzylamine (same carbon count) would come from reduction of the amide with \(\ce{LiAlH4}\).""",
      wrong=[
          r"""The product is correct, because the Hofmann rearrangement retains the carbonyl carbon as a \(\ce{CH2}\) group.""",
          r"""The product should be benzoic acid, because aqueous hydroxide hydrolyzes amides faster than bromine can react.""",
          r"""The product should be phenyl isocyanate, because the Hofmann rearrangement stops at the isocyanate in water.""",
      ],
      hints=[
          "Count carbons. Does the Hofmann rearrangement shorten the chain, or lengthen it, or leave it unchanged?",
          "Which reagent would convert \\(\\ce{C(=O)NH2}\\) into \\(\\ce{CH2NH2}\\) while retaining the carbon?",
      ],
      feedback=r"""In the Hofmann rearrangement, the N-bromoamide anion rearranges as the aryl group migrates from carbon to nitrogen with loss of bromide, giving an isocyanate; hydroxide and water convert it to a carbamate and then to the amine with loss of \(\ce{CO2}\) (as carbonate). The product has one carbon fewer: aniline.

Reducing the carbonyl to \(\ce{CH2}\) with \(\ce{LiAlH4}\) is what gives benzylamine. In aqueous base the isocyanate does not survive.""",
      diff="core"),
    Q(SYN, "error_spotter", "alkyl-diazonium-sandmeyer-error",
      stem=r"""A student plans to convert ethylamine into bromoethane by treating it with \(\ce{NaNO2}\)/\(\ce{HCl}\) at 0 \(^\circ\text{C}\), then \(\ce{CuBr}\), copying a Sandmeyer procedure that works for aniline. What is the flaw?""",
      answer=r"""Alkyl diazonium ions are not stable: they lose \(\ce{N2}\) at once to give carbocations (and mixtures of alcohols, alkenes and halides). Only arenediazonium salts are stable enough at 0-5 \(^\circ\text{C}\) to be used in Sandmeyer reactions.""",
      wrong=[
          r"""Primary amines do not react with nitrous acid at all.""",
          r"""\(\ce{CuBr}\) can only be used with iodides; bromides require \(\ce{NaBr}\) alone.""",
          r"""The diazonium salt forms, but it is stable and unreactive, so \(\ce{CuBr}\) is unable to convert it.""",
      ],
      hints=[
          "Compare what stabilizes an arenediazonium ion with what an alkyl diazonium ion has.",
          "Ask what a diazonium ion on an \\(sp^3\\) carbon can lose, and what that leaves behind.",
      ],
      feedback=r"""Aryl diazonium ions are stabilized by conjugation of the \(\ce{N2+}\) with the ring \(\pi\) system, and the aryl cation that would form on losing \(\ce{N2}\) is very unstable, so they persist at low temperature. Alkyl diazonium ions have no such stabilization and decompose to carbocations that react with water, lose a proton or capture halide, giving mixtures.

Primary amines do react with nitrous acid, and the Sandmeyer reaction is a copper-catalyzed radical-type substitution that applies to aryl diazonium salts.""",
      diff="challenge"),

    # ---------------- scaffolded_steps ----------------
    Q(MECH, "scaffolded_steps", "gabriel-steps",
      stem=r"""Work through the Gabriel synthesis of propan-1-amine.

Step 1: phthalimide is deprotonated by \(\ce{KOH}\) to give potassium phthalimide.
Step 2: potassium phthalimide reacts with 1-bromopropane in an \(S_N2\) reaction.
Step 3: the N-propylphthalimide is heated with hydrazine, \(\ce{N2H4}\).
What are the two products of step 3?""",
      answer=r"""Propan-1-amine and phthalhydrazide""",
      wrong=[
          r"""Propan-1-amine and phthalic acid""",
          r"""Dipropylamine and phthalhydrazide""",
          r"""N-Propylhydrazine and phthalic anhydride""",
      ],
      hints=[
          "Hydrazine acts as a nucleophile twice at the two imide carbonyl carbons. What ring does it form from the phthaloyl unit?",
          "The nitrogen that carries the propyl group is released as a free primary amine.",
      ],
      feedback=r"""Hydrazine attacks the imide carbonyls in succession and forms the stable cyclic phthalhydrazide, releasing the free primary amine, propan-1-amine. Because the nitrogen in the phthalimide can only be alkylated once, over-alkylation is avoided.

Phthalic acid would arise from hydrolysis, not hydrazinolysis; dipropylamine requires a second alkylation that the imide prevents; and the nitrogen of the product comes from the imide, not from hydrazine.""",
      second="synthesis_strategist", diff="core"),
    Q(SYN, "scaffolded_steps", "sandmeyer-cyanide-hydrolysis-steps",
      stem=r"""Convert 4-methylaniline into a carboxylic acid in three steps.

Step 1: \(\ce{NaNO2}\), \(\ce{HCl}\), 0-5 \(^\circ\text{C}\) gives the arenediazonium chloride.
Step 2: \(\ce{CuCN}\) replaces \(\ce{N2}\) with a nitrile.
Step 3: \(\ce{H3O+}\), heat.
What is the final product?""",
      answer=r"""4-Methylbenzoic acid (p-toluic acid)""",
      wrong=[
          r"""4-Methylbenzonitrile""",
          r"""4-Methylbenzylamine""",
          r"""4-Methylphenol""",
      ],
      hints=[
          "After step 2 you have an aryl nitrile. What does hot aqueous acid do to a nitrile?",
          "Note that the methyl group and the ring are untouched throughout; only the nitrogen-containing group changes.",
      ],
      feedback=r"""The Sandmeyer cyanation installs \(\ce{C#N}\) in place of \(\ce{N2+}\), and aqueous acid with heat hydrolyzes the nitrile through the amide to the carboxylic acid. The net result is replacement of \(\ce{NH2}\) by \(\ce{CO2H}\) on the ring: 4-methylbenzoic acid.

The nitrile is the intermediate rather than the final product, reduction would be needed for the amine, and phenols form from the diazonium salt with hot water, not from \(\ce{CuCN}\).""",
      second="pattern_recognition", diff="core"),

    # ---------------- pattern_recognition ----------------
    Q(SYN, "pattern_recognition", "hofmann-reagent-pattern",
      stem=r"""Which reagents convert a primary amide \(\ce{RCONH2}\) into the primary amine \(\ce{RNH2}\), losing one carbon?""",
      answer=r"""\(\ce{Br2}\), \(\ce{NaOH}\), \(\ce{H2O}\) (Hofmann rearrangement)""",
      wrong=[
          r"""\(\ce{LiAlH4}\), then \(\ce{H2O}\), which gives \(\ce{RCH2NH2}\) with the same carbon count""",
          r"""\(\ce{SOCl2}\), heat, which gives the nitrile \(\ce{RC#N}\)""",
          r"""\(\ce{NaNO2}\), \(\ce{HCl}\), which gives a diazonium salt""",
      ],
      hints=[
          "Note the pattern: amide to amine with loss of one carbon. Which named rearrangement has that signature?",
          "Rule out reagents whose products keep the carbon, or do not make an amine.",
      ],
      feedback=r"""\(\ce{RCONH2 -> RNH2}\) with one fewer carbon is the signature of the Hofmann rearrangement, brought about by \(\ce{Br2}\)/\(\ce{NaOH}\) (or \(\ce{NaOCl}\)). The Curtius rearrangement gives the same carbon change from an acyl azide.

\(\ce{LiAlH4}\) reduction keeps the carbon (\(\ce{RCH2NH2}\)), \(\ce{SOCl2}\) dehydrates the amide to a nitrile, and nitrous acid reacts with amines, not amides.""",
      diff="intro"),
    Q(EX2, "pattern_recognition", "aniline-to-bromobenzene",
      stem=r"""Which sequence converts aniline into bromobenzene?""",
      answer=r"""\(\ce{NaNO2}\), \(\ce{HCl}\), 0-5 \(^\circ\text{C}\); then \(\ce{CuBr}\) (diazotization, Sandmeyer)""",
      wrong=[
          r"""\(\ce{Br2}\), \(\ce{FeBr3}\) (electrophilic aromatic bromination), which gives ortho and para bromoanilines""",
          r"""\(\ce{Br2}\), \(\ce{NaOH}\), \(\ce{H2O}\), which gives a rearranged amine""",
          r"""\(\ce{NaNO2}\), \(\ce{HCl}\), 0-5 \(^\circ\text{C}\); then \(\ce{H3PO2}\)""",
      ],
      hints=[
          "The \\(\\ce{NH2}\\) group must be replaced by \\(\\ce{Br}\\). Which two-step pattern turns \\(\\ce{ArNH2}\\) into \\(\\ce{ArBr}\\)?",
          "Check what each wrong reagent produces: ring substitution, a rearrangement, or hydrogen in place of the diazonium group.",
      ],
      feedback=r"""\(\ce{ArNH2 -> ArN2+ -> ArBr}\) is the diazotization/Sandmeyer pattern: nitrous acid at 0-5 \(^\circ\text{C}\) makes the diazonium salt, and \(\ce{CuBr}\) replaces \(\ce{N2}\) with bromine.

Direct bromination of aniline adds bromine to the ring ortho and para to the amino group and leaves \(\ce{NH2}\) in place; \(\ce{Br2}\)/\(\ce{NaOH}\) is the Hofmann reagent set; and \(\ce{H3PO2}\) reduces the diazonium to the arene (\(\ce{ArH}\)) instead.""",
      diff="intro"),

    # ---------------- synthesis_strategist ----------------
    Q(SYN, "synthesis_strategist", "secondary-amine-reductive-retro",
      stem=r"""Retrosynthesis: the target is N-ethylcyclohexanamine, a secondary amine. Which route avoids over-alkylation and makes it cleanly?""",
      answer=r"""Cyclohexanone and ethylamine with \(\ce{NaBH3CN}\) (reductive amination)""",
      wrong=[
          r"""Cyclohexylamine and one equivalent of bromoethane (\(S_N2\) alkylation)""",
          r"""Bromocyclohexane and ethylamine (\(S_N2\) at a secondary carbon)""",
          r"""Cyclohexanecarboxamide with \(\ce{LiAlH4}\)""",
      ],
      hints=[
          "Disconnect the C-N bond that is easier to build selectively. Which bond forms at a carbonyl carbon?",
          "Beware of routes that need \\(S_N2\\) with an amine nucleophile, or that change the carbon skeleton.",
      ],
      feedback=r"""Disconnecting the ring carbon-nitrogen bond gives cyclohexanone and ethylamine, which combine through an iminium ion that \(\ce{NaBH3CN}\) reduces. Reductive amination installs exactly one new C-N bond and stops at the secondary amine.

Alkylating cyclohexylamine gives over-alkylation to the tertiary amine, \(S_N2\) at a secondary carbon competes with elimination, and reducing cyclohexanecarboxamide gives cyclohexylmethanamine, which has an extra carbon.""",
      second="pattern_recognition", diff="core"),
    Q(SYN, "synthesis_strategist", "chain-extension-amine",
      stem=r"""Retrosynthesis: the target is 3-phenylpropan-1-amine, \(\ce{PhCH2CH2CH2NH2}\), and the available starting material is 2-phenylethyl bromide, \(\ce{PhCH2CH2Br}\). Which route builds the extra carbon and the amine?""",
      answer=r"""\(\ce{NaCN}\), then \(\ce{LiAlH4}\) followed by water""",
      wrong=[
          r"""Potassium phthalimide, then \(\ce{N2H4}\) (Gabriel synthesis)""",
          r"""\(\ce{NaN3}\), then \(\ce{H2}\), Pd/C""",
          r"""Excess \(\ce{NH3}\)""",
      ],
      hints=[
          "Count carbons: the target chain has one more carbon between the ring and nitrogen than the starting bromide does.",
          "Which one-carbon nucleophile adds a carbon and can later be reduced to \\(\\ce{CH2NH2}\\)?",
      ],
      feedback=r"""Cyanide displaces bromide to give \(\ce{PhCH2CH2C#N}\), which adds the required carbon, and \(\ce{LiAlH4}\) reduces the nitrile to \(\ce{PhCH2CH2CH2NH2}\).

The Gabriel, azide and ammonia routes all place nitrogen on the same carbon the bromide was on and give 2-phenylethylamine, which is one carbon short.""",
      diff="challenge"),

    # ---------------- rule_theory ----------------
    Q(MECH, "rule_theory", "amide-nitrogen-not-basic",
      stem=r"""Triethylamine is a typical base (conjugate acid pKa about 10.7), while N,N-dimethylacetamide, also a tertiary nitrogen compound, is essentially not basic at nitrogen (conjugate acid pKa about \(-0.5\)). Which principle explains this?""",
      answer=r"""The amide nitrogen lone pair is delocalized into the carbonyl by resonance, so it is not available for protonation; the amide is protonated, weakly, on oxygen instead.""",
      wrong=[
          r"""Amide nitrogen is \(sp^3\) with a more crowded lone pair than triethylamine, which blocks protonation.""",
          r"""The carbonyl oxygen withdraws the lone pair completely, so the nitrogen carries a full positive charge in the neutral amide.""",
          r"""Acetamide-type nitrogens have no lone pair, since all five valence electrons are used in bonds.""",
      ],
      hints=[
          "Draw the resonance forms of an amide. Where does the nitrogen lone pair spend part of its time?",
          "A lone pair that is part of a delocalized \\(\\pi\\) system is less available to bond to a proton.",
      ],
      feedback=r"""An amide has a resonance form \(\ce{^-O-C=N+R2}\): the nitrogen lone pair is part of a conjugated \(\pi\) system and the nitrogen is planar \(sp^2\)-like. That delocalization stabilizes the neutral amide, so using the lone pair to bind \(\ce{H+}\) is unfavorable by many pKa units. Protonation occurs on the carbonyl oxygen, which retains the resonance.

Amide nitrogen does have a lone pair (it is just delocalized), it is not \(sp^3\) and hindered, and it carries only a partial, not full, positive charge in the neutral resonance hybrid.""",
      diff="core"),
    Q(SYN, "rule_theory", "isomer-boiling-points",
      stem=r"""Four isomers of \(\ce{C4H11N}\): butan-1-amine, N-methylpropan-1-amine, diethylamine and N,N-dimethylethanamine. Which has the highest boiling point, and which rule explains it?""",
      answer=r"""Butan-1-amine: a primary amine has two N-H bonds available for hydrogen bonding, and it is unbranched, so it has the strongest intermolecular attractions.""",
      wrong=[
          r"""N,N-Dimethylethanamine: tertiary amines pack best and have the strongest hydrogen bonds.""",
          r"""Diethylamine: secondary amines have the greatest dipole moment, which controls boiling point.""",
          r"""All four have the same boiling point, because they have the same molecular formula.""",
      ],
      hints=[
          "Count N-H bonds in each isomer. Which can donate hydrogen bonds, and how many?",
          "Isomers have equal mass, so the difference comes from intermolecular forces and shape.",
      ],
      feedback=r"""Hydrogen bonding requires N-H. A primary amine has two N-H bonds, secondary amines one, tertiary amines none. Among isomers of the same mass, the more hydrogen bonding (and the less branching) gives the higher boiling point: butan-1-amine (about 78 \(^\circ\text{C}\)) > N-methylpropan-1-amine (about 62 \(^\circ\text{C}\)) > diethylamine (about 56 \(^\circ\text{C}\)) > N,N-dimethylethanamine (about 37 \(^\circ\text{C}\)).

Tertiary amines cannot donate hydrogen bonds, and isomers differ in intermolecular forces even when their formulas match.""",
      diff="core"),

    # ---------------- exam_application ----------------
    Q(EX2, "exam_application", "pentanoic-acid-hofmann-sequence",
      stem=r"""Pentanoic acid is carried through this sequence:

1. \(\ce{SOCl2}\)
2. Excess \(\ce{NH3}\)
3. \(\ce{Br2}\), \(\ce{NaOH}\), \(\ce{H2O}\)
4. Excess \(\ce{CH3I}\), then \(\ce{Ag2O}\), \(\ce{H2O}\), heat

What is the principal organic product of step 4 (besides trimethylamine)?""",
      answer=r"""But-1-ene""",
      wrong=[
          r"""But-2-ene""",
          r"""Pent-1-ene""",
          r"""Butan-1-ol""",
      ],
      hints=[
          "Track the carbon count and the functional group through steps 1-3. What amine do you have at the end of step 3?",
          "Step 4 is exhaustive methylation followed by a Hofmann elimination, which favors the less substituted alkene.",
      ],
      feedback=r"""Steps 1-2 give pentanamide, and the Hofmann rearrangement in step 3 removes the carbonyl carbon to give butan-1-amine. Exhaustive methylation yields the butyltrimethylammonium salt; \(\ce{Ag2O}\)/\(\ce{H2O}\) generates the hydroxide, and heating causes Hofmann elimination to but-1-ene plus trimethylamine.

But-2-ene would be the Zaitsev product of an E1 or small-leaving-group elimination, pent-1-ene retains an extra carbon, and the alcohol would arise from substitution.""",
      second="pattern_recognition", diff="challenge"),
    Q(EX2, "exam_application", "nitrobenzene-to-benzylamine",
      stem=r"""Nitrobenzene is converted into a final product in four steps:

1. \(\ce{Fe}\), \(\ce{HCl}\), then \(\ce{NaOH}\)
2. \(\ce{NaNO2}\), \(\ce{HCl}\), 0-5 \(^\circ\text{C}\)
3. \(\ce{CuCN}\)
4. \(\ce{LiAlH4}\), then \(\ce{H2O}\)

What is the final product?""",
      answer=r"""Benzylamine, \(\ce{PhCH2NH2}\)""",
      wrong=[
          r"""Aniline, \(\ce{PhNH2}\)""",
          r"""Benzonitrile, \(\ce{PhC#N}\)""",
          r"""Benzoic acid, \(\ce{PhCO2H}\)""",
      ],
      hints=[
          "Name the intermediate after each step: aniline, then a diazonium salt, then an aryl nitrile.",
          "The last step reduces the nitrile; think about what \\(\\ce{LiAlH4}\\) makes from \\(\\ce{C#N}\\).",
      ],
      feedback=r"""Step 1 reduces the nitro group to aniline, step 2 diazotizes it, step 3 (Sandmeyer) gives benzonitrile, and step 4 reduces \(\ce{C#N}\) to \(\ce{CH2NH2}\), giving benzylamine.

Aniline and benzonitrile are intermediates, and benzoic acid would need aqueous acid hydrolysis instead of \(\ce{LiAlH4}\).""",
      second="synthesis_strategist", diff="challenge"),
]
