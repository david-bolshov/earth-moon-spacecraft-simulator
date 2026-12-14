from vpython import color, curve, mag, norm, rate, scene, sphere, textures, vec
from math import pi, sqrt
from collections import deque


# --------------Earth---------------------------------------------
earth = sphere(
    pos=vec(0,0,0),
    radius=6.371e6,
    texture=textures.earth
)

# --------------Moon----------------------------------------------
moon = sphere(
    pos=vec(0, 0, 3.633e8),  # Initial position of the Moon
    radius=1.737e6,
    color=color.gray(0.7),
    make_trail=True,
    trail_type="points",
    interval=50,
)
# --------------Spacecraft Around Moon---------------------------------
spacecraft = sphere(
    pos=moon.pos + vec(0, 0, 1e7),  # Initial position of the spacecraft
    radius=0.5e6,
    color=color.red,
)
spacecraft_trail = curve(color=color.red)
MAX_TRAIL = 500
TRAIL_INTERVAL = 5
spacecraft_relative_positions = deque(maxlen=MAX_TRAIL)


scene.title = "Earth–Moon–Spacecraft Orbit Simulator"
scene.width = 1000
scene.height = 700
scene.background = color.black

scene.forward = vec(-1, -0.3, -1)
scene.up = vec(0, 1, 0)
scene.range = 5e7


# Constants
G = 6.67e-11
dt = 50
omega_earth = 2*pi / 86400

earth_mass = 5.972e24  # Mass of Earth in kg
moon_mass = 7.342e22  # Mass of Moon in kg

# Initial velocity (sideways)
moon_velocity = vec(1082, 0, 0)
v_orbit = sqrt(G * moon_mass / mag(spacecraft.pos - moon.pos))  # local circular speed around the Moon
spacecraft_velocity = moon_velocity + vec(-v_orbit, 0, 0)
earth_velocity = -moon_velocity * (moon_mass / earth_mass)

frame = 0


while True:
    rate(60)

    # Compute initial accelerations. The spacecraft does not affect Earth or Moon.
    r_vec = moon.pos - earth.pos
    r = mag(r_vec)
    r_spacecraft_moon = spacecraft.pos - moon.pos
    r_spacecraft_earth = spacecraft.pos - earth.pos


    a_moon = -(G * earth_mass / r**2) * norm(r_vec)
    a_earth = +(G * moon_mass / r**2) * norm(r_vec)
    a_spacecraft = (-(G * moon_mass / mag(r_spacecraft_moon)**2) * norm(r_spacecraft_moon)
               -(G * earth_mass / mag(r_spacecraft_earth)**2) * norm(r_spacecraft_earth))

    # --- POSITION UPDATE ---
    moon.pos = moon.pos + moon_velocity * dt + 0.5 * a_moon * dt**2
    earth.pos = earth.pos + earth_velocity * dt + 0.5 * a_earth * dt**2
    spacecraft.pos = spacecraft.pos + spacecraft_velocity * dt + 0.5 * a_spacecraft * dt**2

    # --- NEW ACCELERATION ---
    r_vec_new = moon.pos - earth.pos
    r_new = mag(r_vec_new)
    r_spacecraft_moon_new = spacecraft.pos - moon.pos
    r_spacecraft_earth_new = spacecraft.pos - earth.pos

    new_a_moon = -(G * earth_mass / r_new**2) * norm(r_vec_new)
    new_a_earth = +(G * moon_mass / r_new**2) * norm(r_vec_new)
    new_a_spacecraft = (-(G * moon_mass / mag(r_spacecraft_moon_new)**2) * norm(r_spacecraft_moon_new)
                   -(G * earth_mass / mag(r_spacecraft_earth_new)**2) * norm(r_spacecraft_earth_new))

    # --- VELOCITY UPDATE ---
    moon_velocity = moon_velocity + 0.5 * (a_moon + new_a_moon) * dt
    earth_velocity = earth_velocity + 0.5 * (a_earth + new_a_earth) * dt
    spacecraft_velocity = spacecraft_velocity + 0.5 * (a_spacecraft + new_a_spacecraft) * dt

    earth.rotate(angle=omega_earth * dt, axis=vec(0,1,0))

    scene.center = moon.pos

    frame += 1
    if frame % TRAIL_INTERVAL == 0:
        spacecraft_relative_positions.append(spacecraft.pos - moon.pos)
        spacecraft_trail.clear()
        for rp in spacecraft_relative_positions:
            spacecraft_trail.append(moon.pos + rp)

    # Mechanical energy of the mutually interacting Earth-Moon pair.
    # The spacecraft is a test particle; its back-reaction is neglected.
    PE = -G * earth_mass * moon_mass / mag(moon.pos - earth.pos)
    KE = (0.5 * moon_mass * mag(moon_velocity)**2
          + 0.5 * earth_mass * mag(earth_velocity)**2)
    ME = PE + KE

    if frame % 50 == 0:
        print(f"Frame: {frame}, Earth-Moon PE: {PE:.2e} J, "
              f"KE: {KE:.2e} J, ME: {ME:.2e} J")
