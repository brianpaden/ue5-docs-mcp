# Landscape Sculpt Mode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-sculpt-mode-in-unreal-engine

> Application Version: 5.8

The **Landscape Sculpt Mode** provides direct control over the shape of the landscape terrain. Using a variety of brush types and configurations, you can raise, lower, smooth, flatten or otherwise modify the landscape’s heightmap data in real time. This mode offers hands-on sculpting for shaping hills, valleys, cliffs, and other terrain features directly in the viewport.

Sculpt mode operates on the currently-active **Edit Layer**, making every change non-destructive and reversible. Combined with procedural systems such as **Blueprint Brushes** and **Landscape Splines**, it provides for hybrid workflows that mix hand-sculpted terrain with procedural features.

![Tools available in Landscape Sculpt Mode](https://dev.epicgames.com/community/api/documentation/image/9c866680-2cd7-4e72-9082-85487070dad1)

## Tool Workflow

Once you've [created your Landscape](https://dev.epicgames.com/documentation/unreal-engine/creating-landscapes-in-unreal-engine?application_version=5.5), you have access to the other features of the Landscape tool. To use sculpting, select the **Sculpt** mode tab.

When you select Sculpt mode, the **Sculpt tool options** become available for choosing the type of sculpting tool along with the [brush style and falloff type](https://dev.epicgames.com/documentation/unreal-engine/landscape-brushes-in-unreal-engine?application_version=5.8) you want to use to apply their effects to your landscape heightmap using strokes.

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

- [Sculpt](https://dev.epicgames.com/documentation/unreal-engine/landscape-sculpt-mode-in-unreal-engine?application_version=5.8)
- [Smooth](https://dev.epicgames.com/documentation/unreal-engine/landscape-smooth-tool-in-unreal-engine?application_version=5.8)
- [Flatten](https://dev.epicgames.com/documentation/unreal-engine/landscape-flatten-tool-in-unreal-engine?application_version=5.8)
- [Ramp](https://dev.epicgames.com/documentation/unreal-engine/landscape-ramp-tool-in-unreal-engine?application_version=5.8)
- [Erosion](https://dev.epicgames.com/documentation/unreal-engine/landscape-erosion-tool-in-unreal-engine?application_version=5.8)
- [Hydro](https://dev.epicgames.com/documentation/unreal-engine/landscape-hydroerosion-tool-in-unreal-engine?application_version=5.8)
- [Noise](https://dev.epicgames.com/documentation/unreal-engine/landscape-noise-tool-in-unreal-engine?application_version=5.8)
- [Visibility](https://dev.epicgames.com/documentation/unreal-engine/landscape-visibility-tool-in-unreal-engine?application_version=5.8)
- [Mirror](https://dev.epicgames.com/documentation/unreal-engine/landscape-mirror-tool-in-unreal-engine?application_version=5.8)
- [Region Select](https://dev.epicgames.com/documentation/unreal-engine/landscape-region-selection-tool-in-unreal-engine?application_version=5.8)
- [Copy](https://dev.epicgames.com/documentation/unreal-engine/landscape-copy-tool-in-unreal-engine?application_version=5.8)
