# Panel Widget Selection Guide

Choose widgets based on data type, cardinality, and user task.

## Quick Mapping

| Need | Recommended widget | Use when |
| ---- | ------------------ | -------- |
| One option from 2-5 values | `RadioButtonGroup` | Fast comparison without opening dropdown |
| One option from many values | `Select` / `AutocompleteInput` | Long categorical lists |
| Multiple options | `MultiChoice` / `MultiSelect` | User needs subset exploration |
| Numeric threshold | `IntSlider` / `FloatSlider` | Bounded numeric value |
| Numeric range | `RangeSlider` | Min/max filtering |
| Date range | `DateRangeSlider` / `DatetimeRangePicker` | Time window filtering |
| Boolean toggle | `Checkbox` / `Switch` | Feature on/off |
| Trigger action | `Button` | Export, refresh, reset |

## Cardinality Decision Tree

```text
How many options does the field have?
|- 2-5  -> RadioButtonGroup (single) or CheckBoxGroup (multi)
|- 6-30 -> Select or MultiChoice
`- 30+  -> AutocompleteInput + server-side filtering
```

## Global vs Local Controls

- **Global (sidebar)**: date range, region, business unit, scenario.
- **Local (near component)**: chart-specific metric switches, chart mode, sort option.

## Good Defaults

- Prefer explicit defaults so page loads with meaningful data.
- Preselect common values; avoid empty screen on first load.
- Provide a reset button when multiple filters can conflict.

## Interaction Patterns

```python
@pn.depends(region_widget, metric_widget)
def chart_view(region, metric):
    filtered = get_data(region=region)
    return build_chart(filtered, metric=metric)
```

Use `value_throttled` for expensive slider updates.

## Widget Anti-Patterns

- Dropdown used for 2 options where radio buttons are clearer.
- Multi-select with hundreds of options and no search.
- Required filters with no default value.
- Too many controls that do not affect visible content.
