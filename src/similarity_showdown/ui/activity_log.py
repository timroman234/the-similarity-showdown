"""Timestamped, color-coded sidebar activity log."""

from datetime import datetime

import streamlit as st

from similarity_showdown.config import METRIC_LABELS


class ActivityLog:
    """Manages a scrollable activity log in the sidebar."""

    def __init__(self, placeholder: st.delta_generator.DeltaGenerator):
        self._placeholder = placeholder
        self._entries: list[str] = []

    def add_entry(self, message: str, source: str = "system") -> None:
        """Add a timestamped, color-coded entry."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        tag_label = METRIC_LABELS.get(source, source.upper())
        tag_css = source.replace(" ", "_").lower()

        entry_html = (
            f'<div class="log-entry">'
            f'<span class="log-time">{timestamp}</span>'
            f'<span class="log-tag {tag_css}">{tag_label}</span>'
            f"{message}"
            f"</div>"
        )
        self._entries.append(entry_html)
        self._render()

    def _render(self) -> None:
        all_entries = "\n".join(self._entries)
        html = (
            f'<div class="activity-log">'
            f"{all_entries}"
            f"</div>"
        )
        self._placeholder.markdown(html, unsafe_allow_html=True)

    def clear(self) -> None:
        self._entries.clear()
        self._placeholder.empty()
