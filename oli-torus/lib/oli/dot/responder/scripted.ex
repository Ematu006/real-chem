defmodule Oli.Dot.Responder.Scripted do
  @moduledoc """
  Scripted DOT replies: keyword rules with fixed responses, no API.

  Purpose: exercise the whole chat experience (hint ladder, profile-aware links,
  generated practice problems, image questions) before an LLM is connected.

  Behaviour:

    * Socratic by default. Each topic has a three-step ladder: guiding questions,
      then a concrete hint, then a full worked solution. The ladder advances when the
      student stays on the same topic or asks for the full steps.
    * Profile-aware. If the profile lists the topic as a weak spot, the reply names
      the missed RealChem problems, links back to them, and (on the full-steps rung)
      adds a fresh practice problem. Visual learners also get a sketching tip.
    * Asking for practice ("give me a new problem") returns a generated problem.
    * Asking about their own weaknesses or learning style ("where am I weak?") describes
      the profile (`Oli.Dot.ProfileNarrative`), with inline links.
    * Course links. When the context carries a `:suggestion` (see `Oli.Dot.Links.suggest/4`)
      its real CHEM 8C pages and Question Bank problems are added as link blocks. Without
      one (as in unit tests) no links are added.
  """
  @behaviour Oli.Dot.Responder

  alias Oli.Dot.{Links, ProfileNarrative, StudentProfile}

  @max_level 3

  @impl true
  def respond(message, context) do
    text = String.trim(message || "")
    wants_practice? = Regex.match?(practice_regex(), text)
    topic = pick_topic(text, context, wants_practice?)
    level = hint_level(topic, text, context, wants_practice?)
    profile = Map.fetch!(context, :profile)
    suggestion = suggestion(context)

    reply_text = reply_text(topic, profile, level, wants_practice?, suggestion, context)

    {:ok,
     %{
       text: reply_text,
       blocks:
         blocks(topic, profile, context, level, wants_practice?) ++
           link_blocks(topic, suggestion),
       topic: topic.id,
       hint_level: level
     }}
  end

  defp reply_text(topic, profile, level, wants_practice?, suggestion, context) do
    cond do
      topic.id == "progress" ->
        ProfileNarrative.progress_reply(profile, context[:section_slug], suggestion)

      topic.id == "general" and links?(suggestion) ->
        found_material_text()

      wants_practice? and topic.practice ->
        practice_intro(topic, profile)

      true ->
        [
          profile_intro(topic, profile, level),
          Enum.at(topic.hints, level - 1),
          visual_tip(topic, profile, level)
        ]
        |> Enum.reject(&is_nil/1)
        |> Enum.join("\n\n")
    end
  end

  defp found_material_text,
    do:
      "I found CHEM 8C material on that. Open a page below to read it, or try the practice problems, then tell me which step trips you up and we'll work through it together."

  defp suggestion(context),
    do: Map.get(context, :suggestion) || %{intent: :topic, pages: [], practice: []}

  defp links?(%{pages: pages, practice: practice}), do: pages != [] or practice != []

  # Real course pages and practice problems. Greetings get none, and the profile
  # summary already links inline.
  defp link_blocks(%{id: id}, _suggestion) when id in ["greeting", "progress"], do: []
  defp link_blocks(_topic, suggestion), do: Links.blocks(suggestion)

  # ---- topic + level selection -------------------------------------------

  defp pick_topic(text, context, wants_practice?) do
    by_keyword = Enum.find(topics(), &(&1.match && Regex.match?(&1.match, text)))
    last = find_topic(context[:last_topic])

    cond do
      Map.get(context, :has_image, false) and not wants_practice? -> find_topic("image")
      Links.intent(text) == :progress -> find_topic("progress")
      by_keyword -> by_keyword
      last && last.ladder? && (wants_practice? or follow_up?(text)) -> last
      Regex.match?(greeting_regex(), text) -> find_topic("greeting")
      true -> find_topic("general")
    end
  end

  defp hint_level(topic, text, context, wants_practice?) do
    cond do
      wants_practice? -> 1
      topic.ladder? == false -> 1
      Regex.match?(full_steps_regex(), text) -> @max_level
      context[:last_topic] == topic.id -> min((context[:last_level] || 0) + 1, @max_level)
      true -> 1
    end
  end

  defp follow_up?(text), do: Regex.match?(follow_up_regex(), text)

  defp find_topic(nil), do: nil
  defp find_topic(id), do: Enum.find(topics(), &(&1.id == id))

  # ---- profile-aware pieces ----------------------------------------------

  defp profile_intro(topic, profile, 1) do
    with %{missed: missed, label: label} when missed != [] <- entry_for(profile, topic) do
      "I noticed you missed #{length(missed)} #{label} problem#{plural(missed)} in RealChem, so I'll build on exactly that."
    else
      _ -> nil
    end
  end

  defp profile_intro(_topic, _profile, _level), do: nil

  defp visual_tip(%{visual_tip: tip}, profile, level)
       when level < @max_level and not is_nil(tip) do
    if StudentProfile.learns?(profile, "visual"), do: "Visual tip: " <> tip, else: nil
  end

  defp visual_tip(_topic, _profile, _level), do: nil

  defp practice_intro(topic, profile) do
    case entry_for(profile, topic) do
      nil ->
        "Here's a fresh problem to try. Work it out, then open the answer to check."

      _ ->
        "Here's a new problem written around the spots you've been missing. Work it out, then open the answer to check."
    end
  end

  defp blocks(topic, profile, context, level, wants_practice?) do
    entry = entry_for(profile, topic)
    slug = context[:section_slug]

    links =
      case entry do
        %{missed: [_ | _] = missed, label: label} ->
          [
            %{
              "type" => "problem_links",
              "heading" => "Revisit these RealChem problems (#{label})",
              "items" =>
                Enum.map(missed, fn m ->
                  %{
                    "title" => m.title,
                    "unit" => m.unit,
                    "href" => Map.get(m, :href) || "/sections/#{slug}/learn"
                  }
                end)
            }
          ]

        _ ->
          []
      end

    practice =
      if topic.practice && (wants_practice? or (entry && level == @max_level)) do
        [
          %{
            "type" => "practice_problem",
            "title" => "New practice problem",
            "prompt" => topic.practice.prompt,
            "answer" => topic.practice.answer
          }
        ]
      else
        []
      end

    links ++ practice
  end

  # The image topic reuses the mechanism entry of the profile.
  defp entry_for(profile, topic),
    do: StudentProfile.struggling_entry(profile, Map.get(topic, :profile_key, topic.id))

  defp plural([_]), do: ""
  defp plural(_), do: "s"

  # ---- regexes (functions, not module attributes) ------------------------

  defp practice_regex, do: ~r/\bpractice\b|new problem|another problem|quiz me|test me/i
  defp greeting_regex, do: ~r/^\s*(hi|hello|hey|yo|good (morning|afternoon|evening))\b/i

  defp follow_up_regex,
    do:
      ~r/stuck|hint|\bmore\b|\bhelp\b|hmm|don'?t (get|understand)|confus|\bwhy\b|\bnext\b|\bokay\b|\bok\b/i

  defp full_steps_regex,
    do:
      ~r/full (steps|solution)|show me (the )?(answer|solution|steps|work)|work(ed)? (it )?out|give me the answer|still (stuck|confused)|i give up/i

  # ---- scripted content --------------------------------------------------

  defp topics do
    [
      %{
        id: "progress",
        match: nil,
        ladder?: false,
        visual_tip: nil,
        hints: [""],
        practice: nil
      },
      %{
        id: "mechanism",
        match:
          ~r/mechanism|\bsn[12]\b|\be[12]\b|nucleophil|electrophil|carbocation|arrow.?push|leaving group/i,
        ladder?: true,
        visual_tip:
          "redraw the substrate and put a small box around the carbon being attacked, then trace each curved arrow from electrons to where they end up.",
        hints: [
          ~S"""
          Let's reason it out before I show anything. Look at your reaction and tell me:

          1. Which atom is the **nucleophile** (electron-rich) and which carbon is the **electrophile** (electron-poor)?
          2. Where does the **leaving group** sit?
          3. Is the carbon being attacked methyl, primary, secondary or tertiary?

          Give me your best guess for each and we'll build the mechanism from there.
          """,
          ~S"""
          Here's a nudge. The substrate decides the pathway:

          - **Methyl or primary** carbon favors \(\text{S}_\text{N}2\): one concerted step, backside attack, inversion of configuration.
          - **Tertiary** carbon favors \(\text{S}_\text{N}1\): the leaving group departs first to form a carbocation, then the nucleophile attacks, giving racemization.

          Which one fits your substrate, and what does that tell you about the number of steps?
          """,
          ~S"""
          Here is a full worked example: \(\ce{(CH3)3C-Br + H2O}\).

          1. The carbon bearing Br is **tertiary**, so the pathway is \(\text{S}_\text{N}1\).
          2. **Step 1 (slow):** Br leaves with the bonding pair, forming the tertiary carbocation \(\ce{(CH3)3C+}\).
          3. **Step 2:** a lone pair on water attacks the carbocation, giving \(\ce{(CH3)3C-OH2+}\).
          4. **Step 3:** another water removes the proton, giving **tert-butanol**.

          For a primary substrate such as \(\ce{CH3CH2-Br}\) with \(\ce{HO-}\), the same questions give \(\text{S}_\text{N}2\): one step, hydroxide attacks from the side opposite bromine.
          """
        ],
        practice: %{
          prompt: ~S"""
          Decide whether each reaction goes by \(\text{S}_\text{N}1\) or \(\text{S}_\text{N}2\) and draw the arrow-pushing:

          a) \(\ce{(CH3)3C-Br}\) in water
          b) \(\ce{CH3CH2-Br}\) with \(\ce{NaOH}\)
          """,
          answer: ~S"""
          a) \(\text{S}_\text{N}1\): tertiary substrate, carbocation intermediate, two or more steps.

          b) \(\text{S}_\text{N}2\): primary substrate, strong nucleophile, one concerted backside attack.
          """
        }
      },
      %{
        id: "balancing",
        match: ~r/balanc|coefficient/i,
        ladder?: true,
        visual_tip:
          "make a two-column atom tally (reactants | products) and update it after every coefficient you change.",
        hints: [
          ~S"""
          Start by counting. For your equation, list every element and how many atoms of it appear on each side.

          Which element appears in the **fewest** compounds? That's usually the best place to begin, and we leave \(\ce{O}\) and \(\ce{H}\) for last. What do you get?
          """,
          ~S"""
          Hint: balance elements that show up in only one reactant and one product first, then \(\ce{O}\), then \(\ce{H}\). Change only coefficients, never subscripts. If you end up with a fraction, multiply the whole equation to clear it.

          Which coefficient will you change first?
          """,
          ~S"""
          Worked example: \(\ce{C3H8 + O2 -> CO2 + H2O}\)

          1. \(\ce{C}\): 3 on the left, so put **3** in front of \(\ce{CO2}\).
          2. \(\ce{H}\): 8 on the left, so put **4** in front of \(\ce{H2O}\).
          3. \(\ce{O}\): right side has \(3 \times 2 + 4 = 10\), so put **5** in front of \(\ce{O2}\).

          $$\ce{C3H8 + 5O2 -> 3CO2 + 4H2O}$$
          """
        ],
        practice: %{
          prompt: ~S"Balance \(\ce{C4H10 + O2 -> CO2 + H2O}\).",
          answer:
            ~S"\(\ce{2C4H10 + 13O2 -> 8CO2 + 10H2O}\) (the half-integer \(6.5\ \ce{O2}\) is doubled to clear the fraction)."
        }
      },
      %{
        id: "stoichiometry",
        match: ~r/stoich|\bmoles?\b|molar mass|limiting|theoretical yield|percent yield/i,
        ladder?: true,
        visual_tip:
          "draw the conversion path as boxes and arrows (grams A -> moles A -> moles B -> grams B) and tick off each arrow as you cross it.",
        hints: [
          ~S"""
          Before any numbers: what does the **balanced equation** tell you about the *ratio* of moles?

          Write down (1) what you are given, with its unit, (2) what you are asked for, and (3) which conversion factor connects them. What's your plan?
          """,
          ~S"""
          Hint: almost every stoichiometry problem follows one path.

          $$\text{g A} \to \text{mol A} \to \text{mol B} \to \text{g B}$$

          Molar mass moves you between grams and moles, and the **coefficients** give the mole ratio between A and B. Which arrow do you want to cross first?
          """,
          ~S"""
          Worked example: how many grams of \(\ce{H2O}\) form from 4.0 g \(\ce{H2}\) with excess \(\ce{O2}\)? \(\ce{2H2 + O2 -> 2H2O}\)

          1. Moles of \(\ce{H2}\): \(4.0\ \text{g} \div 2.016\ \text{g/mol} = 1.98\ \text{mol}\)
          2. Mole ratio \(2:2\), so \(1.98\ \text{mol}\ \ce{H2O}\)
          3. Mass: \(1.98\ \text{mol} \times 18.02\ \text{g/mol} \approx 36\ \text{g}\) (2 significant figures)
          """
        ],
        practice: %{
          prompt:
            ~S"How many grams of \(\ce{NH3}\) form from 10.0 g \(\ce{N2}\) with excess \(\ce{H2}\)? \(\ce{N2 + 3H2 -> 2NH3}\).",
          answer:
            ~S"\(10.0 \div 28.01 = 0.357\ \text{mol}\ \ce{N2}\), times 2 gives \(0.714\ \text{mol}\ \ce{NH3}\), times \(17.03\ \text{g/mol}\) gives **12.2 g**."
        }
      },
      %{
        id: "gas_laws",
        match: ~r/\bgas(es)?\b|pressure|ideal gas|boyle|charles|\batm\b|\btorr\b|\bPV\b/i,
        ladder?: true,
        visual_tip:
          "sketch the container before and after, and label P, V, T and n on each drawing so you can see which ones change.",
        hints: [
          ~S"""
          Which of **P, V, T and n** change in your problem, and which are held constant? Once you know the two that change, which gas law connects them?

          Tell me what you think.
          """,
          ~S"""
          Hint: with \(T\) and \(n\) constant, \(P\) and \(V\) are inversely related (Boyle). If all four matter, use

          $$PV = nRT, \quad R = 0.08206\ \text{L atm mol}^{-1}\text{K}^{-1}$$

          and convert temperature to **Kelvin** first. Which form fits your problem?
          """,
          ~S"""
          Worked example: moles in 5.00 L at 2.00 atm and 300. K.

          $$n = \frac{PV}{RT} = \frac{(2.00)(5.00)}{(0.08206)(300.)} = 0.406\ \text{mol}$$

          Always check units: atm and L pair with \(R = 0.08206\), and \(T\) must be in K.
          """
        ],
        practice: %{
          prompt:
            ~S"A gas occupies 6.00 L at 2.00 atm. What volume does it occupy at 4.00 atm (same \(T\) and \(n\))?",
          answer:
            ~S"Boyle's law: \(P_1V_1 = P_2V_2\), so \(V_2 = (2.00)(6.00) / 4.00 = \) **3.00 L**."
        }
      },
      %{
        id: "periodic_table",
        match:
          ~r/periodic|electronegativ|atomic radius|ionization|\btrends?\b|valence|effective nuclear/i,
        ladder?: true,
        visual_tip:
          "draw a blank periodic table and add two arrows, one across a period and one down a group, for each trend you study.",
        hints: [
          ~S"""
          Let's predict before I tell you anything. Look at Period 3, from Na to Cl.

          Moving left to right, what happens to the number of **protons**, and to the number of **inner electron shells**? Based on that, what do you predict for atomic radius?
          """,
          ~S"""
          Hint: across a period, protons increase but electrons go into the *same* shell, so the effective nuclear charge \(Z_\text{eff}\) rises and pulls the electrons in.

          Down a group, what changes about the number of shells? Use both ideas to predict how **ionization energy** changes in each direction.
          """,
          ~S"""
          Full picture:

          - Atomic radius **decreases** left to right (higher \(Z_\text{eff}\)) and **increases** down a group (more shells).
          - Ionization energy and electronegativity move the **opposite** way.

          Worked example, rank Mg, Si and Cl by first ionization energy: all three are in Period 3 and \(Z_\text{eff}\) rises from Mg to Cl, so

          $$\ce{Mg} < \ce{Si} < \ce{Cl}$$
          """
        ],
        practice: %{
          prompt:
            ~S"Rank \(\ce{Na}\), \(\ce{Mg}\) and \(\ce{Al}\) by increasing atomic radius and explain using \(Z_\text{eff}\).",
          answer:
            ~S"\(\ce{Al} < \ce{Mg} < \ce{Na}\). Same shell, but \(Z_\text{eff}\) increases from Na to Al, so the radius shrinks."
        }
      },
      %{
        id: "image",
        profile_key: "mechanism",
        match: nil,
        ladder?: true,
        visual_tip: nil,
        hints: [
          ~S"""
          Thanks for the image of your mechanism. In this scripted preview I can't read the picture yet, so once the real model is connected I'll trace your arrows myself. For now, walk me through it:

          Which **step** are you least sure about, and where does your first curved arrow start and end?
          """,
          ~S"""
          Check every curved arrow against two rules:

          - It starts at **electrons** (a lone pair or a bond), never at an atom.
          - It ends at an atom or bond that can **accept** electrons.

          Does each arrow in your drawing pass both?
          """,
          ~S"""
          The most common mistakes in mechanism drawings:

          1. An arrow that starts at an atom instead of a lone pair or bond.
          2. Missing formal charges on intermediates.
          3. Forgetting that the leaving group takes the bonding pair with it.

          Send the step you're stuck on as text and I'll work through it with you.
          """
        ],
        practice: nil
      },
      %{
        id: "greeting",
        match: nil,
        ladder?: false,
        visual_tip: nil,
        hints: [
          ~S"""
          Hi, I'm DOT. Ask me anything in chemistry, attach a picture of a mechanism, or ask for a new practice problem. I'll guide you with hints first and give full steps when you ask.
          """
        ],
        practice: nil
      },
      %{
        id: "general",
        match: nil,
        ladder?: false,
        visual_tip: nil,
        hints: [
          ~S"""
          I'm running in scripted preview mode, so I only know a few topics right now: **periodic trends, stoichiometry, balancing equations, gas laws and reaction mechanisms**. Try asking about one of those, attach a picture of a mechanism, or say "give me a new practice problem".
          """
        ],
        practice: nil
      }
    ]
  end
end
