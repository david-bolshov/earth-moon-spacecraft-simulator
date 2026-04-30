from vpython import rate, vec, curve, color, sqrt, mag, scene
from config import G, DT, EARTH_MASS, MOON_MASS, MOON_INIT_VEL, OMEGA_EARTH, MAX_TRAIL
from bodies import create_earth, create_moon, create_rover
from physics import compute_accelerations, update_positions, update_velocities
from scene import setup_scene


def main():
    setup_scene()

    earth = create_earth()
    moon = create_moon()
    rover = create_rover(moon.pos)

    moon_vel = vec(*MOON_INIT_VEL)
    earth_vel = -moon_vel * (MOON_MASS / EARTH_MASS)
    v_orbit = sqrt(G * MOON_MASS / mag(rover.pos - moon.pos))
    rover_vel = moon_vel + vec(-v_orbit, 0, 0)

    rover_trail = curve(color=color.red)
    rover_relative_positions = []

    while True:
        rate(60)

        a_earth, a_moon, a_rover = compute_accelerations(earth.pos, moon.pos, rover.pos)

        earth.pos, moon.pos, rover.pos = update_positions(
            [earth.pos, moon.pos, rover.pos],
            [earth_vel, moon_vel, rover_vel],
            [a_earth, a_moon, a_rover],
            DT,
        )

        new_a_earth, new_a_moon, new_a_rover = compute_accelerations(earth.pos, moon.pos, rover.pos)

        earth_vel, moon_vel, rover_vel = update_velocities(
            [earth_vel, moon_vel, rover_vel],
            [a_earth, a_moon, a_rover],
            [new_a_earth, new_a_moon, new_a_rover],
            DT,
        )

        earth.rotate(angle=OMEGA_EARTH * DT, axis=vec(0, 1, 0))
        scene.center = moon.pos

        rover_relative_positions.append(rover.pos - moon.pos)
        if len(rover_relative_positions) > MAX_TRAIL:
            rover_relative_positions.pop(0)
        rover_trail.clear()
        for rp in rover_relative_positions:
            rover_trail.append(moon.pos + rp)


if __name__ == "__main__":
    main()
