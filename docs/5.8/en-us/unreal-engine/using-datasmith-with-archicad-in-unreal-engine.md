# Archicad

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-datasmith-with-archicad-in-unreal-engine

> Application Version: 5.8

How to import Datasmith scenes from Graphisoft Archicad into Unreal Engine.

This page describes how **Datasmith** imports scenes from **Graphisoft Archicad** into **Unreal Engine**. It follows the basic process outlined in the  and Datasmith Import Process, but it provides additional details on the Direct Link workflow and translation behaviors specific to Archicad. If you are planning to use Datasmith to import scenes from Archicad to Unreal Engine, reading this page can help you understand how your scene is translated, and how you can work with the imported scene in Unreal Editor.

## Archicad Workflows

### Datasmith DirectLink

With the DirectLink workflow, you can set up a Datasmith DirectLink between Archicad and Unreal Engine or Twinmotion. This link updates your Unreal Engine level or Twinmotion model, removing the need to re-export a `*.udatasmith` file from your Archicad scene every time you make a change.

### Export Workflow

Using the Export workflow, a `.udatasmith` file can be exported from Archicad for use in Unreal Engine or Twinmotion. For more information on exporting Datasmith content from Archicad, see [Exporting Datasmith Content from Archicad](exporting-datasmith-content-from-archicad-to-unreal-engine.md).

For more information importing `.udatasmith` files into Unreal Engine, see [Importing Datasmith Content into Unreal Engine](importing-datasmith-content-into-unreal-engine.md).

## Using the Datasmith Toolbar

The Datasmith plugin adds the Datasmith toolbar option to the **Windows > Palettes** menu.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/64064cb3-d0be-4369-b537-3268d1d69a44)

*Datasmith DirectLink toolbar.*

