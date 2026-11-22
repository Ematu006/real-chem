# Arrange the Torus project as the CHEM 8C course, modelled on REAL Chem.
# torus_push.py runs it after torus_qb_sync.exs, inside the live node:
#
#   TorusLayout.apply("<project slug>", "/tmp/qb/layout.json")
#
# layout.json = torus_course.json plus, from every built bank, where its
# questions go (see torus_push.py). The result:
#
#   Introduction to CHEM 8C                         page
#   Unit N: <title>                                 container per torus_course.json unit
#     Introduction to <title>                       page
#     Module: <chapter title> (Ch. 20)              the book's chapter container
#       20 Why This Chapter?, 20.1 ... 20.n         concept pages: textbook problems as
#                                                   Learn by Doing, practice questions as
#                                                   Did I Get This? (torus_placement.json)
#       Additional Problems, Key Terms, Summary, Summary of Reactions, Chemistry Matters
#       <chapter title> Module Checkpoint           graded, from the chapter's HW banks
#     <title> Unit Checkpoint                       graded, draws the unit's exam questions
#   Appendix A: Textbook Chapters Outside CHEM 8C   the other chapters
#   Appendix B: Textbook Preface and Appendices
#
# Checkpoints use REAL Chem's settings: 3 attempts, best score, targeted retakes
# (only missed questions), scored at the end, same questions each attempt.
# Hints are off by default in course sections.
#
# Everything is keyed by legacy ids (book:chNN for chapters, qb:... for what
# this script creates), so re-running converges instead of duplicating, and
# only resources whose content, settings or children differ get a revision.

