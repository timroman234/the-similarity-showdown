"""Generator-based calculation engine.

Yields typed event dicts consumed by the UI event loop.
No time.sleep() calls — all timing is handled in the UI layer.
"""

from typing import Generator

from similarity_showdown.config import METRIC_ORDER, METRIC_LABELS
from similarity_showdown.metrics import ALL_METRICS
from similarity_showdown.scenarios import Scenario


def run_analysis(scenario: Scenario) -> Generator[dict, None, None]:
    """Run full analysis for a scenario, yielding events for the UI."""

    # Initial setup
    yield {
        "type": "scenario_loaded",
        "scenario": scenario,
    }

    results: dict[str, float] = {}

    for metric_name in METRIC_ORDER:
        metric = ALL_METRICS[metric_name]

        # Signal phase start
        yield {
            "type": "phase_start",
            "phase": METRIC_LABELS[metric_name],
            "metric": metric_name,
        }

        # Run step-by-step computation
        gen = metric.compute_steps(scenario.vector_a, scenario.vector_b)
        result = None
        try:
            while True:
                event = next(gen)
                yield event
        except StopIteration as e:
            result = e.value

        if result is None:
            result = metric.compute(scenario.vector_a, scenario.vector_b)

        results[metric_name] = result

        # Formula and result
        formula_html = metric.get_formula_html(
            scenario.vector_a, scenario.vector_b, result
        )
        yield {
            "type": "metric_result",
            "metric": metric_name,
            "value": result,
            "formula_html": formula_html,
        }

        # Animation parameters
        anim_params = metric.get_animation_params(
            scenario.vector_a, scenario.vector_b, result
        )
        yield {
            "type": "viz_update",
            "metric": metric_name,
            "animation_params": anim_params,
        }

    # Verdicts for each metric
    for metric_name in METRIC_ORDER:
        is_winner = metric_name == scenario.winner
        yield {
            "type": "winner",
            "metric": metric_name,
            "explanation": scenario.verdicts[metric_name],
            "is_winner": is_winner,
        }

    # Insight
    yield {
        "type": "insight",
        "text": scenario.lesson,
    }

    # Done
    yield {
        "type": "complete",
    }
