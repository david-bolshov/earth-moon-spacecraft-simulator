# Earth–Moon–Spacecraft Orbit Simulator

A 3D orbital simulation of Earth, the Moon and a spacecraft near the Moon.

## Physical model

Earth and the Moon exert Newtonian gravitational forces on each other. The spacecraft experiences gravity from both but is treated as a test particle: its gravitational influence on Earth and the Moon is neglected. This is not a fully mutually interacting three-body model.

The program uses Velocity Verlet integration with a 50-second time step. The spacecraft starts 10,000 km from the Moon's center with a tangential velocity relative to the Moon based on the local circular speed. Earth's influence means this is not necessarily an exactly circular lunar orbit.

## Visualization and diagnostics

The camera follows the Moon, and the spacecraft's recent trail is drawn relative to the Moon. The terminal reports the kinetic, potential and total mechanical energy of the Earth–Moon pair. The Moon uses a plain color rather than an external texture file.

## Limitations

The model omits the Sun, propulsion, impacts and other perturbations. The spacecraft is visually enlarged. The energy output is a diagnostic for the Earth–Moon pair, not a measurement of spacecraft orbital stability. No quantitative validation study is included.

## Run locally

Open a terminal in this repository with Python installed.

```powershell
python -m pip install -r requirements.txt
python satellite_orbit_around_Earth.py
```

VPython opens an interactive visualization in a browser. Stop the program with `Ctrl+C` in the terminal.
