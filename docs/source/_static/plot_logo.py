r"""
PhaseFieldX Logo
----------------

Minimal logo based on the logarithmic phase-field profiles

    xi(phi) = ln((phi - phi_prev) / (1 - phi))

The right asymptote is always phi = 1.
"""

import numpy as np
import matplotlib.pyplot as plt


# =============================================================================
# Configuration
# =============================================================================
phi_prev_values = [0.0, 0.25, 0.50, 0.75]


# =============================================================================
# Colors
# =============================================================================

colors = [
    "#111111",   # black
    "#1565C0",   # blue
    "#2E7D32",   # green
    "#C62828",   # red
]

common_asymptote_color = "#111111"


# =============================================================================
# Figure
# =============================================================================

fig, ax = plt.subplots(
    figsize=(12, 4.5),
    facecolor="white",
)

ax.set_facecolor("white")


# =============================================================================
# Logarithmic profiles
# =============================================================================

for phi_prev, color in zip(phi_prev_values, colors):

    # Domain of the logarithmic function:
    # phi_prev < phi < 1
    phi = np.linspace(
        phi_prev + 1e-4,
        1.0 - 1e-4,
        20000,
    )

    xi = np.log(
        (phi - phi_prev)
        / (1.0 - phi)
    )

    ax.plot(
        phi,
        xi,
        color=color,
        linewidth=3.8,
        linestyle="-",
        solid_capstyle="round",
        solid_joinstyle="round",
        zorder=3,
    )


# =============================================================================
# Left asymptotes
# =============================================================================

for phi_prev, color in zip(phi_prev_values, colors):

    ax.axvline(
        phi_prev,
        color=color,
        linewidth=1.5,
        linestyle="--",
        alpha=0.55,
        zorder=1,
    )


# =============================================================================
# Common right asymptote
#
# phi = 1 for ALL profiles
# =============================================================================

ax.axvline(
    1.0,
    color=common_asymptote_color,
    linewidth=2.2,
    linestyle="--",
    alpha=0.70,
    zorder=2,
)


# =============================================================================
# Logo appearance
# =============================================================================

ax.set_xlim(-0.04, 1.04)
ax.set_ylim(-7.5, 7.5)

# Remove all conventional plot elements
ax.set_xticks([])
ax.set_yticks([])

for spine in ax.spines.values():
    spine.set_visible(False)

ax.margins(0)

plt.subplots_adjust(
    left=0,
    right=1,
    bottom=0,
    top=1,
)


# =============================================================================
# Save
# =============================================================================

# PNG
fig.savefig(
    "logo_name.png",
    dpi=600,
    facecolor="white",
    edgecolor="none",
    bbox_inches="tight",
    pad_inches=0.02,
)

plt.show()
