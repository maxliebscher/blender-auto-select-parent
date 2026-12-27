# SPDX-License-Identifier: MIT
# Copyright (c) 2026 maxliebscher

bl_info = {
    "name": "Auto Select Parent",
    "author": "maxliebscher",
    "version": (1, 1, 0),
    "blender": (4, 2, 0),
    "location": "3D View header > Auto Parent",
    "description": "Click any part to select its whole parent block",
    "category": "Object",
}

import bpy
from bpy.props import BoolProperty, IntVectorProperty

_keymaps = []


def preferences(context):
    addon = context.preferences.addons.get(__package__ or __name__)
    return addon.preferences if addon else None


class ASP_Preferences(bpy.types.AddonPreferences):
    bl_idname = __package__ or __name__

    enabled: BoolProperty(
        name="Auto Parent", default=True,
        description="Click a part to select its nearest parent block",
    )

    def draw(self, context):
        self.layout.prop(self, "enabled")
        self.layout.label(text="Object Mode: click a part to select the whole block.")
        self.layout.label(text="Shift-click: add or remove a block.")


class ASP_OT_select(bpy.types.Operator):
    bl_idname = "view3d.auto_select_parent"
    bl_label = "Select Parent Block"
    bl_description = "Select the nearest parent block and its selectable descendants"
    bl_options = {'UNDO'}

    location: IntVectorProperty(size=2, options={'HIDDEN', 'SKIP_SAVE'})
    extend: BoolProperty(default=False, options={'HIDDEN', 'SKIP_SAVE'})

    @classmethod
    def poll(cls, context):
        prefs = preferences(context)
        return (context.area is not None and context.area.type == 'VIEW_3D'
                and context.region is not None and context.region.type == 'WINDOW'
                and context.mode == 'OBJECT' and prefs is not None and prefs.enabled)

    def invoke(self, context, event):
        self.location = (event.mouse_region_x, event.mouse_region_y)
        return self.execute(context)

    def execute(self, context):
        previous = set(context.selected_objects)
        old_active = context.view_layer.objects.active
        # Use Blender's native viewport picking.
        bpy.ops.view3d.select('EXEC_DEFAULT', location=self.location,
                             deselect_all=True, select_passthrough=False)
        hit = context.view_layer.objects.active
        if hit is None or not hit.select_get():
            if self.extend:
                for obj in previous:
                    obj.select_set(True)
                context.view_layer.objects.active = old_active
            else:
                context.view_layer.objects.active = None
            return {'FINISHED'}

        # A parent object is already a block; a leaf uses its direct parent.
        # Do not climb into scene-wide grouping parents.
        root = hit if hit.children else (hit.parent or hit)
        selectable = set(context.selectable_objects)
        block = {obj for obj in (root, *root.children_recursive) if obj in selectable}
        remove = self.extend and block.issubset(previous)
        wanted = ((previous - block) if remove else (previous | block)) if self.extend else block
        for obj in set(context.selected_objects) - wanted:
            obj.select_set(False)
        for obj in wanted:
            obj.select_set(True)
        if remove:
            active = old_active if old_active in wanted else next(iter(wanted), None)
        else:
            active = root if root in block else hit
        context.view_layer.objects.active = active
        return {'FINISHED'}


def draw_header(self, context):
    prefs = preferences(context)
    if prefs is not None and context.mode == 'OBJECT':
        self.layout.prop(prefs, "enabled", text="Auto Parent", toggle=True)


_classes = (ASP_Preferences, ASP_OT_select)


def register():
    for cls in _classes:
        bpy.utils.register_class(cls)
    bpy.types.VIEW3D_HT_header.append(draw_header)
    config = bpy.context.window_manager.keyconfigs.addon
    if config:
        km = config.keymaps.new(name='Object Mode', space_type='EMPTY')
        prefs = getattr(bpy.context.window_manager.keyconfigs.active, 'preferences', None)
        button = 'RIGHTMOUSE' if getattr(prefs, 'select_mouse', 'LEFT') == 'RIGHT' else 'LEFTMOUSE'
        event_value = 'CLICK' if button == 'LEFTMOUSE' else 'PRESS'
        for shift in (False, True):
            item = km.keymap_items.new(ASP_OT_select.bl_idname, button, event_value, shift=shift)
            item.properties.extend = shift
            _keymaps.append((km, item))


def unregister():
    for km, item in _keymaps:
        try:
            km.keymap_items.remove(item)
        except RuntimeError:
            pass
    _keymaps.clear()
    bpy.types.VIEW3D_HT_header.remove(draw_header)
    for cls in reversed(_classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
