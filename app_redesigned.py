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
GRID = "rgba(148, 163, 184, 0.13)"
PALETTE = [BLUE, CYAN, PURPLE, "#38BDF8", "#A78BFA", GREEN, AMBER, "#64748B"]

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
    /* Keep long financial figures fully visible inside the five KPI cards. */
    [data-testid="stMetricValue"] {{ overflow: visible !important; }}
    [data-testid="stMetricValue"] div {{
        color: {TEXT} !important;
        font-family: 'Manrope',sans-serif;
        font-size: clamp(1.02rem,1.35vw,1.35rem) !important;
        font-weight: 800 !important;
        letter-spacing: -.035em;
        white-space: nowrap !important;
        overflow: visible !important;
        text-overflow: clip !important;
    }}
    [data-testid="stMetricDelta"] {{ font-size: .78rem; }}

    /* Sidebar collapse arrow: crisp white on the navy sidebar. */
    [data-testid="stSidebarCollapseButton"] button,
    [data-testid="stSidebarCollapseButton"] span {{
        color: #F7FBFF !important;
    }}
    [data-testid="stSidebarCollapseButton"] svg {{
        fill: #F7FBFF !important;
        color: #F7FBFF !important;
    }}

    /* Multiselect outer boxes: deep navy with a fine blue border. */
    [data-testid="stMultiSelect"] [data-baseweb="select"] > div {{
        background: #0B1430 !important;
        border: 1px solid #53658F !important;
        border-radius: 12px !important;
        box-shadow: none !important;
        min-height: 46px;
    }}
    /* Selected values: individual muted-blue chips inside the dark box. */
    [data-testid="stMultiSelect"] [data-baseweb="tag"] {{
        background: #24365F !important;
        border: 1px solid #304875 !important;
        border-radius: 8px !important;
        color: #F1F5FF !important;
        box-shadow: none !important;
    }}
    [data-testid="stMultiSelect"] [data-baseweb="tag"] span {{
        color: #F1F5FF !important;
        font-weight: 500 !important;
    }}
    [data-testid="stMultiSelect"] [data-baseweb="tag"] svg {{
        fill: #C5D9F2 !important;
        color: #C5D9F2 !important;
    }}
    [data-testid="stMultiSelect"] [data-baseweb="tag"]:hover {{
        background: #2B416F !important;
        border-color: #6681B5 !important;
    }}
    [data-testid="stMultiSelect"] [data-baseweb="select"] svg {{
        color: #C5D9F2 !important;
        fill: #C5D9F2 !important;
    }}

    /* Date range field: muted periwinkle fill and a clear light border. */
    [data-testid="stDateInput"] [data-baseweb="input"] > div {{
        background: #5C70A3 !important;
        border: 1px solid #E8EEF8 !important;
        border-radius: 12px !important;
        box-shadow: none !important;
    }}
    [data-testid="stDateInput"] input {{
        background: transparent !important;
        color: #263650 !important;
        -webkit-text-fill-color: #263650 !important;
    }}
    [data-testid="stDateInput"] svg {{
        color: #263650 !important;
        fill: #263650 !important;
    }}
    @media (max-width: 900px) {{
        [data-testid="stMetricValue"] div {{ font-size: 1rem !important; }}
    }}
    div[data-testid="stPlotlyChart"] {{
        background: linear-gradient(145deg, rgba(17,30,51,.96), rgba(15,27,46,.96));
        border: 1px solid {BORDER};
        border-radius: 17px;
        padding: 8px 8px 2px 8px;
        box-shadow: 0 10px 28px rgba(0,0,0,.12);
    }}
    div[data-testid="stDataFrame"], div[data-testid="stTable"] {{
        border: 1px solid {BORDER};
        border-radius: 14px;
        overflow: hidden;
    }}
    .brand {{
        display:flex; align-items:center; gap:12px; padding: 7px 0 18px 0;
    }}
    .brand-mark {{
        width:42px;height:42px;border-radius:13px;
        display:flex;align-items:center;justify-content:center;
        background:linear-gradient(135deg, rgba(79,140,255,.24), rgba(49,214,232,.15));
        border:1px solid rgba(79,140,255,.35);
        box-shadow:0 6px 22px rgba(49,130,246,.15);
    }}
    .brand-name {{ color:{TEXT};font:800 1.32rem 'Manrope',sans-serif;letter-spacing:-.04em; }}
    .brand-sub {{ color:{MUTED};font-size:.68rem;letter-spacing:.12em;text-transform:uppercase;margin-top:1px; }}
    .eyebrow {{ color:{CYAN};font-size:.70rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;margin-bottom:8px; }}
    .hero-title {{ color:{TEXT};font:800 clamp(1.8rem,3vw,2.55rem) 'Manrope',sans-serif;letter-spacing:-.055em;line-height:1.1; }}
    .hero-copy {{ color:{MUTED};font-size:.94rem;margin-top:9px;max-width:720px; }}
    .section-kicker {{ color:{CYAN};font-size:.68rem;font-weight:700;letter-spacing:.15em;text-transform:uppercase;margin: 5px 0 4px 0; }}
    .section-title {{ color:{TEXT};font:750 1.35rem 'Manrope',sans-serif;letter-spacing:-.035em;margin:0 0 12px 0; }}
    .panel-note {{ color:{MUTED};font-size:.82rem;margin-top:-5px;margin-bottom:12px; }}
    .status-pill {{
        display:inline-flex;align-items:center;gap:7px;padding:6px 10px;
        border-radius:999px;border:1px solid rgba(52,211,153,.25);
        background:rgba(52,211,153,.08);color:#8BE6C2;font-size:.72rem;font-weight:600;
    }}
    .status-dot {{ width:7px;height:7px;border-radius:50%;background:{GREEN};box-shadow:0 0 10px {GREEN}; }}
    .insight-card {{
        background:linear-gradient(145deg, rgba(20,36,59,.98), rgba(16,29,49,.98));
        border:1px solid {BORDER};border-radius:15px;padding:16px 18px;margin-bottom:10px;
    }}
    .insight-label {{ color:{MUTED};font-size:.73rem;text-transform:uppercase;letter-spacing:.10em;font-weight:700; }}
    .insight-value {{ color:{TEXT};font:750 1.1rem 'Manrope',sans-serif;margin-top:5px; }}
    .small-muted {{ color:{MUTED};font-size:.78rem; }}
    div.stButton > button {{
        border-radius:10px;border:1px solid rgba(79,140,255,.35);
        background:rgba(79,140,255,.12);color:{TEXT};font-weight:600;
    }}
    div.stButton > button:hover {{ border-color:{CYAN};color:white;background:rgba(49,214,232,.12); }}
    /* Keep general select/input styling separate from the sidebar filters above. */
    div[data-baseweb="select"] > div {{
        border-radius:10px !important;
    }}
    div[data-baseweb="input"] > div {{
        background-color:#14243B !important;border-color:{BORDER} !important;border-radius:10px !important;
    }}
    [data-testid="stFileUploader"] section {{
        background:rgba(20,36,59,.65);border:1px dashed rgba(79,140,255,.4);border-radius:12px;
    }}
    [data-testid="stAlert"] {{ border-radius:12px; }}
    footer {{ visibility:hidden; }}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Final UI overrides: white sidebar + navy filter controls ----------
