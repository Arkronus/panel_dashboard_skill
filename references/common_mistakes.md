# Common Panel Dashboard Mistakes

Frequent anti-patterns and how to fix them.

## Requirements Mistakes

### Too much content on one page

**Problem**: 10+ charts and many widgets without priority.

**Fix**: Keep one primary question per page/tab and move details to secondary views.

### No decision context

**Problem**: Metrics shown without explaining what action they drive.

**Fix**: Tie each KPI and chart to a concrete user decision.

## Layout Mistakes

### Sidebar overload

**Problem**: Every possible control is global.

**Fix**: Keep only cross-dashboard controls in sidebar; move local controls near charts.

### Inconsistent sizing

**Problem**: Mixed chart heights and cramped rows reduce readability.

**Fix**: Standardize chart heights within rows and use consistent spacing.

### Desktop-only design

**Problem**: Layout breaks on narrow screens.

**Fix**: Test at mobile width and stack major components vertically when needed.

## Reactivity Mistakes

### Blocking callbacks

**Problem**: Long-running queries execute on each widget change.

**Fix**: Cache results, debounce sliders, and pre-aggregate data.

### Hidden update paths

**Problem**: Multiple watchers modify shared state unexpectedly.

**Fix**: Centralize reactivity in `@pn.depends` or a single `param` state object.

## Data and Validation Mistakes

### Missing empty-state handling

**Problem**: Filters produce empty data and charts fail silently.

**Fix**: Add explicit empty-state alerts and fallback messaging.

### No launch validation

**Problem**: App appears to run, but terminal logs warnings/errors.

**Fix**: Treat startup logs as part of acceptance criteria.
