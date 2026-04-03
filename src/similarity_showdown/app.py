"""Streamlit entry point and event loop for The Similarity Showdown."""

import time

import streamlit as st

from similarity_showdown.config import (
    APP_TITLE,
    APP_SUBTITLE,
    CALC_STEP_DELAY,
    PHASE_TRANSITION_DELAY,
    INSIGHT_DISPLAY_DELAY,
    METRIC_LABELS,
)
from similarity_showdown.calculator import run_analysis
from similarity_showdown.ui.styles import get_carbon_css, get_showdown_css
from similarity_showdown.ui.scenario_selector import render_scenario_selector
from similarity_showdown.ui.activity_log import ActivityLog
from similarity_showdown.ui.metric_panels import create_metric_panels
from similarity_showdown.ui.vector_viz import render_full_svg


def main():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="\U0001f4d0",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    # Inject CSS
    st.markdown(get_carbon_css(), unsafe_allow_html=True)
    st.markdown(get_showdown_css(), unsafe_allow_html=True)

    # Initialize session state
    if "running" not in st.session_state:
        st.session_state.running = False
    if "completed" not in st.session_state:
        st.session_state.completed = False

    # --- Sidebar ---
    with st.sidebar:
        st.markdown(
            f'<div class="app-title">{APP_TITLE}</div>',
            unsafe_allow_html=True,
        )
        st.markdown("---")

        scenario, run_clicked = render_scenario_selector()

        st.markdown("---")
        st.markdown(
            '<div class="metric-panel-title">Calculation Log</div>',
            unsafe_allow_html=True,
        )
        log_placeholder = st.empty()
        activity_log = ActivityLog(log_placeholder)

    # --- Main Content ---
    st.markdown(
        f'<div class="app-title">{APP_TITLE}</div>'
        f'<div class="app-subtitle">{APP_SUBTITLE}</div>',
        unsafe_allow_html=True,
    )

    # Phase badge
    phase_placeholder = st.empty()

    # Metric panels
    panels = create_metric_panels()

    # Insight box
    insight_placeholder = st.empty()

    # Reset button area
    reset_placeholder = st.empty()

    # Handle reset
    if st.session_state.completed:
        if reset_placeholder.button("\u21bb Reset & Try Another", key="reset_button"):
            st.session_state.running = False
            st.session_state.completed = False
            st.rerun()

    # --- Event Loop ---
    if run_clicked and scenario and not st.session_state.running:
        st.session_state.running = True
        st.session_state.completed = False

        # Show initial vectors in all panels
        for metric_name, panel in panels.items():
            base_svg = render_full_svg(scenario, metric_name, None)
            panel.update_viz(base_svg)

        time.sleep(PHASE_TRANSITION_DELAY / 1000)

        for event in run_analysis(scenario):
            etype = event["type"]

            if etype == "scenario_loaded":
                activity_log.add_entry("Scenario loaded", "system")

            elif etype == "phase_start":
                metric = event["metric"]
                label = event["phase"]
                phase_placeholder.markdown(
                    f'<div class="phase-badge {metric}">\u25b6 {label}</div>',
                    unsafe_allow_html=True,
                )
                activity_log.add_entry(f"Starting {label}...", metric)
                time.sleep(PHASE_TRANSITION_DELAY / 1000)

            elif etype == "calc_step":
                metric = event["metric"]
                detail = event["detail"]
                activity_log.add_entry(detail, metric)
                time.sleep(CALC_STEP_DELAY / 1000)

            elif etype == "metric_result":
                metric = event["metric"]
                panels[metric].set_result(event["value"], event["formula_html"])
                time.sleep(CALC_STEP_DELAY / 1000)

            elif etype == "viz_update":
                metric = event["metric"]
                anim_params = event["animation_params"]
                svg_html = render_full_svg(scenario, metric, anim_params)
                panels[metric].update_viz(svg_html)
                time.sleep(PHASE_TRANSITION_DELAY / 1000)

            elif etype == "winner":
                metric = event["metric"]
                is_winner = event["is_winner"]
                panels[metric].set_verdict(event["explanation"], is_winner)
                activity_log.add_entry(
                    f"{'WINNER' if is_winner else 'Verdict'}: {event['explanation']}",
                    metric,
                )
                time.sleep(CALC_STEP_DELAY / 1000)

            elif etype == "insight":
                insight_placeholder.markdown(
                    f'<div class="insight-box">'
                    f'<div class="insight-label">Key Insight</div>'
                    f'{event["text"]}'
                    f"</div>",
                    unsafe_allow_html=True,
                )
                activity_log.add_entry(event["text"], "insight")
                time.sleep(INSIGHT_DISPLAY_DELAY / 1000)

            elif etype == "complete":
                phase_placeholder.markdown(
                    '<div class="phase-badge complete">\u2713 Analysis Complete</div>',
                    unsafe_allow_html=True,
                )
                activity_log.add_entry("Analysis complete!", "system")
                st.session_state.running = False
                st.session_state.completed = True

        # Show reset button
        if reset_placeholder.button("\u21bb Reset & Try Another", key="reset_after_run"):
            st.session_state.running = False
            st.session_state.completed = False
            st.rerun()
