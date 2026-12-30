r"""
.. _ref_Compare_Crack_Surface_Convergence_at1_meshN:

PG Algorithmic Mesh Independence Comparison ($l/h = 100, 50, 10, 5$)
====================================================================

This script evaluates the algorithmic convergence rate of the Proximal Galerkin (PG) 
method across varying spatial mesh resolutions ($l/h = 100, 50, 10, 5$) for the AT1 
model using the adaptive $\beta$ update strategy.

+----------------------+-------+-----------+------------------------------------------------------+
| Script Name          | Model | Parameter | Reference                                            |
+======================+=======+===========+======================================================+
| ``c0_l_update``      | AT1   | $l/h=100$ | :ref:`ref_examples_csdf_plot_at1_beta_updated`       |
+----------------------+-------+-----------+------------------------------------------------------+
| ``c0_l_update_lh50`` | AT1   | $l/h=50$  | :ref:`ref_examples_csdf_plot_at1_beta_updated_lh50`  |
+----------------------+-------+-----------+------------------------------------------------------+
| ``c0_l_update_lh10`` | AT1   | $l/h=10$  | :ref:`ref_examples_csdf_plot_at1_beta_updated_lh10`  |
+----------------------+-------+-----------+------------------------------------------------------+
| ``c0_l_update_lh5``  | AT1   | $l/h=5$   | :ref:`ref_examples_csdf_plot_at1_beta_updated_lh5`   |
+----------------------+-------+-----------+------------------------------------------------------+

The error evolution curves demonstrate that the iteration convergence rate of the PG 
method is nearly independent of the spatial finite element mesh size.
"""
###############################################################################
# Import necessary libraries
# --------------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import pyvista as pv
import os
import sys

sys.path.insert(0, os.path.abspath('../../'))
plt.style.use('../../graph.mplstyle') 
import plot_config as pcfg

results_folder = "results_compare_PG_AT1_mesh2"
if not os.path.exists(results_folder):
    os.makedirs(results_folder)


###############################################################################
# Convergence
# -----------
l = 0.1

