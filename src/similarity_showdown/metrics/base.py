"""Abstract base class for all metrics."""

from abc import ABC, abstractmethod
from typing import Generator


class BaseMetric(ABC):
    """Base class that all metrics must implement."""

    name: str
    label: str

    @abstractmethod
    def compute(self, a: tuple[float, float], b: tuple[float, float]) -> float:
        """Direct computation of the metric value."""

    @abstractmethod
    def compute_steps(
        self, a: tuple[float, float], b: tuple[float, float]
    ) -> Generator[dict, None, float]:
        """Yield calc_step events and return the final result."""

    @abstractmethod
    def get_animation_params(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> dict:
        """Return CSS animation parameters for the SVG overlay."""

    @abstractmethod
    def get_formula_html(
        self,
        a: tuple[float, float],
        b: tuple[float, float],
        result: float,
    ) -> str:
        """Return HTML showing the formula with substituted values."""
