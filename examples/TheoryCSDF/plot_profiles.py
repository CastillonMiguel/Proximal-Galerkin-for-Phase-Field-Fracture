r"""
.. _ref_TheoryPhaseField_plot_profiles_psi:

Phase-Field and Latent Variable 1D Profiles
===========================================

This script calculates and plots theoretical 1D analytical profiles for a fully 
developed crack centered at $x = 0$ within a domain $[-a, a]$.

For both the AT1 and AT2 phase-field fracture models, the non-linear mapping 
transforms the bounded physical phase-field variable $\phi(x) \in [0, 1]$ to 
the unconstrained latent variable $\xi(x)$:

.. math::
    \xi(x) = \ln \left( \frac{\phi(x)}{1 - \phi(x)} \right)

1. **AT1 Model** ($w(\phi) = \phi$):
   Features compact support of width $2l$ on each side of the crack ($|x| \le 2l$):

   .. math::
       \phi_\text{AT1}(x) = \left(1 - \frac{|x|}{2l}\right)^2 \quad \text{for } |x| \le 2l, \quad 0 \text{ otherwise}

   At the crack center ($x = 0$), $\phi = 1 \implies \xi \to +\infty$.
   At the boundary of compact support ($|x| = 2l$), $\phi = 0 \implies \xi \to -\infty$.

2. **AT2 Model** ($w(\phi) = \phi^2$):
   Exhibits an exponentially decaying diffuse crack profile:

   .. math::
       \phi_\text{AT2}(x) = e^{-|x|/l}

   At the crack center ($x = 0$), $\phi = 1 \implies \xi \to +\infty$.
   Far from the crack ($|x| \to \infty$), $\phi \to 0 \implies \xi \to -\infty$.
"""

###############################################################################
# Import necessary libraries
# --------------------------
import numpy as np
import matplotlib.pyplot as plt
import os
import sys

sys.path.insert(0, os.path.abspath('../../'))
plt.style.use('../../graph.mplstyle')
import plot_config as pcfg

save_figures = True
if save_figures:
    results_folder = "results_plot_profiles_psi"
    if not os.path.exists(results_folder):
        os.makedirs(results_folder)

###############################################################################
# Psi profile functions
# ---------------------
def phi_at2(x, length_scale, a):
    """
    Phase field profile AT2

    Parameters:
    - x: Position along the bar.
    - length_scale: Length scale parameter controlling the width of the transition zone.
    - a: Half-length of the bar [-a, a].

    Returns:
    - Phase field value at position x.
    """
    one_div_exp2adivl_one = 1 / (np.exp(2 * a / length_scale) + 1)
    return np.exp(-abs(x) / length_scale) + one_div_exp2adivl_one * 2 * np.sinh(np.abs(x) / length_scale)

def psi_at2(x, length_scale, a):
    phi = (
        np.exp(-abs(x) / length_scale)
        + 2.0 * np.sinh(abs(x) / length_scale)
        / (np.exp(2 * a / length_scale) + 1.0)
    )
    return np.log(phi / (1.0 - phi))

def phi_at1(x, length_scale, a):
    """
    Phase field profile AT1

    Parameters:
    - x: Position along the bar.
    - length_scale: Length scale parameter controlling the width of the transition zone.
    - a: Half-length of the bar [-a, a].

    Returns:
    - Phase field value at position x.
    """
    control1 = np.heaviside(2 * length_scale - abs(x), 0)
    control2 = np.heaviside(2 * length_scale - a, 0)
    phi = (abs(x**2) / (4 * length_scale**2) - abs(x) / (length_scale) + 1) * control1
    phi += abs(x) / length_scale * (1 - a / (2 * length_scale)) * control2
    return phi

def psi_at1(x, length_scale, a):
    control1 = np.heaviside(2 * length_scale - abs(x), 0)
    control2 = np.heaviside(2 * length_scale - a, 0)

    phi = (x**2 / (4 * length_scale**2) - abs(x) / length_scale + 1.0) * control1
    phi += abs(x) / length_scale * (1.0 - a / (2 * length_scale)) * control2

    return np.log(phi / (1.0 - phi))



###############################################################################
# Parameters definitions
# ----------------------
l = 0.1
a = 1.0
x = np.linspace(-a, a, 100000)

