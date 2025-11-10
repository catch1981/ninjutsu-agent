import pyvista as pv
import numpy as np

def create_landscape(name):
    plotter = pv.Plotter(off_screen=True)
    # Create a plane
    plane = pv.Plane(i_size=10, j_size=10)
    # Add some elevation
    plane.elevation = np.random.random(plane.n_points) * 2
    plotter.add_mesh(plane, scalars=plane.elevation, show_scalar_bar=False, color='green')
    plotter.camera_position = 'xy'
    plotter.screenshot(f'{name}.png')
    plotter.close()

for name in ['Forest', 'Mountain', 'Desert']:
    create_landscape(name)