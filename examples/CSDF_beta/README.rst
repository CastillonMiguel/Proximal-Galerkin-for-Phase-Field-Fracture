.. _ref_examples_csdf:

1D Bar Crack Surface Density Functional (CSDF) & Proximal Galerkin Convergence
==============================================================================

This section presents the 1D canonical bar example with a central crack evaluated under zero strain energy. It analyzes the analytical regularization solutions for the AT1 and AT2 models and examines the algorithmic convergence of the Proximal Galerkin (PG) method.

1. **Adaptive vs. Constant $\beta$ Update**: The adaptive update strategy ($\beta_k$ systematically increases) dramatically accelerates the decay of both the $L_2$ iterative difference norm $\|\phi_k - \phi_{k-1}\|_{L^2}$ and the relative energy error compared to a fixed proximity parameter ($\beta_0 = c_0 l$).
2. **Initial Parameter Sensitivity ($\beta_0$)**: Convergence performance is robust and insensitive to initial variations around the reference guess $\beta_0 \in \{0.5 c_0 l, c_0 l, 2.0 c_0 l\}$.
3. **Mesh Independence of PG Iterations**: When evaluated across varying spatial resolutions ($l/h = 100, 50, 10, 5$), the iteration count and error reduction rate of the PG algorithm remain virtually independent of the spatial mesh size.



+------------------------+-------------+-----------------+-------------------------------------------------------------+
| Script Name            | Model       | Parameter       | Reference                                                   |
+========================+=============+=================+=============================================================+
| ``c0_l_constant``      | AT1         | Constant $\beta$| :ref:`ref_examples_csdf_plot_at1_beta_constant`             |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
| ``c0_l_update``        | AT1         | Adaptive $\beta$| :ref:`ref_examples_csdf_plot_at1_beta_updated`              |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
| ``0.5c0_l_update``     | AT1         | $\beta_0=0.5c_0$| :ref:`ref_examples_csdf_plot_at1_beta_05c0_l_updated`       |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
| ``2c0_l_update``       | AT1         | $\beta_0=2.0c_0$| :ref:`ref_examples_csdf_plot_at1_beta_2c0_l_updated`        |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
| ``c0_l_update_lh50``   | AT1         | $l/h = 50$      | :ref:`ref_examples_csdf_plot_at1_beta_updated_lh50`         |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
| ``c0_l_update_lh10``   | AT1         | $l/h = 10$      | :ref:`ref_examples_csdf_plot_at1_beta_updated_lh10`         |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
| ``c0_l_update_lh5``    | AT1         | $l/h = 5$       | :ref:`ref_examples_csdf_plot_at1_beta_updated_lh5`          |
+------------------------+-------------+-----------------+-------------------------------------------------------------+
