import re

import bpy


class XNAL_OT_WoW_Item_Split(bpy.types.Operator):
    """"""

    bl_label = ""
    bl_idname = "xnal.operator_wow_item_split"

    @classmethod
    def poll(cls, context):
        return True

    def execute(self, context):
        if (scene := context.scene) is not None:
            item_collection = bpy.data.collections.get("Items")

            if item_collection is None:
                item_collection = bpy.data.collections.new("Items")
                context.scene.collection.children.link(item_collection)

            for scene_object in scene.objects:
                if (
                        scene_object is not None
                        and scene_object.type == "MESH"
                        and re.match(r"[item[0-9_]", scene_object.name, re.IGNORECASE)
                        is not None
                ):
                    if scene_object.name not in item_collection.objects:
                        for collection in scene_object.users_collection:
                            collection.objects.unlink(scene_object)

                        item_collection.objects.link(scene_object)

        return {"FINISHED"}
