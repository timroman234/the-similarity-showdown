"""Constants, colors, timing, and metadata for The Similarity Showdown."""

APP_TITLE = "The Similarity Showdown"
APP_SUBTITLE = "See how three metrics interpret the same vectors differently"

# Metric ordering — drives panel layout and calculation sequence
METRIC_ORDER = ["euclidean", "cosine", "dot_product"]

METRIC_COLORS = {
    "euclidean": "#0f62fe",
    "cosine": "#6929c4",
    "dot_product": "#198038",
}

METRIC_LABELS = {
    "euclidean": "Euclidean Distance",
    "cosine": "Cosine Similarity",
    "dot_product": "Dot Product",
}

METRIC_NICKNAMES = {
    "euclidean": "The Ruler",
    "cosine": "The Protractor",
    "dot_product": "The Shadow",
}

# Timing constants (milliseconds) — applied in UI event loop
CALC_STEP_DELAY = 300
PHASE_TRANSITION_DELAY = 500
INSIGHT_DISPLAY_DELAY = 800

# SVG configuration
SVG_WIDTH = 400
SVG_HEIGHT = 400
SVG_ORIGIN_X = 200
SVG_ORIGIN_Y = 200

# IBM Carbon Design tokens
THEME = {
    # Colors
    "background": "#ffffff",
    "sidebar_bg": "#f4f4f4",
    "text_primary": "#161616",
    "text_secondary": "#525252",
    "text_helper": "#6f6f6f",
    "border": "#e0e0e0",
    "winner_bg": "#24a148",
    "misleading_bg": "#e0e0e0",
    "insight_border": "#0f62fe",
    "grid_color": "#e0e0e0",
    "axis_color": "#8d8d8d",
    # Fonts
    "font_family": "'IBM Plex Sans', 'Helvetica Neue', Arial, sans-serif",
    "font_mono": "'IBM Plex Mono', 'Courier New', monospace",
}
