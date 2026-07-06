bl_info = {
    "name": "切换界面翻译",
    "author": "sbbtd",
    "version": (1, 0, 0),
    "blender": (3, 0, 0),
    "location": "顶部菜单栏",
    "description": "一键切换设置中的“翻译界面”选项。",
    "category": "界面",
}

import bpy


addon_keymaps = []


class WM_OT_toggle_translate_interface(bpy.types.Operator):
    bl_idname = "wm.toggle_translate_interface"
    bl_label = "切换语言"
    bl_description = "切换设置中的“翻译界面”选项"
    bl_options = {"REGISTER"}

    save_preferences: bpy.props.BoolProperty(
        name="保存偏好设置",
        description="切换后立即保存偏好设置",
        default=True,
    )

    def execute(self, context):
        view = context.preferences.view
        view.use_translate_interface = not view.use_translate_interface

        if self.save_preferences:
            bpy.ops.wm.save_userpref()

        state = "开启" if view.use_translate_interface else "关闭"
        self.report({"INFO"}, f"翻译界面：{state}")
        return {"FINISHED"}


def draw_topbar_button(self, context):
    self.layout.operator(
        WM_OT_toggle_translate_interface.bl_idname,
        text="切换语言",
        icon="WORLD",
    )


classes = (
    WM_OT_toggle_translate_interface,
)


def register_shortcut():
    keyconfig = bpy.context.window_manager.keyconfigs.addon
    if not keyconfig:
        return

    keymap = keyconfig.keymaps.new(name="Window", space_type="EMPTY")
    keymap_item = keymap.keymap_items.new(
        WM_OT_toggle_translate_interface.bl_idname,
        type="F8",
        value="PRESS",
    )
    addon_keymaps.append((keymap, keymap_item))


def unregister_shortcut():
    for keymap, keymap_item in addon_keymaps:
        keymap.keymap_items.remove(keymap_item)
    addon_keymaps.clear()


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.TOPBAR_MT_editor_menus.append(draw_topbar_button)
    register_shortcut()


def unregister():
    unregister_shortcut()
    bpy.types.TOPBAR_MT_editor_menus.remove(draw_topbar_button)
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
