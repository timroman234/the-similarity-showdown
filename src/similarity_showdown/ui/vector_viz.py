"""SVG generation with CSS @keyframes animations for each metric."""

import math

from similarity_showdown.config import (
    SVG_WIDTH,
    SVG_HEIGHT,
    SVG_ORIGIN_X,
    SVG_ORIGIN_Y,
    METRIC_COLORS,
    THEME,
)
from similarity_showdown.scenarios import Scenario


def _compute_scale(scenario: Scenario) -> float:
    """Dynamic scale so vectors use ~80% of half-viewport."""
    max_val = max(
        abs(scenario.vector_a[0]),
        abs(scenario.vector_a[1]),
        abs(scenario.vector_b[0]),
        abs(scenario.vector_b[1]),
        0.01,
    )
    return 160 / max_val


def world_to_svg(x: float, y: float, scale: float) -> tuple[float, float]:
    """Convert math coordinates to SVG coordinates (y-axis inverted)."""
    sx = SVG_ORIGIN_X + x * scale
    sy = SVG_ORIGIN_Y - y * scale  # invert y
    return sx, sy


def _build_grid_svg(scale: float) -> str:
    """Build grid lines and axes."""
    lines = []
    grid_color = THEME["grid_color"]
    axis_color = THEME["axis_color"]

    # Light grid lines
    for i in range(-5, 6):
        if i == 0:
            continue
        gx, _ = world_to_svg(i * scale * 0.2, 0, 1)
        _, gy = world_to_svg(0, i * scale * 0.2, 1)
        # Vertical grid
        lines.append(
            f'<line x1="{SVG_ORIGIN_X + i * 32}" y1="20" '
            f'x2="{SVG_ORIGIN_X + i * 32}" y2="{SVG_HEIGHT - 20}" '
            f'stroke="{grid_color}" stroke-width="0.5" opacity="0.5"/>'
        )
        # Horizontal grid
        lines.append(
            f'<line x1="20" y1="{SVG_ORIGIN_Y + i * 32}" '
            f'x2="{SVG_WIDTH - 20}" y2="{SVG_ORIGIN_Y + i * 32}" '
            f'stroke="{grid_color}" stroke-width="0.5" opacity="0.5"/>'
        )

    # X axis
    lines.append(
        f'<line x1="20" y1="{SVG_ORIGIN_Y}" '
        f'x2="{SVG_WIDTH - 20}" y2="{SVG_ORIGIN_Y}" '
        f'stroke="{axis_color}" stroke-width="1"/>'
    )
    # Y axis
    lines.append(
        f'<line x1="{SVG_ORIGIN_X}" y1="20" '
        f'x2="{SVG_ORIGIN_X}" y2="{SVG_HEIGHT - 20}" '
        f'stroke="{axis_color}" stroke-width="1"/>'
    )
    # Origin label
    lines.append(
        f'<text x="{SVG_ORIGIN_X - 12}" y="{SVG_ORIGIN_Y + 14}" '
        f'font-size="10" fill="{axis_color}" '
        f'font-family="{THEME["font_mono"]}">O</text>'
    )
    return "\n".join(lines)


def _build_vectors_svg(scenario: Scenario, scale: float) -> str:
    """Draw two vector arrows from origin."""
    elements = []

    # Arrowhead marker definitions
    elements.append(
        '<defs>'
        '<marker id="arrow-a" markerWidth="8" markerHeight="6" '
        'refX="8" refY="3" orient="auto">'
        f'<path d="M0,0 L8,3 L0,6 Z" fill="{METRIC_COLORS["euclidean"]}"/>'
        '</marker>'
        '<marker id="arrow-b" markerWidth="8" markerHeight="6" '
        'refX="8" refY="3" orient="auto">'
        f'<path d="M0,0 L8,3 L0,6 Z" fill="#da1e28"/>'
        '</marker>'
        '</defs>'
    )

    # Vector A
    ax, ay = world_to_svg(scenario.vector_a[0], scenario.vector_a[1], scale)
    elements.append(
        f'<line x1="{SVG_ORIGIN_X}" y1="{SVG_ORIGIN_Y}" '
        f'x2="{ax}" y2="{ay}" '
        f'stroke="{METRIC_COLORS["euclidean"]}" stroke-width="2.5" '
        f'marker-end="url(#arrow-a)"/>'
    )
    elements.append(
        f'<text x="{ax + 8}" y="{ay - 5}" font-size="11" '
        f'font-weight="600" fill="{METRIC_COLORS["euclidean"]}" '
        f'font-family="{THEME["font_family"]}">'
        f'A ({scenario.vector_a[0]}, {scenario.vector_a[1]})</text>'
    )

    # Vector B
    bx, by = world_to_svg(scenario.vector_b[0], scenario.vector_b[1], scale)
    elements.append(
        f'<line x1="{SVG_ORIGIN_X}" y1="{SVG_ORIGIN_Y}" '
        f'x2="{bx}" y2="{by}" '
        f'stroke="#da1e28" stroke-width="2.5" '
        f'marker-end="url(#arrow-b)"/>'
    )
    elements.append(
        f'<text x="{bx + 8}" y="{by - 5}" font-size="11" '
        f'font-weight="600" fill="#da1e28" '
        f'font-family="{THEME["font_family"]}">'
        f'B ({scenario.vector_b[0]}, {scenario.vector_b[1]})</text>'
    )

    return "\n".join(elements)


