import math

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Circle

from main import PALS, RIVALS

# MTG order clockwise..
COLOR_ORDER = ['white', 'blue', 'black', 'red', 'green']

MANA_FILL = {
    'white': '#f8f1d8',
    'blue': '#3ea6e6',
    'black': '#3b3240',
    'red': '#e0473a',
    'green': '#4caf50',
}

PAL_COLOR = '#a45ad2'
RIVAL_COLOR = '#f5af14'
BACKGROUND = '#2b1d14'
TEXT_COLOR = '#f5ecdf'

RADIUS = 1.0
DOT_RADIUS = 0.14


def color_position(color):
    """Place each color on a pentagon, starting at the top and going clockwise."""
    angle = math.pi / 2 - COLOR_ORDER.index(color) * 2 * math.pi / len(COLOR_ORDER)
    return RADIUS * math.cos(angle), RADIUS * math.sin(angle)


def edge_points(a, b, inset=DOT_RADIUS + 0.03):
    """Trim a line between two dots so it starts and ends at the dot edges."""
    (x1, y1), (x2, y2) = a, b
    length = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / length, (y2 - y1) / length
    return (x1 + ux * inset, x2 - ux * inset), (y1 + uy * inset, y2 - uy * inset)


def draw_relationships(ax, present_colors):
    for relations, style in ((PALS, dict(color=PAL_COLOR, linestyle='-', linewidth=4)),
                             (RIVALS, dict(color=RIVAL_COLOR, linestyle='--', linewidth=3))):
        seen = set()
        for color, others in relations.items():
            for other in others:
                pair = frozenset((color, other))
                if pair in seen or not {color, other} <= present_colors:
                    continue
                seen.add(pair)
                xs, ys = edge_points(color_position(color), color_position(other))
                ax.plot(xs, ys, solid_capstyle='round', dash_capstyle='round', zorder=1, **style)


def draw_colors(ax, factions_by_color):
    for color in COLOR_ORDER:
        x, y = color_position(color)
        present = color in factions_by_color
        ax.add_patch(Circle(
            (x, y), DOT_RADIUS, facecolor=MANA_FILL[color], edgecolor='#111111',
            linewidth=2, alpha=1.0 if present else 0.25, zorder=2,
        ))

        if not present:
            continue

        # Push labels outward from the centre of the pentagon.
        dx, dy = x / RADIUS, y / RADIUS
        lx, ly = x + dx * (DOT_RADIUS + 0.08), y + dy * (DOT_RADIUS + 0.08)
        ha = 'center' if abs(dx) < 0.3 else ('left' if dx > 0 else 'right')
        va = 'bottom' if dy > 0.3 else ('top' if dy < -0.3 else 'center')
        names = "\n".join(f['name'] for f in factions_by_color[color])
        ax.text(lx, ly, names, ha=ha, va=va, color=TEXT_COLOR, fontsize=11,
                fontweight='bold', linespacing=1.3, zorder=3)


def visualize(factions_list, output_path="factions.png"):
    factions_by_color = {}
    for faction in factions_list:
        factions_by_color.setdefault(faction['color'], []).append(faction)

    fig, ax = plt.subplots(figsize=(8, 8), facecolor=BACKGROUND)
    ax.set_facecolor(BACKGROUND)
    ax.set_aspect('equal')
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.8, 1.8)
    ax.axis('off')

    draw_relationships(ax, set(factions_by_color))
    draw_colors(ax, factions_by_color)

    ax.set_title("Faction Relationships", color=TEXT_COLOR, fontsize=18, fontweight='bold')
    legend = ax.legend(
        handles=[
            Line2D([], [], color=PAL_COLOR, linewidth=4, label='Pals'),
            Line2D([], [], color=RIVAL_COLOR, linewidth=3, linestyle='--', label='Rivals'),
            Line2D([], [], marker='o', color='none', markerfacecolor='#888888',
                   markersize=12, label='Same color = allies'),
        ],
        loc='lower center', ncol=3, frameon=False, labelcolor=TEXT_COLOR, fontsize=11,
    )
    legend.set_zorder(4)

    fig.savefig(output_path, dpi=120, facecolor=BACKGROUND, bbox_inches='tight')
    plt.close(fig)
    return output_path
