# IFC Files

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-ifc-files-into-unreal-engine-using-datasmith

> Application Version: 5.8

Describes special considerations that apply only when you use Datasmith to bring scenes from IFC files into the Unreal Editor.

This page describes how Datasmith imports scenes from Industry Foundation Classes (IFC) files into Unreal Editor. It follows the basic process outlined by the  and Datasmith Import Process pages, but adds some special translation behavior that is specific to IFC. If you're planning to use Datasmith to import scenes from IFC into Unreal Editor, reading this page can help you understand how your scene is translated, and how you can work with the results in Unreal Editor.

![IFC Viewer](https://dev.epicgames.com/community/api/documentation/image/1cadeeba-25ae-48b3-a242-a641f1e41c6a)

_IFC Viewer_

![Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/d9f13355-8b08-4c55-be8e-28d8530b510b)

_Unreal Engine_

## IFC Workflow

Datasmith uses a direct workflow for IFC. This means that to get the content of an IFC file into Unreal Engine using Datasmith, you need to:

1. Save the `.ifc` file.
2. Activate the **Importers > Datasmith CAD Importer** plugin for your project.
3. Use the Datasmith **IFC** importer available in the Toolbar of the Unreal Editor to import your `.ifc` file. See [Importing Datasmith Content into Unreal Engine](importing-datasmith-content-into-unreal-engine.md).

> [!TIP]
> To learn more about other types of Datasmith workflows, see .

### Supported IFC versions

Datasmith currently supports the **IFC2x Editions 2, 3 and 4** format.

For details about IFC formats and specifications, see the [buildingSMART International technical site](https://technical.buildingsmart.org/standards/ifc).

## Scene Hierarchy

Datasmith creates an Actor for each object in your IFC scene and gives each Actor a name that matches its corresponding object, prefaced by the object's IFC type. The Datasmith scene arranges the Actors into a hierarchy of parent-child relationships that closely matches the way your IFC objects are organized: sites contain buildings, buildings contain storeys, storeys contain walls, doors, spaces, and so on.

![IFC Scene Hierarchy Comparison](https://dev.epicgames.com/community/api/documentation/image/d0855ec9-9761-4888-a948-7bbeb1a11c6b)

_IFC Scene Hierarchy Comparison_

*Left: an IFC hierarchy shown in IFC Viewer. Center: an IFC hierarchy shown in Open IFC Viewer. Right: the same hierarchy in Unreal Engine. Click for full image.*

You may notice a few differences:

- In the Unreal Editor **Outliner**, shown above on the right, the Actors at each level of the hierarchy are always ordered alphabetically. This may cause visual differences in ordering siblings between Unreal Engine and other IFC viewing and editing applications, but the parent-child relationships remain unchanged.
- An IFC file can have multiple objects with the same name, but each Actor in the Unreal Engine level needs to have a unique name. Datasmith appends a different numeric suffix to distinguish between objects that share the same name.
- Datasmith only allows alphanumeric characters, underscores, and hyphens in Actor names. All other characters are changed to underscores.

> [!NOTE]
> These minor visual differences do not affect unique IDs or other data assigned to the IFC objects. These values are preserved by Datasmith in [metadata](importing-ifc-files-into-unreal-engine-using-datasmith.md#metadata) assigned to each Actor. You can create best-practice IFC workflows in Unreal Engine by leveraging these metadata values.

## Lights and Cameras

The IFC specification does not define light emitters or cameras in the same way as Unreal Engine or other 3D design and visualization tools.

- Lights in IFC are treated as building elements. These objects do not have measurements of the properties required for realtime rendering, such as illumination radii, intensity, color, and so on. Datasmith imports each ifcLamp element as an Actor in the Datasmith Scene, the same way it imports all other types of objects from the IFC file. However, Datasmith does not create any light sources for them, like [Point Lights](building-virtual-worlds/lighting-and-shadows/light-types-and-mobility/Point), [Spot Lights](building-virtual-worlds/lighting-and-shadows/light-types-and-mobility/Spot), [Rectangular Area Lights](building-virtual-worlds/lighting-and-shadows/light-types-and-mobility/RectLights), and so on.
- Cameras are not part of the IFC specification, nor can an IFC file save viewpoints on the scene. Therefore, Datasmith does not create any cameras in the Datasmith Scene.

## Materials

For each surface material that Datasmith finds in your IFC scene, it creates a [Material Asset](designing-visuals-rendering-and-graphics/materials) in Unreal Engine with the same name, and places that Material in the **Materials** folder next to your Datasmith Scene Asset. Datasmith assigns these Material Assets to the Static Mesh Assets it creates in order to shade their surfaces.

- Each Material in the **Materials** folder is a [Material Instance](designing-visuals-rendering-and-graphics/materials/material-instances) that exposes properties set in the IFC file: color values, transparency values, specular colors, and so on. Double-click one of these Material Assets to open it in the Material Instance Editor: ![Material Instance created for IFC](https://dev.epicgames.com/community/api/documentation/image/3f284606-22e3-4cd2-b801-4f537dc584bf) *Click for full image.* You can change the exposed properties in the **Details** panel to modify the way the Material looks when applied to a surface. For example, the Material shown above exposes properties for its base color and transparency. > [!NOTE] > Unlike some other file formats and design applications Datasmith works with, IFC does not offer deep controls over the physical characteristics of surface properties. When Datasmith translates Materials from an IFC file, it preserves your original properties as faithfully as possible. However, the results are not typically lifelike or well-suited to the physically based rendering of the Unreal Engine. Typically, you'll want to replace the default Materials that Datasmith creates and assigns to your Static Mesh Assets. You can author your own physically based Materials in Unreal Engine, or import physically based Materials from other sources—for example, from the Marketplace tab of the Epic Games Launcher.
- Datasmith also creates a set of parent Materials in the **Materials/Master** folder. Each of these is the parent of at least one of the Material Assets in the **Materials** folder. You can edit these parent Materials to have greater control over the Material graphs that defines how each surface appears, to expose additional parameters to child instances, or to change the way the exposed parameters are taken into account during rendering. > [!NOTE] > Changing a parent Material also automatically changes all Material Instances that inherit from that parent. It is a good idea to duplicate a parent Material before you modify it, make your changes to the duplicate, then update specific Material Instances to use the new duplicate as their parent. For details, see [Modifying a Datasmith Master Material](modifying-a-datasmith-master-material-in-unreal-engine.md).

## Metadata

Datasmith records the properties of each object it imports from the IFC file, and saves those property values as Datasmith Metadata on the Actor it creates to represent that object. You can access this metadata in the Unreal Editor or at runtime in the Unreal Engine.

![IFC properties and Datasmith Metadata](https://dev.epicgames.com/community/api/documentation/image/674a8aa8-d818-4e9d-be25-757da19a3602)

_IFC properties and Datasmith Metadata_

*Left: properties in an IFC file. Right: Datasmith Metadata built from those properties. Click for full image.*

### How Datasmith Converts Properties from IFC Files

IFC properties are organized into groups. For example, the image above shows several groups: **PSet\_Revit\_Mechanical**, **PSet\_Revit\_Dimensions**, **PSet\_Revit\_Identity Data**, and so on. However, Datasmith Metadata is always a flat list of keys and values. If your IFC properties contain any groups, as shown above, Datasmith flattens the hierarchy, putting all metadata keys from all groups into a single flat list. The group names themselves are discarded.

![IFC Properties in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/ba740d94-dec2-47be-b87b-1ee7210633be)

_IFC Properties in Unreal Engine_

*IFC Properties in Unreal Engine.*

## Credits

- IFC building courtesy of <https://github.com/buildingSMART/Sample-Test-Files/tree/master/IFC%202x3/Schependomlaan>. © original owners. This work is licensed under the Creative Commons Attribution 4.0 International License. More info and a link to the full license text is available on <http://creativecommons.org/licenses/by/4.0/>.
- Other IFC hierarchy images are from Project 3: Clinic, available from the [National Institute of Building Sciences](https://www.nibs.org/?page=bsa_commonbimfiles).
- IFC screen captures taken in the [RDF IFC Viewer](http://rdf.bg/product-list/ifc-engine/) and [Open IFC Viewer](https://openifcviewer.com/) application.
