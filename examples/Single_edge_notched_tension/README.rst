Single edge notched tension
---------------------------

A well-known benchmark simulation in fracture mechanics is performed following :footcite:t:`phase_field_Miehe2010`. This simulation considers an anisotropic phase-field formulation with spectral energy decomposition under uniaxial tension.

Problem Description & Setup
~~~~~~~~~~~~~~~~~~~~~~~~~~~
The specimen consists of a square domain of width :math:`2W = 1.0\,\text{mm}` and height :math:`2W = 1.0\,\text{mm}`, containing a horizontal notch of length :math:`a = 0.5\,\text{mm}` extending from the center of the left edge. The bottom edge is fully constrained in all directions, while a prescribed vertical displacement is applied at the top edge in loading increments of :math:`\Delta u = 10^{-4}\,\text{mm}`.

.. code-block::

   #           u/\/\/\/\/\/\       
   #            ||||||||||||  
   #            *----------*  
   #            |          | 
   #            | a=0.5    |
   #            |---       |
   #            |          |
   #            |          | 
   #            *----------*
   #            /_\/_\/_\/_\       
   #     |Y    /////////////
   #     |
   #      ---X
   #  Z /

Material Properties & Discretization
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
The material parameters are summarized in Table :ref:`Properties <table_properties_label>`. Young's modulus :math:`E` and Poisson's ratio :math:`\nu` can also be expressed via Lamé parameters: :math:`\lambda = \frac{E\nu}{(1+\nu)(1-2\nu)}` and :math:`\mu = \frac{E}{2(1+\nu)}`.

The domain is discretized using linear quadrilateral elements, with local mesh refinement in the expected crack propagation region (:math:`h = 0.002\,\text{mm}`), giving a resolution ratio of :math:`l/h = 7.5`.

.. _table_properties_label:

+----+---------+--------+
|    | VALUE   | UNITS  |
+====+=========+========+
| E  | 210     | kN/mm2 |
+----+---------+--------+
| nu | 0.3     | [-]    |
+----+---------+--------+
| Gc | 0.0027  | kN/mm  |
+----+---------+--------+
| l  | 0.015   | mm     |
+----+---------+--------+


Simulation Results
~~~~~~~~~~~~~~~~~~
The simulation is performed using the phase-field method with AT1 and AT2 models, comparing PG and Penalty methods:

+-----------+-------------------------------------------------------------+------------------------------------------------------------+
| Model     | PG                                                          | Penalty                                                    |
+===========+=============================================================+============================================================+
| AT1       | :ref:`ref_single_edge_notched_tension_pg_at1`               | :ref:`ref_single_edge_notched_tension_penalty_at1`         |
+-----------+-------------------------------------------------------------+------------------------------------------------------------+
| AT2       | :ref:`ref_single_edge_notched_tension_pg_at2`               | :ref:`ref_single_edge_notched_tension_penalty_at2`         |
+-----------+-------------------------------------------------------------+------------------------------------------------------------+

.. footbibliography::
