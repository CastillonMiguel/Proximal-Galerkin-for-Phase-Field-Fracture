r"""
.. _ref_Compare_Crack_Surface_Convergence_hrefinement:

h-Refinement Comparison: AT1 vs. AT2
====================================

This script compares the relative spatial discretization error of the computed 
crack surface energy $\Gamma$ as a function of mesh density ratio $l/h$ for 
both AT1 and AT2 phase-field models using linear finite elements.

+-------------------------------+-------+-------------------+-------------------------------+
| Script Name                   | Model | Parameter         | Reference                     |
+===============================+=======+===================+===============================+
| ``convergence_h_at1``         | AT1   | Spatial FE $l/h$  | :ref:`ref_convergence_h_at1`  |
+-------------------------------+-------+-------------------+-------------------------------+
| ``convergence_h_at2``         | AT2   | Spatial FE $l/h$  | :ref:`ref_convergence_h_at2`  |
+-------------------------------+-------+-------------------+-------------------------------+

Consistent with theoretical expectations, a resolution of $l/h \approx 2$ 
achieves a relative spatial discretization error around 1% for both models.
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

results_folder = "results_compare_h_refinement"
if not os.path.exists(results_folder):
    os.makedirs(results_folder)


###############################################################################
# Convergence
# -----------
l = 0.1

label_at1 = r"AT1" 
color_at1 = pcfg.color_black
marker_at1 = 'x'
linestyle_at1 = '-'

gamma_t_l, gamma_phi_t_l, gamma_gradphi_t_l = 1.0, 0.5, 0.5
results_folder_at1_linear = "../CSDF_h/results_lvpp_convergence_h_at1"
linear_at1 = pd.read_csv(os.path.join(results_folder_at1_linear, "energy.num_crack_surface"), delimiter="\t", comment="#", header=0)

markevery_linear_at1 = max(1, len(linear_at1["div"]) // 20)

label_at2 = r"AT2" 
marker_at2 = 'h'
linestyle_at2 = '--'
color_at2 = pcfg.color_red
gamma_t_l, gamma_phi_t_l, gamma_gradphi_t_l = 1.0, 0.5, 0.5
results_folder_at2_linear = "../CSDF_h/results_lvpp_convergence_h_at2"
linear_at2 = pd.read_csv(os.path.join(results_folder_at2_linear, "energy.num_crack_surface"), delimiter="\t", comment="#", header=0)

markevery_linear_at2 = max(1, len(linear_at2["div"]) // 20)

def relative_error(value, reference):
    return abs(value - reference) / abs(reference)



###############################################################################
# Gamma error
# -------------------
fig, energy = plt.subplots() 

energy.semilogx(linear_at1["l_div_h"], linear_at1["k_iter"],'-', color=color_at1, label=label_at1)
energy.semilogx(linear_at2["l_div_h"], linear_at2["k_iter"],'-', color=color_at2, label=label_at2)

energy.set_xlabel(pcfg.length_l_div_h)
energy.set_ylabel(pcfg.label_k_iteration) 
energy.legend()

###############################################################################
# Gamma error
# -------------------
# fig, energy = plt.subplots(figsize=(11.69, 5.85)) 
fig, energy = plt.subplots() 

energy.loglog(linear_at2["l_div_h"], relative_error(linear_at2["gamma"], gamma_t_l),color=color_at2,linestyle=linestyle_at2, label=label_at2)
energy.loglog(linear_at1["l_div_h"], relative_error(linear_at1["gamma"], gamma_t_l),color=color_at1,linestyle=linestyle_at1, label=label_at1)

energy.axhline(1/100, color='grey', linestyle='-.', linewidth=1, label='$1\%$ error')

energy.set_xlabel(pcfg.length_l_div_h)
energy.set_ylabel(pcfg.relative_error) 
energy.legend()

plt.show()
