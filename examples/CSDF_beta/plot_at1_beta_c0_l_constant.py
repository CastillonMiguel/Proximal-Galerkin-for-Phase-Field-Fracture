r"""
.. _ref_examples_csdf_plot_at1_beta_constant:

AT1 CSDF: Constant Proximity Parameter ($\beta_0 = c_0 l$, $l/h = 100$)
=======================================================================

1D bar crack surface density functional simulation for the AT1 model using a constant proximity parameter $\beta = c_0 l$ on a fine mesh ($l/h = 100$).
"""

import sys
sys.path.append("../../src/code")

# Libraries ############################################################
########################################################################
import os
import dolfinx
import dolfinx.fem.petsc
import numpy as np
import mpi4py
import basix

###############################################################################
# Import from phasefieldx package
# -------------------------------
from phasefieldx.Element.Phase_Field.Input import Input
from phasefieldx.Element.Phase_Field.solver.solver_pg import solve
from phasefieldx.Boundary.boundary_conditions import bc_phi, get_ds_bound_from_marker

Data = Input(l = 0.1,
             save_solution_xdmf=False,
             save_solution_vtu=True,
             results_folder_name="results_at1_beta_c0_l_constant")

###############################################################################
# Mesh Definition
# ---------------
divx = 1000
lx = 1.0
msh = dolfinx.mesh.create_interval(
        mpi4py.MPI.COMM_WORLD,
        divx,
        np.array([0.0, lx])
    )

h = lx/divx


###############################################################################
# Boundary Identification
# -----------------------
def bottom_boundary(x):
    return np.isclose(x[0], 0.0)

fdim = msh.topology.dim - 1 # Dimension of the mesh facets


bottom_facet_marker = dolfinx.mesh.locate_entities_boundary(msh,  fdim, bottom_boundary)

ds_bound = None

###############################################################################
# Function Space Definition
# -------------------------
element_degree = 1
quadrature_degree = 5

V_phi = dolfinx.fem.functionspace(msh, ("Lagrange", element_degree))
V_psi = dolfinx.fem.functionspace(msh, ("Lagrange", element_degree))
V_gradient_phi = dolfinx.fem.functionspace(msh, ("Lagrange", element_degree, (msh.geometry.dim, )))
V_gradient_phi_quadrature = dolfinx.fem.functionspace(msh, ("DG", quadrature_degree, (msh.geometry.dim, )))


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
beta0= (c0*Data.l)
print(f"beta0 = {beta0}")
# solve(Data,
#       msh,
#       final_time,
#       V_phi,
#       V_psi,
#       bcs_list_phi,
#       update_boundary_conditions=None,
#       update_loading=None,
#       dt=1.0,
#       path=None,
#       bcs_list_phi_names=None,
#       quadrature_degree=quadrature_degree,
#       case=CASE,
#       bound_type="Upper_Lower",
#       irreversibility=False,
#       beta0=beta0,
#       V_gradient_Φ=V_gradient_phi,
#       V_gradient_Φ_quadrature=V_gradient_phi_quadrature,
#       update_beta=False,
#       save_t0_pg_iter=True)

# ###############################################################################
# # Import necessary libraries
# # --------------------------
# import numpy as np
# import matplotlib.pyplot as plt
# from phasefieldx.PostProcessing.ReferenceResult import AllResults
# import pyvista as pv

# import sys
# import glob

# sys.path.insert(0, os.path.abspath('../../'))
# plt.style.use('../../graph.mplstyle') 
# import plot_config as pcfg
# import pandas as pd
# ###############################################################################
# # Load results
# # ------------
# # Once the simulation finishes, the results are loaded from the results folder.
# # The AllResults class takes the folder path as an argument and stores all
# # the results, including logs, energy, convergence, and DOF files.
# # Note that it is possible to load results from other results folders to compare results.
# # It is also possible to define a custom label and color to automate plot labels.
# S = AllResults(Data.results_folder_name+"/t0_pg_iter")
# S.set_label('LVPP')
# S.set_color('b')
# beta = S.convergence_files['phasefieldx.conv']["beta"]
# steps = S.energy_files['total.energy']["#step"]

