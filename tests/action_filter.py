# SPDX-FileCopyrightText: 2026 The Khronos Group, Inc.
# SPDX-License-Identifier: Apache-2.0

import bpy
import io_scene_gltf2
from types import SimpleNamespace

cube = bpy.context.scene.objects["Cube"]
cube.keyframe_insert(data_path="location", frame=1)
action = cube.animation_data.action
io_scene_gltf2.on_export_action_filter_changed(SimpleNamespace(export_action_filter=True), bpy.context)
assert action.users == 2

cube.animation_data.action = None
assert action.users == 1
scene = bpy.data.scenes[0]
assert bpy.ops.scene.gltf2_action_filter_remove() == {'FINISHED'}
assert action.users == 0
assert len(scene.gltf_action_filter) == 0
assert not bpy.ops.scene.gltf2_action_filter_remove.poll()
print("Action filter removal passed")
