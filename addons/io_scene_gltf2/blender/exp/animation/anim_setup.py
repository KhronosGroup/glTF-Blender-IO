# Copyright 2018-2026 The glTF-Blender-IO authors.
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

from ..tree import VExportNode
from .anim_utils import reset_bone_matrix, reset_sk_data
from .drivers import get_driver_on_shapekey, get_sk_drivers


class AnimSetup:
    def __init__(self, export_settings):
        self.export_settings = export_settings
        self.current_data = CurrentData()

    def keep_current(self, blender_object, blender_actions):
        if blender_object and blender_object.animation_data and blender_object.animation_data.action and blender_object.animation_data.action_slot:
            # There is an active action. Storing it, to be able to restore after switching all actions during export
            self.current_data.set_current(
                action=blender_object.animation_data.action,
                action_slot=blender_object.animation_data.action_slot
            )
        elif len(blender_actions) != 0 and blender_object.animation_data is not None and (
            blender_object.animation_data.action is None or (
                blender_object.animation_data.action is not None and blender_object.animation_data.action_slot is None)):
            # No current action set, storing world matrix of object
            self.current_data.set_current(
                world_matrix=blender_object.matrix_world.copy()
            )

        if blender_object and blender_object.type == "MESH" \
                and blender_object.data is not None \
                and blender_object.data.shape_keys is not None \
                and blender_object.data.shape_keys.animation_data is not None \
                and blender_object.data.shape_keys.animation_data.action is not None \
                and blender_object.data.shape_keys.animation_data.action_slot is not None:
            self.current_data.set_current(
                sk_action=blender_object.data.shape_keys.animation_data.action,
                sk_action_slot=blender_object.data.shape_keys.animation_data.action_slot
            )

    def remove_solo(self, blender_object):
        if blender_object and blender_object.animation_data:
            for track in blender_object.animation_data.nla_tracks:
                if track.is_solo:
                    self.current_data.set_current(
                        solo_track=track
                    )
                    track.is_solo = False
                    break

    def remove_tweak_mode(self, blender_object):
        if blender_object and blender_object.animation_data:
            self.current_data.set_current(
                use_tweak_mode=blender_object.animation_data.use_tweak_mode
            )
            blender_object.animation_data.use_tweak_mode = False

    def remove_use_nla(self, blender_object):
        if blender_object and blender_object.animation_data:
            self.current_data.set_current(
                use_nla=blender_object.animation_data.use_nla
            )
            blender_object.animation_data.use_nla = False

    def optimize_viewport(self, obj_uuid):
        if not self.export_settings['gltf_optimize_disable_viewport']:
            return

        # Enable viewport for the object we are exporting
        self.export_settings['vtree'].nodes[obj_uuid].blender_object.hide_viewport = False

        if self.export_settings['vtree'].nodes[obj_uuid].blender_object.type != "ARMATURE":
            return

        # We need to create custom properties on armature to store shape keys drivers on disabled meshes
        # This way, we can evaluate drivers on shape keys, and bake them
        self.__create_drivers(obj_uuid)

    def __create_drivers(self, obj_uuid):
        blender_object = self.export_settings['vtree'].nodes[obj_uuid].blender_object
        drivers = get_sk_drivers(obj_uuid, self.export_settings)
        if drivers:
            # So ... Let's create some custom properties and the armature
            # First, retrieve the armature object
            for mesh_uuid in drivers:
                _, channels = get_driver_on_shapekey(mesh_uuid, self.export_settings)
                blender_object["gltf_" + mesh_uuid] = [0.0] * len(channels)
                for idx, channel in enumerate(channels):
                    if channel is None:
                        continue
                    if blender_object.animation_data is None or blender_object.animation_data.drivers is None:
                        # There is no animation on the armature, so no need to create driver
                        # But, we need to copy the current value of the shape key to the custom property
                        blender_object["gltf_" + mesh_uuid][idx] = blender_object.data.shape_keys.key_blocks[channel.data_path.split('"')[
                            1]].value
                    else:
                        dr = blender_object.animation_data.drivers.from_existing(src_driver=channel)
                        dr.data_path = "[\"gltf_" + mesh_uuid + "\"]"
                        dr.array_index = idx

    def restore(self, obj_uuid, blender_actions):
        # TODO: do this in a finally
        blender_object = self.export_settings['vtree'].nodes[obj_uuid].blender_object
        self.__restore_object(blender_object)
        self.__restore_solo(blender_object)
        self.__restore_use_tweak_mode(blender_object)
        self.__restore_use_nla(blender_object)
        self.__restore_sk(blender_object, blender_actions)
        self.__restore_world_matrix(blender_object)
        self.__restore_optimize_viewport(obj_uuid)

    @classmethod
    def restore_viewport(cls, export_settings):
        if not export_settings['gltf_optimize_disable_viewport']:
            return

        for obj, default_hide_viewport in [
            (n.blender_object, n.default_hide_viewport) for n in export_settings['vtree'].nodes.values() if n.blender_type in [
                VExportNode.OBJECT, VExportNode.ARMATURE, VExportNode.COLLECTION]]:
            # Set it back to the initial value, in case some objects were hidden in viewport before export
            obj.hide_viewport = default_hide_viewport

    @classmethod
    def disable_viewport(cls, export_settings, keep_object=None):
        if not export_settings['gltf_optimize_disable_viewport']:
            return

        for obj in [
            n.blender_object for n in export_settings['vtree'].nodes.values() if n.blender_type in [
                VExportNode.OBJECT, VExportNode.ARMATURE, VExportNode.COLLECTION] and (
                n.uuid != keep_object if keep_object is not None else True)]:
            # Set it back to the initial value, in case some objects were hidden in viewport before export
            obj.hide_viewport = True

    def __restore_object(self, blender_object):
        if not (blender_object and blender_object.animation_data):
            return

        if blender_object.animation_data.action is None:
            return

        if self.current_data.action is None:
            reset_bone_matrix(blender_object, self.export_settings)
            if blender_object.animation_data.action is not None:
                blender_object.animation_data.action_slot = None
            blender_object.animation_data.action = None
        # TODO action name is not unique (library)
        elif blender_object.animation_data.action.name != self.current_data.action.name:
            # Restore action that was active at start of exporting
            reset_bone_matrix(blender_object, self.export_settings)
            blender_object.animation_data.action = self.current_data.action
            if self.current_data.action is not None:
                blender_object.animation_data.action_slot = self.current_data.action_slot

    def __restore_solo(self, blender_object):
        if not blender_object:
            return

        if not blender_object.animation_data:
            return

        if self.current_data.solo_track is None:
            return

        self.current_data.solo_track.is_solo = True

    def __restore_use_tweak_mode(self, blender_object):
        if not blender_object:
            return

        if not blender_object.animation_data:
            return

        blender_object.animation_data.use_tweak_mode = self.current_data.use_tweak_mode

    def __restore_use_nla(self, blender_object):
        if not blender_object:
            return

        if not blender_object.animation_data:
            return

        blender_object.animation_data.use_nla = self.current_data.use_nla

    def __restore_sk(self, blender_object, blender_actions):
        if not blender_object:
            return

        if blender_object.type != 'MESH':
            return

        if blender_object.data is None:
            return

        if blender_object.data.shape_keys is None:
            return

        if blender_object.data.shape_keys.animation_data is None:
            return

        reset_sk_data(blender_object, blender_actions, self.export_settings)

        blender_object.data.shape_keys.animation_data.action = self.current_data.sk_action
        if self.current_data.sk_action is not None:
            blender_object.data.shape_keys.animation_data.action_slot = self.current_data.sk_action_slot

    def __restore_world_matrix(self, blender_object):
        if blender_object is None:
            return

        if self.current_data.world_matrix is None:
            return

        blender_object.matrix_world = self.current_data.world_matrix

    def __restore_optimize_viewport(self, obj_uuid):
        if not self.export_settings['gltf_optimize_disable_viewport']:
            return

        # And now, disable viewport for the object we exported, to not have
        # performance issue during export of other objects
        self.export_settings['vtree'].nodes[obj_uuid].blender_object.hide_viewport = True

        # Remove drivers
        self.__remove_drivers(obj_uuid)

    def __remove_drivers(self, obj_uuid):
        blender_object = self.export_settings['vtree'].nodes[obj_uuid].blender_object

        if blender_object.type != "ARMATURE":
            return

        # Let's remove the custom properties, and first, remove drivers
        drivers = get_sk_drivers(obj_uuid, self.export_settings)
        if drivers:
            for mesh_uuid in drivers:
                for armature_driver in blender_object.animation_data.drivers:
                    if "gltf_" + mesh_uuid in armature_driver.data_path:
                        blender_object.animation_data.drivers.remove(armature_driver)
                del blender_object["gltf_" + mesh_uuid]


class CurrentData:
    def __init__(self):
        self.action = None
        self.action_slot = None
        self.sk_action = None
        self.sk_action_slot = None
        self.world_matrix = None
        self.solo_track = None
        self.use_nla = None
        self.use_tweak_mode = None

    def set_current(
            self,
            action=None,
            action_slot=None,
            sk_action=None,
            sk_action_slot=None,
            world_matrix=None,
            solo_track=None,
            use_nla=None,
            use_tweak_mode=None):
        if action is not None:
            self.action = action
        if action_slot is not None:
            self.action_slot = action_slot
        if sk_action is not None:
            self.sk_action = sk_action
        if sk_action_slot is not None:
            self.sk_action_slot = sk_action_slot
        if world_matrix is not None:
            self.world_matrix = world_matrix
        if solo_track is not None:
            self.solo_track = solo_track
        if use_nla is not None:
            self.use_nla = use_nla
        if use_tweak_mode is not None:
            self.use_tweak_mode = use_tweak_mode