# # ###############################################################################
# # # Plot: phase-field $\phi$
# # # ------------------------
# # # The phase-field result saved in the .vtu files is shown for all time steps.
# # # For this, all files are loaded using PyVista.


# # # Find all .vtu files for each time step
# # vtu_files = sorted(
# #     glob.glob(os.path.join(Data.results_folder_name, "paraview-solutions_vtu", "phasefieldx_p0_*.vtu"))
# # )

# # # Load all files into a list
# # file_vtu_list = [pv.read(f) for f in vtu_files]

# # # Try to load all quadrature files if they exist
# # vtu_quadrature_files = sorted(
# #     glob.glob(os.path.join(Data.results_folder_name, "paraview-solutions_vtu_quadrature", "phasefieldx_p0_*.vtu"))
# # )
# # file_vtu_phi_quadrature_list = [pv.read(f) for f in vtu_quadrature_files] if vtu_quadrature_files else []

# # # # Plot the last time step as an example
# # # if file_vtu_list:
# # #     file_vtu_list[-1].plot(scalars='phi', cpos='xy', show_scalar_bar=True, show_edges=False)


# # ###############################################################################
# # # Plot: Phase-field along the x-axis for all time steps
# # # -----------------------------------------------------
# # xt = np.linspace(-lx, lx, 10000)
# # phi_theory, gradphi_theory = get_phi_profile(CASE, xt, Data.l, lx)

# # ###############################################################################
# # # Plot: Phase-field $\phi$ for the last 11 time steps
# # # ---------------------------------------------------
# # fig, ax_phi = plt.subplots()

# # ax_phi.plot(xt, phi_theory, 'k-', label='Theory')

# # alpha_vals = S.convergence_files['phasefieldx.conv']['alpha']

# # # Plot only the last 11 iterations
# # num_to_plot = 11
# # start_idx = max(0, len(file_vtu_list) - num_to_plot)
# # for k, file_vtu in enumerate(file_vtu_list[start_idx:]):
# #     alpha_curr = alpha_vals[start_idx + k]
# #     label_text = f"$\\beta_{{{start_idx + k}}}={alpha_curr:.4f}$"
# #     ax_phi.plot(file_vtu.points[:, 0], file_vtu['phi'], label=label_text, alpha=0.5)

# # ax_phi.set_ylabel(pcfg.phi_profile_1d)
# # ax_phi.set_xlabel(pcfg.x_label)
# # ax_phi.legend()
# # ax_phi.set_xlim(-1.01, 1.01)

# # fig.savefig(os.path.join(Data.results_folder_name, "phi_lvpp_iterations_last11"))


# # ###############################################################################
# # # Plot: Latent variable $\xi$ for the last 11 time steps
# # # ------------------------------------------------------
# # fig, ax_phi = plt.subplots()

# # ax_phi.plot(xt, np.log(phi_theory/(1-phi_theory)), 'k-', label='Theory')

# # for i, file_vtu in enumerate(file_vtu_list[start_idx:]):
# #     ax_phi.plot(file_vtu.points[:, 0], file_vtu['psi'], label=f"{S.label} step {start_idx + i}", alpha=0.5)

# # ax_phi.set_ylabel(pcfg.psi_label_1d)
# # ax_phi.set_xlabel(pcfg.x_label)
# # ax_phi.set_xlim(-1.01, 1.01)
# # # ax_phi.legend()
# # fig.savefig(os.path.join(Data.results_folder_name, "xi_lvpp_iterations_last11"))

# # ###############################################################################
# # # Plot: Gradient
# # # --------------
# # fig, ax_phi = plt.subplots()

# # ax_phi.plot(xt, gradphi_theory, 'k-', label='Theory')
# # if V_gradient_phi is not None:
# #     ax_phi.plot(file_vtu.points[:, 0], file_vtu['gradient_phi'], 'r*', label=S.label)

# # ax_phi.set_ylabel(pcfg.gradphi_profile_1d)
# # ax_phi.set_xlabel(pcfg.x_label)
# # ax_phi.set_ylim(-1/Data.l, 1/Data.l)
# # ax_phi.legend()


