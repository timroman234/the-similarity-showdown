"""Metric implementations registry."""

from similarity_showdown.metrics.euclidean import EuclideanMetric
from similarity_showdown.metrics.cosine import CosineMetric
from similarity_showdown.metrics.dot_product import DotProductMetric

ALL_METRICS = {
    "euclidean": EuclideanMetric(),
    "cosine": CosineMetric(),
    "dot_product": DotProductMetric(),
}
