Proximal Galerkin for Phase Field Fracture
==========================================

.. image:: https://raw.githubusercontent.com/CastillonMiguel/Proximal-Galerkin-for-Phase-Field-Fracture/main/docs/source/_static/logo_name.png
   :target: https://ProximalGalerkinForPhaseFieldFracture.readthedocs.io/en/latest/
   :alt: Proximal Galerkin for Phase Field Fracture

.. image:: https://readthedocs.org/projects/ProximalGalerkinForPhaseFieldFracture/badge/?version=latest
    :target: https://ProximalGalerkinForPhaseFieldFracture.readthedocs.io/en/latest/
    :alt: Documentation Status

Repository code
---------------
The code in this repository is the same version used for the paper `https://arxiv.org/abs/2604.26210 <https://arxiv.org/abs/2604.26210>`_. For a more visual and faster experience we recommend using the generated documentation, which provides interactive views and graphs: `Documentation and interactive views <https://proximalgalerkinforphasefieldfracture.readthedocs.io/en/latest/>`_.

.. highlights::

   The simulations, examples, and results presented in this paper and the
   associated repository should be reproduced using **PhaseFieldX v0.5.0**,
   corresponding to the archived release available at
   `https://zenodo.org/records/25789309 <https://zenodo.org/records/25789309>`_.


Overview
--------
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

PhaseFieldX
-----------
Not all simulations in this work were performed with PhaseFieldX; some were
also performed with MFEM. Here, only the simulations performed with
PhaseFieldX are presented. Implementation details, examples, and the API
documentation can be found at:

- Project repository: `PhaseFieldX on GitHub <https://github.com/CastillonMiguel/phasefieldx>`_
- Documentation: `PhaseFieldX documentation <https://phasefieldx.readthedocs.io>`_
- Software paper (JOSS): `Castillón et al., JOSS (doi:10.21105/joss.07307) <https://doi.org/10.21105/joss.07307>`_

See the repository examples and the documentation for instructions to reproduce the simulations and to inspect the model implementations.