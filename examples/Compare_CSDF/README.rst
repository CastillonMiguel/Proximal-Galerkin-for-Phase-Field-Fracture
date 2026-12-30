.. _ref_examples_csdf_compare_convergence:

Comparison Studies: Crack Surface Density Functional & PG Convergence
======================================================================

This directory collects comparative analysis scripts for the 1D Crack Surface Density Functional (CSDF). It evaluates the convergence properties of the Proximal Galerkin (PG) algorithm and spatial finite element discretization errors.

Overview of Comparison Studies
------------------------------
1. **Adaptive vs. Constant Proximity Parameter ($\beta$)**:
   Compares the iteration convergence rate and energy error decay between a constant proximity parameter ($\beta_0 = c_0 l$) and the adaptive update strategy ($\beta_k$ systematically increased). The adaptive scheme leads to a rapid, superior collapse of the iterative $L_2$-norm difference $\|\phi_k - \phi_{k-1}\|_{L^2}$ and energy error.

2. **Mesh Independence of PG Iterations**:
   Evaluates the PG iterative error norm across varying mesh densities ($l/h = 100, 50, 10, 5$). Demonstrates that the algorithmic convergence rate of the PG solver is virtually independent of spatial mesh refinement.

3. **Sensitivity to Initial Proximity Parameter ($\beta_0$)**:
   Tests the robustness of the adaptive PG scheme against different initial proximity parameters ($\beta_0 = 0.5 c_0 l$, $c_0 l$, and $2.0 c_0 l$), confirming that convergence behavior is stable and insensitive to initial parameter variations.

4. **Spatial FE $h$-Refinement Error**:
   Compares the pure spatial finite element discretization error in the computed crack surface energy $\Gamma$ as a function of effective mesh density ratio $l/h$ for linear FE elements (AT1 vs. AT2 models).

Comparison Scripts in this Directory
------------------------------------

+-------------------------------------+-------------------------------------------------------------+------------------------------------------------------------+
| Study Topic                         | Script Name                                                 | Reference                                                  |
+=====================================+=============================================================+============================================================+
| Constant vs. Adaptive $\beta$       | ``plot_compare_PG_AT1.py``                                  | :ref:`ref_Compare_Crack_Surface_Convergence_at1_beta`      |
+-------------------------------------+-------------------------------------------------------------+------------------------------------------------------------+
| Mesh Independence ($l/h$)           | ``plot_compare_PG_AT1_meshN.py``                            | :ref:`ref_Compare_Crack_Surface_Convergence_at1_meshN`     |
+-------------------------------------+-------------------------------------------------------------+------------------------------------------------------------+
| Sensitivity to $\beta_0$            | ``plot_compare_PG_AT1_sensitivity.py``                      | :ref:`ref_Compare_Crack_Surface_Convergence_at1_sens`      |
+-------------------------------------+-------------------------------------------------------------+------------------------------------------------------------+
| Spatial $h$-Refinement (AT1 vs AT2) | ``plot_compare_h_refinement.py``                            | :ref:`ref_Compare_Crack_Surface_Convergence_hrefinement`   |
+-------------------------------------+-------------------------------------------------------------+------------------------------------------------------------+

