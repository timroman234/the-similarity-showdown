"""IBM Carbon Design CSS for The Similarity Showdown."""

from similarity_showdown.config import METRIC_COLORS, THEME


def get_carbon_css() -> str:
    """Base Carbon CSS: fonts, Streamlit chrome hiding, spacing."""
    return f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&family=IBM+Plex+Mono:wght@400;500&display=swap');

    /* Global font */
    html, body, [class*="st-"] {{
        font-family: {THEME["font_family"]};
    }}
    code, pre, .stCode {{
        font-family: {THEME["font_mono"]};
    }}

    /* Hide Streamlit chrome */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}

    /* Reduce top padding */
    .stMainBlockContainer {{
        padding-top: 0.75rem !important;
    }}

    /* Sidebar styling */
    section[data-testid="stSidebar"] {{
        background-color: {THEME["sidebar_bg"]};
    }}
    section[data-testid="stSidebar"] .stMarkdown {{
        font-size: 0.85rem;
    }}

    /* Button styling */
    .stButton > button {{
        background-color: #0f62fe;
        color: white;
        border: none;
        border-radius: 0;
        padding: 0.6rem 1rem;
        font-family: {THEME["font_family"]};
        font-weight: 500;
        font-size: 0.85rem;
        width: 100%;
        transition: background-color 0.15s;
    }}
    .stButton > button:hover {{
        background-color: #0353e9;
        color: white;
    }}
    .stButton > button:active {{
        background-color: #002d9c;
        color: white;
    }}
    .stButton > button:disabled {{
        background-color: {THEME["border"]};
        color: {THEME["text_helper"]};
    }}

    /* Selectbox styling */
    .stSelectbox label {{
        font-weight: 600;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.32px;
        color: {THEME["text_secondary"]};
    }}

    /* Hide sidebar collapse button (shows "keyboard_double_arrow" text
       when Material Symbols font fails to load) */
    [data-testid="collapsedControl"],
    [data-testid="stSidebarCollapseButton"],
    button[kind="headerNoPadding"],
    section[data-testid="stSidebar"] button[kind="header"],
    section[data-testid="stSidebar"] > div:first-child > button {{
        display: none !important;
        visibility: hidden !important;
    }}
    /* Fallback: hide any Material Symbols text globally */
    .material-symbols-outlined,
    .material-symbols-rounded {{
        font-size: 0 !important;
        visibility: hidden !important;
        width: 0 !important;
        height: 0 !important;
        overflow: hidden !important;
    }}
    </style>
    """


def get_showdown_css() -> str:
    """App-specific CSS: metric panels, badges, log, insight box."""
    euclidean = METRIC_COLORS["euclidean"]
    cosine = METRIC_COLORS["cosine"]
    dot_product = METRIC_COLORS["dot_product"]

    return f"""
    <style>
    /* Metric panel cards */
    .metric-panel {{
        background: {THEME["background"]};
        border: 1px solid {THEME["border"]};
        border-radius: 2px;
        padding: 0.75rem;
        position: relative;
        min-height: 120px;
    }}
    .metric-panel.euclidean {{ border-top: 3px solid {euclidean}; }}
    .metric-panel.cosine {{ border-top: 3px solid {cosine}; }}
    .metric-panel.dot_product {{ border-top: 3px solid {dot_product}; }}

    .metric-panel.active {{
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
    }}

    .metric-panel-title {{
        font-size: 0.9rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.32px;
        color: {THEME["text_secondary"]};
        margin-bottom: 0.25rem;
    }}
    .metric-panel-nickname {{
        font-size: 0.7rem;
        color: {THEME["text_helper"]};
        font-style: italic;
        margin-bottom: 0.5rem;
    }}

    /* Result display */
    .metric-result {{
        font-size: 1.5rem;
        font-weight: 700;
        font-family: {THEME["font_mono"]};
        margin: 0.25rem 0;
    }}
    .metric-result.euclidean {{ color: {euclidean}; }}
    .metric-result.cosine {{ color: {cosine}; }}
    .metric-result.dot_product {{ color: {dot_product}; }}

    .metric-formula {{
        font-size: 0.75rem;
        font-family: {THEME["font_mono"]};
        color: {THEME["text_secondary"]};
        margin-bottom: 0.5rem;
        line-height: 1.4;
    }}

    /* Verdict badges */
    .verdict-badge {{
        display: inline-block;
        padding: 0.2rem 0.5rem;
        border-radius: 2px;
        font-size: 0.85rem;
        font-weight: 500;
        margin-top: 0.25rem;
        line-height: 1.3;
    }}
    .verdict-badge.winner {{
        background-color: {THEME["winner_bg"]};
        color: white;
    }}
    .verdict-badge.misleading {{
        background-color: {THEME["misleading_bg"]};
        color: {THEME["text_primary"]};
    }}

    /* Phase badge */
    .phase-badge {{
        display: inline-block;
        padding: 0.3rem 0.75rem;
        border-radius: 2px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.32px;
        background-color: #e0e0e0;
        color: {THEME["text_primary"]};
        margin-bottom: 0.75rem;
    }}
    .phase-badge.euclidean {{ background-color: {euclidean}; color: white; }}
    .phase-badge.cosine {{ background-color: {cosine}; color: white; }}
    .phase-badge.dot_product {{ background-color: {dot_product}; color: white; }}
    .phase-badge.complete {{ background-color: {THEME["winner_bg"]}; color: white; }}

    /* Insight box */
    .insight-box {{
        border-left: 4px solid {THEME["insight_border"]};
        background-color: #f4f4f4;
        padding: 0.75rem 1rem;
        margin-top: 0.75rem;
        font-size: 1rem;
        line-height: 1.6;
        color: {THEME["text_primary"]};
    }}
    .insight-box .insight-label {{
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.32px;
        color: {THEME["text_secondary"]};
        margin-bottom: 0.25rem;
    }}

    /* Activity log */
    .activity-log {{
        max-height: 400px;
        overflow-y: auto;
        font-family: {THEME["font_mono"]};
        font-size: 0.7rem;
        line-height: 1.5;
    }}
    .log-entry {{
        padding: 0.15rem 0;
        border-bottom: 1px solid #f4f4f4;
    }}
    .log-time {{
        color: {THEME["text_helper"]};
        margin-right: 0.5rem;
    }}
    .log-tag {{
        display: inline-block;
        padding: 0 0.3rem;
        border-radius: 2px;
        font-size: 0.65rem;
        font-weight: 600;
        color: white;
        margin-right: 0.3rem;
    }}
    .log-tag.euclidean {{ background-color: {euclidean}; }}
    .log-tag.cosine {{ background-color: {cosine}; }}
    .log-tag.dot_product {{ background-color: {dot_product}; }}
    .log-tag.insight {{ background-color: {THEME["text_helper"]}; }}
    .log-tag.system {{ background-color: {THEME["text_secondary"]}; }}

    /* App title */
    .app-title {{
        font-size: 1.6rem;
        font-weight: 700;
        color: {THEME["text_primary"]};
        margin-bottom: 0.15rem;
    }}
    .app-subtitle {{
        font-size: 0.85rem;
        color: {THEME["text_secondary"]};
        margin-bottom: 0.75rem;
    }}

    /* Scenario info in sidebar */
    .scenario-info {{
        font-size: 0.8rem;
        color: {THEME["text_secondary"]};
        line-height: 1.5;
        margin: 0.5rem 0;
    }}
    .domain-tag {{
        display: inline-block;
        padding: 0.1rem 0.4rem;
        border-radius: 2px;
        font-size: 0.65rem;
        font-weight: 600;
        background-color: {THEME["border"]};
        color: {THEME["text_secondary"]};
        text-transform: uppercase;
        letter-spacing: 0.32px;
    }}
    .vector-preview {{
        font-family: {THEME["font_mono"]};
        font-size: 0.75rem;
        color: {THEME["text_primary"]};
        margin: 0.25rem 0;
    }}
    </style>
    """