# Loaded after the base stylesheet so these rules take precedence. Every rule is
# scoped to the sidebar, its widgets, or the dropdown popovers those widgets open,
# so the main dashboard styling is unaffected.
st.markdown(
    """
<style>
/* ===== 1. Sidebar surface: pure white, dark navy text ===== */
section[data-testid="stSidebar"],
[data-testid="stSidebar"],
[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebarContent"],
[data-testid="stSidebarUserContent"] {
    background: #FFFFFF !important;
    background-image: none !important;
}
[data-testid="stSidebar"] {
    border-right: 1px solid #E3E8F0 !important;
    color: #172B45 !important;
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] small,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] h4,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] p,
[data-testid="stSidebar"] [data-testid="stWidgetLabel"] label {
    color: #172B45 !important;
}
/* Branding and section headings */
[data-testid="stSidebar"] .brand-name { color: #172B45 !important; }
[data-testid="stSidebar"] .brand-sub { color: #172B45 !important; opacity: .72; }
[data-testid="stSidebar"] .brand-mark {
    background: linear-gradient(135deg, rgba(79,140,255,.14), rgba(49,214,232,.16)) !important;
    border: 1px solid rgba(79,140,255,.38) !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] .small-muted {
    color: #172B45 !important;
    font-weight: 700 !important;
    letter-spacing: .10em;
    opacity: .78;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] { opacity: .8; }
[data-testid="stSidebar"] hr { border-color: #E3E8F0 !important; }
/* Dataset status pill: keep green, readable on white */
[data-testid="stSidebar"] .status-pill {
    background: rgba(52,211,153,.12) !important;
    border-color: rgba(16,150,105,.35) !important;
    color: #0E7A55 !important;
}
/* Upload area and instructions */
[data-testid="stSidebar"] [data-testid="stFileUploader"] section,
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] {
    background: #F4F7FC !important;
    border: 1px dashed #8FA6CF !important;
    border-radius: 12px !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] section *,
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzone"] *,
[data-testid="stSidebar"] [data-testid="stFileUploaderDropzoneInstructions"] * {
    color: #172B45 !important;
}
[data-testid="stSidebar"] [data-testid="stFileUploader"] section svg { fill: #172B45 !important; }
[data-testid="stSidebar"] [data-testid="stFileUploader"] button {
    background: #FFFFFF !important;
    color: #172B45 !important;
    border: 1px solid #8FA6CF !important;
    border-radius: 8px !important;
}
/* Column-mapping expander (shown after an upload) */
[data-testid="stSidebar"] [data-testid="stExpander"] details {
    background: #FFFFFF !important;
    border: 1px solid #E3E8F0 !important;
    border-radius: 12px !important;
}
[data-testid="stSidebar"] [data-testid="stExpander"] summary,
[data-testid="stSidebar"] [data-testid="stExpander"] summary * {
    color: #172B45 !important;
    fill: #172B45 !important;
}

/* ===== Sidebar collapse / expand arrow: dark navy ===== */
[data-testid="stSidebarCollapseButton"] button,
[data-testid="stSidebarCollapseButton"] span,
[data-testid="stSidebarCollapseButton"] svg,
[data-testid="stSidebar"] [data-testid="baseButton-headerNoPadding"],
[data-testid="stSidebar"] [data-testid="baseButton-headerNoPadding"] * {
    color: #172B45 !important;
    fill: #172B45 !important;
}
[data-testid="stSidebarCollapseButton"] button:hover {
    background: #EEF3FA !important;
}
/* Expand control sits on the dark header when the sidebar is collapsed:
   give it a white chip so the navy arrow stays visible. */
[data-testid="stExpandSidebarButton"],
[data-testid="collapsedControl"] button {
    background: #FFFFFF !important;
    border: 1px solid #D5DEEB !important;
    border-radius: 8px !important;
}
[data-testid="stExpandSidebarButton"],
[data-testid="stExpandSidebarButton"] *,
[data-testid="collapsedControl"] button,
[data-testid="collapsedControl"] button * {
    color: #172B45 !important;
    fill: #172B45 !important;
}

/* ===== 2. Sidebar navigation (radio) ===== */
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] {
    padding: 4px 0 !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] p,
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] div {
    color: #172B45 !important;
}
/* Inactive indicator: subtle light grey */
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child {
    background-color: #E6EAF0 !important;
    border: 1px solid #D3DAE4 !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"] > div:first-child > div {
    background-color: #FFFFFF !important;
}
/* Selected indicator: light cyan */
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) > div:first-child {
    background-color: #31D6E8 !important;
    border-color: #31D6E8 !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) > div:first-child > div {
    background-color: #FFFFFF !important;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label[data-baseweb="radio"]:has(input:checked) p {
    font-weight: 700 !important;
}

/* ===== 3. Multi-select filters (Products, Cities, Purchase type, Payment method) ===== */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] > div,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] > div:hover {
    background: #0B1430 !important;
    background-color: #0B1430 !important;
    border: 1px solid #53658F !important;
    border-radius: 12px !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] > div:hover {
    border-color: #7F95C6 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] > div:focus-within {
    border-color: #8FB3FF !important;
    box-shadow: 0 0 0 1px #8FB3FF !important;
}
/* Inner wrappers stay transparent so no white/grey shows through */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] > div > div {
    background: transparent !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] input {
    color: #F1F5FF !important;
    -webkit-text-fill-color: #F1F5FF !important;
    caret-color: #F1F5FF !important;
    background: transparent !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] [aria-hidden="true"],
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] > div > div:first-child > div:not([data-baseweb="tag"]) {
    color: #C5D9F2 !important;
}
/* Selected chips: muted blue, white text, light-blue remove icon — no red */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"],
[data-testid="stSidebar"] [data-testid="stMultiSelect"] span[data-baseweb="tag"] {
    background: #24365F !important;
    background-color: #24365F !important;
    border: 1px solid #304875 !important;
    border-radius: 8px !important;
    color: #F1F5FF !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"]:hover {
    background: #2B416F !important;
    background-color: #2B416F !important;
    border-color: #6681B5 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] span,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] div {
    color: #F1F5FF !important;
    font-weight: 500 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] span[role="presentation"],
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] [role="presentation"] {
    background: transparent !important;
    color: #C5D9F2 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] svg,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] svg path {
    fill: #C5D9F2 !important;
    color: #C5D9F2 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] [role="presentation"]:hover svg,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="tag"] [role="presentation"]:hover svg path {
    fill: #FFFFFF !important;
}

/* ===== 4. Dropdown arrow, clear-all icon, dropdown menus ===== */
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] svg,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] svg path,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] [role="button"] {
    fill: #C5D9F2 !important;
    color: #C5D9F2 !important;
}
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] [role="button"]:hover svg,
[data-testid="stSidebar"] [data-testid="stMultiSelect"] [data-baseweb="select"] [role="button"]:hover svg path {
    fill: #FFFFFF !important;
}
/* Option lists render in a floating popover outside the sidebar. The only
   select widgets in this app live in the sidebar, so this styles their menus. */
div[data-baseweb="popover"] ul[role="listbox"],
div[data-baseweb="popover"] [data-baseweb="menu"],
div[data-baseweb="popover"] [data-testid="stSelectboxVirtualDropdown"] {
    background: #0B1430 !important;
    background-color: #0B1430 !important;
    border: 1px solid #53658F !important;
    border-radius: 12px !important;
}
div[data-baseweb="popover"] ul[role="listbox"] li,
div[data-baseweb="popover"] [role="option"] {
    background: #0B1430 !important;
    background-color: #0B1430 !important;
    color: #F1F5FF !important;
}
div[data-baseweb="popover"] [role="option"] *,
div[data-baseweb="popover"] ul[role="listbox"] li * {
    color: #F1F5FF !important;
}
div[data-baseweb="popover"] ul[role="listbox"] li:hover,
div[data-baseweb="popover"] [role="option"]:hover,
div[data-baseweb="popover"] [role="option"][aria-selected="true"],
div[data-baseweb="popover"] li[aria-selected="true"] {
    background: #24365F !important;
    background-color: #24365F !important;
}

/* ===== 5. Date range field ===== */
[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"],
[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] > div {
    background: #5C70A3 !important;
    background-color: #5C70A3 !important;
    border-radius: 12px !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] {
    border: 1px solid #FFFFFF !important;
}
[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"] > div {
    border: none !important;
    /* Calendar icon, drawn in dark navy at the right edge of the field */
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='%23172B45' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Crect x='3' y='5' width='18' height='16' rx='2'/%3E%3Cpath d='M16 3v4M8 3v4M3 11h18'/%3E%3C/svg%3E") !important;
    background-repeat: no-repeat !important;
    background-position: right 12px center !important;
    background-size: 18px 18px !important;
    padding-right: 38px !important;
}
[data-testid="stSidebar"] [data-testid="stDateInput"] [data-baseweb="input"]:focus-within {
    border-color: #FFFFFF !important;
    box-shadow: 0 0 0 2px rgba(49,214,232,.55) !important;
}
[data-testid="stSidebar"] [data-testid="stDateInput"] input {
    background: transparent !important;
    color: #172B45 !important;
    -webkit-text-fill-color: #172B45 !important;
    font-weight: 600 !important;
    caret-color: #172B45 !important;
}
[data-testid="stSidebar"] [data-testid="stDateInput"] svg {
    fill: #172B45 !important;
    color: #172B45 !important;
}
/* Calendar popup: keep the selected range blue instead of the default red */
div[data-baseweb="calendar"] [aria-selected="true"]::after,
div[data-baseweb="calendar"] [aria-selected="true"] > div {
    background-color: #4F8CFF !important;
    border-color: #4F8CFF !important;
}

/* ===== 6. Reset all filters button ===== */
[data-testid="stSidebar"] div.stButton > button,
[data-testid="stSidebar"] [data-testid="stButton"] > button {
    background: #0B1430 !important;
    border: 1px solid #53658F !important;
    border-radius: 10px !important;
    color: #F1F5FF !important;
    font-weight: 600 !important;
    box-shadow: none !important;
}
[data-testid="stSidebar"] div.stButton > button *,
[data-testid="stSidebar"] [data-testid="stButton"] > button * {
    color: #F1F5FF !important;
}
[data-testid="stSidebar"] div.stButton > button:hover,
[data-testid="stSidebar"] [data-testid="stButton"] > button:hover {
    background: #24365F !important;
    border-color: #8FB3FF !important;
}
[data-testid="stSidebar"] div.stButton > button:focus:not(:active),
[data-testid="stSidebar"] [data-testid="stButton"] > button:focus-visible {
    border-color: #8FB3FF !important;
    box-shadow: 0 0 0 1px #8FB3FF !important;
    color: #F1F5FF !important;
}
[data-testid="stSidebar"] div.stButton > button:active {
    background: #2B416F !important;
    color: #F1F5FF !important;
}
</style>
""",
    unsafe_allow_html=True,
)

