import bpy

from .XPS_Import import Import_Xps_Model_Op
from .armature_tools import xnal_armature_operators
from .modules.ALXCompatibilityLayer.ALXCompatibilityLayer import UILayout
from .xps_tools import Export_Xps_Model_Op, Export_Xps_Pose_Op, Import_Xps_Pose_Op


class XNAL_RootPanel:
    """"""

    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "XNALara"

    scale: int = 0


class XNAL_PT_ObjectPanel(XNAL_RootPanel, bpy.types.Panel):
    bl_idname = "XNAL_PT_object_panel"
    bl_label = ""

    def draw_header(self, context):
        if (layout := self.layout) is not None:
            layout = layout

            layout.label(text="XNALara IO Tools")

            if (
                    context.region is not None
                    and (_width := context.region.width) is not None
            ):
                if _width >= 265:
                    r = layout.grid_flow(
                        columns=2 if _width >= 350 else 1,
                        even_columns=True,
                        row_major=True,
                        align=False,
                    )

                    i_b = r.row(align=True)
                    i_b.label(text="", icon="OBJECT_DATA")
                    i_b.operator(Import_Xps_Model_Op.bl_idname, text="", icon="IMPORT")
                    i_b.label(text="", icon="POSE_HLT")
                    i_b.operator(Import_Xps_Pose_Op.bl_idname, text="", icon="IMPORT")

                    o_b = r.row(align=True)
                    o_b.label(text="", icon="OBJECT_DATA")
                    o_b.operator(Export_Xps_Model_Op.bl_idname, text="", icon="EXPORT")
                    o_b.label(text="", icon="POSE_HLT")
                    o_b.operator(Export_Xps_Pose_Op.bl_idname, text="", icon="EXPORT")

    def draw(self, context):
        if (layout := self.layout) is not None:
            layout = layout

            if (
                    context.region is not None
                    and (_width := context.region.width) is not None
            ):
                if _width < 265:
                    gf = layout.grid_flow(row_major=True, align=False)

                    i_b = gf.row(align=True)
                    i_b.label(text="", icon="OBJECT_DATA")
                    i_b.operator(Import_Xps_Model_Op.bl_idname, text="", icon="IMPORT")
                    i_b.label(text="", icon="POSE_HLT")
                    i_b.operator(Import_Xps_Pose_Op.bl_idname, text="", icon="IMPORT")

                    o_b = gf.row(align=True)
                    o_b.label(text="", icon="OBJECT_DATA")
                    o_b.operator(Export_Xps_Model_Op.bl_idname, text="", icon="EXPORT")
                    o_b.label(text="", icon="POSE_HLT")
                    o_b.operator(Export_Xps_Pose_Op.bl_idname, text="", icon="EXPORT")

                if 350 > _width >= 265:
                    UILayout.separator(layout, type="SPACE")
                    UILayout.separator(layout, type="SPACE")

                UILayout.separator(layout, type="LINE")

                layout.operator(
                    xnal_armature_operators.XNAL_OT_WoW_Item_Split.bl_idname,
                    text="Split Items to Collection",
                    icon="GROUP",
                )

                b_has_armature = next(
                    (
                        True
                        for obj in context.selected_objects
                        if obj.type == "ARMATURE"
                    ),
                    False,
                )

                column = layout.column()
                column.enabled = b_has_armature

                xnal_bone_panel(column)
                xnal_animation_panel(column)


def xnal_bone_panel(layout: bpy.types.UILayout):
    col = layout.column()

    col.label(text="Hide Bones:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.bones_hide_by_name", text="Unused")
    r.operator("xps_tools.bones_hide_by_vertex_group", text="Vertex Group")
    r = c.row(align=True)
    r.operator("xps_tools.bones_show_all", text="Show All")

    col = layout.column()

    col.label(text="BoneDict:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.bones_dictionary_generate", text="Generate BoneDict")
    r = c.row(align=True)
    r.operator("xps_tools.bones_dictionary_rename", text="Rename Bones")
    r = c.row(align=True)
    r.operator("xps_tools.bones_dictionary_restore_name", text="Restore Names")

    col = layout.column()

    col.label(text="Rename Bones:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.bones_rename_to_blender", text="XPS to Blender")
    r = c.row(align=True)
    r.operator("xps_tools.bones_rename_to_xps", text="Blender To XPS")

    col = layout.column()

    col.label(text="Connect Bones:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.bones_connect", text="Connect All").connectBones = True
    r = c.row(align=True)
    r.operator("xps_tools.bones_connect", text="Disconnect All").connectBones = False
    col.label(text="New Rest Pose:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.new_rest_pose", text="New Rest Pose")


def xnal_animation_panel(layout: bpy.types.UILayout):
    col = layout.column()

    col.label(text="Import:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.import_poses_to_keyframes", text="Poses to Keyframes")

    col = layout.column()

    col.label(text="Export:")
    c = col.column(align=True)
    r = c.row(align=True)
    r.operator("xps_tools.export_frames_to_poses", text="Frames to Poses")