# ###############################################################################
# # Plot: Energy Values Comparison
# # -------------------------------
# l_array = np.linspace(0.0, 1*Data.l, 100)  # Create an array of length scale values
# W, W_phi, W_gradphi = 1.0 , 0.5, 0.5




# ###############################################################################
# # Plotting Energy Comparison
# # --------------------------
# fig, energy = plt.subplots()  # Create a figure for plotting energy



# def relative_error(value, reference):
#     return abs(value - reference) / abs(reference) * 100

# energy.semilogy(relative_error(2 * S.energy_files['total.energy']["gamma"], 1.0), 'k*', label="Gamma")
# # energy.semilogy(relative_error(2 * S.energy_files['total.energy']["gamma_phi"],0.5), 'r*')
# # energy.semilogy(relative_error(2 * S.energy_files['total.energy']["gamma_gradphi"],0.5), 'g*')

# energy.set_xlabel(r'k iteration')  
# energy.set_ylabel('$|\Gamma_{\mathrm{numerical}} - \Gamma_{\mathrm{theory}}|/|\Gamma_{\mathrm{theory}}|$')
# energy.grid(color='k', linestyle='-', linewidth=0.3)
# energy.legend()


# # fig, energy = plt.subplots()  # Create a figure for plotting energy

# # steps = S.energy_files['total.energy']["#step"]


# # energy.semilogy(2 * S.energy_files['total.energy']["gamma"], 'k*', label="Gamma")
# # # energy.semilogy(relative_error(2 * S.energy_files['total.energy']["gamma_phi"],0.5), 'r*')
# # # energy.semilogy(relative_error(2 * S.energy_files['total.energy']["gamma_gradphi"],0.5), 'g*')

# # energy.set_xlabel('k iteration')  
# # energy.set_ylabel('$|\Gamma_{\mathrm{numerical}} - \Gamma_{\mathrm{theory}}|/|\Gamma_{\mathrm{theory}}|$')
# # energy.grid(color='k', linestyle='-', linewidth=0.3)
# # energy.legend()


# ###############################################################################
# # Plotting
# # --------
# fig, energy = plt.subplots()  # Create a figure for plotting energy

# energy.semilogy(S.energy_files['total.energy']["#step"], S.energy_files['total.energy']["norm_phi_H1"], 'k-', label="H1")
# energy.semilogy(S.energy_files['total.energy']["#step"], S.energy_files['total.energy']["norm_phi_L2"], 'r--', label="L2")

# energy.set_xlabel(r'k iteration')  
# energy.set_ylabel(r'Error Norms $|\phi_k - \phi_{k-1}|$')
# energy.grid(color='k', linestyle='-', linewidth=0.3)
# energy.legend()


# ###############################################################################
# # Plotting 
# # --------
# fig, energy = plt.subplots()  # Create a figure for plotting energy

# energy.plot(S.energy_files['total.energy']["#step"], S.convergence_files['phasefieldx.conv']["beta"], 'k-')


# energy.set_xlabel(r'k iteration')  
# energy.set_ylabel(r'$\beta$')  
# energy.grid(color='k', linestyle='-', linewidth=0.3)
# energy.legend()

# ###############################################################################
# # Plotting 
# # --------
# # fig, energy = plt.subplots()  # Create a figure for plotting energy

# # energy.plot(S.energy_files['total.energy']["#step"], S.convergence_files['phasefieldx.conv']["newtoniter"], 'k-')

# # energy.set_xlabel(r'k iteration')  
# # energy.set_ylabel(r'Newton Iterations')  
# # energy.grid(color='k', linestyle='-', linewidth=0.3)
# # energy.legend()

# plt.show()

# header = ["k_iter", "phi_phikm1_l2", "beta", "gamma_rel_error"]
# data_save = np.column_stack((S.energy_files['total.energy']["#step"], S.energy_files['total.energy']["norm_phi_L2"], S.convergence_files['phasefieldx.conv']["beta"], relative_error(2 * S.energy_files['total.energy']["gamma"], 1.0)))
# save_path = os.path.join(Data.results_folder_name, "results.csdf")
# np.savetxt(save_path, data_save, fmt="%.6e", delimiter="\t", header="\t".join(header), comments="")