# ---------- Helpers ----------
def svg_icon(name: str, color: str = BLUE, size: int = 22) -> str:
    paths = {
        "restaurant": '<path d="M4 3v7a4 4 0 0 0 4 4h1"/><path d="M8 3v18"/><path d="M12 3v7a4 4 0 0 1-4 4"/><path d="M16 3v18"/><path d="M16 8h4"/><path d="M20 3v5"/>',
        "chart": '<path d="M3 3v18h18"/><path d="m7 14 4-4 4 4 6-7"/>',
        "wallet": '<rect x="3" y="5" width="18" height="15" rx="2"/><path d="M3 8h18"/><path d="M16 14h.01"/>',
        "trend": '<path d="m3 17 6-6 4 4 8-9"/><path d="M15 6h6v6"/>',
        "package": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="M3 8v9l9 5 9-5V8"/><path d="M12 13v9"/>',
        "orders": '<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 8h8M8 12h8M8 16h5"/>',
        "activity": '<path d="M3 12h4l3-8 4 16 3-8h4"/>',
        "pin": '<path d="M20 10c0 5-8 11-8 11S4 15 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>',
        "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="10" cy="7" r="4"/><path d="M20 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
        "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M16 3v4M8 3v4M3 11h18"/>',
        "brain": '<path d="M12 18V5a3 3 0 0 0-5.8-1A4 4 0 0 0 4 11a4 4 0 0 0 2 7 3 3 0 0 0 6 0Z"/><path d="M12 18V5a3 3 0 0 1 5.8-1A4 4 0 0 1 20 11a4 4 0 0 1-2 7 3 3 0 0 1-6 0Z"/>',
    }
    return f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths.get(name, paths["chart"])}</svg>'


