from vpython import norm, mag
from config import G, EARTH_MASS, MOON_MASS


def compute_accelerations(earth_pos, moon_pos, rover_pos):
    r_vec = moon_pos - earth_pos
    r = mag(r_vec)
    r_rover_moon = rover_pos - moon_pos
    r_rover_earth = rover_pos - earth_pos

    a_earth = (G * MOON_MASS / r**2) * norm(r_vec)
    a_moon = -(G * EARTH_MASS / r**2) * norm(r_vec)
    a_rover = (
        -(G * MOON_MASS / mag(r_rover_moon)**2) * norm(r_rover_moon)
        - (G * EARTH_MASS / mag(r_rover_earth)**2) * norm(r_rover_earth)
    )
    return a_earth, a_moon, a_rover


def update_positions(pos_list, vel_list, acc_list, dt):
    return [p + v * dt + 0.5 * a * dt**2 for p, v, a in zip(pos_list, vel_list, acc_list)]


def update_velocities(vel_list, acc_list, new_acc_list, dt):
    return [v + 0.5 * (a + na) * dt for v, a, na in zip(vel_list, acc_list, new_acc_list)]
