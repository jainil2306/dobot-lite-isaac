# Paste into Isaac Sim: Window > Script Editor, then Run.
# Press Play first. The sim arm follows the real Dobot.
import json, math, socket, threading
import omni.usd, omni.kit.app
from pxr import UsdPhysics

PORT = 9870
latest = None

# find the joint prims by name (works wherever the URDF was imported)
stage = omni.usd.get_context().get_stage()
joints = {}
for prim in stage.Traverse():
    if prim.GetName() in ("j1_base", "j2_shoulder", "j3_elbow", "j4_level", "j5_tool"):
        joints[prim.GetName()] = UsdPhysics.DriveAPI.Apply(prim, "angular")
print("found joints:", list(joints))

for d in joints.values():                   # stiff drives so it tracks closely
    d.CreateStiffnessAttr(10000.0)
    d.CreateDampingAttr(500.0)

def listen():
    global latest
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("0.0.0.0", PORT))
    while True:
        latest = json.loads(s.recv(1024))

threading.Thread(target=listen, daemon=True).start()

def on_update(_):
    if latest is None or len(joints) < 5:
        return
    j1, j2, j3, j4 = latest                 # Dobot angles in degrees
    targets = {                             # drive targets use degrees
        "j1_base": j1,
        "j2_shoulder": j2,
        "j3_elbow": j3 - j2,
        "j4_level": -j3,
        "j5_tool": j4,
    }
    for name, deg in targets.items():
        joints[name].GetTargetPositionAttr().Set(float(deg))

sub = omni.kit.app.get_app().get_update_event_stream().create_subscription_to_pop(on_update)
print("listening on UDP", PORT)