def section_heading(icon: str, title: str, subtitle: str = ""):
    st.markdown(
        f'<div style="display:flex;align-items:center;gap:10px;margin:8px 0 5px 0;">'
        f'{svg_icon(icon, CYAN, 25)}<div class="section-title">{title}</div></div>',
        unsafe_allow_html=True,
    )
    if subtitle:
        st.markdown(f'<div class="panel-note">{subtitle}</div>', unsafe_allow_html=True)


def money(value):
    try:
        return f"₹{float(value):,.0f}"
    except (TypeError, ValueError):
        return "₹0"


def chart_layout(fig, height=350, show_legend=True):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, sans-serif", color=TEXT, size=12),
        title=dict(font=dict(family="Manrope, sans-serif", size=15, color=TEXT), x=0.02, xanchor="left"),
        margin=dict(l=18, r=18, t=58, b=35),
        height=height,
        showlegend=show_legend,
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color=MUTED)),
        hoverlabel=dict(bgcolor="#172943", bordercolor=BLUE, font=dict(color=TEXT, family="DM Sans")),
        hovermode="x unified",
        xaxis=dict(showgrid=False, zeroline=False, linecolor=GRID, tickfont=dict(color=MUTED)),
        yaxis=dict(showgrid=True, gridcolor=GRID, zeroline=False, linecolor=GRID, tickfont=dict(color=MUTED)),
        transition=dict(duration=350, easing="cubic-in-out"),
    )
    return fig


def bar_chart(data, x, y, title, color=BLUE, horizontal=False, height=350, text_auto=False):
    if data.empty:
        return None
    if horizontal:
        fig = px.bar(data, x=y, y=x, orientation="h", title=title, color_discrete_sequence=[color], text_auto=".2s" if text_auto else False)
    else:
        fig = px.bar(data, x=x, y=y, title=title, color_discrete_sequence=[color], text_auto=".2s" if text_auto else False)
    fig.update_traces(
        marker=dict(color=color, line=dict(width=0)),
        hovertemplate="<b>%{x}</b><br>Value: %{y:,.2f}<extra></extra>" if not horizontal else "<b>%{y}</b><br>Value: %{x:,.2f}<extra></extra>",
        hoverlabel=dict(namelength=-1),
    )
    if not horizontal:
        fig.update_xaxes(tickangle=-20)
    return chart_layout(fig, height=height, show_legend=False)


