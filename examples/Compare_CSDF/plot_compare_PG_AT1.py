r"""
.. _ref_Compare_Crack_Surface_Convergence_at1_beta:

PG Convergence Comparison: Constant vs. Adaptive Proximity Parameter ($\beta$)
==============================================================================

This script compares the convergence rate of the Proximal Galerkin (PG) method for 
the AT1 model using a constant proximity parameter ($\beta_0 = c_0 l$) versus the 
adaptive update strategy ($\beta_k$ updated dynamically) on a fine mesh ($l/h = 100$).

+--------------------+-------+-------------------+--------------------------------------------------+
| Script Name        | Model | Parameter         | Reference                                        |
+====================+=======+===================+==================================================+
| ``c0_l_constant``  | AT1   | Constant $\beta$  | :ref:`ref_examples_csdf_plot_at1_beta_constant`  |
+--------------------+-------+-------------------+--------------------------------------------------+
| ``c0_l_update``    | AT1   | Adaptive $\beta$  | :ref:`ref_examples_csdf_plot_at1_beta_updated`   |
+--------------------+-------+-------------------+--------------------------------------------------+

The adaptive update strategy significantly accelerates both the $L_2$-norm decay 
$\|\phi_k - \phi_{k-1}\|_{L^2}$ and the relative energy error collapse.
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

results_folder = "results_compare_PG_AT1"
if not os.path.exists(results_folder):
    os.makedirs(results_folder)


###############################################################################
# Convergence
# -----------
l = 0.1

results_folder_constant_beta = "../CSDF_beta/results_at1_beta_c0_l_constant"
constant_beta = pd.read_csv(os.path.join(results_folder_constant_beta, "results.csdf"), delimiter="\t", comment=None, header=0)
label_constant_beta = r"Constant $\beta$" 
color_constant_beta = pcfg.color_black
marker_constant_beta = 'x'
linestyle_constant = '--'
markevery_constant_beta = max(1, len(constant_beta["k_iter"]) // 20)


results_folder_updated_beta = "../CSDF_beta/results_at1_beta_c0_l_update/"
updated_beta = pd.read_csv(os.path.join(results_folder_updated_beta, "results.csdf"), delimiter="\t", comment=None, header=0)
label_updated_beta = r"Updated $\beta$"
color_updated_beta = pcfg.color_red
marker_updated_beta = 'h'
linestyle_updated = '-'
markevery_updated_beta = max(1, len(updated_beta["k_iter"]) // 20)


###############################################################################
# L2
# --
fig, energy = plt.subplots() 

energy.loglog(constant_beta["k_iter"], constant_beta["phi_phikm1_l2"],linestyle_constant, color=color_constant_beta, markevery=markevery_constant_beta, label=label_constant_beta)
energy.loglog(updated_beta["k_iter"], updated_beta["phi_phikm1_l2"],linestyle_updated, color=color_updated_beta, markevery=markevery_updated_beta, label=label_updated_beta )

# energy.set_ylabel(r'$\| \phi^* - \phi_h^k \|_{L^2}^2$')
energy.set_ylabel(r'$\vert\vert \phi_k - \phi_{k-1} \vert\vert_{L^2}$')
energy.set_xlabel(pcfg.label_k_iteration ) 
energy.legend()

plt.savefig(os.path.join(results_folder, "k_iter_L2_phi_norm"))


###############################################################################
# Beta
# ----
fig, energy = plt.subplots() 
energy.loglog(constant_beta["k_iter"], constant_beta["beta"],linestyle_constant, color=color_constant_beta, markevery=markevery_constant_beta, label=label_constant_beta)
energy.loglog(updated_beta["k_iter"], updated_beta["beta"],linestyle_updated, color=color_updated_beta, markevery=markevery_updated_beta, label=label_updated_beta )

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

energy.loglog(constant_beta["k_iter"], constant_beta["gamma_rel_error"], linestyle_constant, color=color_constant_beta, markevery=markevery_constant_beta, label=label_constant_beta)
energy.loglog(updated_beta["k_iter"], updated_beta["gamma_rel_error"], linestyle_updated, color=color_updated_beta, markevery=markevery_updated_beta, label=label_updated_beta)

energy.set_xlabel(pcfg.label_k_iteration)
energy.set_ylabel(pcfg.relative_error) 
energy.legend()

plt.savefig(os.path.join(results_folder, "k_iter_energy_error"))


plt.show()