| Action | Button | Description |
| --- | --- | --- |
| Synchronize with Direct Link | ![Image](https://dev.epicgames.com/community/api/documentation/image/0fba2f3a-6338-4168-83c0-2513359ccc38) | Pushes the selected models to Unreal Engine or Twinmotion through the Direct Link connection. |
| Manage Connections | ![Image](https://dev.epicgames.com/community/api/documentation/image/c03995ef-5fbb-4503-a330-c145cc89f93a) | Launches the Connection Status dialog. |
| Export to Datasmith File | ![Image](https://dev.epicgames.com/community/api/documentation/image/cb2652c9-817c-4a0e-b461-fb35567e023e) | Launches the existing `.udatasmith` exporter, used to save a `.udatasmith` file to disk. |
| Show Messages | ![Image](https://dev.epicgames.com/community/api/documentation/image/f63f12b8-a21e-44d8-b879-81b7d07faa63) | Launches the messages and logging window. This is useful for reporting errors, missing textures, and other information. |

## Geometry, Layers, and Scene Hierarchy

Archicad objects are imported into Unreal Engine as a single Actor composed of several nested Static Mesh components.

![World Outliner showing the hierarchy of an imported Archicad file.](https://dev.epicgames.com/community/api/documentation/image/5566cc1c-40fe-459b-8270-ab092ac67bb2)

*World Outliner showing the hierarchy of an imported Archicad file.*

Each Actor in the World Outliner represents a Layer in Archicad and is visible from the Layers panel in Unreal Editor.

![Layers represented by Actors in the World Outliner are also represented as layers in the Layer panel.](https://dev.epicgames.com/community/api/documentation/image/89a76d13-d104-47ed-8924-562c97d41804)

*Layers represented by Actors in the World Outliner are also represented as layers in the Layer panel.*

> [!NOTE]
> Object pivot points are imported into Unreal Engine and they retain their same locations from Archicad. However, in some cases due to Archicad SDK limitations, it is possible that pivot locations will not be correctly defined resulting in a mismatch like the one shown below.

![Notice that the pivot point for the chair is different in the Editor than in Archicad.](https://dev.epicgames.com/community/api/documentation/image/12212978-b395-4e71-a4a4-eb63691d98e4)

*Notice that the pivot point for the chair is different in the Editor than in Archicad.*

## HotLinks Modules

Unreal Engine retains your Archicad HotLink external references that contain 3D elements by importing them as an extra Actor with nested Static Meshes into the Level.

## Materials

Unreal Engine builds Materials in the Datasmith scene using a Physically Based Rendering (PBR) graph, where the Master materials are built in realtime by the Datasmith Importer. This process retains the look of the Archicad materials when importing them into Unreal Engine.

![The export plugin retains the look of Materials from Archicad when importing into Unreal Engine.](https://dev.epicgames.com/community/api/documentation/image/b4d192d2-8f46-4b30-94d9-dbf9fbdcbd1b)

*The export plugin retains the look of Materials from Archicad when importing into Unreal Engine.*

There are two types of materials in Archicad:

- Standard materials derived from surface attributes.
- Materials derived from GDL objects.

### Standard Archicad Materials

Materials from Archicad are exported as PBR materials and imported into Unreal Engine with the following attributes being retained:

- Base color
- Texture transparency
- UV size and more

![Properties highlighted in green are considered by the Datasmith exporter.](https://dev.epicgames.com/community/api/documentation/image/1b9b0354-b3b4-458c-b8db-8c8bd64cfe61)

*Properties highlighted in green are considered by the Datasmith exporter.*

### GDL and Two-Sided Materials

All architectural objects within Archicad are considered closed objects and are exported with materials that are one-sided.

Objects that are thin, such as GDL and Morph objects, export with materials that are two-sided. When this happens, the material name will be appended with a `_DS` suffix to maintain separation in Unreal Engine from single-sided materials.

![The highlighted material is double sided and the name contains the _DS suffix.](https://dev.epicgames.com/community/api/documentation/image/40809f66-51f1-4305-8cf3-18039ac2cc05)

*The highlighted material is double sided and the name contains the \_DS suffix.*

## Lights

The Datasmith exporter supports basic light types and their parameters. Area lights are imported into Unreal Engine as point lights. Environment and parallel lights are not supported.

![A variety of light types imported from Archicad into Unreal Engine.](https://dev.epicgames.com/community/api/documentation/image/88d6391a-a018-4488-a263-1b6174be5246)

*A variety of light types imported from Archicad into Unreal Engine.*

| Archicad Light Type | Unreal Engine Light Class | Supported Parameters | Unsupported Parameters |
| --- | --- | --- | --- |
| **General Light** | Point Light | Intensity Color Falloff Distance Absolute Light Intensity | Shadow casting parameters (Opacity and Quality) |
| **Spot Light** | Spot Light | Intensity Color Falloff Distance Absolute Light Intensity Fade out between inner and outer angles | Shadow casting parameters (Opacity and Quality) Spot light geometry (limited to circle) |
| **IES Light** | Point Light with IES profile | Intensity Color Falloff Distance Absolute Light Intensity IES Shape IES Intensity | Shadow casting parameters (Opacity and Quality) Use Area Shape and Size given in Photometric file IES Light Quality/Grainy Illumination |
| **Area Light** | Datasmith Area Light | Intensity Color Falloff Distance Absolute Light Intensity Size Length/Width | Shadow casting parameters (Opacity and Quality) Use Area Shape and Size given in Photometric file IES Light Quality/Grainy Illumination |
| **Parallel Light** | Not Supported | Not Supported | Not Supported |
| **Sun Object** | Not Supported | Not Supported | Not Supported |
| **Window Light** | Not Supported | Not Supported | Not Supported |

## Cameras

The current viewpoint in Archicad at the time of export is imported into Unreal Engine as a Camera Actor named "Current View." The following camera properties are supported:

- Transform
- Sensor Width and Height
- Focal Length Min and Max
- FStop Min and Max
- Focus Distance
- Current Focal Length
- Current Aperture

![Archicad camera settings retained during the import into Unreal Engine.](https://dev.epicgames.com/community/api/documentation/image/703905a3-b7db-4fe4-9525-d0d32e2729a6)

*Archicad camera settings retained during the import into Unreal Engine.*

Unreal Engine also supports Path Cameras. They are imported as Camera Actors under a Scene Actor using the Path name in Archicad.

*Path Cameras are supported and are imported into the World Outliner as Camera Actors.*

## Metadata and Classifications

Most properties within Archicad are exported to Unreal Engine as MetaData when:

- The element name Key ID value is the same as the element's name. For example, the ID value for a door is "Wooden\_Door".
- The key value uses a specific classifications, including: Key value uses the classification System suffixed with "\_ID". Key value uses the classification System suffixed with "\_Name". This is generally empty. Key value uses the classification System suffixed with "\_Description". This is generally empty.
- Categories key values contain the prefix "CAT\_Xyz"
- IFCProperties key values contain the prefix "IFC\_Xyz"
- IFCAttributes key values contain the prefix "IFC\_Attribute\_Xyz"

> [!NOTE]
> Undefined metadata will not be exported.

For example, if you were to export a Door from Archicad:

![Properties of a wooden door in Archicad.](https://dev.epicgames.com/community/api/documentation/image/cd947653-52bf-4f0c-9a22-e1ea653cab70)

*Properties of a wooden door in Archicad.*

It would export as:

```cpp
<MetaData name="MetaData_95D3E85A-69DE-4E5D-993D-74480D3FBDBA" reference="Actor.95D3E85A-69DE-4E5D-993D-74480D3FBDBA">
	<KeyValueProperty name="ID" type="String" val="Porte_Bois"/>
	<KeyValueProperty name="ARCHICAD_Classification_ID" type="String" val="Door"/>
	<KeyValueProperty name="CAT_Position" type="String" val="Interior"/>
	<KeyValueProperty name="CAT_Renovation_Status" type="String" val="Existing"/>
	<KeyValueProperty name="CAT_Show_On_Renovation_Filter" type="String" val="All Relevant Filters"/>
	<KeyValueProperty name="CAT_Structural_Function" type="String" val="Non-Load-Bearing Element"/>
	<KeyValueProperty name="IFC_ProductionYear" type="String" val="2021"/>
	<KeyValueProperty name="IFC_AcousticRating" type="String" val="patate"/>
	<KeyValueProperty name="IFC_FireRating" type="String" val="radis"/>
```

<!-- truncated: 10 of 21 lines --> — see [source](using-datasmith-with-archicad-in-unreal-engine.md)

Classifications can be added and edited within Archicad using the Classification Manager:

![The Classification Manager within Archicad is used to add additional Classifications.](https://dev.epicgames.com/community/api/documentation/image/32eb5308-7956-45cf-a4bd-542bd3ef0554)

*The Classification Manager within Archicad is used to add additional Classifications.*

This menu can be found by clicking the **Classification Manager** option in the **Windows** menu.

## Actor Tags

Archicad technical data can be exported to Unreal Engine by leveraging Actor Tags within the editor. The data stored within Actor Tags can then be used to perform a variety of operations using Visual Dataprep, Python scripting, and more.

Currently the Datasmith plugin exports:

- ID
- Type
- LibPart (Main, Rev, Name)

![Tag values are imported into Unreal Engine as Actor Tags.](https://dev.epicgames.com/community/api/documentation/image/5b29b4d4-a930-40d6-a030-3ee061a2a81a)

*Tag values are imported into Unreal Engine as Actor Tags.*
