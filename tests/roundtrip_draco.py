# Copyright 2018-2021 The Khronos Group Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.


import json
from pathlib import Path
from tempfile import TemporaryDirectory

import bpy


def triangle_positions(obj):
    """Return triangle geometry independent of vertex and face order."""
    mesh = obj.data
    mesh.calc_loop_triangles()
    positions = [
        tuple(round(float(component), 3) for component in obj.matrix_world @ vertex.co)
        for vertex in mesh.vertices
    ]
    return sorted(tuple(sorted(positions[i] for i in triangle.vertices)) for triangle in mesh.loop_triangles)


bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

mesh = bpy.data.meshes.new("Draco round-trip")
mesh.from_pydata([(0, 0, 0), (2, 0, 0), (0, 1, 0), (0.25, 0.5, 1)], [], [(0, 1, 2), (1, 2, 3)])
mesh.update()
obj = bpy.data.objects.new(mesh.name, mesh)
bpy.context.collection.objects.link(obj)
bpy.context.view_layer.update()
expected = triangle_positions(obj)

with TemporaryDirectory() as directory:
    path = Path(directory) / "compressed.gltf"
    assert bpy.ops.export_scene.gltf(
        filepath=str(path),
        export_format='GLTF_SEPARATE',
        export_draco_mesh_compression_enable=True,
    ) == {'FINISHED'}

    # A build without Draco can export ordinary geometry despite the option.
    asset = json.loads(path.read_text(encoding='utf-8'))
    primitive = asset['meshes'][0]['primitives'][0]
    assert 'KHR_draco_mesh_compression' in primitive.get('extensions', {}), "Fixture was not compressed"

    bpy.data.objects.remove(obj, do_unlink=True)
    assert bpy.ops.import_scene.gltf(filepath=str(path)) == {'FINISHED'}
    imported, = [obj for obj in bpy.context.scene.objects if obj.type == 'MESH']
    assert triangle_positions(imported) == expected