def pie_chart(data, names, values, title):
    if data.empty:
        return None
    fig = px.pie(
        data, names=names, values=values, hole=.58, title=title,
        color_discrete_sequence=PALETTE,
    )
    fig.update_traces(
        textposition="inside", textinfo="percent",
        marker=dict(line=dict(color=PANEL, width=3)),
        pull=[0.035] * len(data),
        hovertemplate="<b>%{label}</b><br>Revenue: ₹%{value:,.0f}<br>Share: %{percent}<extra></extra>",
    )
    return chart_layout(fig, height=350, show_legend=True)


def safe_group(data, group_col, value_col):
    if group_col not in data.columns or value_col not in data.columns:
        return pd.DataFrame(columns=[group_col, value_col])
    return (
        data.groupby(group_col, dropna=False)[value_col]
        .sum().sort_values(ascending=False).reset_index()
    )


# ---------- Data loading ----------
@st.cache_data(show_spinner=False)
def read_default_data():
    candidates = [
        Path("ai_analysis_results.csv"),
        Path(__file__).resolve().parent / "ai_analysis_results.csv",
    ]
    for path in candidates:
        if path.exists():
            return pd.read_csv(path)
    return None


def load_uploaded(file):
    if file.name.lower().endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)


# ---------- Sidebar / brand ----------
with st.sidebar:
    st.markdown(
        f'<div class="brand"><div class="brand-mark">{svg_icon("restaurant", CYAN, 25)}</div>'
        f'<div><div class="brand-name">RestaurantIQ</div><div class="brand-sub">Sales intelligence</div></div></div>',
        unsafe_allow_html=True,
    )
    st.markdown('<div class="small-muted">BUSINESS OVERVIEW</div>', unsafe_allow_html=True)
    page = st.radio(
        "Navigation",
        ["Overview", "Revenue Analytics", "Products & Locations", "Operations", "AI Intelligence", "Data Explorer"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown('<div class="small-muted">DATA SOURCE</div>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader("Upload restaurant data", type=["csv", "xlsx", "xls"], label_visibility="visible")
    st.caption("CSV or Excel • Your original repository data remains unchanged")
    st.markdown("---")

if uploaded_file is not None:
    try:
        raw_df = load_uploaded(uploaded_file)
        source_name = uploaded_file.name
    except Exception as exc:
        st.error(f"Could not read the uploaded file: {exc}")
        st.stop()
else:
    raw_df = read_default_data()
    source_name = "ai_analysis_results.csv"

if raw_df is None:
    st.warning("The default dataset `ai_analysis_results.csv` was not found in the repository. Upload a CSV or Excel file in the sidebar to use the dashboard.")
    st.stop()

df = raw_df.copy()
df.columns = [str(c).strip() for c in df.columns]

# ---------- Flexible column mapping for uploaded files ----------
standard_fields = {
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
rename_map = {}
if uploaded_file is not None:
    with st.sidebar.expander("Column mapping", expanded=False):
        st.caption("Detected matches are preselected. Change any field if needed.")
        for target, aliases in standard_fields.items():
            match = next((c for c in df.columns if str(c).strip().lower() in aliases), None)
            if match is None:
                match = next((c for c in df.columns if any(a in str(c).strip().lower() for a in aliases)), None)
            selected = st.selectbox(target, ["— Not available —"] + list(df.columns), index=(list(df.columns).index(match) + 1) if match in df.columns else 0, key=f"map_{target}")
            if selected != "— Not available —":
                rename_map[selected] = target
    df = df.rename(columns=rename_map)

# Ensure the dashboard can render even when optional fields are absent.
if "Revenue" not in df.columns and {"Price", "Quantity"}.issubset(df.columns):
    df["Revenue"] = pd.to_numeric(df["Price"], errors="coerce").fillna(0) * pd.to_numeric(df["Quantity"], errors="coerce").fillna(0)
for col, default in {
    "Revenue": 0, "Profit": 0, "Quantity": 0, "Product": "Not available",
    "City": "Not available", "Manager": "Not available", "Purchase Type": "Not available",
    "Payment Method": "Not available", "Order ID": None, "AI_Anomaly": "Normal",
    "AI_Result": "No AI analysis available", "Profit Margin": 0,
}.items():
    if col not in df.columns:
        df[col] = default
if df["Order ID"].isna().all():
    df["Order ID"] = range(1, len(df) + 1)
else:
    df["Order ID"] = df["Order ID"].fillna(pd.Series(range(1, len(df) + 1), index=df.index))
for col in ["Price", "Quantity", "Revenue", "Profit", "Profit Margin"]:
    df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
if "Date" in df.columns:
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce", dayfirst=True)

# ---------- Sidebar filters ----------
with st.sidebar:
    st.markdown('<div class="small-muted">FILTERS</div>', unsafe_allow_html=True)
    products = sorted(df["Product"].dropna().astype(str).unique().tolist())
    cities = sorted(df["City"].dropna().astype(str).unique().tolist())
    purchase_types = sorted(df["Purchase Type"].dropna().astype(str).unique().tolist())
    payment_methods = sorted(df["Payment Method"].dropna().astype(str).unique().tolist())
    selected_products = st.multiselect("Products", products, default=products)
    selected_cities = st.multiselect("Cities", cities, default=cities)
    selected_channels = st.multiselect("Purchase type", purchase_types, default=purchase_types)
    selected_payments = st.multiselect("Payment method", payment_methods, default=payment_methods)
    if "Date" in df.columns and df["Date"].notna().any():
        min_date, max_date = df["Date"].min().date(), df["Date"].max().date()
        date_range = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    else:
        date_range = ()
    if st.button("Reset all filters", use_container_width=True):
        st.rerun()
    st.markdown("---")
    st.markdown('<span class="status-pill"><span class="status-dot"></span> Dataset loaded</span>', unsafe_allow_html=True)
    st.caption(f"{len(df):,} records • {source_name}")

filtered = df.copy()
for col, values in [
    ("Product", selected_products), ("City", selected_cities),
    ("Purchase Type", selected_channels), ("Payment Method", selected_payments),
]:
    if values:
        filtered = filtered[filtered[col].astype(str).isin(values)]
if "Date" in filtered.columns and len(date_range) == 2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(microseconds=1)
    filtered = filtered[(filtered["Date"] >= start) & (filtered["Date"] <= end)]

if filtered.empty:
    st.markdown('<div class="hero-title">No records match these filters</div>', unsafe_allow_html=True)
    st.info("Broaden or reset the filters in the sidebar to see the dashboard.")
    st.stop()

# ---------- Derived metrics ----------
total_revenue = filtered["Revenue"].sum()
total_profit = filtered["Profit"].sum()
total_quantity = filtered["Quantity"].sum()
total_orders = filtered["Order ID"].nunique()
anomaly_mask = filtered["AI_Anomaly"].astype(str).str.lower().ne("normal")
total_anomalies = int(anomaly_mask.sum())
profit_margin = (total_profit / total_revenue * 100) if total_revenue else 0
avg_order_value = total_revenue / total_orders if total_orders else 0

# ---------- Header ----------
st.markdown(
    f'<div class="eyebrow">RESTAURANT PERFORMANCE / LIVE VIEW</div>'
    f'<div class="hero-title">Restaurant intelligence,</div>'
    f'<div class="hero-title" style="background:linear-gradient(90deg,{TEXT},{CYAN});-webkit-background-clip:text;-webkit-text-fill-color:transparent;">beautifully in focus.</div>'
    f'<div class="hero-copy">A clear view of revenue, profitability, customer orders and operational patterns across your restaurant business.</div>'
    f'<div style="display:flex;gap:10px;align-items:center;margin-top:17px;flex-wrap:wrap;">'
    f'<span class="status-pill"><span class="status-dot"></span> Data loaded</span>'
    f'<span class="small-muted">Source: {source_name}</span>'
    f'<span class="small-muted">•</span><span class="small-muted">{len(filtered):,} filtered records</span></div>',
    unsafe_allow_html=True,
)
st.write("")

# ---------- KPI strip ----------
if page in ["Overview", "Revenue Analytics"]:
    section_heading("chart", "Key performance indicators", "Core measures update automatically when you change filters.")
    k1, k2, k3, k4, k5 = st.columns(5)
    with k1:
        st.metric("Total revenue", money(total_revenue), help="Sum of revenue in the filtered dataset.")
    with k2:
        st.metric("Total profit", money(total_profit), help="Sum of profit in the filtered dataset.")
    with k3:
        st.metric("Items sold", f"{total_quantity:,.0f}")
    with k4:
        st.metric("Total orders", f"{total_orders:,}")
    with k5:
        st.metric("AI anomalies", f"{total_anomalies:,}", help="Records whose AI_Anomaly value is not Normal.")
    st.write("")

# ---------- Overview ----------
if page == "Overview":
    left, right = st.columns([1.65, 1])
    with left:
        section_heading("trend", "Revenue performance", "Daily revenue across the selected date range.")
        if "Date" in filtered.columns and filtered["Date"].notna().any():
            daily = filtered.dropna(subset=["Date"]).groupby("Date", as_index=False)["Revenue"].sum()
            if not daily.empty:
                fig = px.area(daily, x="Date", y="Revenue", title="Revenue over time", color_discrete_sequence=[BLUE])
                fig.update_traces(line=dict(color=CYAN, width=2.5), fillcolor="rgba(49,214,232,.12)", hovertemplate="%{x|%d %b %Y}<br>Revenue: ₹%{y:,.0f}<extra></extra>")
                chart_layout(fig, 390, False)
                fig.update_layout(hovermode="x")
                st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False, "modeBarButtonsToRemove": ["resetScale2d"]})
            else:
                st.info("No valid dates are available for a revenue trend.")
        else:
            st.info("A Date column is needed to display the revenue trend.")
    with right:
        section_heading("activity", "Business snapshot", "A quick read of the filtered performance.")
        st.markdown(f'<div class="insight-card"><div class="insight-label">Profit margin</div><div class="insight-value">{profit_margin:.1f}%</div><div class="small-muted">Calculated as total profit divided by total revenue.</div></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="insight-card"><div class="insight-label">Average order value</div><div class="insight-value">{money(avg_order_value)}</div><div class="small-muted">Revenue divided by unique order IDs.</div></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="insight-card"><div class="insight-label">Anomaly share</div><div class="insight-value">{(total_anomalies / len(filtered) * 100):.1f}%</div><div class="small-muted">Share of filtered records flagged as non-normal.</div></div>', unsafe_allow_html=True)

    st.write("")
    section_heading("pin", "Where revenue is coming from", "Top cities and products by revenue.")
    c1, c2 = st.columns(2)
    city_rev = safe_group(filtered, "City", "Revenue").head(8)
    product_rev = safe_group(filtered, "Product", "Revenue").head(8)
    with c1:
        fig = bar_chart(city_rev, "City", "Revenue", "Revenue by city", CYAN, horizontal=True, height=360)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False, "modeBarButtonsToRemove": ["resetScale2d"]})
    with c2:
        fig = bar_chart(product_rev, "Product", "Revenue", "Top products by revenue", BLUE, horizontal=True, height=360)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False, "modeBarButtonsToRemove": ["resetScale2d"]})

    section_heading("users", "Top performers", "Highest revenue product, city and most profitable product.")
    p1, p2, p3 = st.columns(3)
    best_product = safe_group(filtered, "Product", "Revenue")
    best_city = safe_group(filtered, "City", "Revenue")
    best_profit_product = safe_group(filtered, "Product", "Profit")
    with p1:
        st.metric("Leading product", str(best_product.iloc[0]["Product"]) if not best_product.empty else "—", money(best_product.iloc[0]["Revenue"]) if not best_product.empty else None)
    with p2:
        st.metric("Leading city", str(best_city.iloc[0]["City"]) if not best_city.empty else "—", money(best_city.iloc[0]["Revenue"]) if not best_city.empty else None)
    with p3:
        st.metric("Most profitable product", str(best_profit_product.iloc[0]["Product"]) if not best_profit_product.empty else "—", money(best_profit_product.iloc[0]["Profit"]) if not best_profit_product.empty else None)

