.. raw:: html

    <style type="text/css">
        .big-font {font-size: var(--pst-font-size-h2); color: var(--pst-color-primary)}
    </style>


.. .. line-break::

.. rst-class:: font-weight-bold big-font

        Proximal Galerkin for Phase Field Fracture


.. raw:: html

    <div style="text-align: center; margin: 24px 0;">
        <img src="_static/logo_name.png"
             alt="Logo"
             style="max-width: 800px; width: 100%; height: auto;">
    </div>

The phase-field method has emerged as a powerful tool for simulating fracture mechanics, yet it presents significant numerical challenges, particularly regarding the enforcement of physical constraints such as irreversibility and boundedness of the phase-field variable. This work proposes the proximal Galerkin (PG) methodology as a robust and efficient framework for solving phase-field fracture problems. By reformulating the inequality-constrained optimization problem into a sequence of saddle-point problems involving latent variables, the PG method rigorously enforces the physical bounds of the phase-field variable and naturally handles the irreversibility condition. This approach is directly applicable to both static and dynamic phase-field fracture problems. The numerical results demonstrate that the PG framework accurately reproduces theoretical predictions and experimental observations, while offering a unified, mathematically consistent treatment of the constraints inherent to phase-field fracture modeling.

.. highlights::

    - The Proximal Galerkin (PG) method is introduced for phase-field fracture problems.
    - Irreversibility and bounds on the phase-field variable are satisfied at the PDE level.
    - PG avoids the need for specialized techniques at the discrete level.
    - Static and dynamic fracture problems are solved for different regularization models.

This repository is designed to ensure complete reproducibility of the results by providing all simulation data, parameter sets, meshes, and detailed numerical configurations.

.. code:: latex

    @misc{castillón2026proximalgalerkinphasefield,
        title={Proximal Galerkin for Phase Field Fracture}, 
        author={Miguel Castillón and Biswajit Khara and Jørgen S. Dokken and Thomas M. Surowiec and Brendan Keith and Yuri Bazilevs},
        year={2026},
        eprint={2604.26210},
        archivePrefix={arXiv},
        primaryClass={math.NA},
        url={https://arxiv.org/abs/2604.26210}, 
    }

All the files are provided in the following `GitHub Repository <https://github.com/CastillonMiguel/Proximal-Galerkin-for-Phase-Field-Fracture>`_

.. note::

   The simulations, examples, and results presented in this paper and the
   associated repository should be reproduced using **PhaseFieldX v0.5.0**,
   corresponding to the archived release available at
   `https://zenodo.org/records/25789309 <https://zenodo.org/records/25789309>`_.

Since the simulations were conducted using the open-source **PhaseFieldX** :footcite:t:`code_phasefieldx` library, the implementation details of the models can be found in the **PhaseFieldX** documentation and source code.

- GitHub Repository: `https://github.com/CastillonMiguel/phasefieldx <https://github.com/CastillonMiguel/phasefieldx>`_
- Documentation: `https://phasefieldx.readthedocs.io <https://phasefieldx.readthedocs.io>`_
- Paper: `https://doi.org/10.21105/joss.07307 <https://doi.org/10.21105/joss.07307>`_

The **PhaseFieldX** project is designed to simulate and analyze material behavior using phase-field models, which provide a continuous approximation of interfaces, phase boundaries, and discontinuities such as cracks. Leveraging the robust capabilities of *FEniCSx*, a renowned finite element framework for solving partial differential equations, this project facilitates efficient and precise numerical simulations. It supports a wide range of applications, including phase-field fracture, solidification, and other complex material phenomena, making it an invaluable resource for researchers and engineers in materials science.

.. image:: _static/logo_phasefieldx.png
   :width: 600px
   :align: center

.. footbibliography::

.. toctree::

   indications/index
   auto_examples/index
   references/index
   related/index
