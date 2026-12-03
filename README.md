# Auto Select Parent

Click any part of an object hierarchy to select the whole block in Blender.

![Before: only the clicked part is selected. With Auto Parent enabled: the nearest parent block and its selectable descendants are selected.](docs/auto-select-parent.png)

## Install

Requires **Blender 4.2 or newer**. Tested in Blender **5.2.0 LTS**.

1. Download [auto_select_parent-1.1.0.zip](https://github.com/maxliebscher/blender-auto-select-parent/releases/download/v1.1.0/auto_select_parent-1.1.0.zip).
2. In Blender, open **Edit → Preferences → Add-ons**.
3. Open the **▾** menu, choose **Install from Disk…**, and select the ZIP.
4. Enable **Auto Select Parent** if it is not already enabled.

To build the ZIP from source, run `python build.py` in the repository folder. The ZIP is written to `dist/`.

## Use

The **Auto Parent** switch in the 3D Viewport header is on by default.

| Action | Result |
| --- | --- |
| Click a part | Select its direct parent and selectable descendants. |
| Shift-click a part | Add its block, or remove it if the whole block is already selected. |
| Click empty space | Clear the selectable viewport selection. |
| Turn Auto Parent off | Return to Blender's regular click selection. |

A leaf object selects its **direct parent** and that parent's selectable descendants. Clicking an object that has children selects **that object's own block**. The selected block parent becomes active. Objects without parents or children select normally.

Selection stops there: it does not climb through higher-level scene or world parents. For example, in `World → Vehicle → Wheel`, clicking the wheel selects the vehicle block; clicking the vehicle also selects the vehicle block. In `World → Vehicle → Wheel → Bolt`, clicking the bolt selects the wheel block.

A hierarchy alone cannot identify which parent represents an asset. If parts are parented directly to a world object, that world object is their direct parent; add a separate asset parent to give the block a boundary.

## Scope

- Works with clicks in the **3D Viewport**, in **Object Mode**.
- Uses actual object parenting, not collection membership. Objects must already be parented.
- Hidden, selection-locked, and excluded objects are left out. If the block parent cannot be selected, the clicked object stays active.
- Outliner selection, box selection, Edit Mode, and Pose Mode keep their normal behavior.
- Uses Blender's left- or right-click selection preference when the add-on is enabled. Re-enable the add-on after changing that preference.

No background polling, network access, or extra dependencies.

## Uninstall

1. Open **Edit → Preferences → Get Extensions**.
2. Filter for **Installed** extensions and find **Auto Select Parent**.
3. Open its **▾** menu and choose **Uninstall**.

Blender disables the add-on and removes its installed files. The viewport switch, click bindings, and registered classes are removed when the add-on is disabled. To keep it installed but inactive, uncheck it under **Preferences → Add-ons**.

Installation, disabling, re-enabling, and uninstallation were verified in Blender 5.2.0 LTS.

## License

[MIT](LICENSE).