###############################################################################
# AT1 model
# ---------
label_1 = r"AT1"
color_1 = pcfg.color_blue
markevery_1 = max(1, len(x)//20)

phi_at1_profile = phi_at1(x, l, a)
psi_at1_profile = psi_at1(x, l, a)

phi_at2_profile = phi_at2(x, l, a)
psi_at2_profile = psi_at2(x, l, a)


###############################################################################
# AT1
# --------------
fig, ax_phi = plt.subplots(figsize=(11.69, 5.85))

# Left axis: phi
p1 = ax_phi.plot(x, phi_at1_profile, color=pcfg.color_blue, linestyle="-", label=pcfg.phi_profile_1d)
ax_phi.set_ylabel(pcfg.phi_profile_1d, color=pcfg.color_blue)
ax_phi.tick_params(axis='y', colors=pcfg.color_blue)

# Distance 2l
two_l = 2 * l

# Add asymptotes (dashed vertical lines) at x = -2l, 0, +2l
ax_phi.axvline(x=-two_l, color='gray', linestyle='--', linewidth=1, alpha=0.8)
ax_phi.axvline(x=0.0, color='gray', linestyle='--', linewidth=1, alpha=0.8)
ax_phi.axvline(x=two_l, color='gray', linestyle='--', linewidth=1, alpha=0.8)

# Draw two double-headed arrows and label each "2l":
ymin, ymax = ax_phi.get_ylim()
y_pos1 = ymin + 0.08 * (ymax - ymin)  # for left arrow (-2l -> 0)
y_pos2 = ymin + 0.08 * (ymax - ymin)  # for right arrow (0 -> 2l)

# Left segment: -2l to 0
ax_phi.annotate(
    '',
    xy=(0.0, y_pos1), xytext=(-two_l, y_pos1),
    arrowprops=dict(arrowstyle='<->', color='gray', linewidth=1, alpha=0.8)
)
ax_phi.text(-two_l / 2.0, y_pos1 + 0.02 * (ymax - ymin), r"$2l$", color='gray', ha='center', va='bottom')

# Right segment: 0 to 2l
ax_phi.annotate(
    '',
    xy=(two_l, y_pos2), xytext=(0.0, y_pos2),
    arrowprops=dict(arrowstyle='<->', color='gray', linewidth=1, alpha=0.8)
)
ax_phi.text(two_l / 2.0, y_pos2 + 0.02 * (ymax - ymin), r"$2l$", color='gray', ha='center', va='bottom')

# Right axis: psi
ax_psi = ax_phi.twinx()
p2 = ax_psi.plot(
    x, psi_at1_profile,
    color=pcfg.color_orangered, linestyle="--", label=pcfg.psi_label_1d
)
ax_psi.set_ylabel(pcfg.psi_label_1d, color=pcfg.color_orangered)
ax_psi.tick_params(axis='y', colors=pcfg.color_orangered)
ax_psi.set_ylim(-10, 10)

# Combined legend
lines1, labels1 = ax_phi.get_legend_handles_labels()
lines2, labels2 = ax_psi.get_legend_handles_labels()
ax_phi.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

ax_phi.set_xlabel(pcfg.length_div_a_1d_label)


###############################################################################
# AT2
# --------------
fig, ax_phi = plt.subplots(figsize=(11.69, 5.85))

# Left axis: phi
p1 = ax_phi.plot(x, phi_at2_profile, color=pcfg.color_blue, linestyle="-", label=pcfg.phi_profile_1d)
ax_phi.set_ylabel(pcfg.phi_profile_1d, color=pcfg.color_blue)
ax_phi.tick_params(axis='y', colors=pcfg.color_blue)

# Distance 2l
two_l = 2 * l

# Add asymptotes (dashed vertical lines) at x = -2l, 0, +2l
ax_phi.axvline(x=0.0, color='gray', linestyle='--', linewidth=1, alpha=0.8)


# Right axis: psi
ax_psi = ax_phi.twinx()
p2 = ax_psi.plot(
    x, psi_at2_profile,
    color=pcfg.color_orangered, linestyle="--", label=pcfg.psi_label_1d
)
ax_psi.set_ylabel(pcfg.psi_label_1d, color=pcfg.color_orangered)
ax_psi.tick_params(axis='y', colors=pcfg.color_orangered)
ax_psi.set_ylim(-10, 10)

# Combined legend
lines1, labels1 = ax_phi.get_legend_handles_labels()
lines2, labels2 = ax_psi.get_legend_handles_labels()
ax_phi.legend(lines1 + lines2, labels1 + labels2, loc='upper left')

ax_phi.set_xlabel(pcfg.length_div_a_1d_label)

plt.show()