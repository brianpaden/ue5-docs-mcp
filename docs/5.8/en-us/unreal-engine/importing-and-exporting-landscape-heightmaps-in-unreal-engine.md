# Importing and Exporting Landscape Heightmaps

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-and-exporting-landscape-heightmaps-in-unreal-engine

> Application Version: 5.8

How to import and export your custom Landscape heightmaps using Unreal Engine

The Unreal Engine Landscape system stores height data in a heightmap, a grayscale image that uses black and white color values to store terrain elevations. In a heightmap, a value of pure black (0 in all RGB color channels) represents the lowest point and a value of pure white (255 in all RGB color channels for an 8-bit channel, 65535 for a 16-bit image) represents the highest point.

![Heightmap Example](https://dev.epicgames.com/community/api/documentation/image/6a89af6b-beb4-456f-8795-bc5b1d98b855)

_An example of a grayscale heightmap exported from Gaea showing mountains_

*An example of a grayscale heightmap exported from Gaea.*

Unreal Engine supports heightmaps created using terrain generation applications (such as Gaea, World Machine, Terragen, or Houdini) or handpainted in image editing applications using the following formats:

- 16-bit grayscale PNG
- 8-bit grayscale r8
- 16-bit grayscale r16

> [!NOTE]
> Unreal Engine also supports RAW format heightmaps using a JSON sidecar file. For more information, see [Landscape Technical Guide](landscape-technical-guide-in-unreal-engine.md).

## Importing a Custom Heightmap

Imported Heightmaps can be used when creating a landscape or applied to an existing landscape using the **Import** tool. Unreal Engine also supports large world creation using [World Partition](building-virtual-worlds/world-partition) and the ability to import tiled heightmaps.

### Import Heightmap for New Landscape

To import a heightmap during landscape creation:

![Importing a Heightmap to a New Landscape](https://dev.epicgames.com/community/api/documentation/image/b1b664b4-b5c5-42c8-8004-5cd1b162b4e3)

_Settings menu for importing a heightmap onto a new landscape_

1. Enter **Landscape** mode.
2. Click **Import from File**. If using [World Partition](building-virtual-worlds/world-partition), adjust the following additional settings. Adjust the **World Partition Grid Size**. Adjust the **World Partition Region Size**.
3. Click the button next to **Heightmap File** and select your heightmap. If your heightmap is tiled (the name contains x/y tile coordinates, like `filename_x0_y0.png`, Unreal Engine asks if you would like to use the tiled image path. Click **Yes** to continue.
4. Calculate the Z scale for your heightmap. The Z scale equation is (Max height of your heightmap in meters) x (100 to convert to centimeters) x 0.001953125. For more information on calculating Z scale, see [Landscape Technical Guide](landscape-technical-guide-in-unreal-engine.md). > [!NOTE] > You may be required to adjust the X and Y scale of your heightmap based on the application used to generate it. Refer to the application's documentation for details.
5. Click **Import**.

### Import Heightmap for an Existing Landscape

To import a heightmap onto an existing landscape:

![Importing a Heightmap to an Existing Landscape](https://dev.epicgames.com/community/api/documentation/image/536b8e8f-57cd-48ca-918f-f583a3ce5cbb)

_Settings menu for importing a heightmap onto an existing landscape_

1. Enter **Landscape** mode.
2. In **Manage** mode, click the **Import** tool.
3. Click the button next to **Heightmap File** and select your heightmap. If your heightmap is tiled the name contains x/y tile coordinates, like `filename_x0_y0.png`, Unreal Engine will ask if you would like to use the tiled image path. Click **Yes** to continue.
4. Adjust the settings as needed. For more information, see [Landscape Import Settings](importing-and-exporting-landscape-heightmaps-in-unreal-engine.md#landscape-import-settings).
5. Adjust the **Import Type**. If you are using [World Partition](building-virtual-worlds/world-partition), select **Subregion**.
6. Adjust the **Mode** option to **All**.
7. Click **Import**.

## Landscape Import Settings

### Import Settings - New Landscape

| Option | Description |
| --- | --- |
| **Flip Y Axis** | Flips the Y coordinate of the imported file. This is used to resolve issues where tiled heightmaps do not fit together properly when imported. |
| **World Partition Grid Size** | Defines the number of Landscape Streaming Proxies per landscape component used along the X and Y axis. Requires [World Partition](building-virtual-worlds/world-partition). |
| **World Partition Region Size** | Defines the number of landscape components per World Partition Region on each axis. Requires [World Partition](building-virtual-worlds/world-partition). |
| **Heightmap File** | Selects which heightmap file to import. |
| **Heightmap Resolution** | Defines the heightmap resolution. Unreal Engine reads this from your heightmap file and auto populates it with the correct value. |
| **Material** | Defines the landscape material initially applied to the landscape. |
| **Layer Alphamap Type** | Defines whether the new landscape target layers that are created are **Additive** or **Layered** (weight blended). Only available when you have selected a default material. |
| **Default Layer Asset Path** | Defines the default content folder to create and search for Layer Info assets. |
| **Layers** | Shows the target landscape layers that will be created on import. Only available when you have selected a default material. Image files to import into each target layer can be optionally specified here. |
| **Location** | Defines the location of the new landscape. |
| **Rotation** | Defines the rotation of the new landscape. |
| **Scale** | Defines the distance between each vertex on the new landscape. For more information on calculating landscape scale, see [Landscape Technical Guide](landscape-technical-guide-in-unreal-engine.md). |
| **Section Size** | Defines the number of quads in a landscape section. One section is the unit of LOD transition during landscape rendering. |
| **Sections Per Component** | Defines the number of sections in each landscape component.This value and Section Size determine the size of each landscape component. For more information on landscape components, see [Landscape Technical Guide](landscape-technical-guide-in-unreal-engine.md). |
| **Number of Components** | Determines the number of components in the X and Y axis. This value determines the overall size of the landscape. |
| **Overall Resolution** | Displays the final overall resolution of the landscape. |
| **Total Components** | Displays the total number of components in the landscape. |

### Import Settings - Existing Landscape

| Option | Description |
| --- | --- |
| **Heightmap File** | Selects which heightmap file to import. |
| **Import Type** | Determines the handling of the imported height data. This drop down has the following options: **Original**: Imports the heightmap data at the gizmo location and at the original size. **Expand**: Imports the data at the gizmo location and expands the data to fit the landscape. **Resample**: Resamples the imported data to fit the landscape. **Subregion**: Imports the heightmap data at the gizmo location without resolution checks. |
| **Flip Y Axis** | Flips the Y coordinate of the imported file. This is used to resolve issues where tiled heightmaps do not fit together properly when imported. |
| **Import Resolution** | Defines the imported heightmap resolution. Unreal Engine reads this from your heightmap file and auto populates it with the correct value. |
| **Layers** | Shows the landscape layers that will be created on import. Only available when you have selected a default material. Image files to import into each target layer can be optionally specified here. |
| **Mode** | Determines whether to import only the loaded regions or all regions. |
| **Snap Gizmo to Landscape grid** | Determines the handling of the imported height data. This drop down has the following options: **None**: No snapping. **Texel**: Snap using texel size. **Component**: Snaps using landscape component size. |
| **Edit Layers** | Displays the edit layers contained in the landscape. The imported data will go in the selected edit layer. New edit layers can also be created by clicking the **+** button. |
| **Edit Blueprint Layers** | Displays the edit layer blueprint brushes that are present in the selected edit layer. |

## Exporting a Heightmap

Unreal Engine can export your heightmap file as a 16-bit grayscale .png or a 16-bit grayscale .r16 file with a variety of supported options.

### Export Heightmap

To export your heightmap:

![Exporting a Heightmap from an Existing Landscape](https://dev.epicgames.com/community/api/documentation/image/395d4444-1a21-4887-8fe7-0957d26821a3)

_Settings menu for exporting a heightmap from an existing landscape._

1. Enter **Landscape** mode.
2. In **Manage** mode, click the **Import** tool.
3. Click **Export**.
4. Click the checkbox button next to **Heightmap File** and then click the button next to the text box to open a file browser window to select your heightmap.
5. Name your file and select the **Save as type**. Once done, click the **Save** button.
6. Adjust the settings as needed. For more information, see [Landscape Export Settings](importing-and-exporting-landscape-heightmaps-in-unreal-engine.md#landscape-export-settings).
7. Click **Export**.

## Landscape Export Settings

| Option | Description |
| --- | --- |
| **Heightmap File** | Selects the file name and file location of the new exported heightmap file. |
| **Flip Y Axis** | Flips the Y coordinate of the exported file. |
| **Export Single File** | Exports the heightmap as a single file. Exports the heightmap as a tiled heightmap, if false. Requires [World Partition](building-virtual-worlds/world-partition). |
| **Export Selected Edit Layer** | Exports the selected edit layer. If false, will export the blended result of all edit layers. |
| **Layers** | Shows the landscape target layers that can be exported. Target layers can also be exported by clicking their checkboxes and selecting file names. |
| **Snap Gizmo to Landscape grid** | Determines the handling of the imported height data. This drop down has the following options: **None**: No snapping. **Texel**: Snap using texel size. **Component**: Snaps using landscape component size. |
| **Edit Layers** | Displays the edit layers contained in the landscape. If **Export Selected Edit Layer** is checked, then only the selected edit layer contents will be exported. |
| **Edit Layer Blueprint Brushes** | Displays the edit layer blueprint brushes that are contained in the selected edit layer. |
