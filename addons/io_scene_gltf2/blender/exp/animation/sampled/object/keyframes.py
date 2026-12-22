# Copyright 2018-2022 The glTF-Blender-IO authors.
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

import numpy as np
from ....cache import cached
from ...keyframes import Keyframe
from ..sampling_cache import get_cache_data


@cached
def gather_object_sampled_keyframes(
        obj_uuid: str,
        channel: str,
        action_name: str,
        slot_identifier: str,
        node_channel_is_animated: bool,
        export_settings
):

    start_frame = export_settings['ranges'][obj_uuid][action_name]['start']
    end_frame = export_settings['ranges'][obj_uuid][action_name]['end']

    frames = []
    values = []

    frame = start_frame
    step = export_settings['gltf_frame_step']
    component = {"location": 0, "rotation_quaternion": 1, "scale": 2}[channel]

    while frame <= end_frame:
        mat = get_cache_data(
            'matrix',
            obj_uuid,
            None,
            action_name,
            frame,
            step,
            slot_identifier,
            export_settings)

        frames.append(frame)
        values.append(mat.decompose()[component])
        frame += step

    if len(frames) == 0:
        # For example, option CROP negative frames, but all are negatives
        return None

    if not export_settings['gltf_optimize_animation']:
        # For objects, if all values are the same, keeping only if changing values, or if user want to keep data
        if node_channel_is_animated is True:
            return create_keyframes(channel, frames, values)  # Always keeping
        else:
            # baked object
            if export_settings['gltf_optimize_animation_keep_object'] is False:
                # Not keeping if not changing property
                cst = values_are_constant(values)
                return None if cst is True else create_keyframes(channel, frames, values)
            else:
                # Keep data, as requested by user. We keep all samples, as user don't want to optimize
                return create_keyframes(channel, frames, values)

    else:

        # For objects, if all values are the same, we keep only first and last
        cst = values_are_constant(values)
        if node_channel_is_animated is True:
            return create_keyframes(channel, frames, values, only_ends=cst)
        else:
            # baked object
            # Not keeping if not changing property if user decided to not keep
            if export_settings['gltf_optimize_animation_keep_object'] is False:
                return None if cst is True else create_keyframes(channel, frames, values)
            else:
                # Keep at least 2 keyframes if data are not changing
                return create_keyframes(channel, frames, values, only_ends=cst)


def create_keyframes(channel, frames, values, only_ends=False):
    if only_ends and len(frames) >= 2:
        frames, values = [frames[0], frames[-1]], [values[0], values[-1]]

    keyframes = []
    for frame, value in zip(frames, values):
        key = Keyframe(None, frame, channel)
        key.set_id_type("OBJECT")
        key.value_total = value
        keyframes.append(key)
    return keyframes


def values_are_constant(values):
    return all([j < 0.0001 for j in np.ptp([tuple(v) for v in values], axis=0)])
