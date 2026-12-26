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

import bpy
import os
import sys

try:
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]  # get all args after "--"
    else:
        argv = []

    filepath = argv[0]

    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.object.delete(use_global=False)

    import_merge_material_slots = True
    if '--import-not-merge' in argv:
        import_merge_material_slots = False

    import_merge_vertices = '--import-merge-vertices' in argv

    if '--unit-scale-0.01' in argv:
        bpy.context.scene.unit_settings.scale_length = 0.01

    bpy.ops.import_scene.gltf(filepath=argv[0], import_merge_material_slots=import_merge_material_slots, merge_vertices=import_merge_vertices)

    bpy.context.scene.frame_start = 0

    extension = '.gltf'
    export_format = 'GLTF_SEPARATE'
    if '--glb' in argv:
        extension = '.glb'
        export_format = 'GLB'

    path = os.path.splitext(filepath)[0] + extension
    path_parts = os.path.split(path)
    output_dir = os.path.join(path_parts[0], argv[1])
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    if '--use-variants' in argv:
        bpy.context.preferences.addons['io_scene_gltf2'].preferences.KHR_materials_variants_ui = True

    export_shared_accessors = '--export_not_shared_accessors' not in argv
    export_tangent = '--export-tangent' in argv
    export_cameras = '--export-cameras' in argv
    export_force_sample_anim = '--no-sample-anim' not in argv
    export_attributes = '--export-attributes' in argv
    export_gpu_instances = '--export-gpu_instances' in argv
    export_image_add_compressed_images = '--export_image_add_compressed_images' in argv
    export_compressed_images_type = 'KTX2'  # will be used only if export_image_add_compressed_images is True
    export_use_ktx_compression = '--export_use_ktx_compression' in argv
    export_ktx_zstd_level = 22  # will be used only if export_use_ktx_compression is True

    bpy.ops.export_scene.gltf(
        export_format=export_format,
        filepath=os.path.join(output_dir, path_parts[1]),
        export_shared_accessors=export_shared_accessors,
        export_tangents=export_tangent,
        export_cameras=export_cameras,
        export_force_sampling=export_force_sample_anim,
        export_attributes=export_attributes,
        export_gpu_instances=export_gpu_instances,
        export_image_add_compressed_images=export_image_add_compressed_images,
        export_compressed_images_type=export_compressed_images_type,
        export_use_ktx_compression=export_use_ktx_compression,
        export_ktx_zstd_level=export_ktx_zstd_level
    )
except Exception as err:
    print(err, file=sys.stderr)
    sys.exit(1)
