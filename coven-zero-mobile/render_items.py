import pyvista as pv
import numpy as np

def create_item(item):
    plotter = pv.Plotter(off_screen=True)
    if item == 'Sword':
        # Blade
        blade = pv.Box(bounds=(-0.05, 0.05, 0, 2, -0.05, 0.05))
        plotter.add_mesh(blade, color='gray')
        # Handle
        handle = pv.Cylinder(center=(0, 1, 0), direction=(0, 1, 0), radius=0.05, height=0.5)
        plotter.add_mesh(handle, color='brown')
    elif item == 'Potion':
        # Bottle
        bottle = pv.Cylinder(center=(0, 0, 0.5), direction=(0, 0, 1), radius=0.2, height=1)
        plotter.add_mesh(bottle, color='blue')
    elif item == 'Armor':
        # Simple armor
        armor = pv.Box(bounds=(-0.3, 0.3, -0.3, 0.3, 0, 1))
        plotter.add_mesh(armor, color='silver')
    plotter.camera_position = 'xy'
    plotter.screenshot(f'{item}.png')
    plotter.close()

for item in ['Sword', 'Potion', 'Armor']:
    create_item(item)