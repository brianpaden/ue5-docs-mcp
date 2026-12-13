# Solidworks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-datasmith-with-solidworks-in-unreal-engine

> Application Version: 5.8

Describes how to install the Datasmith Solidworks Exporter plugin, how to get Solidworks content into Unreal Engine, and how Datasmith coverts Solidworks content.

This page describes how to install the Datasmith Solidworks Exporter plugin, how to get Solidworks content into Unreal Engine using Datasmith, and how Datasmith imports scenes from Solidworks into Unreal Engine.

## Download and install the Solidworks Exporter Plugin

To export Solidworks content with Datasmith, download and install the **Solidworks Exporter** plugin from the [Datasmith Export Plugins](https://www.unrealengine.com/en-US/datasmith/plugins) page.

Make sure to download the plugin for the version of Unreal Engine you plan to use.

To see what versions of Solidworks the plugin supports, see .

### Install the Solidworks Exporter Plugin

Before you install the Solidworks Exporter plugin:

- Uninstall any previous versions of the plugin from your machine.
- Make sure that Solidworks is not running on your machine.

To install the plugin, open the installer and follow the instructions.

> [!NOTE]
> If the plugin installer detects multiple versions of Solidworks on your machine, and at least one of these versions is supported, it will install the export plugin for all of the Solidworks versions it detects.

### Uninstall the Solidworks Exporter Plugin

To uninstall the plugin, locate it in the Windows **Control Panel**, and remove it as you would any other Windows application.

## Datasmith Workflows for Solidworks

You can get Solidworks content into Unreal Engine in the following ways:

- Export a Solidworks scene as a `.udatasmith` file, and import it into Unreal Engine.
- Use Direct Link to preview changes to your Solidworks scene in Unreal Engine in real time.

### Export Content From Solidworks

To export Solidworks content as a `.udatasmith` file, you need to:

1. [Install the Solidworks Exporter Plugin](using-datasmith-with-solidworks-in-unreal-engine.md).
2. In Solidworks, load the scene you want to export.
3. From the main toolbar, open the Save menu (floppy disk icon), and select Save As. ![Save As button in Solidworks](https://dev.epicgames.com/community/api/documentation/image/26995808-e7ec-471c-9c5b-4db14cbd2ea9)
4. In the **Save As** window, set **Save as type** to **Unreal Engine (`*.udatasmith`)**.

Datasmith saves your scene as a `.udatasmith` file that you can import into Unreal Engine. For details, see [Importing Datasmith Content into Unreal Engine](importing-datasmith-content-into-unreal-engine.md).

> [!TIP]
> If you need to perform additional cleaning, merging, or other modifications to Solidworks data during the import process, you can use Dataprep. For details, see .

### Preview Solidworks Content with Direct Link

Instead of manually re-importing a Solidworks scene into Unreal Engine every time you make a change, you can set up a Datasmith DirectLink between Solidworks and Unreal Engine to preview changes to your scene in real time. When you set up a Direct Link, the Unreal Engine preview updates whenever you make a change to the scene in Solidworks.

For more information, see [Using Datasmith Direct Link](using-datasmith-direct-link-in-unreal-engine.md).

In Solidworks, Datasmith Direct Link is available from the Unreal Engine tab of the main toolbar.

![Image](https://dev.epicgames.com/community/api/documentation/image/dc69c238-6ade-4935-92ea-a38ee0ff5836)

> [!NOTE]
> You must [Install the Solidworks Exporter Plugin](using-datasmith-with-solidworks-in-unreal-engine.md) to access Datasmith features, including DirectLink, in Solidworks.

## How Datasmith Imports Content from Solidworks

This section describes what happens when you use Datasmith to convert and import objects from Solidworks scenes into elements in an Unreal Engine Project. Datasmith follows the process outlined in the [Datasmith Overview](working-with-content/datasmith/Overview/) and About the Datasmith Import Process, but adds some special translation behavior that is specific to Solidworks.

### Solidworks Feature Support

The Datasmith Solidworks exporter supports the following features:

- Product structure
- Solid geometry
- Textures and materials
- Display states
- Configurations
- Metadata

The following features are **not** supported.

- Animations
- Lights
- Cameras
- Construction geometry: points, curves, planes

### Converted Entities

When you import a `.udatasmith` file into Unreal Engine, Datasmith converts the following Solidworks entities into their Unreal Engine counterparts:

| Solidworks | Unreal Engine |
| --- | --- |
| Sub-assembly | Actor |
| Part | Static Mesh |
| Part Instance | Static Mesh Actor |
| Configuration | Variant |
| Display State | Variant |
| Appearance | Material |

### Solidworks Data Loading Models

When you open an assembly file, Solidworks can load its active components as either **lightweight** or **fully resolved**. Depending on the selected mode, data from the model may or may not be available in Solidworks.

We recommend opening assemblies in **fully resolved** mode to guarantee that the most amount of information will be transferred through Datasmith.
For more information, see Solidworks documentation on [Components](http://help.solidworks.com/2021/english/SolidWorks/sldworks/c_lightweight_components_swassy.htm).

### Materials and UVs

Solidworks does not have data for UVs associated with parts. Unlike Unreal Engine, Solidworks stores mapping information per material. When exporting data into a `.udatasmith` file, the Datasmith exporter bakes UVs into the static meshes using the material information. So, if a part is instantiated several times in the Solidworks assembly, and each part instance uses different materials, it may end up with multiple static meshes in Unreal Engine.

### Configurations and Display States

If the Solidworks model has display states or configurations, Datasmith may create a Level Variant Set asset. This asset will hold the translated variant entity.
For more information, see Solidworks documentation on [Configurations](http://help.solidworks.com/2021/english/SolidWorks/sldworks/c_Configurations_Overview.htm).

### Metadata

When you import a SolidWorks file, Datasmith adds a minimal amount of pre-set metadata to each Static Mesh Actor it creates, to indicate the part name and assembly of that mesh in the original SolidWorks design. Datasmith does not currently carry over any custom metadata properties that you add to your parts and assemblies.
