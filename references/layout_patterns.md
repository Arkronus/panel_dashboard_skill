# Panel Layout Patterns

Guidance for structuring readable and responsive Panel dashboards.

## Template Selection

| Template | Best for | Tradeoff |
| -------- | -------- | -------- |
| `FastListTemplate` | Most business dashboards; sidebar + content flow | Less explicit cell-level control |
| `FastGridTemplate` | Dense analytical screens with explicit grid placement | More setup effort |
| `BootstrapTemplate` | Custom app-like experiences | Requires stronger CSS discipline |
| `MaterialTemplate` | Material-styled internal tools | Design language is opinionated |

## Baseline Page Anatomy

1. **Header**: dashboard title and global context (time range, scope).
1. **Sidebar**: global filters only.
1. **Main top**: 3-5 KPI indicators.
1. **Main middle**: primary trend/comparison charts.
1. **Main bottom**: detail table and diagnostics.

## Pattern 1: FastListTemplate (recommended default)

```python
import panel as pn

template = pn.template.FastListTemplate(
    title="Operations Dashboard",
    sidebar=["## Filters", region_widget, date_widget],
    main=[
        pn.Row(kpi_1, kpi_2, kpi_3, sizing_mode="stretch_width"),
        pn.Row(trend_chart, split_chart, sizing_mode="stretch_width"),
        detail_table,
    ],
)
```

Use when you want simple structure and fast iteration.

## Pattern 2: FastGridTemplate for dense layouts

```python
import panel as pn

grid = pn.GridSpec(sizing_mode="stretch_both", max_height=900)
grid[0:2, 0:4] = kpi_1
grid[0:2, 4:8] = kpi_2
grid[0:2, 8:12] = kpi_3
grid[2:6, 0:6] = left_chart
grid[2:6, 6:12] = right_chart
grid[6:10, 0:12] = detail_table

template = pn.template.FastGridTemplate(title="Finance Dashboard", main=[grid], sidebar=[filters])
```

Use when exact placement matters.

## Pattern 3: Tabbed sections for pseudo multi-page

```python
tabs = pn.Tabs(
    ("Overview", overview_view),
    ("Regional", regional_view),
    ("Detail", detail_view),
)

template = pn.template.FastListTemplate(title="Sales Dashboard", main=[tabs], sidebar=[filters])
```

Use when one server process should host multiple logical pages.

## Responsive Rules

- Use `sizing_mode="stretch_width"` for most charts and tables.
- Avoid fixed pixel widths except for very small controls.
- Keep 2-3 visuals per row on desktop.
- Collapse to one visual per row on smaller screens.
- Avoid nested scrolling regions unless required.

## Layout Anti-Patterns

- Sidebar overloaded with low-value controls.
- More than 5 KPI cards on a single row.
- Charts with inconsistent heights in the same row.
- Primary insight below the fold.
