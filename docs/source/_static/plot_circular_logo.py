import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle


# =============================================================================
# Configuration
# =============================================================================

phi_prev_values = [0.0, 0.25, 0.50, 0.75]

colors = [
    "#111111",
    "#1565C0",
    "#2E7D32",
    "#C62828",
]

# =============================================================================
# Figure
# =============================================================================

fig, ax = plt.subplots(
    figsize=(8, 8),
    facecolor="white",
)

ax.set_facecolor("white")


# =============================================================================
# Circular clipping region
# =============================================================================

circle = Circle(
    (0.5, 0.0),     # center
    0.55,           # radius
    facecolor="none",
    edgecolor="black",
    linewidth=3,
)

ax.add_patch(circle)


# =============================================================================
# Logarithmic profiles
# =============================================================================

for phi_prev, color in zip(phi_prev_values, colors):

    phi = np.linspace(
        phi_prev + 1e-4,
        1.0 - 1e-4,
        20000,
    )

    xi = np.log(
        (phi - phi_prev)
        / (1.0 - phi)
    )

    # rescale vertical direction to fit circle
    xi = xi / 10.0

    line, = ax.plot(
        phi,
        xi,
        color=color,
        linewidth=4,
        solid_capstyle="round",
        zorder=3,
    )

    line.set_clip_path(circle)


# =============================================================================
# Left asymptotes
# =============================================================================

for phi_prev, color in zip(phi_prev_values, colors):

    line = ax.axvline(
        phi_prev,
        color=color,
        linewidth=1.5,
        linestyle="--",
        alpha=0.55,
    )

    line.set_clip_path(circle)


# =============================================================================
# Common asymptote
# =============================================================================

line = ax.axvline(
    1.0,
    color="black",
    linewidth=2,
    linestyle="--",
    alpha=0.7,
)

line.set_clip_path(circle)


# =============================================================================
# Appearance
# =============================================================================

ax.set_xlim(-0.1, 1.1)
ax.set_ylim(-0.65, 0.65)

ax.set_aspect("equal")

ax.set_xticks([])
ax.set_yticks([])

for spine in ax.spines.values():
    spine.set_visible(False)

plt.subplots_adjust(
    left=0,
    right=1,
    bottom=0,
    top=1,
)

plt.savefig(
    "image.png",
    dpi=600,
    bbox_inches="tight",
    pad_inches=0.02,
)

plt.show()