from __future__ import annotations

from pathlib import Path
from typing import Optional

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st


# ============================================================
# RESTAURANTIQ — PROFESSIONAL WHITE ANALYTICS INTERFACE
# This is a new entry-point. The original app.py is untouched.
# ============================================================

st.set_page_config(
    page_title="RestaurantIQ | Sales Intelligence",
    page_icon="RI",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA_FILE = Path(__file__).resolve().parent / "ai_analysis_results.csv"

# ---------------------------- DESIGN SYSTEM ----------------------------

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

    :root {
        --ink: #172033;
        --muted: #778197;
        --line: #e8ebf2;
        --surface: #ffffff;
        --canvas: #f6f7fb;
        --blue: #4263eb;
        --blue-dark: #3049c7;
        --violet: #7565dc;
        --teal: #18a999;
        --red: #e45b68;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: var(--ink);
    }

    .stApp {
        background: var(--canvas);
    }

    [data-testid="stHeader"] {
        background: rgba(246,247,251,.88);
    }

    [data-testid="stToolbar"] { right: 1rem; }

    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid var(--line);
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.25rem;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: var(--muted);
    }

    h1, h2, h3, h4 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--ink) !important;
        letter-spacing: -.035em;
    }

    h1 { font-size: 2rem !important; font-weight: 800 !important; }
    h2 { font-size: 1.35rem !important; font-weight: 750 !important; }
    h3 { font-size: 1.05rem !important; font-weight: 700 !important; }

    p, label, span, div { }
    [data-testid="stMetric"] {
        background: #fff;
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: 17px 18px;
        box-shadow: 0 3px 12px rgba(24,35,62,.035);
        min-height: 112px;
    }
    [data-testid="stMetricLabel"] {
        color: #778197 !important;
        font-size: .82rem !important;
        font-weight: 600 !important;
    }
    [data-testid="stMetricValue"] {
        color: #172033 !important;
        font-family: 'Manrope', sans-serif;
        font-size: 1.7rem !important;
        font-weight: 800 !important;
    }
    [data-testid="stMetricDelta"] { font-size: .76rem !important; }

    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: #fff;
        border: 1px solid var(--line);
        border-radius: 16px;
        padding: 16px 18px;
    }

    .brand {
        display:flex; align-items:center; gap:11px;
        padding: 5px 2px 22px 2px;
    }
    .brand-mark {
        width:38px; height:38px; border-radius:12px;
        display:flex; align-items:center; justify-content:center;
        background: linear-gradient(135deg,#4263eb,#7968df);
        color:white; font:800 14px 'Manrope',sans-serif;
        box-shadow: 0 6px 15px rgba(66,99,235,.2);
    }
    .brand-name { font:800 17px 'Manrope',sans-serif; color:#172033; }
    .brand-sub { color:#929bad; font-size:10px; letter-spacing:.12em; text-transform:uppercase; }

    .eyebrow {
        color: var(--blue); text-transform:uppercase;
        font-size: .68rem; letter-spacing:.13em; font-weight:800;
        margin-bottom:5px;
    }
    .page-title { font:800 28px 'Manrope',sans-serif; color:#172033; letter-spacing:-1.2px; }
    .page-subtitle { color:#778197; font-size:13px; margin-top:3px; }
    .section-note { color:#8791a4; font-size:12px; margin-top:-8px; margin-bottom:12px; }
    .status-pill {
        display:inline-block; padding:5px 10px; border-radius:30px;
        color:#276a60; background:#e8f7f3; font-size:11px; font-weight:700;
    }
    .soft-divider { height:1px; background:var(--line); margin:18px 0 22px; }
    .insight-card {
        background:#fff; border:1px solid var(--line); border-radius:14px;
        padding:15px 16px; margin-bottom:10px;
    }
    .insight-label { color:#8791a4; font-size:11px; font-weight:700; text-transform:uppercase; letter-spacing:.08em; }
    .insight-value { color:#172033; font:700 15px 'Manrope',sans-serif; margin-top:5px; }
    .footer {
        color:#98a1b2; font-size:11px; text-align:center;
        padding:24px 0 10px; border-top:1px solid var(--line); margin-top:30px;
    }

    .stButton > button, .stDownloadButton > button {
        border-radius:9px; border:1px solid #dce2f0;
        background:#fff; color:#33415f; font-weight:650;
        transition:all .18s ease;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        border-color:#9eafff; color:var(--blue); background:#f7f8ff;
        transform:translateY(-1px);
    }
    .stSelectbox [data-baseweb="select"], .stMultiSelect [data-baseweb="select"] {
        border-radius:9px;
    }
    [data-testid="stDataFrame"] {
        border:1px solid var(--line); border-radius:12px; overflow:hidden;
    }
    [data-testid="stTabs"] button {
        font-weight:650; color:#778197;
    }
    [data-testid="stTabs"] button[aria-selected="true"] {
        color:var(--blue);
    }
    .block-container {
        padding-top: 2.0rem;
        padding-bottom: 2rem;
        max-width: 1600px;
    }
    @media (max-width: 800px) {
        .block-container { padding:1rem .8rem 2rem; }
        .page-title { font-size:23px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------------- DATA HELPERS ----------------------------

def read_uploaded_file(file) -> pd.DataFrame:
    if file.name.lower().endswith(".csv"):
        try:
            return pd.read_csv(file)
        except UnicodeDecodeError:
            file.seek(0)
            return pd.read_csv(file, encoding="latin-1")
    return pd.read_excel(file)


def find_column(columns, candidates):
    cleaned = {str(c).strip().lower(): c for c in columns}
    for candidate in candidates:
        if candidate.lower() in cleaned:
            return cleaned[candidate.lower()]
    for column in columns:
        name = str(column).strip().lower()
        for candidate in candidates:
            if candidate.lower() in name:
                return column
    return None


COLUMN_CANDIDATES = {
    "Date": ["date", "order date", "transaction date", "sale date"],
    "Product": ["product", "product name", "item", "item name", "dish", "dish name", "menu item"],
    "Quantity": ["quantity", "qty", "units", "units sold", "quantity sold"],
    "Price": ["price", "unit price", "selling price", "sale price"],
    "Revenue": ["revenue", "sales", "total sales", "total revenue", "sales amount"],
    "Profit": ["profit", "net profit", "gross profit"],
    "City": ["city", "location", "branch", "outlet"],
    "Purchase Type": ["purchase type", "order type", "sales channel", "channel"],
    "Payment Method": ["payment method", "payment type", "payment"],
    "Manager": ["manager", "manager name", "supervisor"],
    "Order ID": ["order id", "order_id", "transaction id", "transaction_id", "invoice id", "invoice_id"],
}


def normalize_columns(frame: pd.DataFrame, mappings: Optional[dict] = None) -> pd.DataFrame:
    df = frame.copy()
    if mappings:
        rename = {
            source: target for target, source in mappings.items()
            if source and source != "— Not available —" and source in df.columns
        }
        df = df.rename(columns=rename)

    # Normalize common canonical names when using the bundled dataset.
    for target, candidates in COLUMN_CANDIDATES.items():
        if target not in df.columns:
            found = find_column(df.columns, candidates)
            if found is not None and found not in [v for v in []]:
                df = df.rename(columns={found: target})

    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    for col in ["Price", "Quantity", "Revenue", "Profit", "Profit Margin"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    defaults = {
        "Product": "Not Available",
        "City": "Not Available",
        "Manager": "Not Available",
        "Purchase Type": "Not Available",
        "Payment Method": "Not Available",
        "AI_Anomaly": "Normal",
        "AI_Result": "No AI analysis available",
    }
    for col, default in defaults.items():
        if col not in df.columns:
            df[col] = default

    if "Quantity" not in df.columns:
        df["Quantity"] = 0
    if "Revenue" not in df.columns:
        if {"Price", "Quantity"}.issubset(df.columns):
            df["Revenue"] = df["Price"].fillna(0) * df["Quantity"].fillna(0)
        else:
            df["Revenue"] = 0
    if "Profit" not in df.columns:
        df["Profit"] = 0
    if "Order ID" not in df.columns:
        df["Order ID"] = range(1, len(df) + 1)
    if "Profit Margin" not in df.columns:
        df["Profit Margin"] = (
            df["Profit"].div(df["Revenue"].replace(0, pd.NA)).fillna(0) * 100
        )
    return df


def money(value) -> str:
    try:
        return f"₹{float(value):,.0f}"
    except (TypeError, ValueError):
        return "₹0"


def safe_group(df, column, metric, agg="sum"):
    if column not in df.columns or metric not in df.columns or df.empty:
        return pd.DataFrame(columns=[column, metric])
    return (
        df.groupby(column, dropna=False)[metric]
        .agg(agg).reset_index()
        .sort_values(metric, ascending=False)
    )


def chart_layout(fig, height=340, horizontal=False):
    fig.update_layout(
        height=height,
        template="plotly_white",
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        font=dict(family="DM Sans, sans-serif", color="#69758b", size=11),
        title=dict(font=dict(family="Manrope, sans-serif", size=14, color="#202b43"), x=0.01),
        margin=dict(l=12, r=12, t=48, b=12),
        hoverlabel=dict(bgcolor="#172033", font=dict(color="#ffffff", family="DM Sans")),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor="#e9edf4")
    fig.update_yaxes(showgrid=True, gridcolor="#edf0f5", zeroline=False)
    return fig


def show_chart(fig, key, height=340):
    chart_layout(fig, height)
    st.plotly_chart(
        fig,
        use_container_width=True,
        config={
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True,
            "modeBarButtonsToRemove": ["lasso2d", "select2d"],
        },
        key=key,
    )


# ---------------------------- SIDEBAR / DATA SOURCE ----------------------------

with st.sidebar:
    st.markdown(
        """
        <div class="brand">
          <div class="brand-mark">RI</div>
          <div><div class="brand-name">RestaurantIQ</div>
          <div class="brand-sub">Sales intelligence</div></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("#### Data source")
    uploaded_file = st.file_uploader(
        "Upload restaurant data",
        type=["csv", "xlsx", "xls"],
        help="Upload a CSV or Excel file. Your original data is not modified.",
    )

    if uploaded_file is not None:
        raw_df = read_uploaded_file(uploaded_file)
        st.success(f"Loaded {len(raw_df):,} rows from {uploaded_file.name}")
        st.markdown("#### Column mapping")
        available = list(raw_df.columns)
        mappings = {}
        for canonical, candidates in COLUMN_CANDIDATES.items():
            detected = find_column(available, candidates)
            options = ["— Not available —"] + available
            default_index = options.index(detected) if detected in options else 0
            mappings[canonical] = st.selectbox(
                canonical,
                options,
                index=default_index,
                key=f"map_{canonical}",
            )
        df = normalize_columns(raw_df, mappings)
    else:
        if not DATA_FILE.exists():
            st.error("Default dataset not found. Upload a CSV or Excel file to continue.")
            st.stop()
        try:
            raw_df = pd.read_csv(DATA_FILE)
        except Exception as exc:
            st.error(f"Could not read the default dataset: {exc}")
            st.stop()
        df = normalize_columns(raw_df)

    st.markdown("---")
    st.markdown("#### Dashboard filters")

    def multi_filter(label, column):
        values = sorted(df[column].dropna().astype(str).unique().tolist())
        return st.multiselect(label, values, default=values, key=f"filter_{column}")

    selected_products = multi_filter("Products", "Product")
    selected_cities = multi_filter("Cities", "City")
    selected_purchase = multi_filter("Purchase type", "Purchase Type")
    selected_payment = multi_filter("Payment method", "Payment Method")
    selected_managers = multi_filter("Managers", "Manager")

    if "Date" in df.columns and df["Date"].notna().any():
        min_date = df["Date"].min().date()
        max_date = df["Date"].max().date()
        selected_dates = st.date_input(
            "Date range",
            value=(min_date, max_date),
            min_value=min_date,
            max_value=max_date,
            key="date_range",
        )
    else:
        selected_dates = ()

    if st.button("Reset filters", use_container_width=True):
        for key in ["filter_Product", "filter_City", "filter_Purchase Type",
                    "filter_Payment Method", "filter_Manager", "date_range"]:
            st.session_state.pop(key, None)
        st.rerun()

# ---------------------------- APPLY FILTERS ----------------------------

filtered_df = df.copy()
filters = [
    ("Product", selected_products),
    ("City", selected_cities),
    ("Purchase Type", selected_purchase),
    ("Payment Method", selected_payment),
    ("Manager", selected_managers),
]
for column, selected in filters:
    if selected:
        filtered_df = filtered_df[filtered_df[column].astype(str).isin(selected)]

if "Date" in filtered_df.columns and isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start, end = pd.Timestamp(selected_dates[0]), pd.Timestamp(selected_dates[1])
    filtered_df = filtered_df[
        filtered_df["Date"].between(start, end + pd.Timedelta(days=1) - pd.Timedelta(microseconds=1))
    ]

# ---------------------------- HEADER ----------------------------

st.markdown(
    """
    <div class="eyebrow">Restaurant performance workspace</div>
    <div class="page-title">Sales intelligence overview</div>
    <div class="page-subtitle">Monitor revenue, profitability, operations and transaction anomalies in one place.</div>
    """,
    unsafe_allow_html=True,
)
st.markdown("<div class='soft-divider'></div>", unsafe_allow_html=True)

if filtered_df.empty:
    st.warning("No records match the selected filters. Adjust the filters in the sidebar.")
    st.stop()

# ---------------------------- KPI CALCULATIONS ----------------------------

total_revenue = filtered_df["Revenue"].fillna(0).sum()
total_profit = filtered_df["Profit"].fillna(0).sum()
total_quantity = filtered_df["Quantity"].fillna(0).sum()
total_orders = filtered_df["Order ID"].nunique()
anomaly_mask = filtered_df["AI_Anomaly"].astype(str).str.strip().str.lower().ne("normal")
total_anomalies = int(anomaly_mask.sum())
avg_order_value = total_revenue / total_orders if total_orders else 0
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0

st.markdown("### Performance snapshot")
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total revenue", money(total_revenue))
k2.metric("Net profit", money(total_profit))
k3.metric("Orders", f"{total_orders:,}")
k4.metric("Items sold", f"{total_quantity:,.0f}")
k5.metric("AI anomalies", f"{total_anomalies:,}")
st.caption(f"Average order value: {money(avg_order_value)}  ·  Profit margin: {profit_margin:.1f}%  ·  {len(filtered_df):,} records in current view")

# ---------------------------- TABBED ANALYTICS ----------------------------

overview_tab, product_tab, location_tab, operations_tab, ai_tab, data_tab = st.tabs(
    ["Overview", "Product analytics", "Geographic analysis", "Operations", "AI intelligence", "Data explorer"]
)

with overview_tab:
    left, right = st.columns([1.65, 1])
    with left:
        st.markdown("#### Revenue and profit trend")
        if "Date" in filtered_df.columns and filtered_df["Date"].notna().any():
            trend = (
                filtered_df.dropna(subset=["Date"])
                .assign(Date=lambda x: x["Date"].dt.to_period("D").dt.to_timestamp())
                .groupby("Date")[["Revenue", "Profit"]].sum().reset_index()
                .sort_values("Date")
            )
            if not trend.empty:
                metric_choice = st.radio(
                    "Trend metric", ["Revenue", "Profit", "Revenue and profit"],
                    horizontal=True, label_visibility="collapsed", key="trend_metric",
                )
                fig = go.Figure()
                if metric_choice in ["Revenue", "Revenue and profit"]:
                    fig.add_trace(go.Scatter(
                        x=trend["Date"], y=trend["Revenue"], name="Revenue",
                        mode="lines+markers", line=dict(color="#4263eb", width=3),
                        marker=dict(size=5), fill="tozeroy", fillcolor="rgba(66,99,235,.08)",
                    ))
                if metric_choice in ["Profit", "Revenue and profit"]:
                    fig.add_trace(go.Scatter(
                        x=trend["Date"], y=trend["Profit"], name="Profit",
                        mode="lines+markers", line=dict(color="#18a999", width=2.5),
                        marker=dict(size=5),
                    ))
                show_chart(fig, "main_trend", 390)
            else:
                st.info("No valid dates are available for the selected records.")
        else:
            st.info("A date column is required to display the time trend.")

    with right:
        st.markdown("#### Revenue composition")
        composition = safe_group(filtered_df, "Purchase Type", "Revenue")
        if not composition.empty:
            fig = px.pie(
                composition, names="Purchase Type", values="Revenue", hole=.68,
                color_discrete_sequence=["#4263eb", "#7565dc", "#18a999", "#e6a23c", "#7d8ba8"],
            )
            fig.update_traces(
                textposition="outside", textinfo="percent+label",
                marker=dict(line=dict(color="#ffffff", width=3)),
                hovertemplate="<b>%{label}</b><br>Revenue: ₹%{value:,.0f}<br>Share: %{percent}<extra></extra>",
            )
            show_chart(fig, "purchase_mix", 390)
        else:
            st.info("Purchase type data is not available.")

    st.markdown("#### Business performance")
    p1, p2 = st.columns(2)
    with p1:
        product_rev = safe_group(filtered_df, "Product", "Revenue").head(8)
        if not product_rev.empty:
            fig = px.bar(
                product_rev.sort_values("Revenue"),
                x="Revenue", y="Product", orientation="h",
                color="Revenue", color_continuous_scale=["#dfe6ff", "#4263eb"],
                labels={"Revenue": "Revenue", "Product": ""},
            )
            fig.update_layout(coloraxis_showscale=False)
            show_chart(fig, "overview_top_products", 330)
        else:
            st.info("Product revenue is unavailable.")
    with p2:
        city_rev = safe_group(filtered_df, "City", "Revenue").head(8)
        if not city_rev.empty:
            fig = px.bar(
                city_rev.sort_values("Revenue"),
                x="Revenue", y="City", orientation="h",
                color="Revenue", color_continuous_scale=["#e4e0ff", "#7565dc"],
                labels={"Revenue": "Revenue", "City": ""},
            )
            fig.update_layout(coloraxis_showscale=False)
            show_chart(fig, "overview_city_revenue", 330)
        else:
            st.info("City revenue is unavailable.")

with product_tab:
    st.markdown("#### Product performance")
    a, b = st.columns(2)
    product_revenue = safe_group(filtered_df, "Product", "Revenue")
    product_profit = safe_group(filtered_df, "Product", "Profit")
    with a:
        if not product_revenue.empty:
            fig = px.bar(
                product_revenue.head(15).sort_values("Revenue"),
                x="Revenue", y="Product", orientation="h",
                color="Revenue", color_continuous_scale=["#dfe6ff", "#4263eb"],
                labels={"Product": "", "Revenue": "Revenue"},
            )
            fig.update_layout(coloraxis_showscale=False)
            show_chart(fig, "product_revenue", 430)
        else:
            st.info("No product revenue data.")
    with b:
        if not product_profit.empty:
            fig = px.bar(
                product_profit.head(15).sort_values("Profit"),
                x="Profit", y="Product", orientation="h",
                color="Profit", color_continuous_scale=["#d8f3ed", "#18a999"],
                labels={"Product": "", "Profit": "Profit"},
            )
            fig.update_layout(coloraxis_showscale=False)
            show_chart(fig, "product_profit", 430)
        else:
            st.info("No product profit data.")

    st.markdown("#### Product detail")
    product_summary = (
        filtered_df.groupby("Product", dropna=False)
        .agg(Units=("Quantity", "sum"), Revenue=("Revenue", "sum"),
             Profit=("Profit", "sum"), Orders=("Order ID", "nunique"))
        .reset_index()
        .sort_values("Revenue", ascending=False)
    )
    if not product_summary.empty:
        product_summary["Profit margin"] = (
            product_summary["Profit"].div(product_summary["Revenue"].replace(0, pd.NA)).fillna(0) * 100
        ).round(1)
        st.dataframe(product_summary, use_container_width=True, hide_index=True)

with location_tab:
    st.markdown("#### Geographic performance")
    city_summary = (
        filtered_df.groupby("City", dropna=False)
        .agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"),
             Orders=("Order ID", "nunique"), Units=("Quantity", "sum"))
        .reset_index().sort_values("Revenue", ascending=False)
    )
    if not city_summary.empty:
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=city_summary["City"], y=city_summary["Revenue"],
            name="Revenue", marker_color="#4263eb",
            hovertemplate="%{x}<br>Revenue: ₹%{y:,.0f}<extra></extra>",
        ))
        fig.add_trace(go.Bar(
            x=city_summary["City"], y=city_summary["Profit"],
            name="Profit", marker_color="#18a999",
            hovertemplate="%{x}<br>Profit: ₹%{y:,.0f}<extra></extra>",
        ))
        fig.update_layout(barmode="group", xaxis_title="", yaxis_title="Amount (₹)")
        show_chart(fig, "city_comparison", 390)
        st.dataframe(city_summary, use_container_width=True, hide_index=True)
    else:
        st.info("City information is not available in this dataset.")

with operations_tab:
    st.markdown("#### Manager performance")
    m1, m2 = st.columns(2)
    manager_revenue = safe_group(filtered_df, "Manager", "Revenue")
    manager_profit = safe_group(filtered_df, "Manager", "Profit")
    with m1:
        if not manager_revenue.empty:
            fig = px.bar(manager_revenue, x="Manager", y="Revenue",
                         color_discrete_sequence=["#4263eb"])
            show_chart(fig, "manager_revenue", 340)
        else:
            st.info("Manager revenue is unavailable.")
    with m2:
        if not manager_profit.empty:
            fig = px.bar(manager_profit, x="Manager", y="Profit",
                         color_discrete_sequence=["#18a999"])
            show_chart(fig, "manager_profit", 340)
        else:
            st.info("Manager profit is unavailable.")

    st.markdown("#### Payment and order behaviour")
    o1, o2 = st.columns(2)
    with o1:
        payment = safe_group(filtered_df, "Payment Method", "Revenue")
        if not payment.empty:
            fig = px.pie(payment, names="Payment Method", values="Revenue", hole=.55,
                         color_discrete_sequence=["#4263eb", "#7565dc", "#18a999", "#e6a23c", "#8492a6"])
            fig.update_traces(textinfo="percent+label")
            show_chart(fig, "payment_mix", 340)
        else:
            st.info("Payment method data is unavailable.")
    with o2:
        purchase = safe_group(filtered_df, "Purchase Type", "Order ID", "nunique")
        if not purchase.empty:
            purchase = purchase.rename(columns={"Order ID": "Orders"})
            fig = px.bar(purchase, x="Purchase Type", y="Orders",
                         color_discrete_sequence=["#7565dc"])
            show_chart(fig, "purchase_orders", 340)
        else:
            st.info("Purchase type data is unavailable.")

    st.markdown("#### Monthly business trends")
    if "Date" in filtered_df.columns and filtered_df["Date"].notna().any():
        monthly = (
            filtered_df.dropna(subset=["Date"])
            .assign(Month=lambda x: x["Date"].dt.to_period("M").astype(str))
            .groupby("Month")[["Revenue", "Profit"]].sum().reset_index()
        )
        if not monthly.empty:
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Revenue"],
                                     mode="lines+markers", name="Revenue",
                                     line=dict(color="#4263eb", width=3)))
            fig.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Profit"],
                                     mode="lines+markers", name="Profit",
                                     line=dict(color="#18a999", width=3)))
            show_chart(fig, "monthly_trends", 350)
    else:
        st.info("Date information is required for monthly trends.")

with ai_tab:
    st.markdown("#### AI anomaly monitoring")
    anomaly_df = filtered_df[anomaly_mask.loc[filtered_df.index]]
    ai1, ai2, ai3 = st.columns(3)
    ai1.metric("Flagged records", f"{len(anomaly_df):,}")
    ai2.metric("Normal records", f"{len(filtered_df) - len(anomaly_df):,}")
    ai3.metric("Flag rate", f"{(len(anomaly_df) / len(filtered_df) * 100):.1f}%" if len(filtered_df) else "0%")

    if anomaly_df.empty:
        st.success("No anomalous records were identified in the current filtered view.")
    else:
        st.warning(f"{len(anomaly_df):,} records are marked as non-normal by the existing AI analysis.")
        preferred = ["Order ID", "Date", "Product", "City", "Revenue", "Profit", "AI_Anomaly", "AI_Result"]
        visible = [c for c in preferred if c in anomaly_df.columns]
        st.dataframe(anomaly_df[visible], use_container_width=True, hide_index=True)

    st.markdown("#### AI analysis results")
    if "AI_Result" in filtered_df.columns:
        ai_results = filtered_df["AI_Result"].fillna("Not available").astype(str).value_counts().reset_index()
        ai_results.columns = ["AI result", "Records"]
        ai_results = ai_results[ai_results["AI result"].ne("No AI analysis available")]
        if not ai_results.empty:
            fig = px.bar(ai_results.head(12).sort_values("Records"),
                         x="Records", y="AI result", orientation="h",
                         color="Records", color_continuous_scale=["#e4e0ff", "#7565dc"])
            fig.update_layout(coloraxis_showscale=False)
            show_chart(fig, "ai_result_counts", 360)
            st.dataframe(ai_results, use_container_width=True, hide_index=True)
        else:
            st.info("The dataset does not contain populated AI result descriptions.")

    anomaly_counts = filtered_df["AI_Anomaly"].fillna("Unknown").astype(str).value_counts().reset_index()
    anomaly_counts.columns = ["Status", "Records"]
    if not anomaly_counts.empty:
        st.markdown("#### Anomaly status distribution")
        fig = px.bar(anomaly_counts, x="Status", y="Records",
                     color="Status",
                     color_discrete_sequence=["#18a999", "#e45b68", "#7565dc", "#4263eb"])
        show_chart(fig, "anomaly_status", 320)

with data_tab:
    st.markdown("#### Complete filtered dataset")
    search_col1, search_col2 = st.columns([1, 1])
    with search_col1:
        search_text = st.text_input("Search records", placeholder="Search across visible columns...")
    with search_col2:
        row_limit = st.selectbox("Rows to display", [100, 250, 500, 1000, "All"], index=1)

    display_df = filtered_df.copy()
    if search_text.strip():
        mask = display_df.astype(str).apply(
            lambda col: col.str.contains(search_text, case=False, na=False)
        ).any(axis=1)
        display_df = display_df[mask]

    st.caption(f"Showing {len(display_df):,} matching records out of {len(filtered_df):,} filtered records.")
    if row_limit != "All":
        display_df = display_df.head(int(row_limit))
    st.dataframe(display_df, use_container_width=True, hide_index=True, height=520)

    csv_data = filtered_df.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        "Download filtered data as CSV",
        data=csv_data,
        file_name="restaurantiq_filtered_data.csv",
        mime="text/csv",
    )

# ---------------------------- TOP PERFORMERS / FOOTER ----------------------------

st.markdown("<div class='soft-divider'></div>", unsafe_allow_html=True)
st.markdown("### Top performers")
top1, top2, top3 = st.columns(3)

product_units = safe_group(filtered_df, "Product", "Quantity")
product_profit_rank = safe_group(filtered_df, "Product", "Profit")
city_revenue_rank = safe_group(filtered_df, "City", "Revenue")

with top1:
    if not product_units.empty:
        st.metric("Best-selling product", str(product_units.iloc[0]["Product"]))
        st.caption(f"{product_units.iloc[0]['Quantity']:,.0f} units sold")
    else:
        st.metric("Best-selling product", "Not available")
with top2:
    if not product_profit_rank.empty:
        st.metric("Most profitable product", str(product_profit_rank.iloc[0]["Product"]))
        st.caption(money(product_profit_rank.iloc[0]["Profit"]) + " profit")
    else:
        st.metric("Most profitable product", "Not available")
with top3:
    if not city_revenue_rank.empty:
        st.metric("Top revenue city", str(city_revenue_rank.iloc[0]["City"]))
        st.caption(money(city_revenue_rank.iloc[0]["Revenue"]) + " revenue")
    else:
        st.metric("Top revenue city", "Not available")

st.markdown(
    "<div class='footer'>RestaurantIQ · Restaurant Sales Intelligence · Interactive analytics workspace</div>",
    unsafe_allow_html=True,
)
