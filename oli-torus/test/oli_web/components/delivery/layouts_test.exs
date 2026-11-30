defmodule OliWeb.Components.Delivery.LayoutsTest do
  use OliWeb.ConnCase, async: true

  import Phoenix.LiveViewTest

  alias OliWeb.Components.Delivery.Layouts
  alias OliWeb.Common.SessionContext
  alias Oli.Delivery.Sections.Section
  alias Oli.Authoring.Course.Project
  alias Oli.Accounts.User
  alias Oli.Resources.Collaboration.CollabSpaceConfig
  alias OliWeb.Workspaces.SubMenuItem
  alias OliWeb.Workspaces.Utils, as: WorkspaceUtils

  describe "header/1" do
    test "renders header with logo if include_logo is true" do
      assigns = %{
        include_logo: true,
        preview_mode: false,
        section: %Section{id: 1, brand: nil, lti_1p3_deployment: nil},
        ctx: %SessionContext{
          user: %User{id: 1},
          browser_timezone: "America/Montevideo",
          is_liveview: true,
          author: nil,
          local_tz: "America/Montevideo"
        },
        sidebar_expanded: true,
        is_admin: true
      }

      assert render_component(&Layouts.header/1, assigns) =~ "header_logo_button"
    end

    test "renders logos with descriptive alt text" do
      assigns = %{
        include_logo: true,
        preview_mode: false,
        section: %Section{id: 1, brand: nil, lti_1p3_deployment: nil},
        ctx: %SessionContext{
          user: %User{id: 1},
          browser_timezone: "America/Montevideo",
          is_liveview: true,
          author: nil,
          local_tz: "America/Montevideo"
        },
        sidebar_expanded: true,
        is_admin: true
      }

      html = render_component(&Layouts.header/1, assigns)

      assert html =~ ~s(alt="OLI Torus logo")
    end

    test "does not offset the header in normal delivery mode" do
      assigns = %{
        include_logo: true,
        preview_mode: false,
        section: %Section{
          id: 1,
          slug: "test-section",
          title: "Test Section",
          brand: nil,
          lti_1p3_deployment: nil
        },
        ctx: %SessionContext{
          user: %User{id: 1},
          browser_timezone: "America/Montevideo",
          is_liveview: true,
          author: nil,
          local_tz: "America/Montevideo"
        },
        sidebar_expanded: true,
        is_admin: true
      }

      html = render_component(&Layouts.header/1, assigns)

      assert html =~ "top-0"
      assert html =~ "z-50"
      refute html =~ "top-20"
      refute html =~ "z-[60]"
    end

    test "offsets the header below the instructor preview banner in instructor preview mode" do
      assigns = %{
        include_logo: true,
        preview_mode: true,
        instructor_preview_return: %{path: "/sections/test-section/remix", label: "Return"},
        section: %Section{
          id: 1,
          slug: "test-section",
          title: "Test Section",
          brand: nil,
          lti_1p3_deployment: nil
        },
        ctx: %SessionContext{
          user: %User{id: 1},
          browser_timezone: "America/Montevideo",
          is_liveview: true,
          author: nil,
          local_tz: "America/Montevideo"
        },
        sidebar_expanded: true,
        is_admin: true
      }

      html = render_component(&Layouts.header/1, assigns)

      assert html =~ "top-20"
      assert html =~ "z-[60]"
    end
  end

  describe "logo_img/1" do
    test "renders workspace logos with contain sizing so aspect ratio is preserved" do
      html = render_component(&Layouts.logo_img/1, %{section: nil})

      assert html =~ "max-h-9"
      assert html =~ "max-w-full"
      assert html =~ "w-auto"
      assert html =~ "object-contain"
      refute html =~ "object-cover"
    end
  end

  describe "title/1" do
    test "renders resource title if provided" do
      assigns = %{resource_title: "Test Resource", rest: %{class: "custom-class"}}
      assert render_component(&Layouts.title/1, assigns) =~ "Test Resource"
      assert render_component(&Layouts.title/1, assigns) =~ "custom-class"
    end

    test "renders section title if provided" do
      assigns = %{
        section: %Section{title: "Test Section", brand: nil, lti_1p3_deployment: nil},
        rest: %{class: "custom-class"},
        preview_mode: false
      }

      assert render_component(&Layouts.title/1, assigns) =~ "Test Section"
      assert render_component(&Layouts.title/1, assigns) =~ "custom-class"
    end

    test "does not append '(Preview Mode)' when preview_mode is true" do
      assigns = %{
        section: %Section{title: "Test Section", brand: nil, lti_1p3_deployment: nil},
        preview_mode: true,
        rest: %{class: "custom-class"}
      }

      html = render_component(&Layouts.title/1, assigns)

      assert html =~ "Test Section"
      refute html =~ "Preview Mode"
    end

    test "renders project title if provided" do
      assigns = %{project: %Project{title: "Test Project"}, rest: %{class: "custom-class"}}
      assert render_component(&Layouts.title/1, assigns) =~ "Test Project"
      assert render_component(&Layouts.title/1, assigns) =~ "custom-class"
    end

    test "does not render anything if no title is provided" do
      assigns = %{rest: %{class: "custom-class"}}
      assert render_component(&Layouts.title/1, assigns) == "\n\n"
    end
  end

  describe "template_preview_banner/1" do
    test "renders preview banner with exit action when template preview mode is active" do
      html =
        render_component(&Layouts.template_preview_banner/1, %{
          template_preview_mode: true,
          template_preview_exit_path: "/authoring/template_preview/exit"
        })

      assert html =~ "Preview Mode"
      assert html =~ "Exit Preview"
      assert html =~ "/authoring/template_preview/exit"
      assert html =~ "bg-[#deecff]"
      assert html =~ "border-[#8ab8e5]"
    end

    test "does not render when template preview mode is inactive" do
      assert render_component(&Layouts.template_preview_banner/1, %{
               template_preview_mode: false,
               template_preview_exit_path: nil
             }) =~ ""
    end
  end

  describe "user_given_name/1" do
    test "returns 'Guest' if user is a guest" do
      ctx = %SessionContext{
        user: %User{guest: true},
        browser_timezone: "America/Montevideo",
        is_liveview: true,
        author: nil,
        local_tz: "America/Montevideo"
      }

      assert Layouts.user_given_name(ctx) == "Guest"
    end

    test "returns user's given_name if user is present" do
      ctx = %SessionContext{
        user: %User{id: 1, given_name: "John"},
        browser_timezone: "America/Montevideo",
        is_liveview: true,
        author: nil,
        local_tz: "America/Montevideo"
      }

      assert Layouts.user_given_name(ctx) == "John"
    end
  end

  describe "user_name/1" do
    test "returns 'Guest' if user is a guest" do
      ctx = %SessionContext{
        user: %User{guest: true},
        browser_timezone: "America/Montevideo",
        is_liveview: true,
        author: nil,
        local_tz: "America/Montevideo"
      }

      assert Layouts.user_name(ctx) == "Guest"
    end

    test "returns user's name if user is present" do
      ctx = %SessionContext{
        user: %User{name: "John Doe"},
        browser_timezone: "America/Montevideo",
        is_liveview: true,
        author: nil,
        local_tz: "America/Montevideo"
      }

      assert Layouts.user_name(ctx) == "John Doe"
    end
  end

  describe "show_collab_space?/1" do
    test "returns false if config is nil" do
      assert Layouts.show_collab_space?(nil) == false
    end

    test "returns false if status is disabled" do
      assert Layouts.show_collab_space?(%CollabSpaceConfig{status: :disabled}) == false
    end

    test "returns true otherwise" do
      assert Layouts.show_collab_space?(%CollabSpaceConfig{status: :enabled}) == true
    end
  end

  describe "sidebar_nav/1" do
    test "renders mobile menu as a full-screen overlay with settings" do
      assigns = %{
        ctx: %SessionContext{
          user: %User{id: 1, name: "Test User", platform_roles: []},
          browser_timezone: "America/Montevideo",
          is_liveview: true,
          author: nil,
          local_tz: "America/Montevideo"
        },
        is_admin: false,
        section: %Section{
          id: 1,
          title: "Test Section",
          slug: "test-section",
          brand: nil,
          lti_1p3_deployment: nil
        },
        active_tab: :index,
        sidebar_expanded: true,
        notes_enabled: false,
        discussions_enabled: false,
        preview_mode: false,
        has_scheduled_resources?: false,
        notification_badges: %{}
      }

      html = render_component(&Layouts.sidebar_nav/1, assigns)

      assert html =~ ~s(id="mobile-nav-menu")
      assert html =~ "fixed"
      assert html =~ "inset-0"
      assert html =~ "h-[100dvh]"
      assert html =~ ~s(aria-label="Close menu")
      assert html =~ ~s(aria-label="Settings")
      assert html =~ "Exit Course"
    end
  end

  defp sidebar_assigns(active_tab) do
    %{
      section: %Section{
        id: 1,
        title: "Test Section",
        slug: "test-section",
        brand: nil,
        lti_1p3_deployment: nil,
        contains_explorations: false,
        contains_deliberate_practice: false
      },
      active_tab: active_tab,
      preview_mode: false,
      sidebar_expanded: true,
      notes_enabled: false,
      discussions_enabled: false,
      has_scheduled_resources?: true,
      notification_badges: %{},
      platform: "desktop"
    }
  end

  describe "sidebar_links/1" do
    test "renders the primary student tabs in order with the active one marked" do
      html = render_component(&Layouts.sidebar_links/1, sidebar_assigns(:learn))

      home = :binary.match(html, ~s(id="desktop_home_nav_link")) |> elem(0)
      learn = :binary.match(html, ~s(id="desktop_learn_nav_link")) |> elem(0)
      schedule = :binary.match(html, ~s(id="desktop_schedule_nav_link")) |> elem(0)

      assert home < learn
      assert learn < schedule

      # only the active tab gets the accent bar
      assert length(String.split(html, "bg-Fill-Buttons-fill-primary")) == 2
    end

    test "groups secondary tabs under More only when one of them exists" do
      refute render_component(&Layouts.sidebar_links/1, sidebar_assigns(:index)) =~ "More"

      html =
        render_component(
          &Layouts.sidebar_links/1,
          Map.put(sidebar_assigns(:index), :notes_enabled, true)
        )

      assert html =~ "More"
      assert html =~ ~s(id="desktop_discussions_nav_link")
    end
  end

  describe "sidebar_links/1 and the Question Bank" do
    setup do
      previous = Application.get_env(:oli, Oli.QuestionBank, [])
      Application.put_env(:oli, Oli.QuestionBank, Keyword.put(previous, :enabled, true))
      on_exit(fn -> Application.put_env(:oli, Oli.QuestionBank, previous) end)
    end

    test "has no standalone Question Bank tab even when the Question Bank is enabled" do
      assert Oli.QuestionBank.enabled?()

      for tab <- [:index, :learn, :question_bank] do
        html = render_component(&Layouts.sidebar_links/1, sidebar_assigns(tab))

        refute html =~ "question_bank_nav_link"
        refute html =~ "Question Bank"
        refute html =~ "/question_bank"
      end
    end
  end

  describe "dialogue_window_visible?/2" do
    test "shows the floating dialogue widget on regular student pages" do
      section = %Section{id: 1, slug: "test-section"}

      for tab <- [:index, :learn, :schedule, :assignments, :question_bank, nil] do
        assert Layouts.dialogue_window_visible?(section, tab)
      end
    end

    test "hides the floating dialogue widget on the dedicated DOT page" do
      refute Layouts.dialogue_window_visible?(%Section{id: 1, slug: "test-section"}, :dot)
    end

    test "never renders without a section" do
      refute Layouts.dialogue_window_visible?(nil, :index)
    end
  end

  describe "workspace_sidebar_nav/1" do
    test "renders mobile menu as a full-screen overlay with settings" do
      assigns = %{
        ctx: %SessionContext{
          user: %User{id: 1, name: "Test User", platform_roles: []},
          browser_timezone: "America/Montevideo",
          is_liveview: true,
          author: nil,
          local_tz: "America/Montevideo"
        },
        is_admin: false,
        active_workspace: :student,
        active_view: nil,
        sidebar_expanded: true,
        preview_mode: false,
        section: %Section{
          id: 1,
          title: "Test Section",
          slug: "test-section",
          brand: nil,
          lti_1p3_deployment: nil
        },
        resource_title: "Workspace",
        resource_slug: nil,
        show_desktop: true
      }

      html = render_component(&Layouts.workspace_sidebar_nav/1, assigns)

      assert html =~ ~s(id="mobile-nav-menu")
      assert html =~ "fixed"
      assert html =~ "inset-0"
      assert html =~ "h-[100dvh]"
      assert html =~ ~s(aria-label="Close menu")
      assert html =~ ~s(aria-label="Settings")
      assert html =~ "Exit Course"
    end

    test "renders template update badge on Publish when sidebar is expanded but submenu is collapsed" do
      assigns = %{
        hierarchy: [
          %SubMenuItem{
            text: "Publish",
            view: :author_publish,
            badge_key: :template_updates,
            children: [
              %SubMenuItem{text: "Review", view: :review, parent_view: :author_publish},
              %SubMenuItem{text: "Publish", view: :publish, parent_view: :author_publish},
              %SubMenuItem{
                text: "Templates",
                view: :products,
                parent_view: :author_publish,
                badge_key: :template_updates
              }
            ]
          }
        ],
        resource_slug: "project-slug",
        resource_title: "Project",
        active_workspace: :course_author,
        active_view: :overview,
        sidebar_expanded: true,
        notification_badges: %{template_updates: 13}
      }

      html = render_component(&WorkspaceUtils.sub_menu/1, assigns)

      assert html =~ "button_for_author_publish"
      assert html =~ ~s(id="publish_badge")
      assert html =~ ~s(id="templates_badge" class="hidden")
      assert length(Regex.scan(~r/>\s*13\s*<\/span>/, html)) == 2
    end

    test "renders template update badge on Templates when Publish submenu is expanded" do
      assigns = %{
        hierarchy: [
          %SubMenuItem{
            text: "Publish",
            view: :author_publish,
            badge_key: :template_updates,
            children: [
              %SubMenuItem{text: "Review", view: :review, parent_view: :author_publish},
              %SubMenuItem{text: "Publish", view: :publish, parent_view: :author_publish},
              %SubMenuItem{
                text: "Templates",
                view: :products,
                parent_view: :author_publish,
                badge_key: :template_updates
              }
            ]
          }
        ],
        resource_slug: "project-slug",
        resource_title: "Project",
        active_workspace: :course_author,
        active_view: :products,
        sidebar_expanded: true,
        notification_badges: %{template_updates: 13}
      }

      html = render_component(&WorkspaceUtils.sub_menu/1, assigns)

      assert html =~ "Templates"
      assert html =~ ~s(id="publish_badge" class="hidden")
      assert html =~ ~s(id="templates_badge")
      refute html =~ ~s(id="templates_badge" class="hidden")
      assert length(Regex.scan(~r/>\s*13\s*<\/span>/, html)) == 2
    end

    test "renders template update badge on Templates when Publish submenu is expanded on Review" do
      assigns = %{
        hierarchy: [
          %SubMenuItem{
            text: "Publish",
            view: :author_publish,
            badge_key: :template_updates,
            children: [
              %SubMenuItem{text: "Review", view: :review, parent_view: :author_publish},
              %SubMenuItem{text: "Publish", view: :publish, parent_view: :author_publish},
              %SubMenuItem{
                text: "Templates",
                view: :products,
                parent_view: :author_publish,
                badge_key: :template_updates
              }
            ]
          }
        ],
        resource_slug: "project-slug",
        resource_title: "Project",
        active_workspace: :course_author,
        active_view: :review,
        sidebar_expanded: true,
        notification_badges: %{template_updates: 13}
      }

      html = render_component(&WorkspaceUtils.sub_menu/1, assigns)

      assert html =~ ~s(id="publish_badge" class="hidden")
      assert html =~ ~s(id="templates_badge")
      refute html =~ ~s(id="templates_badge" class="hidden")
    end

    test "renders template update badge on Templates when Publish submenu is expanded on Publish" do
      assigns = %{
        hierarchy: [
          %SubMenuItem{
            text: "Publish",
            view: :author_publish,
            badge_key: :template_updates,
            children: [
              %SubMenuItem{text: "Review", view: :review, parent_view: :author_publish},
              %SubMenuItem{text: "Publish", view: :publish, parent_view: :author_publish},
              %SubMenuItem{
                text: "Templates",
                view: :products,
                parent_view: :author_publish,
                badge_key: :template_updates
              }
            ]
          }
        ],
        resource_slug: "project-slug",
        resource_title: "Project",
        active_workspace: :course_author,
        active_view: :publish,
        sidebar_expanded: true,
        notification_badges: %{template_updates: 13}
      }

      html = render_component(&WorkspaceUtils.sub_menu/1, assigns)

      assert html =~ ~s(id="publish_badge" class="hidden")
      assert html =~ ~s(id="templates_badge")
      refute html =~ ~s(id="templates_badge" class="hidden")
    end

    test "renders template update badge on Publish when the whole sidebar is collapsed" do
      assigns = %{
        hierarchy: [
          %SubMenuItem{
            text: "Publish",
            view: :author_publish,
            badge_key: :template_updates,
            children: [
              %SubMenuItem{text: "Review", view: :review, parent_view: :author_publish},
              %SubMenuItem{text: "Publish", view: :publish, parent_view: :author_publish},
              %SubMenuItem{
                text: "Templates",
                view: :products,
                parent_view: :author_publish,
                badge_key: :template_updates
              }
            ]
          }
        ],
        resource_slug: "project-slug",
        resource_title: "Project",
        active_workspace: :course_author,
        active_view: :overview,
        sidebar_expanded: false,
        notification_badges: %{template_updates: 13}
      }

      html = render_component(&WorkspaceUtils.sub_menu/1, assigns)

      assert html =~ "button_for_author_publish"
      assert html =~ ~s(id="publish_badge")
      refute html =~ ~s(id="publish_badge" class="hidden")
      refute html =~ ~s(id="templates_badge")
      assert Regex.match?(~r/>\s*13\s*<\/span>/, html)
      assert length(Regex.scan(~r/>\s*13\s*<\/span>/, html)) == 1
    end
  end
end
