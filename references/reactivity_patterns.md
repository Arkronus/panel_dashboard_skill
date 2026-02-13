# Panel Reactivity Patterns

Use these patterns to keep dashboard interactions clear and maintainable.

## Choose a Reactivity Style

| Pattern | Best for | Notes |
| ------- | -------- | ----- |
| `@pn.depends` | Most dashboards | Simple and readable |
| `pn.bind` | Composable function pipelines | Works well for reusable functions |
| `param.Parameterized` | Complex shared state | Better structure for large apps |

## Pattern 1: `@pn.depends` (default)

```python
@pn.depends(region_widget, metric_widget)
def main_view(region, metric):
    data = load_data(region)
    return build_chart(data, metric)
```

Use for straightforward widget-driven updates.

## Pattern 2: `pn.bind`

```python
bound_data = pn.bind(load_data, region=region_widget)
bound_chart = pn.bind(build_chart, data=bound_data, metric=metric_widget)

layout = pn.Column(bound_chart)
```

Use when composing data transformation and rendering functions.

## Pattern 3: `param.Parameterized`

```python
import param


class DashboardState(param.Parameterized):
    region = param.ObjectSelector(default="North", objects=["North", "South", "East", "West"])
    metric = param.ObjectSelector(default="revenue", objects=["revenue", "orders"])

    @param.depends("region", "metric")
    def view(self):
        data = load_data(self.region)
        return build_chart(data, self.metric)
```

Use when multiple views depend on shared state.

## Performance Patterns

- Use `value_throttled` for sliders triggering expensive updates.
- Cache expensive data pulls in `pn.state.cache` or app-level cache.
- Pre-aggregate data where possible before plotting.
- Return lightweight panes quickly and avoid blocking callbacks.

## Error Handling Pattern

```python
def safe_data_load(*args, **kwargs):
    try:
        return load_data(*args, **kwargs)
    except Exception as exc:
        return pn.pane.Alert(f"Data load failed: {exc}", alert_type="danger")
```

Use this in callbacks that depend on external systems.

## Reactivity Anti-Patterns

- Mutating global dataframes in callbacks.
- Running long queries directly on every widget event.
- Triggering broad page re-renders for tiny local changes.
- Using many bidirectional watchers that are hard to reason about.
