import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# RESTAURANTIQ — PREMIUM NAVY EDITION
# Separate entry point. Original app.py and analysis modules
# are intentionally left untouched.
# ============================================================

st.set_page_config(
    page_title="RestaurantIQ | Sales Intelligence",
    page_icon="RI",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Visual system ----------
BG = "#0A1020"
SIDEBAR = "#0D1729"
PANEL = "#111E33"
PANEL_ALT = "#14243B"
BORDER = "rgba(148, 163, 184, 0.16)"
TEXT = "#E8EEF8"
MUTED = "#91A2BA"
BLUE = "#4F8CFF"
CYAN = "#31D6E8"
PURPLE = "#9B8CFF"
GREEN = "#34D399"
AMBER = "#FBBF24"
RED = "#FB7185"
GRID = "rgba(148, 163, 184, 0.13)"
PALETTE = [BLUE, CYAN, PURPLE, "#38BDF8", "#A78BFA", GREEN, AMBER, "#F472B6"]

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {{
        color-scheme: dark;
        --bg: {BG};
        --panel: {PANEL};
        --text: {TEXT};
        --muted: {MUTED};
        --accent: {BLUE};
    }}

    html, body, [data-testid="stAppViewContainer"] {{
        background: radial-gradient(ellipse at 75% -15%, rgba(49, 214, 232, .10), transparent 34%),
                    radial-gradient(ellipse at 8% 5%, rgba(79, 140, 255, .10), transparent 30%),
                    {BG};
        color: {TEXT};
        font-family: 'DM Sans', sans-serif;
    }}
    [data-testid="stHeader"] {{ background: rgba(10,16,32,.88); }}
    [data-testid="stToolbar"] {{ right: 1rem; }}
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #0D1729 0%, #0A1425 100%);
        border-right: 1px solid {BORDER};
    }}
    [data-testid="stSidebar"] > div:first-child {{ padding-top: 1.1rem; }}
    .block-container {{ padding-top: 1.35rem; padding-bottom: 3rem; max-width: 1600px; }}
    h1, h2, h3, h4 {{ font-family: 'Manrope', sans-serif !important; color: {TEXT} !important; letter-spacing: -.025em; }}
    p, label, span, div {{ }}
    [data-testid="stMarkdownContainer"] p {{ color: {MUTED}; }}
    [data-testid="stCaptionContainer"] {{ color: {MUTED}; }}
    hr {{ border-color: {BORDER}; }}
    [data-testid="stMetric"] {{
        background: linear-gradient(145deg, rgba(24,42,68,.98), rgba(17,30,51,.98));
        border: 1px solid {BORDER};
        border-radius: 17px;
        padding: 18px 19px;
        min-height: 126px;
        box-shadow: 0 10px 28px rgba(0,0,0,.15);
        transition: transform .18s ease, border-color .18s ease, box-shadow .18s ease;
        overflow: visible;
    }}
    [data-testid="stMetric"]:hover {{
        transform: translateY(-3px);
        border-color: rgba(79,140,255,.58);
        box-shadow: 0 12px 30px rgba(31,111,235,.16);
    }}
    [data-testid="stMetricLabel"] p {{ color: {MUTED} !important; font-size: .82rem !important; font-weight: 600 !important; }}
    [data-testid="stMetricValue"] div {{ color: {TEXT} !important; font-family: 'Manrope',sans-serif; font-size: clamp(1.25rem,2vw,1.8rem) !important; font-weight: 800 !important; }}
    [data-testid="stMetricDelta"] {{ font-size: .78rem; }}
    div[data-testid="stPlotlyChart"] {{
        background: linear-gradient(145deg, rgba(17,30,51,.96), rgba(15,27,46,.96));
        border: 1px solid {BORDER};
        border-radius: 17px;
        padding: 8px 8px 2px 8px;
        box-shadow: 0 10px 28px rgba(0,0,0,.12);
    }}
    div[data-testid="stDataFrame"], div[data-testid="stTable"] {{