def _build_euclidean_overlay(
    scenario: Scenario, scale: float, params: dict
) -> tuple[str, str]:
    """Dashed measuring line from A-tip to B-tip with dashoffset animation."""
    ax, ay = world_to_svg(scenario.vector_a[0], scenario.vector_a[1], scale)
    bx, by = world_to_svg(scenario.vector_b[0], scenario.vector_b[1], scale)

    dx = bx - ax
    dy = by - ay
    line_length = math.sqrt(dx * dx + dy * dy)
    color = METRIC_COLORS["euclidean"]

    svg = (
        f'<line class="euclidean-line" '
        f'x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}" '
        f'stroke="{color}" stroke-width="2" '
        f'stroke-dasharray="{line_length}" '
        f'stroke-dashoffset="{line_length}"/>'
        f'<text class="euclidean-label" x="{(ax + bx) / 2 + 8}" '
        f'y="{(ay + by) / 2 - 8}" font-size="12" font-weight="600" '
        f'fill="{color}" font-family="{THEME["font_mono"]}" opacity="0">'
        f'd = {params["distance"]:.2f}</text>'
    )

    css = f"""
    .euclidean-line {{
        animation: draw-line 1s ease-out forwards;
    }}
    @keyframes draw-line {{
        to {{ stroke-dashoffset: 0; }}
    }}
    .euclidean-label {{
        animation: fade-in 0.4s ease-out 0.8s forwards;
    }}
    @keyframes fade-in {{
        to {{ opacity: 1; }}
    }}
    """
    return svg, css


def _build_cosine_overlay(
    scenario: Scenario, scale: float, params: dict
) -> tuple[str, str]:
    """Arc sweep at origin between vector angles."""
    color = METRIC_COLORS["cosine"]
    angle_a = params["angle_a_rad"]
    angle_b = params["angle_b_rad"]
    angle_deg = params["angle_deg"]
    radius = 50  # pixels for the arc

    # Ensure we sweep from the smaller angle to the larger
    # In SVG, angles go clockwise because y is inverted
    # We use negative angles to compensate for SVG y-inversion
    svg_angle_a = -math.degrees(angle_a)
    svg_angle_b = -math.degrees(angle_b)

    # Arc endpoint calculations
    # Start point on the arc
    start_x = SVG_ORIGIN_X + radius * math.cos(angle_a)
    start_y = SVG_ORIGIN_Y - radius * math.sin(angle_a)
    # End point on the arc
    end_x = SVG_ORIGIN_X + radius * math.cos(angle_b)
    end_y = SVG_ORIGIN_Y - radius * math.sin(angle_b)

    # Determine sweep direction
    angle_diff = angle_b - angle_a
    if angle_diff < 0:
        angle_diff += 2 * math.pi
    large_arc = 1 if angle_diff > math.pi else 0
    # SVG sweep: 0 = counterclockwise in SVG coords = clockwise in math
    sweep = 0 if angle_diff <= math.pi else 1

    # Label position at midpoint of arc
    mid_angle = angle_a + angle_diff / 2
    label_x = SVG_ORIGIN_X + (radius + 18) * math.cos(mid_angle)
    label_y = SVG_ORIGIN_Y - (radius + 18) * math.sin(mid_angle)

    arc_path = (
        f'M {start_x} {start_y} '
        f'A {radius} {radius} 0 {large_arc} {sweep} {end_x} {end_y}'
    )

    svg = (
        f'<path class="cosine-arc" d="{arc_path}" '
        f'fill="none" stroke="{color}" stroke-width="2.5" opacity="0"/>'
        f'<text class="cosine-label" x="{label_x}" y="{label_y}" '
        f'font-size="11" font-weight="600" fill="{color}" '
        f'font-family="{THEME["font_mono"]}" text-anchor="middle" opacity="0">'
        f'{angle_deg:.1f}\u00b0</text>'
    )

    css = f"""
    .cosine-arc {{
        animation: sweep-arc 1s ease-out forwards;
    }}
    @keyframes sweep-arc {{
        0% {{ opacity: 0; }}
        10% {{ opacity: 1; }}
        100% {{ opacity: 1; }}
    }}
    .cosine-label {{
        animation: fade-in-label 0.4s ease-out 0.8s forwards;
    }}
    @keyframes fade-in-label {{
        to {{ opacity: 1; }}
    }}
    """
    return svg, css