# ---------- Revenue analytics ----------
elif page == "Revenue Analytics":
    section_heading("trend", "Revenue & profitability", "Explore daily and monthly financial performance.")
    c1, c2 = st.columns(2)
    with c1:
        st.metric("Profit margin", f"{profit_margin:.1f}%")
    with c2:
        st.metric("Average order value", money(avg_order_value))
    if "Date" in filtered.columns and filtered["Date"].notna().any():
        daily = filtered.dropna(subset=["Date"]).groupby("Date", as_index=False).agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"))
        if not daily.empty:
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=daily["Date"], y=daily["Revenue"], name="Revenue", mode="lines+markers", line=dict(color=CYAN, width=2.5), fill="tozeroy", fillcolor="rgba(49,214,232,.08)", hovertemplate="%{x|%d %b %Y}<br>Revenue: ₹%{y:,.0f}<extra></extra>"))
            fig.add_trace(go.Scatter(x=daily["Date"], y=daily["Profit"], name="Profit", mode="lines+markers", line=dict(color=PURPLE, width=2.2), hovertemplate="%{x|%d %b %Y}<br>Profit: ₹%{y:,.0f}<extra></extra>"))
            chart_layout(fig, 420)
            fig.update_layout(title="Daily revenue vs profit", hovermode="x unified")
            st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False, "modeBarButtonsToRemove": ["resetScale2d"]})
        monthly = filtered.dropna(subset=["Date"]).assign(Month=lambda x: x["Date"].dt.to_period("M").astype(str)).groupby("Month", as_index=False).agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"))
        if not monthly.empty:
            fig = go.Figure()
            fig.add_trace(go.Bar(x=monthly["Month"], y=monthly["Revenue"], name="Revenue", marker_color=BLUE, hovertemplate="%{x}<br>Revenue: ₹%{y:,.0f}<extra></extra>"))
            fig.add_trace(go.Bar(x=monthly["Month"], y=monthly["Profit"], name="Profit", marker_color=PURPLE, hovertemplate="%{x}<br>Profit: ₹%{y:,.0f}<extra></extra>"))
            chart_layout(fig, 380)
            fig.update_layout(title="Monthly revenue and profit", barmode="group", hovermode="x")
            st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False, "modeBarButtonsToRemove": ["resetScale2d"]})
    else:
        st.info("A Date column is needed for time-based revenue analytics.")
    section_heading("wallet", "Revenue by sales channel", "Revenue distribution by purchase type and payment method.")
    c1, c2 = st.columns(2)
    with c1:
        fig = pie_chart(safe_group(filtered, "Purchase Type", "Revenue"), "Purchase Type", "Revenue", "Revenue by purchase type")
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    with c2:
        fig = pie_chart(safe_group(filtered, "Payment Method", "Revenue"), "Payment Method", "Revenue", "Revenue by payment method")
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})

