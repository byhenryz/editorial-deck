# -*- coding: utf-8 -*-
"""
chart_theme.py — Matching Warm-Editorial Matplotlib Styling Helpers.

Ensures every 300 DPI chart blends seamlessly onto the #FAF9F5 slide canvas
with zero white-box borders, strong foreground/background hierarchy, and
clean CJK/Latin typography.

License: MIT
"""
from __future__ import annotations

import os
import tempfile
from pathlib import Path
from typing import Sequence

if not os.environ.get("MPLCONFIGDIR"):
    _tmp_mpl = Path(tempfile.gettempdir()) / "editorial_deck_mpl"
    _tmp_mpl.mkdir(parents=True, exist_ok=True)
    os.environ["MPLCONFIGDIR"] = str(_tmp_mpl)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

CHART_PALETTES: dict[str, dict[str, str]] = {
    "terracotta": {
        "bg": "#FAF9F5",
        "ink": "#141413",
        "sub": "#57554F",
        "grid": "#E6E3DA",
        "spine": "#D2CFC5",
        "primary": "#D97757",
        "primary_deep": "#BE5A39",
        "primary_light": "#ECA992",
        "secondary": "#6B8058",
        "secondary_deep": "#4F623E",
        "secondary_light": "#AFC09E",
        "tertiary": "#B4844C",
        "tertiary_deep": "#845A2B",
        "tertiary_light": "#DFC6A6",
        "warm_gray": "#8C877E",
        "light_gray": "#C8C4BC",
        "alert": "#A63D33",
    },
    "forest": {
        "bg": "#FAF9F5",
        "ink": "#141413",
        "sub": "#555850",
        "grid": "#E4E7DF",
        "spine": "#CFD4C9",
        "primary": "#4F6D52",
        "primary_deep": "#38523B",
        "primary_light": "#9CB39E",
        "secondary": "#C46D45",
        "secondary_deep": "#A4522E",
        "secondary_light": "#E3A78C",
        "tertiary": "#A88952",
        "tertiary_deep": "#7C6233",
        "tertiary_light": "#D9C7A3",
        "warm_gray": "#888A82",
        "light_gray": "#C6C8C1",
        "alert": "#A63D33",
    },
    "ochre": {
        "bg": "#FAF9F5",
        "ink": "#141413",
        "sub": "#5A564D",
        "grid": "#E8E3D8",
        "spine": "#D5CFC1",
        "primary": "#A97538",
        "primary_deep": "#845824",
        "primary_light": "#D7B48A",
        "secondary": "#5C7263",
        "secondary_deep": "#435649",
        "secondary_light": "#9FB2A5",
        "tertiary": "#C86A4B",
        "tertiary_deep": "#A34E33",
        "tertiary_light": "#E5A48F",
        "warm_gray": "#8D887E",
        "light_gray": "#CAC5BA",
        "alert": "#9E3B33",
    },
}


def apply_editorial_chart_style(theme: str = "terracotta", font_size: float = 10.0) -> dict[str, str]:
    """Configure matplotlib rcParams for warm-editorial 300 DPI slides and return the palette dict."""
    pal = CHART_PALETTES[theme]
    plt.rcParams.update(
        {
            "font.sans-serif": [
                "PingFang SC",
                "Hiragino Sans GB",
                "Heiti SC",
                "STHeiti",
                "Noto Sans CJK SC",
                "Microsoft YaHei",
                "Arial",
                "DejaVu Sans",
            ],
            "axes.unicode_minus": False,
            "figure.facecolor": pal["bg"],
            "axes.facecolor": pal["bg"],
            "savefig.facecolor": pal["bg"],
            "axes.edgecolor": pal["spine"],
            "axes.linewidth": 0.8,
            "axes.labelcolor": pal["sub"],
            "xtick.color": pal["sub"],
            "ytick.color": pal["sub"],
            "text.color": pal["ink"],
            "grid.color": pal["grid"],
            "grid.linestyle": "--",
            "grid.linewidth": 0.65,
            "legend.frameon": False,
            "font.size": font_size,
        }
    )
    return pal


def clean_ax(ax, grid_axis: str = "y") -> None:
    """Remove top/right spines and apply subtle dashed editorial gridlines."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid_axis:
        ax.grid(True, axis=grid_axis, alpha=0.8)


def add_end_labels(
    ax,
    x_pos,
    items: Sequence[tuple[str, float, str, bool]],
    fontsize_bold: float = 8.8,
    fontsize_regular: float = 8.2,
) -> None:
    """Place direct right-end curve labels: items = [(text, y_val, hex_color, is_bold), ...]."""
    for txt, yv, col, is_bold in items:
        ax.text(
            x_pos,
            yv,
            txt,
            color=col,
            fontsize=(fontsize_bold if is_bold else fontsize_regular),
            fontweight=("bold" if is_bold else "normal"),
            va="center",
            ha="left",
        )


def neutral_stacked_legend(
    ax,
    dark_label: str,
    light_label: str,
    loc: str = "lower right",
    fontsize: float = 8.2,
) -> None:
    """Add neutral dark/light swatches for stacked bars whose rows use distinct category hues."""
    ax.legend(
        handles=[
            Patch(facecolor="#69655D", label=dark_label),
            Patch(facecolor="#C8C4BC", label=light_label),
        ],
        loc=loc,
        fontsize=fontsize,
    )


def save_editorial_fig(fig, output_path: Path | str, dpi: int = 300) -> Path:
    """Save figure onto warm canvas with tight bounding box and close cleanly."""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(str(out), dpi=dpi, bbox_inches="tight", pad_inches=0.10)
    plt.close(fig)
    return out