def _build_dot_product_overlay(
    scenario: Scenario, scale: float, params: dict
) -> tuple[str, str]:
    """Perpendicular drop from A-tip to projection on B, with shadow along B."""
    color = METRIC_COLORS["dot_product"]
    a = params["a"]
    b = params["b"]
    proj = params["projection"]

    ax, ay = world_to_svg(a[0], a[1], scale)
    proj_x, proj_y = world_to_svg(proj[0], proj[1], scale)

    # Shadow segment: origin to projection point on B
    shadow_length = math.sqrt(
        (proj_x - SVG_ORIGIN_X) ** 2 + (proj_y - SVG_ORIGIN_Y) ** 2
    )
    # Perpendicular drop line length
    perp_length = math.sqrt((ax - proj_x) ** 2 + (ay - proj_y) ** 2)

    svg = (
        # Shadow along B (from origin to projection)
        f'<line class="dot-shadow" '
        f'x1="{SVG_ORIGIN_X}" y1="{SVG_ORIGIN_Y}" '
        f'x2="{proj_x}" y2="{proj_y}" '
        f'stroke="{color}" stroke-width="4" opacity="0.5" '
        f'stroke-dasharray="{shadow_length}" '
        f'stroke-dashoffset="{shadow_length}"/>'
        # Perpendicular drop from A-tip to projection
        f'<line class="dot-perp" '
        f'x1="{ax}" y1="{ay}" x2="{proj_x}" y2="{proj_y}" '
        f'stroke="{color}" stroke-width="1.5" stroke-dasharray="4,3" '
        f'opacity="0"/>'
        # Projection point marker
        f'<circle class="dot-proj-point" cx="{proj_x}" cy="{proj_y}" '
        f'r="4" fill="{color}" opacity="0"/>'
        # Label
        f'<text class="dot-label" x="{(SVG_ORIGIN_X + proj_x) / 2}" '
        f'y="{(SVG_ORIGIN_Y + proj_y) / 2 - 10}" '
        f'font-size="11" font-weight="600" fill="{color}" '
        f'font-family="{THEME["font_mono"]}" text-anchor="middle" opacity="0">'
        f'{params["dot_value"]:.0f}</text>'
    )

    css = f"""
    .dot-shadow {{
        animation: draw-shadow 0.8s ease-out 0.1s forwards;
    }}
    @keyframes draw-shadow {{
        to {{ stroke-dashoffset: 0; }}
    }}
    .dot-perp {{
        animation: show-perp 0.5s ease-out 0.5s forwards;
    }}
    @keyframes show-perp {{
        to {{ opacity: 0.7; }}
    }}
    .dot-proj-point {{
        animation: show-point 0.3s ease-out 0.7s forwards;
    }}
    @keyframes show-point {{
        to {{ opacity: 1; }}
    }}
    .dot-label {{
        animation: show-dot-label 0.4s ease-out 0.9s forwards;
    }}
    @keyframes show-dot-label {{
        to {{ opacity: 1; }}
    }}
    """
    return svg, css


def render_full_svg(
    scenario: Scenario,
    metric_name: str,
    animation_params: dict | None,
) -> str:
    """Compose complete HTML document with SVG and CSS animations."""
    scale = _compute_scale(scenario)

    grid = _build_grid_svg(scale)
    vectors = _build_vectors_svg(scenario, scale)

    overlay_svg = ""
    overlay_css = ""

    if animation_params is not None:
        metric = animation_params.get("metric", metric_name)
        if metric == "euclidean":
            overlay_svg, overlay_css = _build_euclidean_overlay(
                scenario, scale, animation_params
            )
        elif metric == "cosine":
            overlay_svg, overlay_css = _build_cosine_overlay(
                scenario, scale, animation_params
            )
        elif metric == "dot_product":
            overlay_svg, overlay_css = _build_dot_product_overlay(
                scenario, scale, animation_params
            )

    html = f"""<!DOCTYPE html>
<html>
<head>
<style>
body {{
    margin: 0;
    padding: 0;
    background: {THEME["background"]};
    overflow: hidden;
}}
svg {{
    display: block;
    width: 100%;
    height: 100%;
}}
{overlay_css}
</style>
</head>
<body>
<svg viewBox="0 0 {SVG_WIDTH} {SVG_HEIGHT}" xmlns="http://www.w3.org/2000/svg">
{grid}
{vectors}
{overlay_svg}
</svg>
</body>
</html>"""
    return html
