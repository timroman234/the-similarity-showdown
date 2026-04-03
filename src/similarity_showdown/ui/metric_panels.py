"""Three-column metric panel layout."""

import streamlit as st
import streamlit.components.v1 as components

from similarity_showdown.config import METRIC_ORDER, METRIC_LABELS, METRIC_NICKNAMES, METRIC_COLORS


class MetricPanel:
    """Wraps a single metric column with viz + info placeholders."""

    def __init__(
        self,
        column: st.delta_generator.DeltaGenerator,
        metric_name: str,
    ):
        self.metric_name = metric_name
        self.column = column
        self._color = METRIC_COLORS[metric_name]

        with column:
            # Panel header
            st.markdown(
                f'<div class="metric-panel-title" style="color: {self._color};">'
                f"{METRIC_LABELS[metric_name]}"
                f"</div>"
                f'<div class="metric-panel-nickname">'
                f'"{METRIC_NICKNAMES[metric_name]}"'
                f"</div>",
                unsafe_allow_html=True,
            )
            self.viz_placeholder = st.empty()
            self.info_placeholder = st.empty()
            self.verdict_placeholder = st.empty()

    def update_viz(self, svg_html: str) -> None:
        """Render animated SVG in the visualization placeholder."""
        with self.column:
            self.viz_placeholder.empty()
            with self.viz_placeholder.container():
                components.html(svg_html, height=300, scrolling=False)

    def set_result(self, value: float, formula_html: str) -> None:
        """Show the numeric result and formula."""
        if isinstance(value, float):
            if value == int(value):
                display_val = f"{value:.1f}"
            else:
                display_val = f"{value:.2f}"
        else:
            display_val = str(value)

        self.info_placeholder.markdown(
            f'<div class="metric-panel {self.metric_name}">'
            f'<div class="metric-formula">{formula_html}</div>'
            f'<div class="metric-result {self.metric_name}">{display_val}</div>'
            f"</div>",
            unsafe_allow_html=True,
        )

    def set_verdict(self, text: str, is_winner: bool) -> None:
        """Show winner or misleading badge."""
        badge_class = "winner" if is_winner else "misleading"
        self.verdict_placeholder.markdown(
            f'<div class="verdict-badge {badge_class}">{text}</div>',
            unsafe_allow_html=True,
        )

    def clear(self) -> None:
        self.viz_placeholder.empty()
        self.info_placeholder.empty()
        self.verdict_placeholder.empty()


def create_metric_panels() -> dict[str, MetricPanel]:
    """Create 3 equal-width columns with MetricPanel instances."""
    cols = st.columns(3)
    panels = {}
    for i, metric_name in enumerate(METRIC_ORDER):
        panels[metric_name] = MetricPanel(cols[i], metric_name)
    return panels
