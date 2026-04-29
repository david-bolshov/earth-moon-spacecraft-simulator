from vpython import *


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
    texture="moon_texture.jpg",
    mapping="spherical",
    make_trail=True,
    trail_type="points",
    interval=50,
)
# --------------Rover Around Moon---------------------------------
rover = sphere(
    pos=moon.pos + vec(0, 0, 1e7),  # Initial position of the rover
    radius=0.5e6,
    color=color.red,
)
rover_trail = curve(color=color.red)
rover_relative_positions = []
MAX_TRAIL = 2000


scene.width = 1000
scene.height = 700
scene.background = color.black

scene.forward = vec(-1, -0.3, -1)
scene.up = vec(0, 1, 0)
scene.range = 5e7


# Constants
G = 6.67e-11
dt = 50


earth_mass = 5.972e24  # Mass of Earth in kg
moon_mass = 7.342e22  # Mass of Moon in kg

# Initial velocity (sideways)
moon_velocity = vec(1082, 0, 0)
v_orbit = sqrt(G * moon_mass / mag(rover.pos - moon.pos))  # local circular speed around the Moon
rover_velocity = moon_velocity + vec(-v_orbit, 0, 0)
earth_velocity = earth_velocity = -moon_velocity * (moon_mass / earth_mass) #Keeping the center of mass stationary

# Constants
G = 6.67e-11
dt = 50



while True:
    rate(60)

    # Compute initial accelerations
    r_vec = moon.pos - earth.pos
    r = mag(r_vec)
    r_rover_moon = rover.pos - moon.pos
    r_rover_earth = rover.pos - earth.pos


    a_moon = -(G * earth_mass / r**2) * norm(r_vec)
    a_earth = +(G * moon_mass / r**2) * norm(r_vec)
    a_rover = (-(G * moon_mass / mag(r_rover_moon)**2) * norm(r_rover_moon)
               -(G * earth_mass / mag(r_rover_earth)**2) * norm(r_rover_earth))

    # --- POSITION UPDATE ---
    moon.pos = moon.pos + moon_velocity * dt + 0.5 * a_moon * dt**2
    earth.pos = earth.pos + earth_velocity * dt + 0.5 * a_earth * dt**2
    rover.pos = rover.pos + rover_velocity * dt + 0.5 * a_rover * dt**2

    # --- NEW ACCELERATION ---
    r_vec_new = moon.pos - earth.pos
    r_new = mag(r_vec_new)
    r_rover_moon_new = rover.pos - moon.pos
    r_rover_earth_new = rover.pos - earth.pos
    
    new_a_moon = -(G * earth_mass / r_new**2) * norm(r_vec_new)
    new_a_earth = +(G * moon_mass / r_new**2) * norm(r_vec_new)
    new_a_rover = (-(G * moon_mass / mag(r_rover_moon_new)**2) * norm(r_rover_moon_new)
                   -(G * earth_mass / mag(r_rover_earth_new)**2) * norm(r_rover_earth_new))

    # --- VELOCITY UPDATE ---
    moon_velocity = moon_velocity + 0.5 * (a_moon + new_a_moon) * dt
    earth_velocity = earth_velocity + 0.5 * (a_earth + new_a_earth) * dt
    rover_velocity = rover_velocity + 0.5 * (a_rover + new_a_rover) * dt
    
    #Earth's rotation
    omega_earth = 2*pi / 86400   # radians per second
    earth.rotate(angle=omega_earth * dt, axis=vec(0,1,0))

    scene.center = moon.pos

    # Trail relative to moon
    rover_relative_positions.append(rover.pos - moon.pos)
    if len(rover_relative_positions) > MAX_TRAIL:
        rover_relative_positions.pop(0)
    rover_trail.clear()
    for rp in rover_relative_positions:
        rover_trail.append(moon.pos + rp)
    
