import sys

import bpy

filepath = sys.argv[sys.argv.index("--") + 1]
bpy.ops.import_scene.gltf(filepath=filepath)
action = bpy.data.actions.get("CameraAnimation")
assert action is not None
assert action.id_properties_ensure().to_dict() == {"fixture": "synthetic", "value": 42}
