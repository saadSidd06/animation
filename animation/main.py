from ursina import *

app = Ursina()

nyan_cat = Animation('nyan-cat.avif')

def update():
    nyan_cat.rotation_z += 5 * time.dt

app.run()