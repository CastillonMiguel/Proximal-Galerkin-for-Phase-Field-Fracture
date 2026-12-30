.. _ref_examples_simulations_mesh_size:

Mesh Size Refinement Study: Crack Surface Density Functional
============================================================

Accurate phase-field representation relies on sufficient spatial mesh resolution to resolve the diffuse crack interface. This section presents an $h$-refinement study evaluating the convergence of the computed crack surface energy $\Gamma$ as a function of the mesh resolution ratio $l/h$.

Problem Setup & Symmetry
------------------------
Due to symmetry, only the right half of the 1D domain $[0, a]$ is discretized using linear finite elements. A Dirichlet boundary condition $\phi = 1$ is applied at $x = 0$ (crack location):

.. code-block::

   #
   #         x=0
   #  phi= 1 *------------------------*  x=a (lx)
   #
   #         |<---------- lx --------->|
   #     |Y
   #     |
   #     *---X

Spatial Discretization vs. Algorithmic Error
--------------------------------------------
* **Resolution Requirements**: Established literature recommends a minimum ratio of $l/h > 2$ to resolve the regularization profile for both AT1 and AT2 models when using linear elements.
* **Pure Spatial Error**: In this study, PG solver iterations are conducted until full convergence tolerance is met. The residual error evaluated here represents purely spatial FE discretization error rather than solver iteration error.
* **Key Finding**: Consistent with theoretical expectations, a resolution of $l/h \approx 2$ yields a total relative crack surface energy error of approximately $1\%$ for both AT1 and AT2 models.

Files in this Directory
-----------------------
* ``plot_lvpp_convergence_h_at1.py``: Performs $h$-refinement simulations for the AT1 model across mesh densities $l/h$.
* ``plot_lvpp_convergence_h_at2.py``: Performs $h$-refinement simulations for the AT2 model across mesh densities $l/h$.
