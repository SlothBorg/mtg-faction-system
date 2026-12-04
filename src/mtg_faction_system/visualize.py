import math
from collections.abc import Callable, Iterable, Mapping
from itertools import combinations
from os import PathLike
from typing import Any

from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

from .colors import Color
from .factions import Faction

MANA_FILL = {
    Color.WHITE: "#f8f1d8",
    Color.BLUE: "#3ea6e6",
    Color.BLACK: "#3b3240",
    Color.RED: "#e0473a",
    Color.GREEN: "#4caf50",
}

PAL_COLOR = "#a45ad2"
RIVAL_COLOR = "#f5af14"
BACKGROUND = "#2b1d14"
TEXT_COLOR = "#f5ecdf"

RADIUS = 1.0
DOT_RADIUS = 0.14

Point = tuple[float, float]


def color_position(color: Color) -> Point:
    """Place each color on a pentagon, starting at the top and going clockwise."""
    angle = math.pi / 2 - color.wheel_position * 2 * math.pi / len(Color)
    return RADIUS * math.cos(angle), RADIUS * math.sin(angle)


def edge_points(a: Point, b: Point, inset: float = DOT_RADIUS + 0.03) -> tuple[Point, Point]:
    """Trim a line between two dots so it starts and ends at the dot edges."""
    (x1, y1), (x2, y2) = a, b
    length = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    return (x1 + ux * inset, x2 - ux * inset), (y1 + uy * inset, y2 - uy * inset)


def draw_relationships(ax: Axes, present_colors: set[Color]) -> None:
    styles: tuple[tuple[Callable[[Color, Color], bool], dict[str, Any]], ...] = (
        (Color.is_pal_of, dict(color=PAL_COLOR, linestyle="-", linewidth=4)),
        (Color.is_rival_of, dict(color=RIVAL_COLOR, linestyle="--", linewidth=3)),
    )
    for is_related, style in styles:
        for color, other in combinations(Color, 2):
            if not is_related(color, other) or not {color, other} <= present_colors:
                continue
            xs, ys = edge_points(color_position(color), color_position(other))
            ax.plot(xs, ys, solid_capstyle="round", dash_capstyle="round", zorder=1, **style)


def draw_colors(ax: Axes, factions_by_color: Mapping[Color, list[Faction]]) -> None:
    for color in Color:
        x, y = color_position(color)
        present = color in factions_by_color
        ax.add_patch(
            Circle(
                (x, y),
                DOT_RADIUS,
                facecolor=MANA_FILL[color],
                edgecolor="#111111",
                linewidth=2,
                alpha=1.0 if present else 0.25,
                zorder=2,
            )
        )

        if not present:
            continue

        # Push labels outward from the centre of the pentagon.
        dx, dy = x / RADIUS, y / RADIUS
        lx, ly = x + dx * (DOT_RADIUS + 0.08), y + dy * (DOT_RADIUS + 0.08)
        ha = "center" if abs(dx) < 0.3 else ("left" if dx > 0 else "right")
        va = "bottom" if dy > 0.3 else ("top" if dy < -0.3 else "center")
        names = "\n".join(f.name for f in factions_by_color[color])
        ax.text(
            lx,
            ly,
            names,
            ha=ha,
            va=va,
            color=TEXT_COLOR,
            fontsize=11,
            fontweight="bold",
            linespacing=1.3,
            zorder=3,
        )


def visualize(
    factions_list: Iterable[Faction], output_path: str | PathLike[str] = "factions.png"
) -> str | PathLike[str]:
    factions_by_color: dict[Color, list[Faction]] = {}
    for faction in factions_list:
        factions_by_color.setdefault(faction.color, []).append(faction)

    # Build the Figure directly rather than through pyplot: no GUI backend or global state.
    fig = Figure(figsize=(8, 8), facecolor=BACKGROUND)
    ax = fig.add_subplot()
    ax.set_facecolor(BACKGROUND)
    ax.set_aspect("equal")
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.8, 1.8)
    ax.axis("off")

    draw_relationships(ax, set(factions_by_color))
    draw_colors(ax, factions_by_color)

    ax.set_title("Faction Relationships", color=TEXT_COLOR, fontsize=18, fontweight="bold")
    legend = ax.legend(
        handles=[
            Line2D([], [], color=PAL_COLOR, linewidth=4, label="Pals"),
            Line2D([], [], color=RIVAL_COLOR, linewidth=3, linestyle="--", label="Rivals"),
            Line2D(
                [],
                [],
                marker="o",
                color="none",
                markerfacecolor="#888888",
                markersize=12,
                label="Same color = allies",
            ),
        ],
        loc="lower center",
        ncol=3,
        frameon=False,
        labelcolor=TEXT_COLOR,
        fontsize=11,
    )
    legend.set_zorder(4)

    fig.savefig(output_path, dpi=120, facecolor=BACKGROUND, bbox_inches="tight")
    return output_path
