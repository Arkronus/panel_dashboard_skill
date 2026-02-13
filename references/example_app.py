# @LLM: Copy this file first, then adapt for the user use case.
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "panel>=1.4",
#     "pandas>=2.0",
# ]
# ///

import panel as pn
import pandas as pd
from bokeh.models import NumeralTickFormatter
from bokeh.plotting import figure

pn.extension("tabulator")

MONTHS = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "May",
    "Jun",
    "Jul",
    "Aug",
    "Sep",
    "Oct",
    "Nov",
    "Dec",
]
REGIONS = ["North", "South", "East", "West"]


def _build_seed_data() -> pd.DataFrame:
    base_revenue = {"North": 145000, "South": 132000, "East": 126000, "West": 151000}
    base_orders = {"North": 1220, "South": 1140, "East": 1080, "West": 1290}

    rows: list[dict[str, int | str]] = []
    for month_index, month in enumerate(MONTHS):
        trend = 1.0 + month_index * 0.03
        seasonal = 1.08 if month in {"Nov", "Dec"} else 1.0

        for region in REGIONS:
            revenue = int(base_revenue[region] * trend * seasonal)
            orders = int(base_orders[region] * trend)
            rows.append(
                {
                    "month": month,
                    "region": region,
                    "revenue": revenue,
                    "orders": orders,
                }
            )

    return pd.DataFrame(rows)


DATA = _build_seed_data()

region_selector = pn.widgets.MultiChoice(
    name="Regions",
    options=REGIONS,
    value=REGIONS.copy(),
)

min_orders_slider = pn.widgets.IntSlider(
    name="Minimum orders",
    start=0,
    end=2200,
    step=50,
    value=900,
)

metric_selector = pn.widgets.Select(
    name="Metric",
    options={"Revenue": "revenue", "Orders": "orders"},
    value="revenue",
)


def _filter_data(selected_regions: list[str], min_orders: int) -> pd.DataFrame:
    df = DATA[DATA["orders"] >= min_orders]
    if selected_regions:
        df = df[df["region"].isin(selected_regions)]
    return df


def _build_kpis(df: pd.DataFrame) -> pn.Row:
    total_revenue = int(df["revenue"].sum())
    total_orders = int(df["orders"].sum())
    avg_order_value = total_revenue / total_orders if total_orders else 0

    return pn.Row(
        pn.indicators.Number(
            name="Revenue", value=total_revenue, format="${value:,.0f}"
        ),
        pn.indicators.Number(name="Orders", value=total_orders, format="{value:,.0f}"),
        pn.indicators.Number(
            name="Avg order value", value=avg_order_value, format="${value:,.2f}"
        ),
        sizing_mode="stretch_width",
    )


def _build_chart(df: pd.DataFrame, metric: str):
    grouped = df.groupby("month", as_index=False)[metric].sum()
    grouped["month"] = pd.Categorical(grouped["month"], categories=MONTHS, ordered=True)
    grouped = grouped.sort_values("month")
    x_values = grouped["month"].astype(str).tolist()

    y_label = "Revenue ($)" if metric == "revenue" else "Orders"
    color = "#1f77b4" if metric == "revenue" else "#2ca25f"

    plot = figure(
        title=f"{y_label} by month",
        x_range=x_values,
        height=360,
        toolbar_location=None,
        sizing_mode="stretch_width",
    )
    plot.vbar(x=x_values, top=grouped[metric], width=0.7, color=color)
    plot.yaxis.axis_label = y_label
    plot.xgrid.grid_line_color = None
    if metric == "revenue":
        plot.yaxis.formatter = NumeralTickFormatter(format="$0,0")

    return plot


def _build_table(df: pd.DataFrame) -> pn.widgets.Tabulator:
    display = df.sort_values(["month", "region"]).reset_index(drop=True)
    return pn.widgets.Tabulator(
        display,
        show_index=False,
        disabled=True,
        pagination="local",
        page_size=10,
        sizing_mode="stretch_width",
    )


@pn.depends(region_selector, min_orders_slider, metric_selector)
def main_view(selected_regions: list[str], min_orders: int, metric: str):
    df = _filter_data(selected_regions, min_orders)

    if df.empty:
        return pn.pane.Alert(
            "No rows match the current filters. Update controls in the sidebar.",
            alert_type="warning",
        )

    return pn.Column(
        _build_kpis(df),
        pn.pane.Bokeh(_build_chart(df, metric), sizing_mode="stretch_width"),
        pn.pane.Markdown("### Filtered data"),
        _build_table(df),
        sizing_mode="stretch_both",
    )


template = pn.template.FastListTemplate(
    title="Panel Dashboard Starter",
    sidebar=[
        "## Controls",
        region_selector,
        min_orders_slider,
        metric_selector,
    ],
    main=[main_view],
    accent_base_color="#1f77b4",
    header_background="#1f77b4",
)

template.servable()


if __name__ == "__main__":
    pn.serve(
        {"Panel Dashboard Starter": template}, port=5006, show=True, autoreload=True
    )
