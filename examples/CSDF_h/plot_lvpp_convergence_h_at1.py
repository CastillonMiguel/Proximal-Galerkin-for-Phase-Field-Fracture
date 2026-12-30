r"""
.. _ref_convergence_h_at1:

h-Refinement Study: AT1 Model
-----------------------------

This script performs an $h$-refinement sensitivity study for the AT1 phase-field 
fracture model on the 1D Crack Surface Density Functional (CSDF).

It evaluates the relative spatial discretization error of the computed final 
crack surface energy $\Gamma$ against the exact value as a function of the effective 
mesh density ratio $l/h$, using linear finite elements. The PG solver is run 
until full convergence is achieved to isolate the spatial FE error.
"""

###############################################################################
# Import necessary libraries
# --------------------------
import numpy as np
import matplotlib.pyplot as plt
import pyvista as pv
import dolfinx
import mpi4py
import os
import pandas as pd

# Libraries ############################################################
########################################################################
import os
import dolfinx
import dolfinx.fem.petsc
import numpy as np

###############################################################################
# Import from phasefieldx package
# -------------------------------
from phasefieldx.Element.Phase_Field.Input import Input
from phasefieldx.Boundary.boundary_conditions import bc_phi, get_ds_bound_from_marker
from phasefieldx.PostProcessing.ReferenceResult import AllResults
from phasefieldx.Element.Phase_Field.solver.solver_pg import solve

###############################################################################
# Parameters definition
# ---------------------
# First, we define an input class, which contains all the parameters needed for the setup 
# and results of the simulation.
#
# The first term, $l$, specifies the length scale parameter for the problem, with $l = 4.0$.
#
# The next two options, `save_solution_xdmf` and `save_solution_vtu`, determine the file format 
# used to save the phase-field results (.xdmf or .vtu), which can then be visualized using 
# tools like ParaView or pvista. Both parameters are boolean values (`True` or `False`). 
# In this case, we set `save_solution_vtu=True` to save the phase-field results in .vtu format.
#
# Lastly, `results_folder_name` specifies the name of the folder where all results 
# and log information will be saved. If the folder does not exist, `phasefieldx` will create it. 
# However, if the folder already exists, any previous data in it will be removed, and a new 
# empty folder will be created in its place.
#



def run_simulations(i, div, l, a, combo_folder_name):

    Data = Input(l,
                 save_solution_xdmf=False,
                 save_solution_vtu=True,
                 results_folder_name=os.path.join(combo_folder_name, str(i)))

    ###############################################################################
    # Mesh Definition
    # ---------------
    divx = div
    lx = a
    msh = dolfinx.mesh.create_interval(
            mpi4py.MPI.COMM_WORLD,
            divx,
            np.array([0.0, lx])
        )

    ###############################################################################
    # Function Space Definition
    # -------------------------
    degree = 1
    V_phi = dolfinx.fem.functionspace(msh, ("Lagrange", degree))
    V_psi = dolfinx.fem.functionspace(msh, ("Lagrange", degree))
    V_gradient_phi = dolfinx.fem.functionspace(msh, ("Lagrange", degree, (msh.geometry.dim, )))


    ###############################################################################
    # Left Boundary Identification
    # ----------------------------
    # This function identifies points on the left side of the domain where the boundary 
    # condition will be applied. Specifically, it returns `True` for points where `x=0`,
    # and `False` otherwise. This allows us to selectively apply boundary conditions 
    # only to this part of the mesh.
    def left(x):
        return np.equal(x[0], 0)

    # %%
    # `fdim` represents the dimension of the boundary facets on the mesh, which is one 
    # less than the mesh's overall dimensionality (`msh.topology.dim`). For example, 
    # if the mesh is 2D, `fdim` will be 1, representing 1D boundary edges.
    fdim = msh.topology.dim - 1

    # %%
    # Using the `left` function, we locate the facets on the left side of the mesh 
    # where `x=0`. The `locate_entities_boundary` function returns an array of facet 
    # indices that represent the identified boundary entities.
    left_facet_marker = dolfinx.mesh.locate_entities_boundary(msh, fdim, left)

    # %%
    # `get_ds_bound_from_marker` is a function that generates a measure for integrating 
    # boundary conditions specifically on the facets identified by `left_facet_marker`. 
    # This measure is assigned to `ds_left` and will be used for applying boundary 
    # conditions on the left side.
    ds_left = get_ds_bound_from_marker(left_facet_marker, msh, fdim)

    # %%
    # `ds_list` is an array that stores boundary condition measures and associated 
    # names for each boundary to facilitate result-saving processes. Each entry in 
    # `ds_list` is an array in the form `[ds_, "name"]`, where `ds_` is the boundary 
    # condition measure, and `"name"` is a label for saving purposes. Here, `ds_left` 
    # is labeled as `"left"` for clarity when saving results.
    ds_list = np.array([
                       [ds_left, "left"],
                        ])

    ###############################################################################
    # Boundary Condition Setup for Scalar Field $\phi$
    # ------------------------------------------------
    # We define and apply a Dirichlet boundary condition for the scalar field $\phi$
    # on the left side of the mesh, setting $phi = 1$ on this boundary. This setup is 
    # for a simple, static linear problem, meaning the boundary conditions and loading 
    # are constant and do not change throughout the simulation.
    #
    # - `bc_phi` is a function that creates a Dirichlet boundary condition on a specified 
    #   facet of the mesh for the scalar field $\phi$.
    # - `bcs_list_phi` is a list that stores all the boundary conditions for $\phi$, 
    #   facilitating easy management and extension of conditions if needed.
    # - `update_boundary_conditions` and `update_loading` are set to `None` as they are 
    #   unused in this static case with constant boundary conditions and loading.
    bc_left = bc_phi(left_facet_marker, V_phi, fdim, value=1.0)
    bcs_list_phi = [bc_left]
    update_boundary_conditions = None
    update_loading = None


    ###############################################################################
    # Solver
    # ------
    final_time = 1
    dt = 1.0
    CASE = 'AT1'
    c0 = 3.0/8.0
    alpha0 = c0*Data.l
    solve(Data,
        msh,
        final_time,
        V_phi,
        V_psi,
        bcs_list_phi,
        update_boundary_conditions=update_boundary_conditions,
        update_loading=update_loading,
        dt=1.0,
        path=None,
        bcs_list_phi_names=None,
        quadrature_degree=3,
        case=CASE,
        bound_type="Upper_Lower",
        irreversibility=False,
        beta0=alpha0,
        V_gradient_Φ=V_gradient_phi)