results_folder_mesh_1 = "../CSDF_beta/results_at1_beta_c0_l_update/"
mesh_1 = pd.read_csv(os.path.join(results_folder_mesh_1, "results.csdf"), delimiter="\t", comment=None, header=0)
label_mesh_1 = r"$l/h=100$"
color_mesh_1 = pcfg.color_black
marker_mesh_1 = 'h'
linestyle_mesh_1 = '-'
markevery_mesh_1 = max(1, len(mesh_1["k_iter"]) // 20)


results_folder_mesh_2 = "../CSDF_beta/results_at1_beta_c0_l_update_lh50/"
mesh_2 = pd.read_csv(os.path.join(results_folder_mesh_2, "results.csdf"), delimiter="\t", comment=None, header=0)
label_mesh_2 = r"$l/h=50$"
color_mesh_2 = pcfg.color_red
marker_mesh_2 = 'h'
linestyle_mesh_2 = '--'
markevery_mesh_2 = max(1, len(mesh_2["k_iter"]) // 20)

results_folder_mesh_3 = "../CSDF_beta/results_at1_beta_c0_l_update_lh10/"
mesh_3 = pd.read_csv(os.path.join(results_folder_mesh_3, "results.csdf"), delimiter="\t", comment=None, header=0)
label_mesh_3 = r"$l/h=10$"
color_mesh_3 = pcfg.color_blue
marker_mesh_3 = 'h'
linestyle_mesh_3 = '-'
markevery_mesh_3 = max(1, len(mesh_3["k_iter"]) // 20)

results_folder_mesh_4 = "../CSDF_beta/results_at1_beta_c0_l_update_lh5/"
mesh_4 = pd.read_csv(os.path.join(results_folder_mesh_4, "results.csdf"), delimiter="\t", comment=None, header=0)
label_mesh_4 = r"$l/h=5$"
color_mesh_4 = pcfg.color_green
marker_mesh_4 = 'h'
linestyle_mesh_4 = '-.'
markevery_mesh_4 = max(1, len(mesh_4["k_iter"]) // 20)


###############################################################################
# L2
# --
fig, energy = plt.subplots() 

energy.loglog(mesh_1["k_iter"], mesh_1["phi_phikm1_l2"],linestyle_mesh_1, color=color_mesh_1, markevery=markevery_mesh_1, label=label_mesh_1 )
energy.loglog(mesh_2["k_iter"], mesh_2["phi_phikm1_l2"],linestyle_mesh_2, color=color_mesh_2, markevery=markevery_mesh_2, label=label_mesh_2 )
energy.loglog(mesh_3["k_iter"], mesh_3["phi_phikm1_l2"],linestyle_mesh_3, color=color_mesh_3, markevery=markevery_mesh_3, label=label_mesh_3 )
energy.loglog(mesh_4["k_iter"], mesh_4["phi_phikm1_l2"],linestyle_mesh_4, color=color_mesh_4, markevery=markevery_mesh_4, label=label_mesh_4 )

energy.set_ylabel(r'$\vert\vert \phi_k - \phi_{k-1} \vert\vert_{L^2}$')
energy.set_xlabel(pcfg.label_k_iteration ) 
energy.legend()

plt.savefig(os.path.join(results_folder, "k_iter_L2_phi_norm"))


###############################################################################
# Beta
# ----
fig, energy = plt.subplots() 
energy.loglog(mesh_1["k_iter"], mesh_1["beta"],linestyle_mesh_1, color=color_mesh_1, markevery=markevery_mesh_1, label=label_mesh_1 )
energy.loglog(mesh_2["k_iter"], mesh_2["beta"],linestyle_mesh_2, color=color_mesh_2, markevery=markevery_mesh_2, label=label_mesh_2 )
energy.loglog(mesh_3["k_iter"], mesh_3["beta"],linestyle_mesh_3, color=color_mesh_3, markevery=markevery_mesh_3, label=label_mesh_3 )
energy.loglog(mesh_4["k_iter"], mesh_4["beta"],linestyle_mesh_4, color=color_mesh_4, markevery=markevery_mesh_4, label=label_mesh_4 )

# energy.plot(mesh_1["k_iter"], mesh_1["beta"],linestyle_mesh_1, color=color_mesh_1, markevery=markevery_mesh_1, label=label_mesh_1 )
# energy.plot(mesh_2["k_iter"], mesh_2["beta"],linestyle_mesh_2, color=color_mesh_2, markevery=markevery_mesh_2, label=label_mesh_2 )
# energy.plot(mesh_3["k_iter"], mesh_3["beta"],linestyle_mesh_3, color=color_mesh_3, markevery=markevery_mesh_3, label=label_mesh_3 )
# energy.plot(mesh_4["k_iter"], mesh_4["beta"],linestyle_mesh_4, color=color_mesh_4, markevery=markevery_mesh_4, label=label_mesh_4 )

energy.set_ylabel(r'$\beta$')
energy.set_xlabel(pcfg.label_k_iteration ) 
# energy.legend()

plt.savefig(os.path.join(results_folder, "k_iter_beta"))


###############################################################################
# Energy error
# ------------

fig, energy = plt.subplots()  # Create a figure for plotting energy

def relative_error(value, reference):
    return abs(value - reference) / abs(reference)

energy.loglog(mesh_1["k_iter"], mesh_1["gamma_rel_error"], linestyle_mesh_1, color=color_mesh_1, markevery=markevery_mesh_1, label=label_mesh_1)
energy.loglog(mesh_2["k_iter"], mesh_2["gamma_rel_error"], linestyle_mesh_2, color=color_mesh_2, markevery=markevery_mesh_2, label=label_mesh_2)
energy.loglog(mesh_3["k_iter"], mesh_3["gamma_rel_error"], linestyle_mesh_3, color=color_mesh_3, markevery=markevery_mesh_3, label=label_mesh_3)
energy.loglog(mesh_4["k_iter"], mesh_4["gamma_rel_error"], linestyle_mesh_4, color=color_mesh_4, markevery=markevery_mesh_4, label=label_mesh_4)

energy.set_xlabel(pcfg.label_k_iteration)
energy.set_ylabel(pcfg.relative_error) 
energy.legend()

plt.savefig(os.path.join(results_folder, "k_iter_energy_error"))


plt.show()

