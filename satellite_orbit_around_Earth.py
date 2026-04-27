from vpython import *

scene.width = 1000
scene.height = 700
scene.background = color.black
scene.center = vec(0, 0, 0)
scene.forward = vec(-1, -0.3, -1)
scene.up = vec(0, 1, 0)
scene.range = 5e7

# Earth
earth = sphere(
    pos=vec(0,0,0),
    radius=6.371e6,
    texture=textures.earth
)


moon = sphere(
    pos=vec(0, 0, 3.633e8),  # Initial position of the Moon
    radius=1.737e6,
    texture="moon_texture.jpg",
    mapping="spherical",
    make_trail=True,
    trail_type="points",
    interval=50,
)


earth_mass = 5.972e24  # Mass of Earth in kg
moon_mass = 7.342e22  # Mass of Moon in kg

# Initial velocity (sideways)
moon_velocity = vec(1082, 0, 0)
earth_velocity = earth_velocity = -moon_velocity * (moon_mass / earth_mass) #Keeping the center of mass stationary

# Constants
G = 6.67e-11
dt = 50



while True:
    rate(60)

    # Compute initial accelerations
    r_vec = moon.pos - earth.pos
    r = mag(r_vec)

    a_moon = -(G * earth_mass / r**2) * norm(r_vec)
    a_earth = +(G * moon_mass / r**2) * norm(r_vec)

    # --- POSITION UPDATE ---
    moon.pos = moon.pos + moon_velocity * dt + 0.5 * a_moon * dt**2
    earth.pos = earth.pos + earth_velocity * dt + 0.5 * a_earth * dt**2

    # --- NEW ACCELERATION ---
    r_vec_new = moon.pos - earth.pos
    r_new = mag(r_vec_new)

    new_a_moon = -(G * earth_mass / r_new**2) * norm(r_vec_new)
    new_a_earth = +(G * moon_mass / r_new**2) * norm(r_vec_new)

    # --- VELOCITY UPDATE ---
    moon_velocity = moon_velocity + 0.5 * (a_moon + new_a_moon) * dt
    earth_velocity = earth_velocity + 0.5 * (a_earth + new_a_earth) * dt
    
    #Earth's rotation
    omega_earth = 2*pi / 86400   # radians per second
    earth.rotate(angle=omega_earth * dt, axis=vec(0,1,0))
