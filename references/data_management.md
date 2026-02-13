# Panel Data Management Guide

Guidance for loading, refreshing, and scaling data in Panel dashboards.

## Data Source Types

| Type | Use case | Refresh |
| ---- | -------- | ------- |
| Static dataframe | Small, fixed datasets | At app startup |
| Function-backed data | API/database data | On demand or interval |
| Cached function | Slow or expensive queries | TTL-based refresh |

## Static Data Pattern

```python
import pandas as pd

sales_df = pd.read_csv("data/sales.csv")
```

Use when data is local and does not need live refresh.

## Dynamic Data Pattern

```python
def load_sales(region: str):
    # query database or API
    return query_sales(region)
```

Call from reactive views instead of loading once globally.

## Caching Pattern

```python
from functools import lru_cache


@lru_cache(maxsize=64)
def load_sales_cached(region: str, month: str):
    return query_sales(region, month)
```

Use for expensive reads with repeated parameter combinations.

## Periodic Refresh Pattern

```python
latest = {"sales": None}


def refresh_data():
    latest["sales"] = query_sales_all()


refresh_data()
pn.state.add_periodic_callback(refresh_data, period=60_000)
```

Use when dashboard should update automatically every N milliseconds.

## API and Database Safety

- Always set HTTP timeouts and handle non-200 responses.
- Keep secrets in environment variables.
- Validate user-provided filters before passing to queries.
- Return clear error panes instead of crashing callbacks.

## Performance Checklist

- Limit columns to only what visuals need.
- Aggregate early, especially for large timeseries.
- Avoid repeated full-table scans in each callback.
- Cache expensive transforms when input parameters are identical.
