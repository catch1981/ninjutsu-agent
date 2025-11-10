import pyvista as pv
import numpy as np

def create_character(gender, race):
    plotter = pv.Plotter(off_screen=True)
    # Body
    body = pv.Cylinder(center=(0, 0, 1), direction=(0, 0, 1), radius=0.5, height=2)
    plotter.add_mesh(body, color='blue' if gender == 'male' else 'pink')
    # Head
    head = pv.Sphere(center=(0, 0, 2.5), radius=0.3)
    plotter.add_mesh(head, color='blue' if gender == 'male' else 'pink')
    plotter.camera_position = 'xy'
    plotter.screenshot(f'{race}_{gender}.png')
    plotter.close()

for gender in ['male', 'female']:
    for race in ['Human', 'Elf']:
        create_character(gender, race)