results_folder = "results_lvpp_convergence_h_at1"
if not os.path.exists(results_folder):
    os.makedirs(results_folder)

dl = 0.01
a = 1.0
l = 0.1
div = np.arange(1, 50, 1)

run_simulation = False

if run_simulation:
    for i in range(0, len(div)):
        run_simulations(i, div[i], l, a, results_folder)

    ###############################################################################
    # Load results
    gamma = np.zeros(len(div))
    gamma_phi = np.zeros(len(div))
    gamma_gradphi= np.zeros(len(div))
    k_iter = np.zeros(len(div))
    alpha_k= np.zeros(len(div))

    for i in range(0,len(div)):
        simulation_folder = os.path.join(results_folder,str(i))
        S = AllResults(simulation_folder)
        convergence_results = pd.read_csv(
            os.path.join(simulation_folder, "phasefieldx.conv"),
            delimiter="\t",
            header=0
        )

        gamma[i] = 2*S.energy_files["total.energy"]["gamma"][0]
        gamma_phi[i] = 2*S.energy_files["total.energy"]["gamma_phi"][0]
        gamma_gradphi[i] = 2*S.energy_files["total.energy"]["gamma_gradphi"][0]
        k_iter[i] = convergence_results["k_iter"][0]
        alpha_k[i] = convergence_results["beta"][0]
    # Combine the arrays into a 2D array with 2 columns
    h = a/div
    h_div_l = h/l
    l_div_h = l/h
    header = ["div", "gamma", "gamma_phi", "gamma_gradphi", "h", "h_div_l", "l_div_h", "k_iter", "alpha"]
    data_save = np.column_stack((div, gamma, gamma_phi, gamma_gradphi, h, h_div_l, l_div_h, k_iter, alpha_k))
    save_path = os.path.join(results_folder, "energy.num_crack_surface")
    np.savetxt(save_path, data_save, fmt="%.6e", delimiter="\t", header="\t".join(header), comments="")


###############################################################################
# Load results 
# ------------
solution = pd.read_csv(os.path.join(results_folder, "energy.num_crack_surface"), delimiter="\t", comment="#", header=0)

###############################################################################
# Figure 
# ------
fig, figure_0 = plt.subplots()  

figure_0.loglog(solution["l_div_h"], abs(solution["gamma"]-1.0)/1.0, 'k-', label=r'$\Gamma$')  
figure_0.set_xlabel('l/h')  
figure_0.set_ylabel('Energy')  
figure_0.grid(color='k', linestyle='-', linewidth=0.3)
figure_0.legend()

###############################################################################
# Figure 
# ------
fig, figure_0 = plt.subplots()  

figure_0.semilogx(solution["l_div_h"], solution["k_iter"], 'r.')  
figure_0.set_xlabel('l/h')  
figure_0.set_ylabel('k iter')  
figure_0.grid(color='k', linestyle='-', linewidth=0.3)


###############################################################################
# Figure 
# ------
fig, figure_0 = plt.subplots()  

figure_0.semilogx(solution["l_div_h"], solution["alpha"], 'r.')  

figure_0.set_xlabel('l/h')  
figure_0.set_ylabel('alpha')  
figure_0.grid(color='k', linestyle='-', linewidth=0.3)

plt.show()
