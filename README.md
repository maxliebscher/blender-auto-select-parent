# Auto Select Parent

Click any part of an object hierarchy to select the whole block in Blender.

![Before: only the clicked part is selected. With Auto Parent enabled: the top-level parent and all selectable descendants are selected.](docs/auto-select-parent.png)

## Install

Requires **Blender 4.2 or newer**. Tested in Blender **5.2.0 LTS**.

1. Download [auto_select_parent-1.0.0.zip](https://github.com/maxliebscher/blender-auto-select-parent/releases/download/v1.0.0/auto_select_parent-1.0.0.zip).
2. In Blender, open **Edit → Preferences → Add-ons**.
3. Open the **▾** menu, choose **Install from Disk…**, and select the ZIP.
4. Enable **Auto Select Parent** if it is not already enabled.

To build the ZIP from source, run `python build.py` in the repository folder. The ZIP is written to `dist/`.

## Use

The **Auto Parent** switch in the 3D Viewport header is on by default.

| Action | Result |
| --- | --- |
| Click a part | Select its top-level parent and selectable descendants. |
| Shift-click a part | Add its block, or remove it if the whole block is already selected. |
| Click empty space | Clear the selectable viewport selection. |
| Turn Auto Parent off | Return to Blender's regular click selection. |

The top-level parent becomes the active object. Nested parents are followed all the way to the root. Objects without a parent select normally.

## Scope

- Works with clicks in the **3D Viewport**, in **Object Mode**.
- Uses actual object parenting, not collection membership. Objects must already be parented.
- Hidden, selection-locked, and excluded objects are left out. If the root cannot be selected, the clicked object stays active.
- Outliner selection, box selection, Edit Mode, and Pose Mode keep their normal behavior.
- Uses Blender's left- or right-click selection preference when the add-on is enabled. Re-enable the add-on after changing that preference.

No background polling, network access, or extra dependencies.

## License

[MIT](LICENSE).
