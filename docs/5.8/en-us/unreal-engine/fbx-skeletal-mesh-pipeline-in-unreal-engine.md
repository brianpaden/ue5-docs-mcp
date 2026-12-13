# FBX Skeletal Mesh Pipeline

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-skeletal-mesh-pipeline-in-unreal-engine

> Application Version: 5.8

Setting up, exporting, and importing Skeletal Meshes using the FBX content pipeline.

*Skeletal Mesh* support in the FBX import pipeline provides a streamlined workflow for getting animated meshes
from 3D applications into Unreal Engine for use in games. In addition to the meshes being imported, animations and
morph targets can be transferred using the FBX format all within the same file if desired. Also, the textures
(diffuse and normal map only) used in the materials applied to those meshes in the 3D application will be
imported and materials will be automatically created and applied to the imported meshes.

Features supported for importing Skeletal Meshes using FBX:

- [Materials including textures](fbx-skeletal-mesh-pipeline-in-unreal-engine.md#materials)
- [Animations](fbx-skeletal-mesh-pipeline-in-unreal-engine.md#animations)
- [Morph Targets](fbx-skeletal-mesh-pipeline-in-unreal-engine.md#morph-targets)
- Multiple UV sets
- Smoothing groups
- [Vertex colors](fbx-skeletal-mesh-pipeline-in-unreal-engine.md#vertex-colors)
- [LODs](fbx-skeletal-mesh-pipeline-in-unreal-engine.md#skeletal-mesh-lo-ds)

> [!NOTE]
> Currently, only a single animation for each *Skeletal Mesh* can be imported in a single file. Multiple morph
> targets can be transferred for a *Skeletal Mesh* in one file, though.

This page is a technical overview of using the FBX content pipeline to import Skeletal Meshes into Unreal Engine.

> [!WARNING]
> The Unreal Engine FBX import pipeline uses **FBX 2020.2**. Using a different version during export may result in incompatibilities.

> [!TIP]
> In any case below where the document tells you to use the **Import Asset** button, you can also just click and drag an FBX file in from your OS's file browser.

> [!TIP]
> This page includes information on both Autodesk Maya and Autodesk 3ds Max, please choose your preferred content creation tool below and the information relevant only to the chosen tool will be displayed:

## General Setup

### Single Mesh vs Multi-Part Mesh

*Skeletal Meshes* can be comprised of a single, contiguous mesh or they can be made up of several separate meshes
all skinned to the same skeleton.

![multipart.png](https://dev.epicgames.com/community/api/documentation/image/3a7a5427-25c8-44e7-94ec-38edf54977e3)

Using multiple meshes makes it possible to LOD individual parts differently as well as exporting parts separately
for use in modular character systems. There is no performance penalty for creating your *Skeletal Meshes* this way.
The individual parts are all combined when being imported into Unreal Editor.

### Rigging

Rigging refers to the binding of a mesh to a skeletal hierarchy of bones/joints. This allows the bones/joints of the underlying skeleton to influence the vertices of the mesh, deforming it as they move.

#### Skeleton

### Autodesk Maya

In Maya, you will generally use the *Joint Tool* to create the skeleton for your *Skeletal Mesh*. Again, there are
endless tutorials on using this tool and creating rigs in Maya. The Maya help is also a good source of information
on the subject.

![maya_rig.png](https://dev.epicgames.com/community/api/documentation/image/8ebf8e57-b036-41d8-8ac9-c383fae3dc29)

### Autodesk 3Ds Max

How you go about creating skeletal hierarchies in 3dsMax is up to you. You may use the standard *Bones Tools* as
they work quite well, or create your own hierarchy of objects to allow for completely custom geometry and controls.
There are many ways to skin a cat (pardon the pun) and tons of tutorials out there that show how to create animation
rigs for game characters. You can also refer to the 3dsMax Help for complete details on how the tools work.

![max_rig.png](https://dev.epicgames.com/community/api/documentation/image/b9f68aac-e1f7-43ce-94ab-7f3ecc4008a3)

#### Binding

### Autodesk Maya

In Maya, the mesh(es) are bound to the skeleton using the *Smooth Bind* command. The process is the same whether
the *Skeletal Mesh* consists of a single complete mesh or is made up of multiple mesh parts.

1. Select the mesh(es) to be bound. ![maya_skin_1.png](https://dev.epicgames.com/community/api/documentation/image/df09b70d-468b-4f18-bab2-4d8eb09cfe2f)
2. **Shift** + Select the root joint of the skeleton. ![maya_skin_2.png](https://dev.epicgames.com/community/api/documentation/image/740e6a7f-c9de-47ca-9447-8f2753fbe95d)
3. Select *Smooth Bind* from the *Skin > Bind Skin* menu. ![maya_skin_3.jpg](https://dev.epicgames.com/community/api/documentation/image/61759c74-282a-4e7b-b51a-4cda6794dd58)
4. Now you can adjust the weights of the vertices of the mesh for each joint to determine which vertices are influenced by which bones and to what degree. This can be done using the *Paint Skin Weights Tool* or whichever method you prefer. ![maya_skin_4.png](https://dev.epicgames.com/community/api/documentation/image/26772166-2c47-49b1-b0cb-97a476608dde)

### Autodesk 3Ds Max

In 3dsMax, the mesh(es) must be bound to the skeleton using the *Skin* modifier. The process is the same whether the
*Skeletal Mesh* consists of a single complete mesh or is made up of multiple mesh parts.

1. Select the mesh to be bound. ![max_skin_1.png](https://dev.epicgames.com/community/api/documentation/image/ff4f48d5-c1ba-4463-a8e9-cc385241ef93)
2. Add a *Skin* modifier from the *Modifier List*. ![max_skin_2.jpg](https://dev.epicgames.com/community/api/documentation/image/3cdcd042-122d-49ae-b0fd-5775f6182ce3)
3. In the Parameters rollout of the *Skin* modifier, click the button to add the bones that will influence the mesh. The **Select Bones** window will open. ![max_skin_3.jpg](https://dev.epicgames.com/community/api/documentation/image/2aaa24f2-24ff-466c-b25f-cf59a3f7fcd3)
4. Select the bones in the **Select Bones** window and click the **Select** button to add the bones. ![max_skin_4.jpg](https://dev.epicgames.com/community/api/documentation/image/0fd3459b-c115-4ef8-8fb0-2bc63d568945)
5. The bones are now displayed in the *Bones* list of the modifier. ![max_skin_5.jpg](https://dev.epicgames.com/community/api/documentation/image/c1e7baca-1589-4fe3-adb7-e00f0dc899ed)
6. Now you can adjust the weights of the vertices of the mesh for each bone to determine which vertices are influenced by which bones and to what degree. This can be done using envelopes, directly entering the weights for the vertices, or whichever method you prefer. ![max_skin_6.png](https://dev.epicgames.com/community/api/documentation/image/f79b06d0-ebcc-40c4-b5b4-5c54d6132538)

### Pivot Point

The pivot point of the mesh in Unreal Engine determines the point around which any transformations (translation,
rotation, scale) will be performed.

![pivot.png](https://dev.epicgames.com/community/api/documentation/image/534f54f5-1c2d-48c2-8507-474ca6f676d7)

The pivot point of a *Skeletal Mesh* is always located at the root bone/joint of the skeleton. This means it does
not matter where the root of the skeleton is located within the scene. It will be as though it is at the origin
(0,0,0) when exporting from a 3D modeling application.

![pivot_root.png](https://dev.epicgames.com/community/api/documentation/image/a7e2debe-b83b-46b2-bdec-34053a1d6e99)

### Triangulation

Meshes in Unreal Engine must be triangulated as the graphics hardware only deals with triangles.

![tris.jpg](https://dev.epicgames.com/community/api/documentation/image/5ead045f-eab0-45a7-90b7-98989694880a)

There are several ways you can ensure your mesh is triangulated.

- Model the mesh with only tris - best solution, provides the most control over the end result.
- Triangulate the mesh in the 3D app - good solution, allows cleanup and modification before export.
- Allow the importer to triangulate the mesh - okay solution, allows no cleanup but can work for simple meshes.
- Allow the FBX exporter to triangulate the mesh - okay solution, allows no cleanup but can work for simple meshes.

**Note:** Allowing the FBX exporter to triangulate the mesh results in completely random smoothing when Split Non-Matching
Triangles is checked. Importing an FBX-triangulated mesh back into Maya and re-exporting shows proper smoothing.

It will always be best to manually triangulate the mesh in the 3D application, controlling the direction and placement of
edges. Automatic triangulation can lead to undesirable results.

![tris_bad.jpg](https://dev.epicgames.com/community/api/documentation/image/a6082024-1e9b-4111-98f2-4b039b38bedc)

### Creating Normal Maps

Normal maps can be created for your meshes directly inside of most modeling applications by creating both a low-res render mesh and a high-res detail mesh.

![SideBySide.jpg](https://dev.epicgames.com/community/api/documentation/image/15f459bb-167f-4596-bd7f-ff6b67f753ea)

The geometry of the high-res detail mesh is used to generate the normals for the normal map. Epic uses a workflow internally that introduces XNormal into the process and generally results in much better normals when rendering inside of Unreal Engine. For details on this process, see .

### Materials

The materials applied to meshes modeled in external applications will be exported along with the mesh and then imported into Unreal Engine. This streamlines the process as textures do not need to be imported separately in Unreal Editor, materials do not need
to be created and applied, etc. The import process is capable of performing all of these actions when using the FBX pipeline.

These materials also need to be set up in a specific way, especially when the mesh has multiple materials or the order of the
materials on the mesh is important (i.e. for character models where material 0 needs to be the body and material 1 needs to be
the head).

For complete details of setting up materials for export, see the [**FBX Material Pipeline**](working-with-content/fbx-content-pipeline/fbx-materials-pipeline) page.

### Vertex Colors

Vertex colors (one set only) for *Skeletal Meshes* can be transferred using the FBX pipeline. No special setup is necessary.

![vertex_color.jpg](https://dev.epicgames.com/community/api/documentation/image/48d3b21e-398d-45f8-aa77-bb469d81a06e)

## Export Mesh from 3D App

*Skeletal Meshes* can be exported individually or multiple meshes can be exported to a single FBX file. The import pipeline will separate multiple *Skeletal Meshes* into multiple assets within the destination package.

### Autodesk Maya

1. Select the mesh(es) and joints to be exported in the viewport. ![meshAndJointsSel.png](https://dev.epicgames.com/community/api/documentation/image/9f2a3f97-8994-4f74-8a77-110ed7529c7f)
2. In the *File* menu choose *Export Selection* (or *Export All* if you want to export everything in the scene regardless of selection). ![maya_export_2.jpg](https://dev.epicgames.com/community/api/documentation/image/12946476-1a82-4ead-9229-768708ef6b7e)
3. Choose the location and name for the FBX file to export the mesh(es) to and set the appropriate options in the **FBX Export** dialog and then click the button to create the FBX file containing the mesh(es). ![maya_export_3.jpg](https://dev.epicgames.com/community/api/documentation/image/df0efc2f-6b48-4ea6-b0fe-eba66bdea829)

### Autodesk 3Ds Max

1. Select the mesh(es) and bones to be exported in the viewport. ![max_export_1.png](https://dev.epicgames.com/community/api/documentation/image/0a479f09-67b3-462d-a21a-cca450accf3c)
2. In the *File* menu, choose *Export Selected* (or *Export All* if you want to export everything in the scene regardless of selection). ![max_export_2.jpg](https://dev.epicgames.com/community/api/documentation/image/ce5cd36d-d066-4493-afb9-83ff4a27b328)
3. Choose the location and name for the FBX file to export the mesh(es) to and click the button. ![max_export_3.jpg](https://dev.epicgames.com/community/api/documentation/image/b57a4be7-18ef-4239-b62c-8ae2bc5c0939)
4. Set the appropriate options in the **FBX Export** dialog and then click the button to create the FBX file containing the mesh(es). ![max_export_4.jpg](https://dev.epicgames.com/community/api/documentation/image/ec839ece-1254-40fa-85fd-2aa0847f26b7)

## Import Mesh

1. Click the button in the **Content Browser**. Navigate to and select the FBX file you want to import in the file browser that opens. **Note:** you may want to select in the dropdown to filter out unwanted files. ![import_file.jpg](https://dev.epicgames.com/community/api/documentation/image/2546b8ce-441a-4bab-be39-14da460fa5f8) > [!NOTE] > The path of the imported asset depends on the current location of the **Content Browser** while importing. Make sure to navigate to the appropriate folder prior to performing the import. You may also drag the imported assets into a new folder once import is complete.
2. Choose the appropriate settings in the **FBX Import Options** dialog. The defaults should be sufficient when importing a mesh that does not share an existing Skeleton. See the [**FBX Import Dialog**](working-with-content/fbx-content-pipeline/fbx-import-options-reference) section for complete details of all of the settings. ![Image](https://dev.epicgames.com/community/api/documentation/image/0bffe598-8795-47c8-b545-e55612a57160) If the *Skeletal Mesh* being imported shares an existing Skeleton, click the **Select Skeleton** dropdown menu and select the Skeleton asset from the list. ![FBX Skeletal Mesh Skeleton Browser](https://dev.epicgames.com/community/api/documentation/image/a696e1fa-02cb-496a-8840-bde763d9622a)
3. Click the button to import the mesh(es). The resulting mesh (as well as materials and textures if those options were enabled) are displayed in the **Content Browser** if the process was successful. ![Image](https://dev.epicgames.com/community/api/documentation/image/033ee784-38f0-4885-96d7-e0cc719e62cd) By viewing the imported mesh within Persona, you can determine that the process worked as expected. ![Image](https://dev.epicgames.com/community/api/documentation/image/5c03ddcb-4bf1-4276-926e-c3328d8a0965)

## Skeletal Mesh LODs

*Skeletal Meshes* can make use of levels of detail (LODs) in-game in order to limit the impact of meshes as they get farther
from the camera. Generally, this means each level of detail will have a reduced number of tris, simpler skeleton, and, perhaps,
a simpler material (or materials) applied to it.

The FBX pipeline can be used to export/import these LOD meshes.

### LOD Setup

In general, LODs are handled by creating models of varying complexity going from the full-detail base mesh to the lowest-detail
LOD mesh. These should all be aligned and occupying the same space with the same pivot point and should all be skinned to the
same skeleton. It is also possible for *Skeletal Meshes* to be made up of multiple individual meshes within the 3D application.
Each of these parts can have LODs independent of the rest of the mesh. This means that some parts can have simplified versions
in different LODs while other parts continue to use higher detail versions. Each LOD mesh can have completely different materials
assigned, including different amounts of materials. This means the base mesh could use multiple materials to give the desired
amount of detail up close, but the lower-detail meshes could use a single material since details will be less noticeable.

### Autodesk Maya

1. Select all of the meshes (base plus LODs) in order from the base LOD down to the last LOD. This is important so that they are added in the correct order in terms of complexity. Then select the *Level of Detail > Group* command from the *Edit* menu. ![maya_lod_group.jpg](https://dev.epicgames.com/community/api/documentation/image/be1daf33-0578-4a1b-868e-6123d2783608)
2. You should now have the meshes all grouped under the LOD Group. ![maya_lod_contents.jpg](https://dev.epicgames.com/community/api/documentation/image/a9250549-350e-4b99-9b77-52e1f0c51990)

### Autodesk 3Ds Max

1. Select all of the meshes (base plus LODs - the order is not important) and then select the *Group* command from the *Group* menu. ![max_lod_group.jpg](https://dev.epicgames.com/community/api/documentation/image/16323d5d-c914-4844-b43d-75bcdc5034fc)
2. Enter a name for the new group in the dialog that opens and the click the button to create the group. ![max_lod_group_name.jpg](https://dev.epicgames.com/community/api/documentation/image/7e383721-669b-4993-97dc-37578d52f3c3)
3. Click the button to view the *Utilities* panel and then choose the *Level of Detail* utility. **Note:** You may need to click and select it from the list. ![max_lod_utility.jpg](https://dev.epicgames.com/community/api/documentation/image/b986bb7d-4a2d-4a38-854f-0aff22369583)
4. With the group selected, click the button to create a new LOD Set and add the meshes in the selected group to it. The meshes will automatically be ordered according to their complexity. ![max_lod_contents.jpg](https://dev.epicgames.com/community/api/documentation/image/50eb5883-e1eb-4b14-946e-96cba892e2a1)

#### Multi-Part LODs

Setting up LODs for multi-part *Skeletal Meshes* is almost identical to setting up LODs for a full mesh with the exception that
each individual part that has LODs will have an LOD group created for it. The process for setting up those individual LOD groups
is identical to the process outlined above.

### Export LODs

To export the *Skeletal Mesh* LODs:

### Autodesk Maya

1. Select the LOD Group(s) and the joints to be exported. ![meshAndJointsSel.png](https://dev.epicgames.com/community/api/documentation/image/585e9888-9545-4b61-860b-1c7a0cb78c0c)
2. Follow the same export steps used for the base mesh (described above in the [Export Mesh](fbx-skeletal-mesh-pipeline-in-unreal-engine.md) section).

### Autodesk 3Ds Max

1. Select the Group(s) of meshes that comprise the LOD Set and the bones to be exported. ![max_export_1.png](https://dev.epicgames.com/community/api/documentation/image/f53e1b91-8046-4feb-be2a-b2f80dbfbe4c)
2. Follow the same export steps used for the base mesh (described above in the [Export Mesh](fbx-skeletal-mesh-pipeline-in-unreal-engine.md) section).

### Import LODs

**Skeletal Mesh** LODs can be imported easily through the **Mesh Details** panel in **Persona** under **LOD Settings**.

1. Open the **Skeletal Mesh** you wish to apply an LOD to in **Persona** and go to the **Mesh** Tab.
2. In the **Mesh Details** panel, scroll down and find the **LOD Settings** section and click the **LOD Import** option. ![Image](https://dev.epicgames.com/community/api/documentation/image/eea273f2-496d-4d81-887b-ff9f366ff508)
3. Navigate to and select the FBX file you want to import in the file browser that opens. ![Image](https://dev.epicgames.com/community/api/documentation/image/50c8f737-623f-4d83-b3f0-913c065a08e2)
4. The imported LOD will be added to the **Mesh Details** panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/d07b93f7-409d-43c2-88e7-661fe8aa9043)

1. Under each LOD, the **Screen Size** setting indicates when to use the LOD. ![Image](https://dev.epicgames.com/community/api/documentation/image/487e4da3-92d0-4462-a3ee-813b5904717f) **Note:** Using a smaller number means use the LOD when further away while larger numbers mean use the LOD when closer. In the image above, LOD0 is used when closer to the **Skeletal Mesh** while LOD1 is used when further away.
2. When importing or adding LODs, **Reduction Settings** can also be adjusted for the LOD. ![Image](https://dev.epicgames.com/community/api/documentation/image/26bb32cd-8e77-46a3-8c7b-98aed3baca59)

## Export to FBX from Unreal Editor

*Skeletal Meshes* previously imported into Unreal Editor can be exported back to an FBX file from within the **Content Browser**.

> [!NOTE]
> Assets in cooked packages cannot be exported as the source data which has been cooked out is required for the export process.

1. In the **Content Browser**, select the *Skeletal Mesh* you want to export. ![Image](https://dev.epicgames.com/community/api/documentation/image/fa387d96-c81f-41b2-979b-8ae021ff6d7c)
2. **Right-click** on the *Skeletal Mesh* and choose **Asset Actions** > **Export**. ![Image](https://dev.epicgames.com/community/api/documentation/image/392f1aec-dda1-4107-ada5-08242fde829f)
3. Choose a location and name for the file to export in the file browser that appears. **Note:** make sure *FBX File (\*.FBX)* is selected as the file type. ![export_file.jpg](https://dev.epicgames.com/community/api/documentation/image/7b90b7e5-a5e6-4a75-a2e8-af52f0566754)

## Physics Assets

For complete details on using the Physics Asset Tool (PhAT), see the [**Physics Asset Tool**](making-interactive-experiences/Physics/physics-asset-editor) user documentation.

## Animations

For complete details on using the FBX content pipeline to create and import animations, see the [**FBX Animation Pipeline**](working-with-content/fbx-content-pipeline/fbx-animation-pipeline) page.

## Morph Targets

For complete details on using the FBX content pipeline to create and import morph targets, see the [**FBX Morph Target Pipeline**](working-with-content/fbx-content-pipeline/fbx-morph-target-pipeline) page.
