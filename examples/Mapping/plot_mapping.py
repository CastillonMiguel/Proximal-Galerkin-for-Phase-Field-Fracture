r"""
.. _ref_mapping:

Mapping Transformation and Irreversibility
=========================================

This script illustrates the non-linear mapping transformation between the bounded 
physical phase-field variable $\phi$ and the unconstrained latent variable $\xi$.

General Mapping Formulation
---------------------------
The mapping transforms a bounded physical interval $[\phi_\text{min}, \phi_\text{max}]$ 
to the unconstrained real line $(-\infty, +\infty)$:

.. math::
    \xi := R'(\phi) = \ln \left(\frac{\phi - \phi_\text{min}}{\phi_\text{max} - \phi}\right)

where $\phi_\text{max} = 1.0$ is the upper physical bound corresponding to the fully damaged state.

Case 1: Standard Interval Constraint Handling ($\phi_\text{min} = 0.0$)
-----------------------------------------------------------------------
In the initial baseline state or when handling standard interval bounds without prior damage history, 
we set $\phi_\text{min} = 0.0$ and $\phi_\text{max} = 1.0$. The mapping simplifies to:

.. math::
    \xi(\phi) = \ln \left(\frac{\phi}{1 - \phi}\right)

This maps the physical domain $[0, 1]$ to $(-\infty, +\infty)$, with vertical asymptotes 
at $\phi = 0.0$ ($\xi \to -\infty$) and $\phi = 1.0$ ($\xi \to +\infty$).

Case 2: Incorporating Damage Irreversibility ($\phi_\text{min} = \phi_\text{prev}$)
-----------------------------------------------------------------------------------
To enforce phase-field damage irreversibility ($\phi \ge \phi_\text{prev}$) without explicit 
inequality constraints, the lower bound is dynamically updated to the previously converged 
history state $\phi_\text{min} = \phi_\text{prev}$. The mapping equation becomes:

.. math::
    \xi(\phi, \phi_\text{prev}) = \ln \left(\frac{\phi - \phi_\text{prev}}{1 - \phi}\right)

As damage accumulates ($\phi_\text{prev}$ increases), the feasible physical domain dynamically updates 
to $[\phi_\text{prev}, 1]$. The left vertical asymptote shifts to $\phi = \phi_\text{prev}$, 
ensuring that $\phi \ge \phi_\text{prev}$ is automatically satisfied and preventing unphysical healing.

Plotted Figures in this Script
------------------------------
1. **Figure 1 (Base Mapping for $\phi_\text{prev} = 0.0$)**:
   Plots the baseline mapping $\xi(\phi) = \ln(\phi / (1 - \phi))$ corresponding to 
   $\phi_\text{min} = 0.0$ and $\phi_\text{max} = 1.0$, highlighting the vertical asymptotes 
   at $\phi = 0$ and $\phi = 1$.

2. **Figure 2 (Dynamic Lower Bound Update for History States $\phi_\text{prev}$)**:
   Plots the family of mapping curves for increasing history values 
   $\phi_\text{prev} \in \{0.0, 0.25, 0.50, 0.75\}$. It demonstrates how updating 
   $\phi_\text{min} = \phi_\text{prev}$ dynamically shifts the left vertical asymptote 
   $\phi = \phi_\text{prev}$ to the right, showing how the lower bound of the feasible set 
   is automatically updated as damage grows.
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


# %%
# Figure 1: Base mapping for phi_prev = 0.0 (phi_min = 0.0, phi_max = 1.0)
# ------------------------------------------------------------------------
# Illustrates the standard interval transformation mapping [0, 1] to (-inf, +inf)
# with asymptotes at phi = 0 and phi = 1.
fig, ax_psi = plt.subplots(figsize=(11.69, 5.85))

phi = np.linspace(1e-6, 1 - 1e-6, 1000000)  # avoid 0 and 1 for log

xi = np.log(phi / (1 - phi))
xi_025 = np.log((phi - 0.25) / (1 - phi))
xi_050 = np.log((phi - 0.5) / (1 - phi))
xi_075 = np.log((phi - 0.75) / (1 - phi))

ax_psi.plot(phi, xi, color=pcfg.color_black, linestyle='-', label=r"$\phi_{prev}=0.0$")


# Add vertical asymptotes for each curve, but do not add to legend
asymptotes = [
    (0.0, pcfg.color_black),
    (1.0, pcfg.color_black),
]
for x_asym, color in asymptotes:
    ax_psi.axvline(
        x=x_asym, color='gray', linestyle='--', linewidth=1, alpha=0.8, zorder=0
    )

# Annotate asymptote positions above the plot
ax_psi.annotate(r"$\phi=0$", xy=(0.0, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)
ax_psi.annotate(r"$\phi=1$", xy=(1.0, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)

# Indicate -infinity at bottom left and +infinity at top right
ax_psi.text(0.01, -9.5, r"$\to -\infty$", color='gray', fontsize=13, ha='left', va='bottom')
ax_psi.text(0.99, 9.5, r"$\to +\infty$", color='gray', fontsize=13, ha='right', va='top')

ax_psi.set_xlim(-0.05, 1.05)
ax_psi.set_ylim(-10, 10)
ax_psi.set_xlabel(pcfg.phi_label)
ax_psi.set_ylabel(r"$\xi(\phi)$")
ax_psi.legend(loc='upper left', bbox_to_anchor=(0.05, 0.8), ncol=1)
ax_psi.grid(True, linestyle=':', alpha=0.5)




# %%
# Figure 2: Dynamic lower bound update for history states phi_prev (phi_min = phi_prev)
# -------------------------------------------------------------------------------------
# Illustrates how updating the lower bound phi_min = phi_prev (for phi_prev = 0.0, 0.25, 0.50, 0.75)
# shifts the left vertical asymptote to phi = phi_prev, enforcing damage irreversibility.
fig, ax_psi = plt.subplots(figsize=(11.69, 5.85))

phi = np.linspace(1e-6, 1 - 1e-6, 1000000)  # avoid 0 and 1 for log

xi = np.log(phi / (1 - phi))
xi_025 = np.log((phi - 0.25) / (1 - phi))
xi_050 = np.log((phi - 0.5) / (1 - phi))
xi_075 = np.log((phi - 0.75) / (1 - phi))

ax_psi.plot(phi, xi, color=pcfg.color_black, linestyle='-', label=r"$\phi_{prev}=0.0$")
ax_psi.plot(phi, xi_025, color=pcfg.color_blue, linestyle='-.', label=r"$\phi_{prev}=0.25$")
ax_psi.plot(phi, xi_050, color=pcfg.color_green, linestyle=':', label=r"$\phi_{prev}=0.50$")
ax_psi.plot(phi, xi_075, color=pcfg.color_red, linestyle='--', label=r"$\phi_{prev}=0.75$")

# Add vertical asymptotes for each curve, but do not add to legend
asymptotes = [
    (0.0, pcfg.color_black),
    (1.0, pcfg.color_black),
    (0.25, pcfg.color_blue),
    (0.5, pcfg.color_green),
    (0.75, pcfg.color_red),
]
for x_asym, color in asymptotes:
    ax_psi.axvline(
        x=x_asym, color='gray', linestyle='--', linewidth=1, alpha=0.8, zorder=0
    )

# Annotate asymptote positions above the plot
ax_psi.annotate(r"$\phi=0$", xy=(0.0, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)
ax_psi.annotate(r"$\phi=0.25$", xy=(0.25, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)
ax_psi.annotate(r"$\phi=0.5$", xy=(0.5, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)
ax_psi.annotate(r"$\phi=0.75$", xy=(0.75, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)
ax_psi.annotate(r"$\phi=1$", xy=(1.0, 9.5), xycoords='data',
                xytext=(0, 5), textcoords='offset points',
                ha='center', va='bottom', color='gray', fontsize=11)

# Indicate -infinity at bottom left and +infinity at top right
ax_psi.text(0.01, -9.5, r"$\to -\infty$", color='gray', fontsize=13, ha='left', va='bottom')
ax_psi.text(0.99, 9.5, r"$\to +\infty$", color='gray', fontsize=13, ha='right', va='top')

ax_psi.set_xlim(-0.05, 1.05)
ax_psi.set_ylim(-10, 10)
ax_psi.set_xlabel(pcfg.phi_label)
ax_psi.set_ylabel(r"$\xi(\phi)$")
ax_psi.legend(loc='upper left', bbox_to_anchor=(0.05, 0.8), ncol=1)
ax_psi.grid(True, linestyle=':', alpha=0.5)

plt.show()
