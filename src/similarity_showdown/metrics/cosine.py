"""Cosine similarity metric implementation."""

import math
from typing import Generator

from similarity_showdown.metrics.base import BaseMetric


class CosineMetric(BaseMetric):
    name = "cosine"
    label = "Cosine Similarity"

    def compute(self, a: tuple[float, float], b: tuple[float, float]) -> float:
        dot = a[0] * b[0] + a[1] * b[1]
        mag_a = math.sqrt(a[0] ** 2 + a[1] ** 2)
        mag_b = math.sqrt(b[0] ** 2 + b[1] ** 2)
        if mag_a == 0 or mag_b == 0:
            return 0.0
        return dot / (mag_a * mag_b)

    def compute_steps(
        self, a: tuple[float, float], b: tuple[float, float]
    ) -> Generator[dict, None, float]:
        dot = a[0] * b[0] + a[1] * b[1]
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "dot_product",
            "detail": f"A\u00b7B = ({a[0]}\u00d7{b[0]}) + ({a[1]}\u00d7{b[1]}) = {dot}",
        }

        mag_a = math.sqrt(a[0] ** 2 + a[1] ** 2)
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "magnitude_a",
            "detail": f"|A| = \u221a({a[0]}\u00b2 + {a[1]}\u00b2) = {mag_a:.2f}",
        }

        mag_b = math.sqrt(b[0] ** 2 + b[1] ** 2)
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "magnitude_b",
            "detail": f"|B| = \u221a({b[0]}\u00b2 + {b[1]}\u00b2) = {mag_b:.2f}",
        }

        if mag_a == 0 or mag_b == 0:
            result = 0.0
        else:
            result = dot / (mag_a * mag_b)
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "cosine",
            "detail": f"cos(\u03b8) = {dot} / ({mag_a:.2f} \u00d7 {mag_b:.2f}) = {result:.2f}",
        }

        angle_deg = math.degrees(math.acos(max(-1, min(1, result))))
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "angle",
            "detail": f"\u03b8 = {angle_deg:.1f}\u00b0",
        }

        return result

    def get_animation_params(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> dict:
        angle_a = math.atan2(a[1], a[0])
        angle_b = math.atan2(b[1], b[0])
        angle_deg = math.degrees(math.acos(max(-1, min(1, result))))
        return {
            "metric": self.name,
            "a": a,
            "b": b,
            "angle_a_rad": angle_a,
            "angle_b_rad": angle_b,
            "angle_deg": angle_deg,
            "cosine_value": result,
        }

    def get_formula_html(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> str:
        return (
            f"cos(\u03b8) = (A\u00b7B) / (|A|\u00b7|B|)"
            f" = <strong>{result:.2f}</strong>"
        )
