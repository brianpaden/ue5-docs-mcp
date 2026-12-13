# Cinema 4D

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-datasmith-with-cinema-4d-in-unreal-engine

> Application Version: 5.8

Describes special considerations that apply only when you use Datasmith to bring scenes from Maxon Cinema 4D into the Unreal Editor.

This page describes how Datasmith imports scenes from Maxon Cinema 4D into Unreal Editor. It follows the basic process outlined in the [Datasmith Overview](working-with-content/datasmith/Overview/) and About the Datasmith Import Process, but adds some special translation behavior that is specific to Cinema 4D. If you're planning to use Datasmith to import scenes from Cinema 4D into Unreal Editor, reading this page can help you understand how your scene is translated, and how you can work with the results in Unreal Editor.

![Cinema 4D](https://dev.epicgames.com/community/api/documentation/image/bc7a6d53-f610-42d9-b137-cdca784c6e0f)

_Cinema 4D_

![Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/f8ba6d4a-27c8-452a-8165-1ba9e994eb5f)

_Unreal Engine_

***Credit:** The classroom scene used on this page is courtesy of [Turbosquid](https://www.turbosquid.com/) user [scripter](https://www.turbosquid.com/Search/Artists/scripter).*

## Cinema 4D Workflow

Datasmith uses a **Direct** workflow for Cinema 4D. This means that to get your Cinema 4D content into Unreal Engine using Datasmith, you need to do the following:

1. In Cinema 4D, save your scene to a `.c4d` file. From the main menu in Cinema 4D, do one of the following: If you are using a more recent version of Cinema 4D, select **File > Save Project for Cineware** option. If you are using an older version you might need to select **File > Save Project for Melange** instead.
2. In Unreal Engine, enable the **Datasmith C4D Importer** Plugin for your Project. To learn how to enable a plugin, see [Working wih Plugins](understanding-the-basics/customizing-unreal-engine/working-with-plugins/).
3. In Unreal Engine, use the Datasmith import options to import the `.c4d` file into your project. For instructions, see [Importing Datasmith Content into Unreal Engine](importing-datasmith-content-into-unreal-engine.md).

> [!TIP]
> In Cinema 4D versions prior to R22, you can configure Cinema 4D to automatically include the information Datasmith needs when you save a `.c4d` file.
>
> 1. From the main menu, select **Edit > Preferences**.
> 2. On the **Files** tab of the **Preferences** dialog, enable the following options: **Save Polygons for Melange**. **Save Animations For Melange**.
>
> ![Cinema 4D Preferences dialog](https://dev.epicgames.com/community/api/documentation/image/b5193f9d-182e-41c2-831d-1820f89c8102)
>
> _Cinema 4D Preferences dialog_
>
> Enabling these options increases the size of the files you save. If file size is a concern, or you frequently work with Cinema 4D scenes that you don't need to import into Unreal Engine, you may prefer to use the **File > Save Project for Melange** option only when you need it.

## Geometry

Datasmith creates a Static Mesh Asset for each visible geometric object in the Cinema 4D scene.

The object name that you see in the Cinema 4D Properties panel is the name Datasmith assigns to the corresponding Static Mesh Asset in Unreal Engine.

To influence the granularity of the Static Mesh Assets and Actors that Datasmith creates, you can merge objects in Cinema 4D before you export the scene.

For example you can do the following:

- Use the **Connect Objects** command in Cinema 4D to merge two objects into a single object. See [Connect Objects](https://help.maxon.net/c4d/en-us/#html/5666.html) in the Cinema 4D documentation.
- For more flexibility, use the **Connect Object** in Cinema 4D to combine objects that are closer than a given threshold value into a single mesh. In this case, the Datasmith importer produces a single Static Mesh Asset for the combined mesh, but the connected pieces remain separate objects in Cinema 4D. See [Connect Object](https://help.maxon.net/c4d/en-us/#html/OCONNECTOR.html) in the Cinema 4D documentation.

### Object Visibility

If you have objects that you don't want to import into Unreal Engine at all, hide them in Cinema 4D before you save your `.c4d` file. The Datasmith importer does not import geometry of hidden objects into Static Mesh Assets, and does not include them in the Datasmith Scene hierarchy.

You can use the **Objects** panel in Cinema 4D to hide the objects individually. Alternatively, you can put the objects you want to omit into their own layer, then use the **Layers** panel to hide all objects in that layer.

### Generators and Deformers

When you save your Cinema 4D scene for Melange, every generator in your scene is *baked* down to a single triangular mesh that represents the total procedurally generated geometry of the object. Similarly, every deformer is baked to a single triangular mesh based on the final state of the deformer. Datasmith imports each of these triangular meshes as a single Static Mesh Asset.

### Instances, Cloners, and Arrays

If you use instances, cloners, or arrays in your Cinema 4D scene to place copies of a single object at multiple different locations in your scene, Datasmith respects your intention by creating a single Static Mesh Asset in your Content Browser from that object's geometry. It then places multiple instances of this Static Mesh Asset into the Datasmith Scene.

### Normal Facing Directions

The Unreal Engine, like most real-time renderers, automatically culls triangles that face away from the camera in order to maximize performance. However, Cinema 4D can render geometry with or without this [backface culling](https://help.maxon.net/c4d/en-us/#html/45030.html). Depending on how you set up Cinema 4D, you may not be used to taking the facing direction of your surfaces into account. If your scene contains single-sided geometry for which the surface normals of the faces point away from the typical viewing direction, that geometry may seem to disappear when viewed from certain angles in the Unreal Engine.

For example, the image below shows a book that was modeled with one of its surface normals facing inward. After the scene is imported into Unreal Engine, the front cover at first appears to be missing. In this case, flipping the normal direction of the surface makes the sides appear as they should.

![Book in Cinema 4D](https://dev.epicgames.com/community/api/documentation/image/fe9d50f2-1dc3-4229-b8dc-b1c3b1cdbae8)

_Book in Cinema 4D_

![Book in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/b0c49a19-54b4-41e1-95a9-39d8a3402b5c)

_Book in Unreal Engine_

You can avoid this problem by verifying in Cinema 4D that your surfaces are facing in the direction you expect. There are a few ways you can do this. For example:

- You can enable the **Options > Backface Culling** setting for your viewport. This hides all faces whose normals are pointing away from the camera, the same way they are hidden in Unreal Engine. ![Backface Culling option](https://dev.epicgames.com/community/api/documentation/image/ff54ebd9-7bd2-473c-87e1-e5e11b58b21b)
- When you are in Polygons mode, selected faces show up with a yellow highlight when they are facing toward you, but a blue highlight when facng away from you. ![Back faces are blue](https://dev.epicgames.com/community/api/documentation/image/5d693237-e27b-4544-a14a-d1dc1b1b0f47)
- You can configure your viewport to show vertex normals as white lines that extend from the center of each face. Choose **Options > Configure** and go to the **Attributes** panel. Make sure the **Polygon Normals** setting is enabled, and disable its **Selected Only** option to visualize the normals for all faces in the model that you have selected while you're in Polygons mode. ![Show vertex normals on all surfaces](https://dev.epicgames.com/community/api/documentation/image/35ec27dc-61de-4f12-8adf-d5de980b0707)

When you find faces with inversed normals in Cinema 4D, you can flip them around using the **Reverse Normals** command. See the [Cinema 4D documentation](https://help.maxon.net/c4d/en-us/#html/5670.html).

For a complete discussion and more possible solutions, see Datasmith Import Process.

## Lights

Datasmith converts most types of lights from Cinema 4D into equivalent light types in Unreal Engine. This translation preserves the most important emissive properties of the light, including its placement in the scene, color, photometric intensity, cone angles, IES profile, and more.

The following table describes how Datasmith maps Cinema 4D light types into Unreal Engine light types:

| Cinema 4D | Unreal Engine |
| --- | --- |
| Point light, IES light | [Point Light](building-virtual-worlds/lighting-and-shadows/light-types-and-mobility/Point) |
| Spot light, Target light |   |
| Area light, PBR light | DatasmithAreaLight Blueprint |
| Sun light, Infinite light |   |

## Cameras

For each camera in your Cinema 4D scene, Datasmith creates a CineCamera Actor in the Datasmith Scene. This camera is placed at the same position and rotation as its counterpart in Cinema 4D, and preserves some optional settings related to the camera's physical characteristics, including its focal length.

## Scene Hierarchy

When Datasmith imports a Cinema 4D scene into Unreal Engine, it creates a hierarchy of Actors that closely matches the hierarchy of objects in Cinema 4D. Datasmith preserves object names and hierarchical relationships as closely as possible, but might not be able to create an exact match.

Possible differences include:

- **Object ordering:** In Unreal Editor the **Outliner** orders Actors at each level of the hierarchy alphabetically. Actors might appear in a different order than their counterpart objects in Cinema 4D, but it does not affect their hierarchical relationships.
- **Object names:** The names of the Actors Datasmith creates can only contain alphanumeric characters, hyphens, and underscores. If the name of a Cinema 4D object contains any other characters, Datasmith converts them to underscores automatically.
- **Baking procedural elements:** During the import process, Datasmith bakes procedural features of the Cinema 4D scene, and replaces them with sets of static Actorsthat replicate their effects. This can affect the final hierarchy in Unreal Engine. See the next section for details.

### How Datasmith Bakes Cinema 4D Procedural Features

Datasmith imports each procedural object in the Cinema 4D scene (for example, a generator, cloner, or array) into Unreal Engine as a single parent Actor with the same name as the original Cinema 4D object.

Under each parent Actor, Datasmith creates Static Mesh Actors that simulate the effect of the procedural geometry. These Static Mesh Actors have the same name as their parent Actors, but with a numeric suffix.

If you use procedural features extensively in Cinema 4D, it can produce complex scene hierachies when Datasmith imports your scenes into Unreal Engine. However, you do have access to each individual Actor as a separate instance in Unreal Engine.

## Layers

When you import a Cinema 4D scene, Datasmith imports every named layer that has at least one object in it. It does not import empty layers, meaning layers in the Cinema 4D scene that have no objects in them. Datasmith assigns Level Actors it creates in Unreal Engine to the same Layer their counterpart objects are assigned to in the Cinema 4D scene.

To view imported layers, use the Layers panel (see [Layers Panel](layers-panel-in-unreal-engine.md))

## Cinema 4D Materials

Datasmith creates a new Material Asset in the Unreal Engine Project for each Standard Material and Physical Material in your Cinema 4D scene.

The goal of these Material Assets is to respect the way you've set up the surfaces to look in Cinema 4D, while exposing properties that help you take advantage of Unreal Engine's physically based renderer.

To modify a Material:

1. Double-click it in the **Content Browser**. Or, select an Actor in your Level that uses the Material you want to modify, and double-click the Material in the **Details** panel.
2. You'll open the Material Instance Editor shown below, where you can use the settings in the **Details** panel to modify the properties imported from Cinema 4D. You can also modify other built-in parameters exposed by the Unreal Engine renderer. ![Material Instance Editor with a Cinema 4D Material](https://dev.epicgames.com/community/api/documentation/image/ab2e4a10-9138-425d-8c60-70b4daf3fd7c)

For more information about how to use the Material Instance Editor, see [Material Instance Editor UI](unreal-engine-material-instance-editor-ui.md).

### Working with Material Channels

When you edit a Material imported from Cinema 4D, the top of the **Details** panel lists the different types of Cinema 4D channels that Datasmith handles during the import process. If you're used to working with materials in Cinema 4D, the effect of these channels and their settings should be familiar to you already.

![Material channels](https://dev.epicgames.com/community/api/documentation/image/9d142738-e74d-4bf4-9aba-42bc7cb51e89)

When a channel is activated in the top **00 Global** section, the **Details** panel also contains a section lower down where you can configure settings related specifically to that channel. These settings expose the most important properties that you can set for the corresponding channel in Cinema 4D.

For example, the channels activated in the image above make additional sections appear. You can see those sections in the image below: **Color** (1), **Reflectance** (2), **Specular** (3), and **Normal** (4).

![Settings for enabled channels](https://dev.epicgames.com/community/api/documentation/image/29b00f09-4085-40b7-98ae-ff8f6a6b6fbf)

> [!NOTE]
> The only exception to this rule is the Reflection Color channel. When the **Use\_ReflectionColor** setting is activated, new **Reflection Color** and **Reflection Color Strength** settings are added to the **01\_Color** group.
>
> ![Reflection Color settings](https://dev.epicgames.com/community/api/documentation/image/1f924fb5-118a-4573-819e-2734a5ac87ca)

> [!NOTE]
> The values you set in the **Reflectance** channel affect multiple Material output channels in the Unreal Engine, including the [Roughness](designing-visuals-rendering-and-graphics/materials/physically-based-materials#roughness), [Metallic](designing-visuals-rendering-and-graphics/materials/physically-based-materials#metallic), and [Specular](designing-visuals-rendering-and-graphics/materials/physically-based-materials#specular) channels. Due to these complex relationships, Datasmith only translates one layer from the Cinema 4D Reflectance channel.

### Controlling Texture UVs

At the bottom of the **Details** panel, you'll see settings that control the UV mapping for all channels in the Material. By changing these settings, you can change the way that the Material applies texture maps to the geometry of the Static Meshes it shades. The values you set here apply to *all* channels that use texture maps. These settings have similar effects to the offset and tiling settings for [Texture Tags](https://help.maxon.net/c4d/en-us/#html/TTEXTURE-ID_TAGPROPERTIES.html) in Cinema 4d:

![Global UV settings that affect all channels with texture maps](https://dev.epicgames.com/community/api/documentation/image/e067e2bb-6874-4eaa-ad1c-957b2dc75e5e)

Each channel that offers a texture map in its settings also has its own optional UV wrapping controls. For example, the **04\_Normal** channel accepts a normal map texture, so it also offers a setting that activates a secondary set of UV controls that apply only to the normal map texture:

![Use per-channel UV settings](https://dev.epicgames.com/community/api/documentation/image/2e8db6f4-0ed0-42ee-a42d-9a78ea1560c9)

When you enable this option, a new set of UV mapping controls are added to the channel settings:

![Per-channel UV settings enabled](https://dev.epicgames.com/community/api/documentation/image/8f6a17df-a5aa-47fa-821d-b4a44ff9d2a4)

> [!TIP]
> If you customize both the general UV settings in the **UV** group and the settings for a specific channel, the effects are added together.

### Parent Materials

Each Material Asset that Datasmith creates is a [Material Instance](designing-visuals-rendering-and-graphics/materials/material-instances). The parent of this Material Instance is always the **C4DMaster** Material that is built in to the Datasmith Plugin. You can open up this parent Material to see how each of the properties exposed in the Material Instance are wired together in the Material graph. You can also modify the parent Material to expose other properties, or to change the way the existing properties are taken into account during the shading calculations. See [Modifying a Datasmith Master Material](modifying-a-datasmith-master-material-in-unreal-engine.md).

### Material Import Limitations

Datasmith's Material conversion process from Cinema 4D to Unreal Engine has a few limitations: it does not support procedural textures such as noise, node-based Materials (introduced in Cinema 4D R20), or third-party renderers.

In these cases, if you need the result in Unreal Engine to closely match what you see in Cinema 4D, the best approach is to bake your Materials out as bitmap textures, and to create new Materials that apply these baked bitmaps to your objects. See [Bake Material](https://help.maxon.net/c4d/en-us/#html/TBAKETEXTURE.html) in the Cinema 4D documentation.

## Animations

If your Cinema 4D scene contains any elements whose 3D transforms are animated over time, including keyframe animations, [MoGraph](https://help.maxon.net/c4d/en-us/#html/7439.html?highlight=mograph), or [Dynamics](https://help.maxon.net/c4d/en-us/#html/42854.html), Datasmith automatically imports those animated transforms into a new Level Sequence Asset. You can use the **Sequencer** Tool to play back your animation in Unreal Editor, and use Blueprint to manage interactive playback at runtime.

For important details about how to work with the Level Sequences that Datasmith produces, see the Animations section of About the Import Process.

## User Data

In Cinema 4D, you can add User Data to objects in a scene by choosing **User Data > Manage User Data** in the **Attributes** panel. For more information about adding User Data in Cinema 4D, see the [Cinema 4D documentation](https://help.maxon.net/c4d/en-us/#html/5826.html).

![User Data set on an object in Cinema 4D](https://dev.epicgames.com/community/api/documentation/image/53d1f4fe-ba5b-4d09-a89e-eb0f3a06fb10)

Datasmith imports User Data from Cinema 4D objects, and stores it as Datasmith Metadata on the corresponding Level Actors. You can access this metadata in the Unreal Editor using Blueprint or Python, and in the Engine at runtime using Blueprint. For more information, see [Accessing Metadata in Blueprint and Python](working-with-content/datasmith/using-datasmith-metadata#accessingmetadatainblueprintandpython).

A few important notes apply to the data conversion:

- In Cinema 4D, you can organize User Data into hierarchical groups, but Datasmith Metadata in Unreal Engine is always a flat list of keys and values. If your User Data contains any groups, Datasmith does the following: flattens the hierarchy. Puts all metadata keys from all groups into a single flat list. Discards the group names.
- Regardless of the data type you set for your User Data in Cinema 4D, the value stored in the Datasmith Metadata is always a string. Wherever possible, Datasmith converts the original data value into a string that you can parse to extract the relevant information. However, some Cinema 4D data types are not supported, such as gradients, links to other scene objects, priority values, splines, and so on.
- Metadata key names can only contain alphanumeric characters, hyphens, and underscores. If the name of your User Data in Cinema 4D contains any other characters, Datasmith converts them to underscores automatically.
