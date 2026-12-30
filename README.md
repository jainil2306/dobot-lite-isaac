# Dobot Magician Lite Digital Twin in Isaac Sim

Mirror a real **Dobot Magician Lite** inside **NVIDIA Isaac Sim**: move the real arm, and the simulated arm follows.

## Files
- `magician_lite_real.urdf` — robot model with the real Magician Lite shape (3D meshes)
- `meshes/` — STL meshes for each arm part, used by the URDF
- `dobot_to_isaac.py` — runs on Ubuntu, reads the real arm's joint angles over USB and streams them to Isaac Sim
- `isaac_receive.py` — paste into Isaac Sim's Script Editor; drives the simulated joints
- `magician_lite_full_assembly.stp` — official full-arm 3D CAD model (STEP) from Dobot
- `cad/` — official STEP models of the gripper, suction cup, control box and camera kit from Dobot

## How it works
1. Import `magician_lite_real.urdf` into Isaac Sim (File > Import), keeping the `meshes/` folder next to it.
2. Press **Play**, then run `isaac_receive.py` in Window > Script Editor.
3. On Ubuntu, connect the Dobot by USB and run:
   ```bash
   pip install pydobot2
   python3 dobot_to_isaac.py
   ```
   Joint angles are sent 20 times per second over UDP port 9870.

## Status
Work in progress — not yet tested on hardware.

Built by Jainil Jogi, Robotics & Automation, ASU.
