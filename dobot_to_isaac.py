# Real Dobot Magician Lite -> Isaac Sim (Ubuntu, no DobotLink needed)
# pip install pydobot2
# Run:  python3 dobot_to_isaac.py
import json, socket, time
import pydobot

PORT = "/dev/ttyUSB0"           # check with: ls /dev/ttyUSB*
ISAAC = ("127.0.0.1", 9870)     # Isaac Sim on the same laptop

m_lite = pydobot.Dobot(port=PORT)
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
print("connected, sending to Isaac Sim...")

while True:
    pose, joint = m_lite.get_pose()          # joint = [j1, j2, j3, j4] in degrees
    sock.sendto(json.dumps(list(joint)[:4]).encode(), ISAAC)
    time.sleep(0.05)                         # 20 updates per second
