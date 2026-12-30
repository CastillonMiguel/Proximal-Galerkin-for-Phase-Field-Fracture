Mapping: Phase-Field and Latent Variable
----------------------------------------

This section illustrates the non-linear mapping transformation between the bounded physical phase-field variable $\phi$ and the unconstrained latent variable $\xi$.

The mapping maps the physical interval $[\phi_\text{min}, \phi_\text{max}]$ to the unconstrained real line $(-\infty, +\infty)$:

.. math::

    \xi = \ln \left(\frac{\phi - \phi_\text{min}}{\phi_\text{max} - \phi}\right)

It demonstrates two core cases:

* **Baseline Interval Constraint Handling** ($\phi_\text{min} = 0.0$): Standard mapping for $\phi \in [0, 1]$, with vertical asymptotes at $\phi = 0$ and $\phi = 1$.
* **Damage Irreversibility** ($\phi_\text{min} = \phi_\text{prev}$): Dynamically updating the lower bound to the previous converged history state $\phi_\text{prev}$ shifts the left asymptote to $\phi = \phi_\text{prev}$, automatically enforcing $\phi \ge \phi_\text{prev}$ without explicit inequality constraints.
