"""Euclidean distance metric implementation."""

import math
from typing import Generator

from similarity_showdown.metrics.base import BaseMetric


class EuclideanMetric(BaseMetric):
    name = "euclidean"
    label = "Euclidean Distance"

    def compute(self, a: tuple[float, float], b: tuple[float, float]) -> float:
        return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

    def compute_steps(
        self, a: tuple[float, float], b: tuple[float, float]
    ) -> Generator[dict, None, float]:
        diff_x = a[0] - b[0]
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "difference_x",
            "detail": f"(a\u2081 - b\u2081) = ({a[0]} - {b[0]}) = {diff_x}",
        }

        diff_y = a[1] - b[1]
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "difference_y",
            "detail": f"(a\u2082 - b\u2082) = ({a[1]} - {b[1]}) = {diff_y}",
        }

        sum_sq = diff_x**2 + diff_y**2
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "sum_of_squares",
            "detail": f"({diff_x})\u00b2 + ({diff_y})\u00b2 = {diff_x**2} + {diff_y**2} = {sum_sq}",
        }

        result = math.sqrt(sum_sq)
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "sqrt",
            "detail": f"\u221a{sum_sq} = {result:.2f}",
        }

        return result

    def get_animation_params(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> dict:
        return {
            "metric": self.name,
            "a": a,
            "b": b,
            "distance": result,
        }

    def get_formula_html(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> str:
        return (
            f"d = \u221a[({a[0]}-{b[0]})\u00b2 + ({a[1]}-{b[1]})\u00b2]"
            f" = <strong>{result:.2f}</strong>"
        )
