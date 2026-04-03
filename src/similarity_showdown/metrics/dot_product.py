"""Dot product metric implementation."""

from typing import Generator

from similarity_showdown.metrics.base import BaseMetric


class DotProductMetric(BaseMetric):
    name = "dot_product"
    label = "Dot Product"

    def compute(self, a: tuple[float, float], b: tuple[float, float]) -> float:
        return a[0] * b[0] + a[1] * b[1]

    def compute_steps(
        self, a: tuple[float, float], b: tuple[float, float]
    ) -> Generator[dict, None, float]:
        prod_1 = a[0] * b[0]
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "product_1",
            "detail": f"a\u2081\u00d7b\u2081 = {a[0]} \u00d7 {b[0]} = {prod_1}",
        }

        prod_2 = a[1] * b[1]
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "product_2",
            "detail": f"a\u2082\u00d7b\u2082 = {a[1]} \u00d7 {b[1]} = {prod_2}",
        }

        result = prod_1 + prod_2
        yield {
            "type": "calc_step",
            "metric": self.name,
            "step": "sum",
            "detail": f"A\u00b7B = {prod_1} + {prod_2} = {result}",
        }

        return result

    def get_animation_params(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> dict:
        # Compute projection of A onto B
        b_dot_b = b[0] ** 2 + b[1] ** 2
        if b_dot_b == 0:
            proj_x, proj_y = 0.0, 0.0
        else:
            scalar = result / b_dot_b
            proj_x = scalar * b[0]
            proj_y = scalar * b[1]
        return {
            "metric": self.name,
            "a": a,
            "b": b,
            "projection": (proj_x, proj_y),
            "dot_value": result,
        }

    def get_formula_html(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> str:
        return (
            f"A\u00b7B = ({a[0]}\u00d7{b[0]}) + ({a[1]}\u00d7{b[1]})"
            f" = <strong>{result:.0f}</strong>"
        )