defmodule TorusLayout do
  alias Oli.Authoring.Course
  alias Oli.Authoring.Editing.ContainerEditor
  alias Oli.Publishing.{AuthoringResolver, ChangeTracker}
  alias Oli.Resources.{ResourceType, ScoringStrategy}

  @book "https://openstax.org/details/books/organic-chemistry"
  @end_order [
    {~r/^\d+ Additional Problems$/, 3},
    {~r/^\d+ Key Terms$/, 4},
    {~r/^\d+ Summary$/, 5},
    {~r/^\d+ Summary of Reactions$/, 6},
    {~r/^\d+ Chemistry Matters/, 7}
  ]

  def apply(slug, path) do
    layout = path |> File.read!() |> Jason.decode!()
    author = Oli.Accounts.get_author_by_email(System.get_env("ADMIN_EMAIL"))
    project = Course.get_project_by_slug(slug) || raise "no project #{slug}"
    ctx = %{slug: slug, author: author, project: project, changed: :counters.new(1, [])}

    labels(project)
    chapters = chapter_containers(ctx)
    titles = Map.new(chapters, fn {n, id} -> {n, base_title(fresh(ctx, id).title)} end)
    index = legacy_index(slug)
    units = layout["course"]["units"]
    unit_chapters = units |> Enum.flat_map(& &1["chapters"]) |> MapSet.new()

    # Chapter containers: "<title> (Ch. N)".
    for {n, id} <- chapters do
      update(ctx, fresh(ctx, id), %{title: "#{titles[n]} (Ch. #{n})"})
    end

    # Pages and containers this layout owns.
    intro_id = ensure_page(ctx, index, "qb:page:course-intro", "Introduction to CHEM 8C",
      course_intro(layout["course"]), %{})

    hw = Enum.group_by(layout["homework"], & &1["chapter"])

    checkpoints =
      for {n, banks} <- hw, into: %{} do
        {n, ensure_page(ctx, index, "qb:page:ch#{pad(n)}-checkpoint",
           "#{titles[n]} Module Checkpoint", module_checkpoint(banks, index), checkpoint_settings())}
      end

    unit_ids =
      for u <- units, into: %{} do
        n = u["number"]
        cont = ensure_container(ctx, index, "qb:unit:#{n}", u["title"])
        uintro = ensure_page(ctx, index, "qb:page:unit-#{n}-intro", "Introduction to #{u["title"]}",
          unit_intro(u, titles, checkpoints, layout["exam_units"]), %{})

        count = Map.get(layout["exam_units"], "#{n}", 0)
        tag = find_tag(slug, "8C Unit #{n}")

        ucheck =
          if count > 0 and tag do
            ensure_page(ctx, index, "qb:page:unit-#{n}-checkpoint", "#{u["title"]} Unit Checkpoint",
              unit_checkpoint(n, tag, count), checkpoint_settings())
          else
            retire(ctx, index["qb:page:unit-#{n}-checkpoint"])
            nil
          end

        {n, %{container: cont, intro: uintro, checkpoint: ucheck, chapters: u["chapters"]}}
      end

    app_a = ensure_container(ctx, index, "qb:appendix:chapters", "Appendix A: Textbook Chapters Outside CHEM 8C")
    app_b = ensure_container(ctx, index, "qb:appendix:book", "Appendix B: Textbook Preface and Appendices")

    # Retire the per-bank pages of the earlier layout and checkpoints no longer needed.
    for {key, rev} <- index, String.starts_with?(key, "qb:page:bank_"), do: retire(ctx, rev)

    for {key, rev} <- index, Regex.match?(~r/^qb:page:ch(\d+)-checkpoint$/, key) do
      [_, n] = Regex.run(~r/^qb:page:ch(\d+)-checkpoint$/, key)
      unless Map.has_key?(hw, String.to_integer(n)), do: retire(ctx, rev)
    end

    # Concept pages: Learn by Doing everywhere, Did I Get This? in 8C chapters.
    digt = digt_by_section(layout["practice"], index)

    for {n, id} <- chapters, page <- fresh(ctx, id).children |> revs(ctx), page_type?(page), not owned?(page) do
      section = case Regex.run(~r/^(\d+\.\d+) /, page.title) do
        [_, s] -> s
        nil -> nil
      end

      ids = if MapSet.member?(unit_chapters, n), do: Map.get(digt, section, []), else: []
      update(ctx, page, %{content: concept_page(page.content, ids)})
    end

    # Hierarchy, built last from fresh revisions.
    for {n, id} <- chapters do
      cont = fresh(ctx, id)
      set_children(ctx, cont, chapter_order(ctx, cont.children, checkpoints[n]))
    end

    for {_, u} <- unit_ids do
      kids = [u.intro] ++ Enum.map(u.chapters, &chapters[&1]) ++ List.wrap(u.checkpoint)
      set_children(ctx, fresh(ctx, u.container), kids)
    end

    ours = MapSet.new([intro_id, app_a, app_b] ++ Enum.map(unit_ids, fn {_, u} -> u.container end))
    root = AuthoringResolver.root_container(slug)
    root_kids = revs(root.children, ctx)

    # Pages left at the root (the preface and the book's appendices) go to Appendix B.
    # New pages this script made are created at the root too; they are placed above.
    stray_pages =
      root_kids
      |> Enum.filter(&(page_type?(&1) and not owned?(&1) and not MapSet.member?(ours, &1.resource_id)))
      |> Enum.map(& &1.resource_id)

    app_b_rev = fresh(ctx, app_b)
    set_children(ctx, app_b_rev, Enum.uniq(app_b_rev.children ++ stray_pages))

    others = for n <- 1..31, not MapSet.member?(unit_chapters, n), do: chapters[n]
    set_children(ctx, fresh(ctx, app_a), others)

    moved = MapSet.new(stray_pages ++ Map.values(chapters))

    extra =
      root_kids
      |> Enum.reject(&owned?/1)
      |> Enum.map(& &1.resource_id)
      |> Enum.reject(&(MapSet.member?(ours, &1) or MapSet.member?(moved, &1)))

    units_in_order = units |> Enum.map(& &1["number"]) |> Enum.map(&unit_ids[&1].container)
    set_children(ctx, AuthoringResolver.root_container(slug), [intro_id] ++ units_in_order ++ extra ++ [app_a, app_b])

    IO.puts("layout applied: #{:counters.get(ctx.changed, 1)} resources changed")
    :ok
  end

  # -- hierarchy ---------------------------------------------------------------

  defp chapter_containers(ctx) do
    index = legacy_index(ctx.slug)
    keys = Enum.map(1..31, &"book:ch#{pad(&1)}")

    if Enum.all?(keys, &Map.has_key?(index, &1)) do
      Map.new(1..31, &{&1, index["book:ch#{pad(&1)}"].resource_id})
    else
      # First run: the 31 chapters are the root's containers, in book order.
      root = AuthoringResolver.root_container(ctx.slug)
      conts = root.children |> revs(ctx) |> Enum.filter(&container_type?/1)
      length(conts) == 31 || raise "expected 31 chapter containers at the root, found #{length(conts)}"

      for {c, n} <- Enum.with_index(conts, 1), into: %{} do
        {:ok, _} = ChangeTracker.track_revision(ctx.slug, c, %{legacy: %{id: "book:ch#{pad(n)}"}, author_id: ctx.author.id})
        {n, c.resource_id}
      end
    end
  end

  # REAL Chem's module order: concept pages, extra practice, summaries, then the checkpoint.
  defp chapter_order(ctx, children, checkpoint) do
    children
    |> revs(ctx)
    |> Enum.with_index()
    |> Enum.reject(fn {r, _} -> r.deleted or (r.legacy && String.starts_with?(r.legacy.id || "", "qb:page:")) end)
    |> Enum.map(fn {r, i} -> {rank(r), i, r.resource_id} end)
    |> Enum.sort()
    |> Enum.map(fn {_, _, id} -> id end)
    |> Kernel.++(List.wrap(checkpoint))
  end

  defp rank(r) do
    cond do
      Regex.match?(~r/^\d+ Why This Chapter/, r.title) -> {0, 0, 0}
      m = Regex.run(~r/^(\d+)\.(\d+) /, r.title) -> {1, String.to_integer(Enum.at(m, 2)), 0}
      true ->
        case Enum.find(@end_order, fn {re, _} -> Regex.match?(re, r.title) end) do
          {_, k} -> {k, 0, 0}
          nil -> {2, 0, 0}
        end
    end
  end

  defp set_children(ctx, cont, kids) do
    kids = Enum.reject(kids, &is_nil/1)
    if cont.children != kids, do: bump(ctx, ChangeTracker.track_revision(ctx.slug, cont, %{children: kids, author_id: ctx.author.id}))
  end

  # -- resources -------------------------------------------------------------

  defp ensure_page(ctx, index, key, title, content, settings) do
    attrs = Map.merge(%{title: title, content: content, graded: false}, settings)

    case index[key] do
      nil ->
        root = AuthoringResolver.root_container(ctx.slug)

        {:ok, rev} =
          ContainerEditor.add_new(
            root,
            Map.merge(attrs, %{
              objectives: %{"attached" => []},
              children: [],
              resource_type_id: ResourceType.id_for_page(),
              scoring_strategy_id: Map.get(settings, :scoring_strategy_id, ScoringStrategy.get_id_by_type("best")),
              legacy: %{id: key}
            }),
            ctx.author,
            ctx.project
          )

        :counters.add(ctx.changed, 1, 1)
        rev.resource_id

      rev ->
        update(ctx, fresh(ctx, rev.resource_id), Map.put(attrs, :deleted, false))
        rev.resource_id
    end
  end

  defp ensure_container(ctx, index, key, title) do
    case index[key] do
      nil ->
        root = AuthoringResolver.root_container(ctx.slug)

        {:ok, rev} =
          ContainerEditor.add_new(
            root,
            %{
              title: title,
              objectives: %{"attached" => []},
              children: [],
              content: %{"model" => []},
              resource_type_id: ResourceType.id_for_container(),
              legacy: %{id: key}
            },
            ctx.author,
            ctx.project
          )

        :counters.add(ctx.changed, 1, 1)
        rev.resource_id

      rev ->
        update(ctx, fresh(ctx, rev.resource_id), %{title: title, deleted: false})
        rev.resource_id
    end
  end

  defp retire(_ctx, nil), do: :ok
  defp retire(_ctx, %{deleted: true}), do: :ok
  defp retire(ctx, rev), do: bump(ctx, ChangeTracker.track_revision(ctx.slug, fresh(ctx, rev.resource_id), %{deleted: true, author_id: ctx.author.id}))

  defp update(ctx, rev, changes) do
    diff = Enum.reject(changes, fn {k, v} -> Map.get(rev, k) == v end) |> Map.new()
    if diff != %{}, do: bump(ctx, ChangeTracker.track_revision(ctx.slug, rev, Map.put(diff, :author_id, ctx.author.id)))
  end

  defp bump(ctx, {:ok, _}), do: :counters.add(ctx.changed, 1, 1)

  defp checkpoint_settings do
    %{
      graded: true,
      max_attempts: 3,
      scoring_strategy_id: ScoringStrategy.get_id_by_type("best"),
      retake_mode: :targeted,
      batch_scoring: true,
      replacement_strategy: :none,
      assessment_mode: :traditional
    }
  end

  defp labels(project) do
    want = %{unit: "Unit", module: "Module", section: "Section"}
    have = project.customizations && Map.take(Map.from_struct(project.customizations), [:unit, :module, :section])
    if have != want, do: {:ok, _} = Course.update_project(project, %{customizations: want})
  end

  # -- page content ----------------------------------------------------------

  # Textbook problems become Learn by Doing; the page's practice questions are
  # one Did I Get This? group just before the attribution footer.
  def concept_page(content, digt_ids) do
    model = (content || %{})["model"] || []
    has_refs = Enum.any?(model, &match?(%{"type" => "activity-reference"}, &1))

    model =
      model
      |> Enum.reject(&match?(%{"type" => "group", "id" => "qb-digt"}, &1))
      |> then(fn m -> if has_refs, do: Enum.map(m, &drop_problems_heading/1), else: m end)
      |> Enum.reject(&match?(%{"type" => "content", "children" => []}, &1))
      |> wrap_lbd()

    model =
      if digt_ids == [] do
        model
      else
        group = %{"type" => "group", "id" => "qb-digt", "layout" => "vertical", "purpose" => "didigetthis",
                  "children" => Enum.map(digt_ids, &ref/1)}
        footer = Enum.find_index(model, &footer?/1) || length(model)
        List.insert_at(model, footer, group)
      end

    Map.put(content || %{"version" => "0.1.0"}, "model", model)
  end

  defp drop_problems_heading(%{"type" => "content", "children" => kids} = c) do
    %{c | "children" => Enum.reject(kids, &match?(%{"type" => "h2", "children" => [%{"text" => "Problems"}]}, &1))}
  end

  defp drop_problems_heading(item), do: item

  defp wrap_lbd(model) do
    model
    |> Enum.chunk_by(&match?(%{"type" => "activity-reference"}, &1))
    |> Enum.flat_map(fn
      [%{"type" => "activity-reference", "activity_id" => first} | _] = refs ->
        [%{"type" => "group", "id" => "lbd-#{first}", "layout" => "vertical", "purpose" => "learnbydoing", "children" => refs}]

      items ->
        items
    end)
  end

  defp footer?(%{"type" => "content", "children" => [%{"type" => "p", "children" => [%{"text" => "Access for free at" <> _} | _]} | _]}), do: true
  defp footer?(_), do: false

  defp digt_by_section(practice, index) do
    practice
    |> Enum.filter(&(&1["section"] && index[&1["key"]] && not index[&1["key"]].deleted))
    |> Enum.group_by(& &1["section"], &index[&1["key"]].resource_id)
  end

  defp ref(id), do: %{"type" => "activity-reference", "id" => "ref-#{id}", "activity_id" => id, "children" => []}

  defp course_intro(course) do
    paras = Enum.with_index(course["course_intro"], 1) |> Enum.map(fn {t, i} -> p("ci#{i}", [%{"text" => t}]) end)

    page([
      content("ci", paras ++ [p("ci-book", [
        %{"text" => "Read the textbook online: "},
        %{"type" => "a", "id" => "ci-a", "href" => @book, "children" => [%{"text" => "Organic Chemistry: A Tenth Edition (OpenStax)."}]}
      ])])
    ])
  end

  defp unit_intro(u, titles, checkpoints, exam_units) do
    n = u["number"]
    mods = for c <- u["chapters"], do: li("ui-m#{c}", "Chapter #{c}: #{titles[c]}")

    graded =
      (for c <- u["chapters"], Map.has_key?(checkpoints, c), do: li("ui-g#{c}", "#{titles[c]} Module Checkpoint")) ++
        if(Map.get(exam_units, "#{n}", 0) > 0, do: [li("ui-gu", "#{u["title"]} Unit Checkpoint")], else: [])

    problems =
      if u["problems"] in [nil, ""],
        do: [],
        else: [
          h2("ui-h3", "Suggested textbook problems"),
          p("ui-p3", [%{"text" => u["problems"]}]),
          p("ui-p4", [%{"text" => "They are in each chapter's Additional Problems page. They are not graded; work them once while you study and again, without the book, before the exam."}])
        ]

    page([
      content("ui", [p("ui-p1", [%{"text" => u["intro"]}]), h2("ui-h1", "Modules in this unit"), ul("ui-l1", mods)] ++
        if(graded == [], do: [], else: [h2("ui-h2", "Graded checkpoints"), ul("ui-l2", graded)]) ++ problems)
    ])
  end

  defp module_checkpoint(banks, index) do
    sections =
      banks
      |> Enum.sort_by(& &1["sort"])
      |> Enum.flat_map(fn b ->
        ids = for k <- b["keys"], index[k] && not index[k].deleted, do: index[k].resource_id
        [content("mc-#{b["bank_id"]}", [h2("mc-h-#{b["bank_id"]}", b["topic"])]) | Enum.map(ids, &ref/1)]
      end)

    page([content("mc", [p("mc-p1", [%{"text" => "Module Checkpoint. Answer every question, then submit. You have 3 attempts and your best score counts; a retake gives you only the questions you missed. Feedback and the correct answers appear after you submit."}])])] ++
      sections ++ [credit()])
  end

  defp unit_checkpoint(n, tag, count) do
    page([
      content("uc", [p("uc-p1", [%{"text" => "Unit Checkpoint: #{count} questions drawn from this unit's exam questions. You have 3 attempts and your best score counts; a retake gives you only the questions you missed. Feedback and the correct answers appear after you submit."}])]),
      %{"type" => "selection", "id" => "qb-sel-unit-#{n}", "count" => count, "pointsPerActivity" => 1, "purpose" => "none",
        "logic" => %{"conditions" => %{"operator" => "all", "children" => [%{"fact" => "tags", "operator" => "contains", "value" => [tag]}]}}},
      credit()
    ])
  end

  defp credit do
    content("qb-credit", [p("qb-credit-p", [
      %{"text" => "Questions by Joshua Hartman, adapted from problems in ", "em" => true},
      %{"type" => "a", "id" => "qb-credit-a", "href" => @book, "children" => [%{"text" => "Organic Chemistry: A Tenth Edition", "em" => true}]},
      %{"text" => " by John McMurry, © 2023 Rice University (OpenStax), CC BY-NC-SA 4.0. Access for free at openstax.org.", "em" => true}
    ])])
  end

  defp page(model), do: %{"version" => "0.1.0", "model" => model}
  defp content(id, kids), do: %{"type" => "content", "id" => id, "children" => kids}
  defp p(id, kids), do: %{"type" => "p", "id" => id, "children" => kids}
  defp h2(id, text), do: %{"type" => "h2", "id" => id, "children" => [%{"text" => text}]}
  defp ul(id, items), do: %{"type" => "ul", "id" => id, "style" => "disc", "children" => items}
  defp li(id, text), do: %{"type" => "li", "id" => id, "children" => [p(id <> "p", [%{"text" => text}])]}

  # -- lookups ---------------------------------------------------------------

  defp legacy_index(slug) do
    AuthoringResolver.all_revisions(slug)
    |> Enum.filter(&(&1.legacy && &1.legacy.id))
    |> Map.new(&{&1.legacy.id, &1})
  end

  defp find_tag(slug, title) do
    AuthoringResolver.all_revisions(slug)
    |> Enum.find(&(&1.resource_type_id == ResourceType.id_for_tag() and &1.title == title and not &1.deleted))
    |> case do
      nil -> nil
      r -> r.resource_id
    end
  end

  defp fresh(ctx, id), do: AuthoringResolver.from_resource_id(ctx.slug, id)
  defp revs(ids, ctx), do: AuthoringResolver.from_resource_id(ctx.slug, ids) |> Enum.reject(&is_nil/1)
  defp owned?(r), do: r.legacy != nil and String.starts_with?(r.legacy.id || "", ["qb:", "book:"])
  defp page_type?(r), do: r.resource_type_id == ResourceType.id_for_page()
  defp container_type?(r), do: r.resource_type_id == ResourceType.id_for_container()
  defp base_title(t), do: Regex.replace(~r/ \(Ch\. \d+\)$/, t, "")
  defp pad(n), do: n |> Integer.to_string() |> String.pad_leading(2, "0")
end
