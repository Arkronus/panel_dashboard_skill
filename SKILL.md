---
name: panel-dashboard
description: Use this skill whenever a user wants to create or iterate on a HoloViz Panel dashboard in OpenCode. It covers requirements, layout and interactions, implementation, and testing in one end-to-end workflow.
---

# Building HoloViz Panel Dashboards

This skill provides a single workflow for creating production-ready dashboards with HoloViz Panel.

## CRITICAL Guidelines

- Follow steps sequentially. Do not skip requirements or layout.
- If the user asks for an example, copy [example_app.py](./references/example_app.py) and run it before major changes.
- Use `uv run ...` for commands to ensure the right environment.
- Run Panel apps with `uv run panel serve <app_file>.py --autoreload --port 5006`.
- **ABSOLUTELY NEVER** run any extra commands in the same terminal where `panel serve` is running.
- Always read terminal output after launch and fix warnings/errors before reporting success.
- Keep all `spec/` files up to date during iteration.

## Spec Files: Documenting Decisions

Each step outputs a file in `spec/`. Create the `spec/` directory at project root if it does not already exist.

## Step 1: Understand Requirements

**Goal**: Define what users need to see and what decisions they must make.

### Key Questions

1. Who uses this dashboard and what actions do they take?
1. What are the top 3-5 questions this dashboard must answer?
1. Which data sources are available (CSV, database, API), and how fresh must they be?
1. Is this single-page, tabbed, or multi-page?

### REQUIRED OUTPUT: spec/1_information_architecture.yaml

Save this before Step 2:

```yaml
# spec/1_information_architecture.yaml
dashboard:
  name: [Name]
  purpose: [One sentence goal]
  audience: [Primary users]

pages:
  - name: [Page or tab name]
    purpose: [What question it answers]
    kpis: [List of key metrics]

data_sources:
  - name: [Source name]
    type: [csv/database/api/function]
    refresh: [static/hourly/daily/on-demand]

decisions:
  - decision: [What was decided]
    reasoning: [Why]
```

### Validation Checklist

- [ ] Every page/tab has a clear purpose
- [ ] KPIs map to user decisions
- [ ] Data sources and refresh needs are documented
- [ ] User confirmed scope and priorities

## Step 2: Design Layout and Interactions

**Goal**: Define how users navigate and explore data.

### Layout Principles

- Choose template intentionally (FastListTemplate, FastGridTemplate, BootstrapTemplate, MaterialTemplate).
- Put global filters in sidebar; keep local controls near affected content.
- Use clear scan flow: KPIs first, then trends, then detail.
- Plan responsive behavior for desktop and mobile from the start.

### REQUIRED OUTPUT: spec/2_interaction_ux.yaml

Save this before Step 3:

```yaml
# spec/2_interaction_ux.yaml
pages:
  - name: [Must match Step 1]
    template: [FastListTemplate/FastGridTemplate/BootstrapTemplate/MaterialTemplate]
    layout_sections:
      sidebar: [Global controls]
      main: [KPIs, charts, tables]
    widgets:
      - name: [Widget name]
        type: [Select/MultiChoice/Slider/DateRangeSlider/etc]
        scope: [global/page/component]
    interactions:
      - source: [Widget or event]
        target: [Component or data function]
        behavior: [filter/update/recompute]

wireframe: |
  [ASCII wireframe for each page/tab]

decisions:
  - decision: [What was decided]
    reasoning: [Why]
```

### Validation Checklist

- [ ] Layout is readable at desktop and mobile sizes
- [ ] Filter placement is intentional and documented
- [ ] Each interaction has a clear trigger and target
- [ ] User approved wireframe before implementation

## Step 3: Implement the Dashboard

**Goal**: Build a working Panel app that matches specs.

### Required Build Flow

1. Copy [example_app.py](./references/example_app.py) to your app file and modify it.
1. Implement data loading strategy using [data_management.md](./references/data_management.md).
1. Implement reactive logic using [reactivity_patterns.md](./references/reactivity_patterns.md).
1. Apply layout and widget decisions from Step 2.
1. Launch app with `uv run panel serve app.py --autoreload --port 5006`.
1. Read terminal output and resolve issues before moving on.

### REQUIRED OUTPUT: spec/3_implementation.yaml

Save this before Step 4:

```yaml
# spec/3_implementation.yaml
implementation:
  app_file: app.py
  run_command: uv run panel serve app.py --autoreload --port 5006
  dependencies:
    - panel
    - [other libs]

data:
  strategy: static/dynamic
  sources:
    - name: [Source name]
      type: csv/database/api/function
      caching: true/false
      refresh_strategy: [none/interval/manual trigger]

reactivity:
  approach: pn.depends/pn.bind/param/hybrid
  callbacks:
    - trigger: [widget or event]
      updates: [component(s)]

spec_compliance:
  followed_specs: true/false
  deviations:
    - spec_item: [Expected]
      actual: [Implemented]
      reason: [Why]
```

### Validation Checklist

- [ ] `panel serve` starts cleanly (no errors)
- [ ] Widgets update the intended components
- [ ] Empty/filter edge states are handled
- [ ] Any deviations are documented

## Step 4: Test and Verify

**Goal**: Confirm dashboard behavior and readiness.

### Basic Testing Flow

1. Open `http://localhost:5006`.
1. Click through all pages/tabs.
1. Exercise every widget and confirm updates.
1. Check terminal/browser console for errors.

### Optional MCP Testing

If Playwright MCP tools are available, run browser validation and screenshots.

```text
Use: playwright:browser_navigate(url="http://localhost:5006")
Use: playwright:browser_click(element="Tab or control", ref="...")
Use: playwright:browser_console_messages()
```

### REQUIRED OUTPUT: spec/4_test_report.yaml

```yaml
# spec/4_test_report.yaml
testing:
  launch:
    successful: true/false
    url: http://localhost:5006
    errors: []

  navigation:
    all_pages_work: true/false
    issues: []

  interactions:
    widgets_verified: true/false
    issues: []

  console:
    no_errors: true/false
    errors_found: []

screenshot_tests:
  performed: true/false
  pages_tested: []
  discrepancies:
    - page: [Page name]
      issue: [Description]
      fixed: true/false
      notes: [Fix details or reason not fixed]

requirements_met: true/false
dashboard_ready: true/false
```

### Done When

- Dashboard launches and stays stable under normal interactions
- No blocking runtime errors in terminal or console
- User confirms requirements are met
- All `spec/` outputs are saved

## Reference Files

| File | When to Read |
| ---- | ------------ |
| [example_app.py](./references/example_app.py) | Step 3 starter template |
| [layout_patterns.md](./references/layout_patterns.md) | Step 2 layout decisions |
| [widget_selection.md](./references/widget_selection.md) | Step 2 widget choices |
| [reactivity_patterns.md](./references/reactivity_patterns.md) | Step 3 callback and state patterns |
| [data_management.md](./references/data_management.md) | Step 3 data loading, refresh, caching |
| [common_mistakes.md](./references/common_mistakes.md) | All steps anti-patterns |
