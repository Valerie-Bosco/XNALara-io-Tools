from typing import Iterable

import bpy

from ..XPS_Constants import BLENDER_VERSION
from ..utils.color_utilities import random_color_rgb

xnal_model_bone_names = []


def SET_ArmatureBonesVisibility(
        armature_objects: list[bpy.types.Object],
        visibility_target=["ALL"],
        visibility: bool = False,
):
    for armature_object in armature_objects:
        SET_BoneVisibility(
            armature_object, armature_object.data.bones, visibility_target, visibility
        )


def SET_ArmatureCollectionVisibility(
        armature_objects: list[bpy.types.Object], visibility=True
):
    for armature_object in armature_objects:
        for collection in armature_object.data.collections:
            collection.is_visible = True


def SET_BoneVisibility(
        armature_object: bpy.types.Object,
        bone: Iterable[str],
        visibility_target=["ALL"],
        visibility: bool = False,
):
    """
    visibility_target: ["ALL"] \n
        ALL:      [Object | Edit | Pose] modes\n
        OBJECT:   Object mode
        EDIT:     Edit mode
        POSE:     Pose mode
    """

    if (armature_object is not None) or (len(bone) > 0):

        _bones = set()

        match visibility_target:
            case "OBJECT":
                _bones = {
                    armature_object.data.bones[bone_name]
                    for bone_name in bone
                    if (bone_name in armature_object.data.bones.keys())
                }
            case "EDIT":
                _bones = {
                    armature_object.data.edit_bones[bone_name]
                    for bone_name in bone
                    if (bone_name in armature_object.data.edit_bones.keys())
                }
            case "POSE":
                if BLENDER_VERSION >= 50:
                    _bones = {
                        armature_object.pose.bones[bone_name]
                        for bone_name in bone
                        if (bone_name in armature_object.pose.bones.keys())
                    }
                else:
                    _bones = {
                        armature_object.data.bones[bone_name]
                        for bone_name in bone
                        if (bone_name in armature_object.data.bones.keys())
                    }
            case _:
                for name in bone:
                    if name in armature_object.data.bones.keys():
                        _bones.add(armature_object.data.bones[name])

                    if name in armature_object.data.edit_bones.keys():
                        _bones.add(armature_object.data.edit_bones[name])

                    if name in armature_object.pose.bones.keys():
                        _bones.add(armature_object.pose.bones[name])

        for bone in _bones:
            match type(bone):
                case bpy.types.Bone:
                    bone.hide = visibility
                case bpy.types.EditBone:
                    bone.hide = visibility
                case bpy.types.PoseBone:
                    if BLENDER_VERSION >= 50:
                        bone.hide = visibility


def ADD_CreateArmatureObject(name: str = "Armature") -> bpy.types.Object:
    armature_data = bpy.data.armatures.new(name)
    armature_data.display_type = "STICK"
    armature_object = bpy.data.objects.new(name, armature_data)
    return armature_object


def ADD_RegisterBoneName(name: str):
    xnal_model_bone_names.append(name)


def GET_BoneNameByIndex(index: int):
    try:
        return xnal_model_bone_names[index]
    except Exception as error:
        print(error)
        return None


def ADD_BoneCollection(
        armature_object: bpy.types.Object, mesh_object: bpy.types.Object
):
    print(armature_object.type)

    armature: bpy.types.Armature = armature_object.data
    pose_bone_normal_color = random_color_rgb()
    pose_bone_select_color = random_color_rgb()
    pose_bone_active_color = random_color_rgb()

    if BLENDER_VERSION <= 36:
        bone_group = armature_object.pose.bone_groups.new(name=mesh_object.name)
        bone_group.color_set = "CUSTOM"
        bone_group.colors.normal = pose_bone_normal_color
        bone_group.colors.select = pose_bone_select_color
        bone_group.colors.active = pose_bone_active_color

        for bone_vertex_group_name in mesh_object.vertex_groups.keys():

            pose_bone = armature_object.pose.bones.get(bone_vertex_group_name)

            if pose_bone is not None:
                pose_bone.bone_group = bone_group

    elif BLENDER_VERSION >= 40:
        bone_collection = armature.collections.new(name=mesh_object.name)

        for bone_vertex_group_name in mesh_object.vertex_groups.keys():
            pose_bone = armature_object.pose.bones.get(bone_vertex_group_name)

            if pose_bone is not None:
                bone_collection.assign(pose_bone)
                pose_bone.color.palette = "CUSTOM"
                pose_bone.color.custom.normal = pose_bone_normal_color
                pose_bone.color.custom.select = pose_bone_select_color
                pose_bone.color.custom.active = pose_bone_active_color
