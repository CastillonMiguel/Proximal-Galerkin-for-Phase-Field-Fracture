import json
import vtk
import numpy as np
import matplotlib.colors as mcolors
import pyvista as pv
import tempfile

# -------------------------------
# Helper: convert vtkLookupTable → Matplotlib colormap
# -------------------------------
def vtk_lut_to_matplotlib(vtk_lut, n_colors=256):
    colors = np.zeros((n_colors, 3))
    for i in range(n_colors):
        rgb = vtk_lut.GetTableValue(i)[:3]  # ignore alpha
        colors[i, :] = rgb
    return mcolors.ListedColormap(colors)

# -------------------------------
# Load ParaView JSON colormap
# -------------------------------
def load_paraview_colormap(json_file, n_colors=256):
    with open(json_file, "r") as f:
        data = json.load(f)[0]

    rgb_points = data["RGBPoints"]
    color_space = data.get("ColorSpace", "RGB")
    nan_color = data.get("NanColor", [0.5, 0.5, 0.5])

    # Build LUT
    lut = vtk.vtkLookupTable()
    lut.SetNumberOfTableValues(n_colors)
    lut.Build()

    # Parse RGBPoints
    points = []
    for i in range(0, len(rgb_points), 4):
        x = rgb_points[i]
        r = rgb_points[i+1]
        g = rgb_points[i+2]
        b = rgb_points[i+3]
        points.append((x, (r, g, b)))

    # Interpolate colors
    for i in range(n_colors):
        t = i / (n_colors - 1)
        for j in range(len(points)-1):
            x0, c0 = points[j]
            x1, c1 = points[j+1]
            if x0 <= t <= x1:
                w = (t - x0) / (x1 - x0) if x1 > x0 else 0

                if color_space == "HSV":
                    hsv0 = [0.0, 0.0, 0.0]
                    hsv1 = [0.0, 0.0, 0.0]

                    vtk.vtkMath.RGBToHSV(c0, hsv0)
                    vtk.vtkMath.RGBToHSV(c1, hsv1)

                    h = hsv0[0] + w * (hsv1[0] - hsv0[0])
                    s = hsv0[1] + w * (hsv1[1] - hsv0[1])
                    v = hsv0[2] + w * (hsv1[2] - hsv0[2])

                    rgb = [0.0, 0.0, 0.0]
                    vtk.vtkMath.HSVToRGB([h, s, v], rgb)
                    r, g, b = rgb
                else:
                    r = c0[0] + w * (c1[0] - c0[0])
                    g = c0[1] + w * (c1[1] - c0[1])
                    b = c0[2] + w * (c1[2] - c0[2])

                lut.SetTableValue(i, r, g, b, 1.0)
                break

    # NaN color
    lut.SetNanColor(*nan_color, 1.0)

    return lut

# -------------------------------
# Reusable Colormap Generator
# -------------------------------
def get_blue_to_red_cmap(n_colors=256):
    """Returns the ParaView 'Blue to Red Rainbow' as a Matplotlib colormap."""
    import os
    _paraview_json = [
        {
            "ColorSpace": "HSV",
            "Name": "Blue to Red Rainbow",
            "NanColor": [0.498039215686, 0.498039215686, 0.498039215686],
            "RGBPoints": [0, 0, 0, 1, 1, 1, 0, 0],
        }
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as _tmp:
        json.dump(_paraview_json, _tmp)
        temp_json_path = _tmp.name

    try:
        vtk_lut = load_paraview_colormap(temp_json_path, n_colors=n_colors)
        mpl_cmap = vtk_lut_to_matplotlib(vtk_lut, n_colors=n_colors)
    finally:
        if os.path.exists(temp_json_path):
            os.remove(temp_json_path)

    return mpl_cmap

# -------------------------------
# Example usage
# -------------------------------
if __name__ == "__main__":
    # Replace with your mesh or load a VTU/VTK file
    mesh = pv.Sphere(theta_resolution=30, phi_resolution=30)
    mesh["values"] = mesh.points[:, 2]  # example scalar field

    # Get the colormap
    mpl_cmap = get_blue_to_red_cmap()
    print("Successfully generated colormap:", mpl_cmap.name)
