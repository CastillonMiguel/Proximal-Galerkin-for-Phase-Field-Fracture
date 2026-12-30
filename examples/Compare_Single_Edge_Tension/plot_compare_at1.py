r"""
.. _ref_compare_single_edge_tension_at1:

Comparison of AT1 model results
-------------------------------

+-----------+-------------------------------------------------------------+------------------------------------------------------------+
| Model     | PG                                                          | Penalty                                                    |
+===========+=============================================================+============================================================+
| AT1       | :ref:`ref_single_edge_notched_tension_pg_at1`               | :ref:`ref_single_edge_notched_tension_penalty_at1`         |
+-----------+-------------------------------------------------------------+------------------------------------------------------------+

"""

###############################################################################
# Import necessary libraries
# --------------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import os
import sys

sys.path.insert(0, os.path.abspath('../../'))
plt.style.use('../../graph.mplstyle') 
import plot_config as pcfg
from mpl_toolkits.axes_grid1.inset_locator import inset_axes, mark_inset


###############################################################################
# Load results
# ------------
# Once the simulation finishes, the results are loaded from the results folder.
# The AllResults class takes the folder path as an argument and stores all
# the results, including logs, energy, convergence, and DOF files.
# Note that it is possible to load results from other results folders to compare results.
# It is also possible to define a custom label and color to automate plot labels

S_staggered_penalty_at1 = pd.read_csv("../Single_edge_notched_tension/results_penalty_at1/results.pff", delimiter="\t", comment="#", header=0)
label_staggered_penalty_at1 = r"Penalty"
color_staggered_penalty_at1 = pcfg.color_black
linestyle_staggered_penalty_at1 = '-'
marker_staggered_penalty_at1 = 'o'

S_staggered_lvpp_at1 = pd.read_csv("../Single_edge_notched_tension/results_pg_at1/results.pff", delimiter="\t", comment="#", header=0)
label_staggered_lvpp_at1 = r"LVPP"
color_staggered_lvpp_at1 = pcfg.color_red
linestyle_staggered_lvpp_at1 = '--'
marker_staggered_lvpp_at1 = 's'

markevery_staggered_penalty_at1 = max(1, len(S_staggered_penalty_at1["displacement"])//20)
markevery_staggered_lvpp_at1 = max(1, len(S_staggered_lvpp_at1["displacement"])//10)


###############################################################################
# Plot: Force vs Vertical Displacement
# ------------------------------------
fig, ax_l1_uf = plt.subplots()

ax_l1_uf.plot(S_staggered_penalty_at1["displacement"], S_staggered_penalty_at1["force"], color=color_staggered_penalty_at1, linestyle=linestyle_staggered_penalty_at1, label=label_staggered_penalty_at1, markevery=markevery_staggered_penalty_at1, marker=marker_staggered_penalty_at1)
ax_l1_uf.plot(S_staggered_lvpp_at1["displacement"], S_staggered_lvpp_at1["force"], color=color_staggered_lvpp_at1, linestyle=linestyle_staggered_lvpp_at1, label=label_staggered_lvpp_at1, markevery=markevery_staggered_lvpp_at1, marker=marker_staggered_lvpp_at1)

ax_l1_uf.set_xlabel(pcfg.displacement_label)
ax_l1_uf.set_ylabel(pcfg.force_label)
ax_l1_uf.legend()
ax_l1_uf.legend(loc='upper left')
ax_l1_uf.set_ylim(bottom=-0.05, top=0.9)
ax_l1_uf.set_xlim(left=-0.0004, right=0.007)


###############################################################################
# Plot: Force vs Vertical Displacement (Gamma)
# --------------------------------------------
fig, ax_l1_uf = plt.subplots()

# Main plot
ax_l1_uf.plot(
    S_staggered_penalty_at1["displacement"], S_staggered_penalty_at1["gamma"],
    color=color_staggered_penalty_at1, linestyle='-', label=pcfg.gamma_label,
    markevery=markevery_staggered_penalty_at1, marker=marker_staggered_penalty_at1
)
ax_l1_uf.plot(
    S_staggered_lvpp_at1["displacement"], S_staggered_lvpp_at1["gamma"],
    color=color_staggered_lvpp_at1, linestyle='--',
    markevery=markevery_staggered_lvpp_at1, marker=marker_staggered_lvpp_at1
)

ax_l1_uf.set_xlabel(pcfg.displacement_label)
ax_l1_uf.set_ylabel(pcfg.gamma_label)
ax_l1_uf.set_ylim(bottom=-0.05, top=0.6)
ax_l1_uf.set_xlim(left=-0.0004, right=0.007)
# ax_l1_uf.legend()

# plt.savefig(os.path.join(results_folder, "displacement_gamma"))

# Define zoomed-in region
x1, x2 = 0.0004, 0.005
y1, y2 = -0.0001, 0.0001

# Add rectangle to indicate zoomed region
rect = plt.Rectangle((x1, y1), x2 - x1, y2 - y1, linewidth=1.5, edgecolor='blue', facecolor='none', linestyle='--')
ax_l1_uf.add_patch(rect)

# Add zoomed-in inset
axins = inset_axes(ax_l1_uf, width="40%", height="40%", loc='upper left', borderpad=2)
axins.plot(
    S_staggered_penalty_at1["displacement"], S_staggered_penalty_at1["gamma"],
    color=color_staggered_penalty_at1, linestyle='-', 
    markevery=markevery_staggered_penalty_at1, marker=marker_staggered_penalty_at1
)
axins.plot(
    S_staggered_lvpp_at1["displacement"], S_staggered_lvpp_at1["gamma"],
    color=color_staggered_lvpp_at1, linestyle='--',
    markevery=markevery_staggered_lvpp_at1, marker=marker_staggered_lvpp_at1
)
# Set zoomed-in limits
axins.set_xlim(x1, x2)
axins.set_ylim(y1, y2)
axins.tick_params(axis='both', which='major', labelsize=8)

# Mark the region on the main plot and draw an arrow to the inset
mark_inset(ax_l1_uf, axins, loc1=2, loc2=4, fc="none", ec="0.5")
# Draw an arrow from the rectangle to the inset
arrowprops = dict(arrowstyle="->", color="blue", lw=1.5)


plt.show()
