"""Helpers for the retail forecasting project. Add your own functions here as you go."""
import matplotlib.pyplot as plt

PINK, PURPLE, GREY = "#e84a8a", "#4b2a7b", "#bdbdbd"


def save_fig(fig, name: str, folder: str = "../reports/figures/") -> None:
    """Save a matplotlib figure as a PNG ready for the README."""
    fig.savefig(folder + name, dpi=150, bbox_inches="tight")
    print(f"Saved {folder + name}")


def style_axis(ax, title: str, ylabel: str = "Sales ($m)") -> None:
    """Apply a consistent, clean style. Titles should state the insight."""
    ax.set_title(title, loc="left", fontweight="bold")
    ax.set_ylabel(ylabel)
    ax.spines[["top", "right"]].set_visible(False)
