r"""
.. _ref_miehe_operator_splits:

C. Miehe: Operator Splits
-------------------------

A phase ﬁeld model for rate-independent crack propagation: Robust algorithmic implementation based on operator splits

This script reproduces key figures from the papers :footcite:t:`phase_field_Miehe2010`.

.. footbibliography::

"""

###############################################################################
# Import required libraries
# -------------------------
# Import standard libraries for numerical operations and plotting, and set up the
# project-specific plotting style and configuration.
import numpy as np
import matplotlib.pyplot as plt
import sys
import os

# Add the parent directory to the system path to allow imports from the project root.
sys.path.insert(0, os.path.abspath('../../'))
plt.style.use('../../graph.mplstyle')
import plot_config as pcfg


###############################################################################
# Define plot labels and styles
# -----------------------------
# Standardize the labels and visual styles for different data sources to ensure
# consistency across all plots.
tension_l_0_015 = np.loadtxt("Miehe_Operator_Splits/fig7a_tension_l_0_0015mm.txt")
tension_l_0_0075 = np.loadtxt("Miehe_Operator_Splits/fig7b_tension_l_0_00075mm.txt")

shear_l_0_015 = np.loadtxt("Miehe_Operator_Splits/fig9a_shear_l_0_0015mm.txt")
shear_l_0_0075 = np.loadtxt("Miehe_Operator_Splits/fig9b_shear_l_0_00075mm.txt")

###############################################################################
# Figure 7a: Tension Test Results l = 0.015 mm
# --------------------------------------------
fig, ax0 = plt.subplots()

ax0.plot(tension_l_0_015[:, 0], tension_l_0_015[:, 1], 'r')

ax0.set_xlabel("dispacement u (mm)")
ax0.set_ylabel("load F (kN)")
ax0.legend()


###############################################################################
# Figure 7b: Tension Test Results l = 0.0075 mm
# ---------------------------------------------
fig, ax0 = plt.subplots()

ax0.plot(tension_l_0_015[:, 0], tension_l_0_015[:, 1], 'b')

ax0.set_xlabel("dispacement u (mm)")
ax0.set_ylabel("load F (kN)")
ax0.legend()


###############################################################################
# Figure 9a: Shear Test Results l = 0.015 mm
# --------------------------------------------
fig, ax0 = plt.subplots()

ax0.plot(shear_l_0_015[:, 0], shear_l_0_015[:, 1], 'r')
ax0.set_xlabel("dispacement u (mm)")
ax0.set_ylabel("load F (kN)")
ax0.legend()


###############################################################################
# Figure 9b: Shear Test Results l = 0.0075 mm
# ---------------------------------------------
fig, ax0 = plt.subplots()

ax0.plot(shear_l_0_0075[:, 0], shear_l_0_0075[:, 1], 'b')
ax0.set_xlabel("dispacement u (mm)")
ax0.set_ylabel("load F (kN)")
ax0.legend()


plt.show()
