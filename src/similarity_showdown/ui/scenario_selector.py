"""Sidebar scenario picker and Run button."""

import streamlit as st

from similarity_showdown.scenarios import Scenario, SCENARIOS


def render_scenario_selector() -> tuple[Scenario | None, bool]:
    """Render scenario selector in sidebar. Returns (scenario, run_clicked)."""

    scenario_names = {s.name: s for s in SCENARIOS.values()}

    selected_name = st.selectbox(
        "CHOOSE A SCENARIO",
        options=list(scenario_names.keys()),
        index=0,
        key="scenario_selector",
    )

    scenario = scenario_names[selected_name]

    # Scenario details
    st.markdown(
        f'<div class="scenario-info">{scenario.description}</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<span class="domain-tag">{scenario.domain}</span>',
        unsafe_allow_html=True,
    )
    st.markdown(
        f'<div class="vector-preview">'
        f"<strong>{scenario.label_a}:</strong> ({scenario.vector_a[0]}, {scenario.vector_a[1]})<br>"
        f"<strong>{scenario.label_b}:</strong> ({scenario.vector_b[0]}, {scenario.vector_b[1]})"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown("<div style='height: 0.5rem'></div>", unsafe_allow_html=True)

    is_running = st.session_state.get("running", False)
    run_clicked = st.button(
        "\u25b6 Run Analysis" if not is_running else "\u23f3 Running...",
        disabled=is_running,
        key="run_button",
    )

    return scenario, run_clicked