# ---------- Products and locations ----------
elif page == "Products & Locations":
    section_heading("package", "Product intelligence", "Compare product-level revenue, quantity and profitability.")
    c1, c2 = st.columns(2)
    product_rev = safe_group(filtered, "Product", "Revenue").head(12)
    product_profit = safe_group(filtered, "Product", "Profit").head(12)
    with c1:
        fig = bar_chart(product_rev, "Product", "Revenue", "Revenue by product", BLUE, horizontal=True, height=420)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    with c2:
        fig = bar_chart(product_profit, "Product", "Profit", "Profit by product", PURPLE, horizontal=True, height=420)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    quantity = safe_group(filtered, "Product", "Quantity").head(10)
    fig = bar_chart(quantity, "Product", "Quantity", "Top products by units sold", CYAN, horizontal=True, height=390)
    if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    section_heading("pin", "City performance", "Compare revenue and profit generated across locations.")
    city_data = filtered.groupby("City", dropna=False).agg(Revenue=("Revenue", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "nunique")).reset_index().sort_values("Revenue", ascending=False)
    if not city_data.empty:
        fig = go.Figure()
        fig.add_trace(go.Bar(x=city_data["City"], y=city_data["Revenue"], name="Revenue", marker_color=BLUE, hovertemplate="%{x}<br>Revenue: ₹%{y:,.0f}<extra></extra>"))
        fig.add_trace(go.Bar(x=city_data["City"], y=city_data["Profit"], name="Profit", marker_color=CYAN, hovertemplate="%{x}<br>Profit: ₹%{y:,.0f}<extra></extra>"))
        chart_layout(fig, 410)
        fig.update_layout(title="Revenue and profit by city", barmode="group", hovermode="x")
        st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False, "modeBarButtonsToRemove": ["resetScale2d"]})
        st.dataframe(city_data, use_container_width=True, hide_index=True)

