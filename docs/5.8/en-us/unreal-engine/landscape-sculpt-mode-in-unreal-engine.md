# Landscape Sculpt Mode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-sculpt-mode-in-unreal-engine

> Application Version: 5.8

Guide to the Landscape tool's Sculpt mode.

The **Landscape Sculpt Mode** provides direct control over the shape of the landscape terrain. Using a variety of brush types and configurations, you can raise, lower, smooth, flatten or otherwise modify the landscape’s heightmap data in real time. This mode offers hands-on sculpting for shaping hills, valleys, cliffs, and other terrain features directly in the viewport.

Sculpt mode operates on the currently-active **Edit Layer**, making every change non-destructive and reversible. Combined with procedural systems such as **Blueprint Brushes** and **Landscape Splines**, it provides for hybrid workflows that mix hand-sculpted terrain with procedural features.

![Tools available in Landscape Sculpt Mode](https://dev.epicgames.com/community/api/documentation/image/9c866680-2cd7-4e72-9082-85487070dad1)

## Tool Workflow

Once you've [created your Landscape](creating-landscapes-in-unreal-engine.md), you have access to the other features of the Landscape tool. To use sculpting, select the **Sculpt** mode tab.

When you select Sculpt mode, the **Sculpt tool options** become available for choosing the type of sculpting tool along with the [brush style and falloff type](landscape-brushes-in-unreal-engine.md) you want to use to apply their effects to your landscape heightmap using strokes.

![Brush-type-and-falloff-menu](https://dev.epicgames.com/community/api/documentation/image/47e381dc-1f2d-4b6c-9e2d-aecbe5fea7de)

[Video: 1_wzgcvjko](https://dev.epicgames.com/community/api/cms/videos/1_wzgcvjko/embed.html)

With your Sculpting tool selected, you can now use the following controls to start sculpting your landscape:

| Common Controls | Operation |
| --- | --- |
| **Left Mouse Button** | Performs a stroke that applies an additive application of the selected tool's effects to the heightmap and raises the terrain. |
| **Left Mouse Button + Shift** | Performs a stroke that applies a subtractive application of the selected tool's effects to the heightmap and lowers the terrain. |
| **Ctrl + Z** | Undo last stroke. |
| **Ctrl + Y** | Redo last undone stroke. |

## Sculpting Tools

Use the **Sculpting Tools** to modify the shape of your Landscape in various ways. Explore the different sculpting selections available below:

- [Sculpt](landscape-sculpt-mode-in-unreal-engine.md)
- [Smooth](landscape-smooth-tool-in-unreal-engine.md)
- [Flatten](landscape-flatten-tool-in-unreal-engine.md)
- [Ramp](landscape-ramp-tool-in-unreal-engine.md)
- [Erosion](landscape-erosion-tool-in-unreal-engine.md)
- [Hydro](landscape-hydroerosion-tool-in-unreal-engine.md)
- [Noise](landscape-noise-tool-in-unreal-engine.md)
- [Visibility](landscape-visibility-tool-in-unreal-engine.md)
- [Mirror](landscape-mirror-tool-in-unreal-engine.md)
- [Region Select](landscape-region-selection-tool-in-unreal-engine.md)
- [Copy](landscape-copy-tool-in-unreal-engine.md)
