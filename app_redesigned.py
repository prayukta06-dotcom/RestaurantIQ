import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# RESTAURANTIQ — PRESENTATION REDESIGN
# The existing data-loading, mapping, filtering, KPI and
# analytical calculations are retained; styling is refreshed.
# =========================================================
st.set_page_config(page_title="RestaurantIQ | Sales Intelligence", page_icon="🍽️", layout="wide", initial_sidebar_state="expanded")

# Professional midnight / indigo / cyan visual system
st.markdown(r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');
:root{--bg:#080E1D;--surface:#101A30;--surface2:#14213B;--line:#263653;--text:#F3F6FC;--muted:#A7B4CA;--cyan:#39D7E8;--blue:#668BFF;--violet:#9277F5;--filter:#E9EEFA;--filtertext:#182640;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;}
.stApp{background:radial-gradient(ellipse at 80% -10%,rgba(73,91,173,.19),transparent 35%),var(--bg);color:var(--text);}
[data-testid="stHeader"]{background:rgba(8,14,29,.88);}
.block-container{padding-top:1.55rem;padding-bottom:3rem;max-width:1500px;}
h1,h2,h3{font-family:'Manrope',sans-serif!important;letter-spacing:-.035em!important;color:#F4F7FF!important;}
h1{font-size:2.15rem!important;font-weight:800!important;}
h2{font-size:1.35rem!important;font-weight:750!important;}
h3{font-size:1.05rem!important;font-weight:700!important;}
p,.stMarkdown{color:#C4CEE0;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#EAF0FC 0%,#DDE6F7 100%);border-right:1px solid #C8D4E9;}
[data-testid="stSidebar"] *{color:var(--filtertext)!important;}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3{color:#14233E!important;}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"]{color:#52627D!important;}
[data-testid="stSidebar"] label{font-weight:700!important;color:#253957!important;}
[data-testid="stSidebar"] [data-baseweb="select"]>div,[data-testid="stSidebar"] [data-baseweb="input"]>div,[data-testid="stSidebar"] [data-testid="stDateInput"] input{background:#F8FAFF!important;border:1px solid #AABBD8!important;border-radius:10px!important;color:#172B45!important;}
[data-testid="stSidebar"] [data-baseweb="tag"]{background:#D4E0F6!important;border:1px solid #B4C6E8!important;border-radius:7px!important;}
[data-testid="stSidebar"] [data-baseweb="tag"] span{color:#1B3154!important;}
[data-testid="stSidebar"] button{border-radius:9px!important;}
[data-testid="stMetric"]{background:linear-gradient(145deg,#14213A,#101A2E)!important;border:1px solid #2A3B5D!important;border-radius:16px!important;padding:19px 20px!important;box-shadow:0 8px 24px rgba(0,0,0,.16)!important;transition:transform .22s ease,border-color .22s ease,box-shadow .22s ease;min-height:118px;}
[data-testid="stMetric"]:hover{transform:translateY(-3px);border-color:#668BFF!important;box-shadow:0 12px 28px rgba(56,119,230,.15)!important;}
[data-testid="stMetricLabel"]{color:#AAB9D1!important;font-weight:600!important;font-size:.84rem!important;}
[data-testid="stMetricValue"]{color:#F7FAFF!important;font-family:'Manrope',sans-serif!important;font-weight:800!important;}
[data-testid="stMetricDelta"]{font-size:.78rem!important;}
[data-testid="stVerticalBlockBorderWrapper"]{border-color:#293A59!important;border-radius:16px!important;}
[data-testid="stPlotlyChart"]{background:linear-gradient(145deg,rgba(18,29,51,.88),rgba(13,23,42,.88));border:1px solid #263653;border-radius:16px;padding:8px 8px 2px;transition:border-color .2s ease,transform .2s ease;}
[data-testid="stPlotlyChart"]:hover{border-color:#526DA7;transform:translateY(-1px);}
.stButton>button{background:linear-gradient(110deg,#536FE3,#8069E8)!important;color:white!important;border:0!important;border-radius:10px!important;font-weight:700!important;padding:.55rem 1rem!important;transition:filter .2s ease,transform .2s ease!important;}
.stButton>button:hover{filter:brightness(1.12);transform:translateY(-1px);}
[data-testid="stDataFrame"]{border:1px solid #293A59;border-radius:13px;overflow:hidden;}
hr{border-color:#263653!important;margin:1.5rem 0!important;}
[data-testid="stAlert"]{border-radius:12px!important;}
footer{visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ------------------------- DATA LOADING -------------------------
st.sidebar.title("RestaurantIQ")
st.sidebar.caption("SALES INTELLIGENCE · DATA WORKSPACE")
uploaded_file = st.sidebar.file_uploader("Upload restaurant data", type=["csv", "xlsx", "xls"])

def load_data():
    if uploaded_file is not None:
        if uploaded_file.name.lower().endswith(".csv"):
            data = pd.read_csv(uploaded_file)
        else:
            data = pd.read_excel(uploaded_file)
    else:
        data = pd.read_csv("ai_analysis_results.csv")
    if "Date" in data.columns:
        data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    for col in ["Price", "Quantity", "Revenue", "Profit", "Profit Margin"]:
        if col in data.columns:
            data[col] = pd.to_numeric(data[col], errors="coerce")
    return data

df = load_data()

# ------------------------- FLEXIBLE COLUMN MAPPING -------------------------
if uploaded_file is not None:
    st.sidebar.markdown("### Column mapping")
    available_columns = list(df.columns)
    def find_column(names):
        for column in available_columns:
            clean = str(column).strip().lower()
            if any(name.lower() == clean for name in names):
                return column
        for column in available_columns:
            clean = str(column).strip().lower()
            if any(name.lower() in clean for name in names):
                return column
        return None
    def column_selector(label, detected):
        options = ["— Not available —"] + available_columns
        return st.sidebar.selectbox(label, options, index=options.index(detected) if detected in options else 0)
    mapping_specs = {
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
        "Order ID": ["order id", "order_id", "transaction id", "transaction_id", "invoice id", "invoice_id"]
    }
    rename_map = {}
    for target, names in mapping_specs.items():
        selected = column_selector(target, find_column(names))
        if selected != "— Not available —":
            rename_map[selected] = target
    df = df.rename(columns=rename_map)
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    for col in ["Price", "Quantity", "Revenue", "Profit", "Profit Margin"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

# ------------------------- OPTIONAL STANDARD COLUMNS -------------------------
if "Profit" not in df.columns: df["Profit"] = 0
if "Order ID" not in df.columns: df["Order ID"] = range(1, len(df) + 1)
if "Manager" not in df.columns: df["Manager"] = "Not Available"
if "Purchase Type" not in df.columns: df["Purchase Type"] = "Not Available"
if "Payment Method" not in df.columns: df["Payment Method"] = "Not Available"
if "AI_Anomaly" not in df.columns: df["AI_Anomaly"] = "Normal"
if "AI_Result" not in df.columns: df["AI_Result"] = "No AI analysis available"
if "Profit Margin" not in df.columns: df["Profit Margin"] = 0
for col in ["Revenue", "Quantity"]:
    if col not in df.columns: df[col] = 0
for col in ["Product", "City"]:
    if col not in df.columns: df[col] = "Not Available"

# ------------------------- HEADER -------------------------
st.markdown("<div style='display:flex;align-items:center;gap:12px;margin-bottom:2px'><div style='width:42px;height:42px;border-radius:13px;background:linear-gradient(135deg,#35D7E8,#6D7CF2);display:flex;align-items:center;justify-content:center;color:#071426;font-size:22px;font-weight:900'>R</div><div><div style='font-family:Manrope;font-size:12px;letter-spacing:2px;color:#8EA5CA;font-weight:800'>RESTAURANTIQ · BUSINESS INTELLIGENCE</div><div style='font-family:Manrope;font-size:30px;font-weight:800;color:#F4F7FF;line-height:1.2'>Restaurant Sales Overview</div></div></div>", unsafe_allow_html=True)
st.markdown("Monitor revenue, profitability, product performance and operational patterns from one workspace.")
st.divider()

# ------------------------- SIDEBAR FILTERS -------------------------
st.sidebar.markdown("### Refine dashboard")
st.sidebar.caption("Selections update all metrics and visualisations.")
def multi_filter(label, column):
    options = sorted(df[column].dropna().astype(str).unique().tolist())
    return st.sidebar.multiselect(label, options, default=options)
selected_products = multi_filter("Products", "Product")
selected_cities = multi_filter("Cities", "City")
selected_purchase_types = multi_filter("Purchase type", "Purchase Type")
selected_payment_methods = multi_filter("Payment method", "Payment Method")
if "Date" in df.columns and df["Date"].notna().any():
    min_date, max_date = df["Date"].min().date(), df["Date"].max().date()
    selected_dates = st.sidebar.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
else:
    selected_dates = ()
if st.sidebar.button("Reset filters", use_container_width=True):
    st.rerun()

# ------------------------- APPLY FILTERS (original logic) -------------------------
filtered_df = df.copy()
if selected_products:
    filtered_df = filtered_df[filtered_df["Product"].astype(str).isin(selected_products)]
if selected_cities:
    filtered_df = filtered_df[filtered_df["City"].astype(str).isin(selected_cities)]
if selected_purchase_types:
    filtered_df = filtered_df[filtered_df["Purchase Type"].astype(str).isin(selected_purchase_types)]
if selected_payment_methods:
    filtered_df = filtered_df[filtered_df["Payment Method"].astype(str).isin(selected_payment_methods)]
if "Date" in df.columns and len(selected_dates) == 2:
    start_date, end_date = pd.Timestamp(selected_dates[0]), pd.Timestamp(selected_dates[1])
    filtered_df = filtered_df[(filtered_df["Date"] >= start_date) & (filtered_df["Date"] < end_date + pd.Timedelta(days=1))].copy()

# ------------------------- KPI CALCULATIONS (unchanged formulas) -------------------------
total_revenue = filtered_df["Revenue"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_anomalies = filtered_df["AI_Anomaly"].astype(str).str.lower().ne("normal").sum()

st.markdown("### Performance snapshot")
k1,k2,k3,k4,k5 = st.columns(5)
with k1: st.metric("Total revenue", f"₹{total_revenue:,.0f}")
with k2: st.metric("Total profit", f"₹{total_profit:,.0f}")
with k3: st.metric("Items sold", f"{total_quantity:,.0f}")
with k4: st.metric("Total orders", f"{total_orders:,}")
with k5: st.metric("Anomalies", f"{total_anomalies:,}")

# ------------------------- PLOTLY PROFESSIONAL THEME -------------------------
PALETTE = ["#39D7E8", "#668BFF", "#9277F5", "#42B7A8", "#E6B85C", "#E27BA8", "#8DA5C8"]
def polish(fig, height=370):
    fig.update_layout(template="plotly_dark", height=height, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, sans-serif", color="#C7D2E5", size=12), title=dict(font=dict(family="Manrope",size=15,color="#F2F6FF"),x=0.02,xanchor="left"),
        margin=dict(l=22,r=20,t=58,b=38), legend=dict(bgcolor="rgba(0,0,0,0)",font=dict(color="#C7D2E5")),
        hoverlabel=dict(bgcolor="#172640",bordercolor="#668BFF",font=dict(color="#FFFFFF",family="DM Sans")))
    fig.update_xaxes(gridcolor="rgba(133,157,195,.12)",zerolinecolor="rgba(133,157,195,.15)",linecolor="rgba(133,157,195,.2)")
    fig.update_yaxes(gridcolor="rgba(133,157,195,.12)",zerolinecolor="rgba(133,157,195,.15)",linecolor="rgba(133,157,195,.2)")
    return fig

def show_chart(fig, height=370):
    st.plotly_chart(polish(fig,height), use_container_width=True, config={"displayModeBar": True, "displaylogo": False, "modeBarButtonsToRemove": ["lasso2d", "select2d"]})

# Revenue trend
st.markdown("### Revenue trend")
if "Date" in filtered_df.columns and not filtered_df.empty:
    daily_revenue = filtered_df.groupby("Date", dropna=True)["Revenue"].sum().reset_index()
    fig = px.line(daily_revenue,x="Date",y="Revenue",markers=True,title="Daily revenue over time")
    fig.update_traces(line=dict(color="#39D7E8",width=3),marker=dict(size=7,color="#39D7E8",line=dict(color="#DDFBFF",width=1.5)),hovertemplate="Date: %{x|%d %b %Y}<br>Revenue: ₹%{y:,.2f}<extra></extra>")
    show_chart(fig,350)
else:
    st.info("Date data is not available for the revenue trend.")

# Product analysis
st.markdown("### Product analysis")
a,b = st.columns(2)
product_revenue = filtered_df.groupby("Product")["Revenue"].sum().sort_values(ascending=False).reset_index()
product_profit = filtered_df.groupby("Product")["Profit"].sum().sort_values(ascending=False).reset_index()
with a:
    fig=px.bar(product_revenue,x="Product",y="Revenue",title="Revenue by product",color_discrete_sequence=["#668BFF"])
    fig.update_traces(marker_line_width=0,hovertemplate="%{x}<br>Revenue: ₹%{y:,.2f}<extra></extra>")
    show_chart(fig)
with b:
    fig=px.bar(product_profit,x="Product",y="Profit",title="Profit by product",color_discrete_sequence=["#9277F5"])
    fig.update_traces(marker_line_width=0,hovertemplate="%{x}<br>Profit: ₹%{y:,.2f}<extra></extra>")
    show_chart(fig)

# City analysis
st.markdown("### City analysis")
city_revenue=filtered_df.groupby("City")["Revenue"].sum().sort_values(ascending=False).reset_index()
fig=px.bar(city_revenue,x="City",y="Revenue",title="Revenue by city",color="Revenue",color_continuous_scale=[[0,"#344B83"],[.55,"#668BFF"],[1,"#39D7E8"]])
fig.update_traces(hovertemplate="%{x}<br>Revenue: ₹%{y:,.2f}<extra></extra>")
fig.update_layout(coloraxis_showscale=False)
show_chart(fig,390)

# Manager analysis
st.markdown("### Manager performance")
a,b=st.columns(2)
manager_revenue=filtered_df.groupby("Manager")["Revenue"].sum().sort_values(ascending=False).reset_index()
manager_profit=filtered_df.groupby("Manager")["Profit"].sum().sort_values(ascending=False).reset_index()
with a:
    fig=px.bar(manager_revenue,x="Manager",y="Revenue",title="Revenue by manager",text_auto=".2s",color_discrete_sequence=["#39D7E8"])
    show_chart(fig)
with b:
    fig=px.bar(manager_profit,x="Manager",y="Profit",title="Profit by manager",text_auto=".2s",color_discrete_sequence=["#9277F5"])
    show_chart(fig)

# Purchase and payment analysis
st.markdown("### Purchase & payment mix")
a,b=st.columns(2)
purchase_revenue=filtered_df.groupby("Purchase Type")["Revenue"].sum().reset_index()
payment_revenue=filtered_df.groupby("Payment Method")["Revenue"].sum().reset_index()
with a:
    fig=px.pie(purchase_revenue,names="Purchase Type",values="Revenue",title="Revenue by purchase type",color_discrete_sequence=PALETTE,hole=.48)
    fig.update_traces(pull=[.035]*len(purchase_revenue),marker=dict(line=dict(color="#101A30",width=3)),hovertemplate="%{label}<br>Revenue: ₹%{value:,.2f}<br>Share: %{percent}<extra></extra>")
    show_chart(fig)
with b:
    fig=px.pie(payment_revenue,names="Payment Method",values="Revenue",title="Revenue by payment method",color_discrete_sequence=PALETTE,hole=.48)
    fig.update_traces(pull=[.035]*len(payment_revenue),marker=dict(line=dict(color="#101A30",width=3)),hovertemplate="%{label}<br>Revenue: ₹%{value:,.2f}<br>Share: %{percent}<extra></extra>")
    show_chart(fig)

# Additional trends
st.markdown("### Additional business trends")
a,b=st.columns(2)
if "Date" in filtered_df.columns:
    monthly_revenue=filtered_df.assign(Month=filtered_df["Date"].dt.to_period("M").astype(str)).groupby("Month")["Revenue"].sum().reset_index()
    monthly_profit=filtered_df.assign(Month=filtered_df["Date"].dt.to_period("M").astype(str)).groupby("Month")["Profit"].sum().reset_index()
else:
    monthly_revenue=pd.DataFrame(columns=["Month","Revenue"]); monthly_profit=pd.DataFrame(columns=["Month","Profit"])
with a:
    fig=px.line(monthly_revenue,x="Month",y="Revenue",markers=True,title="Monthly revenue",color_discrete_sequence=["#39D7E8"])
    fig.update_traces(line=dict(width=3),marker=dict(size=7),hovertemplate="%{x}<br>Revenue: ₹%{y:,.2f}<extra></extra>")
    show_chart(fig)
with b:
    fig=px.line(monthly_profit,x="Month",y="Profit",markers=True,title="Monthly profit",color_discrete_sequence=["#9277F5"])
    fig.update_traces(line=dict(width=3),marker=dict(size=7),hovertemplate="%{x}<br>Profit: ₹%{y:,.2f}<extra></extra>")
    show_chart(fig)

# Order behaviour
st.markdown("### Order behaviour")
a,b=st.columns(2)
payment_orders=filtered_df.groupby("Payment Method")["Order ID"].nunique().reset_index(name="Orders")
purchase_orders=filtered_df.groupby("Purchase Type")["Order ID"].nunique().reset_index(name="Orders")
with a:
    fig=px.bar(payment_orders,x="Payment Method",y="Orders",title="Orders by payment method",text_auto=True,color_discrete_sequence=["#668BFF"])
    show_chart(fig)
with b:
    fig=px.bar(purchase_orders,x="Purchase Type",y="Orders",title="Orders by purchase type",text_auto=True,color_discrete_sequence=["#39D7E8"])
    show_chart(fig)

# AI anomaly analysis
st.markdown("### AI anomaly analysis")
anomaly_df=filtered_df[filtered_df["AI_Anomaly"].astype(str).str.lower().ne("normal")]
if anomaly_df.empty:
    st.success("No anomalies detected in the selected data.")
else:
    st.warning(f"{len(anomaly_df)} anomalous records detected.")
    anomaly_columns=[c for c in ["Order ID","Date","Product","Revenue","Profit","AI_Anomaly"] if c in anomaly_df.columns]
    st.dataframe(anomaly_df[anomaly_columns],use_container_width=True,hide_index=True)

# AI business insights
st.markdown("### AI business insights")
ai_col1,ai_col2=st.columns(2)
with ai_col1:
    st.markdown("#### AI analysis")
    ai_results=filtered_df["AI_Result"].astype(str).value_counts()
    if not ai_results.empty:
        for result,count in ai_results.items(): st.markdown(f"- **{result}** · {count:,} records")
    else: st.info("No AI analysis available for the selected data.")
with ai_col2:
    st.markdown("#### Anomaly status")
    anomaly_counts=filtered_df["AI_Anomaly"].astype(str).value_counts()
    if not anomaly_counts.empty:
        for status,count in anomaly_counts.items():
            if status.lower()=="normal": st.success(f"{status}: {count:,} records")
            else: st.warning(f"{status}: {count:,} records")

# Top performers
st.markdown("### Top performers")
t1,t2,t3=st.columns(3)
if not filtered_df.empty:
    product_quantity=filtered_df.groupby("Product")["Quantity"].sum()
    profit_by_product=filtered_df.groupby("Product")["Profit"].sum()
    revenue_by_city=filtered_df.groupby("City")["Revenue"].sum()
    with t1:
        if not product_quantity.empty:
            top_product=product_quantity.idxmax(); top_quantity=product_quantity.max()
            st.metric("Best-selling product",str(top_product)); st.caption(f"{top_quantity:,.2f} units sold")
    with t2:
        if not profit_by_product.empty:
            best_profit_product=profit_by_product.idxmax(); best_profit=profit_by_product.max()
            st.metric("Most profitable product",str(best_profit_product)); st.caption(f"₹{best_profit:,.2f} profit")
    with t3:
        if not revenue_by_city.empty:
            best_city=revenue_by_city.idxmax(); best_city_revenue=revenue_by_city.max()
            st.metric("Top revenue city",str(best_city)); st.caption(f"₹{best_city_revenue:,.2f} revenue")
else:
    st.info("No records match the current filters.")

# Data table
st.markdown("### Restaurant data")
st.caption(f"Showing {len(filtered_df):,} of {len(df):,} records after filters.")
st.dataframe(filtered_df,use_container_width=True,hide_index=True)

st.divider()
st.markdown("<div style='text-align:center;color:#788BAA;font-size:12px;letter-spacing:.5px'>RESTAURANTIQ · RESTAURANT SALES INTELLIGENCE</div>",unsafe_allow_html=True)