# ---------- Operations ----------
elif page == "Operations":
    section_heading("users", "Manager performance", "Revenue and profit contribution by manager.")
    c1, c2 = st.columns(2)
    manager_rev = safe_group(filtered, "Manager", "Revenue")
    manager_profit = safe_group(filtered, "Manager", "Profit")
    with c1:
        fig = bar_chart(manager_rev, "Manager", "Revenue", "Revenue by manager", BLUE, horizontal=True, height=390)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    with c2:
        fig = bar_chart(manager_profit, "Manager", "Profit", "Profit by manager", PURPLE, horizontal=True, height=390)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    section_heading("orders", "Order behaviour", "Understand how customers place and pay for orders.")
    c1, c2 = st.columns(2)
    with c1:
        data = filtered.groupby("Payment Method")["Order ID"].nunique().reset_index(name="Orders").sort_values("Orders", ascending=False)
        fig = bar_chart(data, "Payment Method", "Orders", "Orders by payment method", CYAN, horizontal=True, height=350)
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    with c2:
        data = filtered.groupby("Purchase Type")["Order ID"].nunique().reset_index(name="Orders").sort_values("Orders", ascending=False)
        fig = pie_chart(data, "Purchase Type", "Orders", "Orders by purchase type")
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    section_heading("calendar", "Operational summary", "Order volumes and average order value by manager.")
    manager_summary = filtered.groupby("Manager", dropna=False).agg(Orders=("Order ID", "nunique"), Revenue=("Revenue", "sum"), Profit=("Profit", "sum")).reset_index()
    manager_summary["Average order value"] = manager_summary["Revenue"] / manager_summary["Orders"].replace(0, pd.NA)
    st.dataframe(manager_summary.sort_values("Revenue", ascending=False), use_container_width=True, hide_index=True)

# ---------- AI Intelligence ----------
elif page == "AI Intelligence":
    section_heading("brain", "AI intelligence centre", "Review the anomaly flags and AI result labels already present in your dataset.")
    anomaly_df = filtered[filtered["AI_Anomaly"].astype(str).str.lower().ne("normal")].copy()
    normal_count = len(filtered) - len(anomaly_df)
    a1, a2, a3 = st.columns(3)
    a1.metric("Records analysed", f"{len(filtered):,}")
    a2.metric("Normal records", f"{normal_count:,}")
    a3.metric("Flagged records", f"{len(anomaly_df):,}")
    if len(anomaly_df):
        st.warning(f"{len(anomaly_df):,} records are marked as non-normal by the existing AI analysis.")
        visible = [c for c in ["Order ID", "Date", "Product", "City", "Revenue", "Profit", "AI_Anomaly", "AI_Result"] if c in anomaly_df.columns]
        st.dataframe(anomaly_df[visible].sort_values("Revenue", ascending=False), use_container_width=True, hide_index=True)
    else:
        st.success("No non-normal records are flagged in the current filtered dataset.")
    section_heading("activity", "AI result distribution", "Counts of the AI_Result labels stored in the dataset.")
    result_counts = filtered["AI_Result"].astype(str).value_counts().reset_index()
    result_counts.columns = ["AI result", "Records"]
    c1, c2 = st.columns([1, 1.3])
    with c1:
        fig = pie_chart(result_counts, "AI result", "Records", "AI result distribution")
        if fig: st.plotly_chart(fig, use_container_width=True, config={"displaylogo": False})
    with c2:
        st.dataframe(result_counts, use_container_width=True, hide_index=True)
        st.caption("This page visualises the AI labels already stored in the data. It does not train a new model or claim a live AI inference.")

# ---------- Data Explorer ----------
elif page == "Data Explorer":
    section_heading("orders", "Restaurant data explorer", "Inspect, search and export the currently filtered records.")
    search = st.text_input("Search records", placeholder="Search across visible text fields...")
    view_df = filtered.copy()
    if search:
        mask = view_df.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
        view_df = view_df[mask]
    st.caption(f"Showing {len(view_df):,} of {len(filtered):,} filtered records")
    st.dataframe(view_df, use_container_width=True, hide_index=True, height=520)
    csv_bytes = view_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download filtered data (CSV)", csv_bytes, file_name="restaurantiq_filtered_data.csv", mime="text/csv")

# ---------- Footer ----------
st.markdown(
    f'<div style="border-top:1px solid {BORDER};margin-top:38px;padding-top:17px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;">'
    f'<span style="color:{MUTED};font-size:.76rem;">RestaurantIQ · Restaurant Sales Intelligence</span>'
    f'<span style="color:{MUTED};font-size:.76rem;">Designed for clear, evidence-led business decisions</span></div>',
    unsafe_allow_html=True,
)
