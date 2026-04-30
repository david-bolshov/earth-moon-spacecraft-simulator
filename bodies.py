from vpython import sphere, vec, color, textures
from config import EARTH_RADIUS, MOON_RADIUS, MOON_INIT_POS, ROVER_RADIUS, ROVER_MOON_OFFSET


def create_earth():
    return sphere(
        pos=vec(0, 0, 0),
        radius=EARTH_RADIUS,
        texture=textures.earth,
    )


def create_moon():
    return sphere(
        pos=vec(*MOON_INIT_POS),
        radius=MOON_RADIUS,
        texture="moon_texture.jpg",
        mapping="spherical",
        make_trail=True,
        trail_type="points",
        interval=50,
    )


def create_rover(moon_pos):
    return sphere(
        pos=moon_pos + vec(*ROVER_MOON_OFFSET),
        radius=ROVER_RADIUS,
        color=color.red,
    )
