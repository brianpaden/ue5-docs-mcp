# Crafting Mesh Terrain

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/crafting-mesh-terrain-in-unreal-engine

> Application Version: 5.8

## Level Requirements

You must use **Mesh Partition** in a **World Partition level**. When creating a new level make sure to select an **Open World level**.

![Mesh terrain level options](https://dev.epicgames.com/community/api/documentation/image/b1200fce-eab8-4bdd-8da0-eea3cb3350db)

## Create Mesh Partition Actor

To create the base of a mesh partition actor you have 3 options available:

- Create Rectangle
- Import Heightmap
- Convert Mesh

### Create Rectangle

The **Create Rectangle** tool establishes a flat grid as the base for your mesh partition, making it the approach most similar to creating a conventional landscape.

[Video: V_8aO7dA](https://dev.epicgames.com/community/api/cms/videos/V_8aO7dA/embed.html)

![Create Mesh Partition Rectangle settings](https://dev.epicgames.com/community/api/documentation/image/7b4ca03b-e54c-4009-a69f-e6807ebb17c8)

| Setting | Description |
| --- | --- |
| Mesh |   |
| **Size** | Size in default units (cm). |
| **Resolution** | Number of quads created on each XY axis. |
| Sections |   |
| **Generation** | Automatic (based on max triangles) Explicit (based on Layout and Resolution) |
| **Max Triangles** | Maximum number of triangles allowed per section. This controls the automatic partitioning of the imported mesh into manageable sections. You can later combine and split these sections manually as desired using the Split and Merge tools. This is only available if the Sections Generation is set to Automatic. |
| **Layout** | Defines the number of sections on the X-Y axis. |
| **Resolution** | Defines a specific resolution for each section (the number of quads on the X-Y axis). |
| **Save and Unload** | When enabled, automatically unloads created base sections in the world partition when created. This is useful when creating a very large mesh partition that is difficult to load all at once. |
| Add |   |
| **Existing Mesh Partition** | Gives you the option to add the new rectangle grid to an existing mesh partition actor instead of creating a new one. |
| **New Mesh Partition Definition** | Select a mesh partition definition to assign to the newly created mesh partition. |

### Import Heightmap

The **Import Heightmap** tool gives you a way to create a grid deformed by a selected heightmap as your mesh partition base.

[Video: V_kdPCpT](https://dev.epicgames.com/community/api/cms/videos/V_kdPCpT/embed.html)

![Mesh Terrain Import Heightmap settings](https://dev.epicgames.com/community/api/documentation/image/f94e3137-26f7-4862-978f-c605b6701bd8)

| Setting | Description |
| --- | --- |
| Heightmap |   |
| **Filename** | Browse to the desired heightmap file. |
| Mesh |   |
| **Resolution** | Number of quads created on each XY axis. |
| **Size** | Size in default units (cm). |

### Convert Mesh

**Convert Mesh** gives you a method to turn a static mesh actor into a mesh partition actor and split it into base sections.

[Video: V_ko0q1p](https://dev.epicgames.com/community/api/cms/videos/V_ko0q1p/embed.html)

![Mesh Terrain Convert Tool settings](https://dev.epicgames.com/community/api/documentation/image/08e7b712-0f16-4e4b-96af-18547c2860a9)

| Setting | Description |
| --- | --- |
| Split |   |
| **Number Of Sections Per Side** | This controls how many sections the mesh is split into. For example, a value of 3 means splitting the grid into 9 (3x3) sections. |
| Add |   |
| **Existing Mesh Partition** | If selected, the convert operation adds the new mesh to an existing mesh partition instead of creating a new one. |
| **New Mesh Partition Definition** | Select a mesh partition definition to assign to the newly created mesh partition. |

## Edit Mesh Partition Sections

When working with mesh partition sections, you can use the **Edit** tools to modify them in a variety of ways. You can modify the mesh itself, as follows:

- **Convert** existing meshes into mesh partition sections.
- **Expand** a mesh partition by adding sections at the edges.
- **Merge** two or more mesh partition sections into one.
- **Stitch** a static mesh into a mesh partition.
- **Split** an existing mesh partition section into custom sections using a brush tool.
- **Resection** one or more mesh partition sections by merging them then splitting them into even sections.

You can also modify or inspect other features of the mesh:

- **Edit Pivot** to modify the pivot point for the selected mesh.
- **Bake Transform** to bake in rotation and scale changes applied to the selected mesh.
- **Edit Attributes** such as normals and tangents for the selected mesh.
- **Inspect** to get detailed information about the selected mesh.

![Mesh Terrain Edit tools](https://dev.epicgames.com/community/api/documentation/image/40265bc3-44ee-4e13-9409-394c0f137d89)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Be aware of the difference between a mesh partition preview section and a mesh partition section. Mesh partition preview sections are transient and only visible in the editor viewport. You must generate compiled sections to use them with PIE or cooked games.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Many of the Create and Edit tools available in Mesh Terrain mode are also available in Modeling mode under MeshPartition. Tools with the same name have the same functionality, but Mesh Terrain mode has additional tools and more comprehensive functionality.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Convert

The **Convert** tool converts an existing mesh into a mesh partition section. To use it, select an existing mesh, then click the tool in the Edit menu. You are presented with the **Convert Tool** properties.

| Property | Definition |
| --- | --- |
| Split |   |
| **Layout** | Defines whether to split the converted mesh into sections along the X, Y, or Z axes, defined individually per axis. |
| Add |   |
| **Existing Mega Mesh** | Adds the converted mesh to an existing mesh partition. |
| New Mega Mesh Definition | Adds an existing mesh partition definition to the converted mesh. |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can only choose one of the <b>Add</b> options for your converted mesh. They are mutually exclusive.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

![Convert Tool properties](https://dev.epicgames.com/community/api/documentation/image/520e280b-50fd-446c-a7c8-5ef298a4bfdd)

When you are done configuring the properties, click **Accept** on the popup message to finalize the conversion.

![Convert accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/bd0f389b-298f-4ce6-9197-fe219f65c881)

### Expand

The **Expand** tool adds sections to the edge of an existing mesh partition. To use it, select an existing mesh partition section, then click the tool in the Edit menu. You are presented with the **Expand Tool** properties.

| Property | Description |
| --- | --- |
| Settings |   |
| **Corner Threshold Degrees** | Defines how sharp the angle must be to warrant corner placement. Lower values require sharper corners, so are more tolerant of curved boundary edges. The default value is 135 degrees. |
| **Min Span Size** | Defines the minimum span size when expanding the mesh. The default value is 1. |
| Expand Type | Determines which algorithm to use to expand the mesh. Options are: **Extrude**: Extrudes one or more topology edges simultaneously. **Mirror**: Mirrors the mesh across the selected edge or corner. |
| Extrude |   |
| **Num Steps** | The number of steps to expand outwards. |
| **Step Size** | The size of each outward step. |
| **Extrude Direction** | Defines the method for determining extrude direction. Options are: **Local Extrude Frames**: Each vertex extrudes along its local frame. **Single Direction**: All vertices extrude in the same direction. |
| **Adjust to Extrude Evenly** | When enabled, UE adjusts extrude direction so extruded edges parallel original edges. Enabled by default. Only available when Extrude Direction is set to Local Extrude Frames. |
| **Use Unselected for Frames** | When enabled, use unselected neighbors to set extruded frames. Disabled by default. Only available when Extrude Direction is set to Local Extrude Frames. |
| Mirror |   |
| **Should Mirror Corners** | Determines whether to mirror across topological corners as well as edges. Enabled by defaults. Only available when Expand Type is set to Mirror. |
| Visualization |   |
| **Render New Sections** | When enabled, UE renders potential new sections in different colors. Disabled by default. |

![Expand properties](https://dev.epicgames.com/community/api/documentation/image/c571055d-019b-4a31-9f79-055c6f3c73d0)

When you are done configuring the properties, click **Accept** on the popup message to finalize the expansion.

![Expand tool accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/74d78662-0037-40d8-bf76-bde9cb04ecdd)

### Split

The **Split** tool splits an existing mesh partition section into custom sections using a brush tool to select the triangles to split out. To it, select an existing mesh partition section you want to split into two separate sections, then click the tool in the Edit menu. You are presented with the **Select Triangles** properties.

| Property | Description |
| --- | --- |
| Brush |   |
| **Size** | Defines the size of the brush relative to the mesh. |
| Brush - Advanced |   |
| **Specify Radius** | Enable to set a specific radius for the brush. Disabled by default. |
| **Radius** | Defines a specific radius for the brush. Only available when Specify Radius is enabled. |
| Mesh Element Visualization |   |
| **Visible** | When disabled, no mesh elements are visible. Enabled by default. |
| **Show [Mesh Element]** | There are seven different mesh elements you can show by enabling the associated property. Wireframe (disabled by default) Borders UV Seams Normal Seams Tangent Seams Color Seams Group Boundaries (disabled by default) |
| Mesh Element Visualization - Advanced |   |
| **Thickness Scale** | Multiplies the edge thickness by the value. The default is 1.0. |
| **[Mesh Element] Color** | There are seven different mesh elements whose color you can define using the associated property. For each property, you can either set specific RGBA values or use the UE Color Picker to select a color. Wireframe Boundary Edge UV Seams Normal Seams Tangent Seams Color Seams Group Boundaries |
| **Depth Bias** | Shifts the depth of the lines by the value. The default value is 0.2. |

![Select Triangles properties](https://dev.epicgames.com/community/api/documentation/image/2e80be97-cb26-4516-a8f1-fca7ec91a0cc)

![Image](https://dev.epicgames.com/community/api/documentation/image/16aca18f-d86b-4789-bfc7-072d59f86650)

When you are done configuring the properties, use the brush to select triangles to split into a new mesh partition section.

![Paint triangles to split](https://dev.epicgames.com/community/api/documentation/image/638a77d6-a1f6-4e11-a0e5-63b780fc14de)

Click **Accept** on the confirmation pop-up message to finalize the triangle selection for the split.

![Select Triangles accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/82cdbee7-0a52-4434-8eff-59429c1eccfd)

### Stitch

The **Stitch** tool adds a static mesh to a mesh partition section, creating a single combined mesh partition section. To use it, select a static mesh and a mesh partition section, then click the tool in the Edit menu. You are presented with the **Stitch Tool** properties.

| Property | Description |
| --- | --- |
| **FillHole** | Optional. Fills holes in the stitched static mesh. Throws an error message if there are no holes to fill when you attempt to use it. |
| **Weld** | Optional. Welds the static mesh and the mesh partition together if they have two edges touching. Throws an error message if there are no edges touching when you attempt to use it. |

![Stitch Tool properties](https://dev.epicgames.com/community/api/documentation/image/6d688feb-70af-4f0d-a44f-8ad28e5be689)

Click **Accept** on the confirmation pop-up message to finalize stitching the static mesh to the mesh partition section.

![Stitch Tool accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/4f551592-e0e8-41d8-9803-dadbb108c9c5)

### Merge

The **Merge** tool merges two or more existing mesh partition sections into one mesh partition section. To use it, select two or more existing mesh partition sections, then click the tool in the Edit menu. You are presented with the **Merge Tool** properties.

| Property | Description |
| --- | --- |
| **Weld Edges** | When enabled, the seams between merged sections are removed. Enabled by default. |

![Merge Tool properties](https://dev.epicgames.com/community/api/documentation/image/e5d7037d-2a09-46e1-8d32-2ffd1b831780)

Click **Accept** on the confirmation pop-up message to finalize the merge.

![Merge Tool accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/a9e25fb2-572f-42b4-89e4-353c306cf34c)

### Resection

The **Resection** tool gives you a way to evenly separate one or more existing mesh partition sections, by first merging then splitting them into new mesh partition sections along whichever axes you designate. To use it, select one or more mesh partition sections, then click the tool in the Edit menu. You are presented with the **Mesh Partition Resection Tool** properties.

| Property | Description |
| --- | --- |
| **Weld Edges** | When enabled, the seams between merged sections are removed. Enabled by default. |
| **Layout** | Defines whether to split the resectioned mesh into sections along the X, Y, or Z axes, defined individually per axis. |

![Mesh Partition Resection Tool options](https://dev.epicgames.com/community/api/documentation/image/b8026f64-7aad-4916-8f73-23e95aea2a8e)

Click **Accept** on the confirmation pop-up message to finalize the resection.

![Mesh Partition Resection Tool accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/57156b30-49ff-4416-a5e5-a1a65eccd758)

### Edit Pivot

The **Edit Pivot** tool gives you a way to modify a mesh partition's pivot point and associated transformation gizmos. To use it, select one or more mesh partition sections, then click the tool in the Edit menu. If you selected multiple meshes, the initial pivot point is the shared pivot for all selected meshes. You are presented with the **Edit Pivot** properties.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This tool modifies the selected static mesh asset, not just the mesh partition. If you don't want to modify the original asset, duplicate it in the Content Browser first.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

| Property | Description |
| --- | --- |
| Options |   |
| **Apply to All LODs** | When enabled, changes to the pivot point also apply to all LOD meshes. Enabled by default. |
| Snap Dragging |   |
| **Snap Drag Position** | When enabled, you can use click-drag to reposition the pivot. Disabled by default. |
| **Snap Drag Rotation** | When enabled, you can use click-drag to reorient the pivot. Disabled by default. |
| **Rotation Mode** | Defines the rotation mode. Only available when Snap Drag Rotation is enabled. Options are: **Align**: Snap-drag aligns the pivot Z axis and target normals in the same direction. **Align Mirror**: Snap-drag aligns the pivot Z axis and target normals in opposite directions. |
| Box Positions |   |
| **Positions** | Click the associated button to select a new box position. Options are: Center Bottom Top Left Front Back WorldOrigin |
| **Use World Box** | When enabled, use the world-space bounding box for the target object, instead of the object-space bounding box. Disabled by default. |

![Edit Pivot properties](https://dev.epicgames.com/community/api/documentation/image/acf62743-f6a6-435c-bd14-340e970a1d0c)

When you are done editing the pivot point, click **Accept** to finalize the changes.

![Edit Pivot accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/8cac7f37-0eed-4bda-87a4-f56f29618a40)

### Bake Transform

The **Bake Transform** tool gives you a way to make scale and rotation transformations permanent for meshes you select. To do so, select the mesh partition sections you transformed, then click the tool in the Edit menu. You are presented with the **Bake Transform** properties.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This tool modifies the selected static mesh asset, not just the mesh partition. If you don't want to modify the original asset, duplicate it in the Content Browser first.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

| Property | Definition |
| --- | --- |
| Options |   |
| **Apply to All LODs** | When enabled, the baked transforms apply to all LODs. Has no effect on meshes that lack LODs. Enabled by default. |
| **Bake Rotation** | When enabled, rotation transforms are baked. Enabled by default. |
| **Bake Scale** | You can choose between three options for Bake Scale: **Bake Full Scale**: Bake all scale information, so the component has scale of 1 on all axes. (Default) **Bake Nonuniform Scale**: Bake all nonuniform scaling, so the component has uniform scaling on all axes. **Do Not Bake Scale**: Disables baking scale transforms. |
| **Recenter Pivot** | When enabled, recenters the pivot after baking the transform data. Disabled by default. |

![Bake Transform properties](https://dev.epicgames.com/community/api/documentation/image/a098cb54-3ba0-4bbd-876b-f420db1dd433)

When you are done, click **Accept** to bake the transforms into the selected meshes.

![Bake Transform accept or cancel popup](https://dev.epicgames.com/community/api/documentation/image/ac048775-67de-40d8-a83f-79c13c0950c0)

### Edit Attributes

The **Edit Attributes** tool gives you access to two features you can use to clean up your mesh partition sections. To do so, select one or more meshes whose attributes you want to edit, then select the tool in the Edit menu. You are presented with the **Edit Attributes** properties.

| Property | Description |
| --- | --- |
| Normals |   |
| **Reset Hard Normals** | Click this button to remove any hard edges or split normals, setting all normals to a single averaged vertex normal. |
| **Discard Tangents** | Click this button to clear tangents from the selected mesh. |

![Edit Attributes properties](https://dev.epicgames.com/community/api/documentation/image/47310fd7-0077-4905-85bd-a44087e1fa40)

When you are done, click **Complete** to close the window.

![Edit Attributes complete popup](https://dev.epicgames.com/community/api/documentation/image/bf20927f-dddb-430f-acfb-91d451ec86c9)

### Inspect

The **Inspect** tool gives you granular control over the visibility of the mesh partitions, so you can show only the elements you want to see. You can also review read-only data about the selected mesh partition. To do so, click the tool in the Edit menu. You are shown the **Mesh Inspector** properties.

| Property | Definition |
| --- | --- |
| Options |   |
| Visibility toggles | Visibility toggle properties all function the same way. When enabled, the associated element is visible, when disabled, not visible. The following toggles are available: **Wireframe** (default enabled) **Boundary Edges** (default enabled) **Bowtie Vertices** (default enabled) **Polygon Borders** (default disabled) **UVSeams** (default disabled) **UVBowties** (default disabled) **Missing UV**s (default disabled) **Normal Seams** (default disabled) **Tangent Seams** (default disabled) **Normal Vectors** (default disabled) **Tangent Vectors** (default disabled) **Draw Hidden Edges and Seams** (default enabled) |
| **Show Indices** | Draws the mesh indices of the selected type. A maximum of 500 indices are drawn. Options are: **None** (default) **Vertex ID** **Triangle ID** **Group ID** **Edge ID** |
| Options- Advanced |   |
| **Normal **Length**** | Defines the length of the line segments representing normal vectors. The default value is 5. Only available when Normal Vectors are enabled. |
| **Tangent Length** | Defines the length of the line segments representing tangent vectors. The default value is 5. Only available when Tangent Vectors are enabled. |
| PolyGroup Layer |   |
| **Active PolyGroup** | Select the PolyGroup layer used from a dropdown menu. If there are no PolyGroup layers, the only option available is **Default**. |
| Preview Material |   |
| **Material Mode** | Select the material used to render the mesh from a dropdown menu. Options are: **Original** (default) **Flat Shaded** **Grey** **Transparent** **Tangent Normal** **Vertex Color** **Group Color** **Checkerboard** **Override** |
| Mesh Statistics |   |
| **Mesh** | Read only. Displays a count of triangles (T), vertices (V), and edges (E). |
| Mesh Statistics- Advanced |   |
| **UV** | Read only. Displays the UV0 channel. |
| **Attributes** | Read only, Displays the Normals channel. |
| Mesh Analysis |   |
| **Surface Area** | Read only. Displays the surface area of the selected mesh. |
| **Volume** | Read only. Displays the volume of the selected mesh. |

![Mesh Inspector properties, part 1](https://dev.epicgames.com/community/api/documentation/image/7734cc86-7063-4401-be84-05e6f714f99b)

![Mesh Inspector properties, part 2](https://dev.epicgames.com/community/api/documentation/image/26a180b9-9930-43ff-8099-6dee1996e989)

When you are done, click **Complete** to close the window.

![Mesh Inspector complete popup](https://dev.epicgames.com/community/api/documentation/image/7094e799-788d-4253-8edf-d80a2238b214)

## Build Compiled Sections

Mesh partition preview sections are transient and only visible in the editor viewport. For gameplay use (for PIE or a cooked game), you must generate compiled sections. These are the true runtime representations of the mesh partition data.

To build a compiled mesh partition, proceed as follows:

1. Create a mesh partition, then open the **Build** menu in the editor
2. Click **Build Mesh Partitions**.
3. Wait for the build to complete (this might take some time as it does more work than for preview sections).

![Image](https://dev.epicgames.com/community/api/documentation/image/65d209f8-4edd-4e1e-958d-4fb6c66bcae5)

## Assign a Mesh Partition Definition

As explained in the [Mesh Partition Definition documentation](https://dev.epicgames.com/documentation/unreal-engine/mesh-partition-definition-in-unreal-engine?application_version=5.8), a definition holds an important configuration setting for your mesh partition actor. Here is how to assign one to your actor:

1. In your level, select your **mesh partition actor**.
2. In the **Details** panel, find the **Mesh Partition Definition** setting, then assign your MPD\_<name> asset from the Content Browser.

![Select a mesh partition definition](https://dev.epicgames.com/community/api/documentation/image/a3fea6e7-fd47-4312-85d3-a8e40de05c2d)

## Using Mesh Terrain Modifiers

Now that you have a base mesh partition actor you can start to shape up your world. Open the **Mesh Terrain Mode** from the editor toolbar, then go to the **Modifiers** tab. There are a lot of different modifiers that you can use. Depending on the type of input you want to provide you can select a different modifier. Most of the modifiers move the vertices of the terrain based on an input.

- A texture modifier uses the values of the texture to displace the terrain.
- Splines, noise, sculpt, and mesh also use different inputs to displace the terrain.
- There are additional modifiers that alter the topology of the terrain, they can remesh or subdivide the terrain to provide additional resolution for finer detail.
- A boolean modifier adds or subtracts a section of the mesh and merges the triangles from the source.

You can combine the different methods in a variety of ways to achieve different terrain structures and optimize topology. Modifiers are added by a drag and drop from the toolbar.

[Video: V_WuUbu8](https://dev.epicgames.com/community/api/cms/videos/V_WuUbu8/embed.html)

### Modifier Basic Parameters

| Parameter | Description |
| --- | --- |
| Affected Mesh Partition | The affected mesh terrain is normally automatically set but you can adjust it if you want to disconnect a modifier or wish to reassign it to a different mesh terrain. |
| Priority Layer | The priority layer is the primary layer that impacts the build order. The layers are defined in the mesh partition definition. |
| Layer Sub-Priority | You can define a sub-priority if needed. For example, if two modifiers need to exist on a specific layer but you need one to build after another you can set the value to a higher number. |
| Projection Plane | The projection plane shows the primary plane size and orientation of the modifiers projection. |
| Local Bounds | Displays the local bounds in yellow (like a volume) of the modifier component. |
| World Bounds | The world bounds displays the complete world space bounds of the component; this can be helpful to see the area being evaluated for any particular modifier. |
| Disabled in Editor | Disabling the modifier in editor effectively turns the modifier off in the current session. It will be active in the build. |
| Disabled in Build | Disables the modifier both in editor and in build. |
| Base Growth | When the Mesh Partition builder builds modifiers, it initially only considers modifiers whose bounding boxes overlap the original base bounds (known as "bases") that contribute to that section. Base growth enables a modifier to conceptually "grow" the original base bounding box in a specified direction. This enables following modifiers to intersect the updated base bounds. |

#### Coverage and Extent

Just like the Modifier settings, there is a general set of coverage values that define the size and coverage area of the modifier. Modifiers can have slightly different options for coverage depending on the functionality.

![Modifier coverage settings](https://dev.epicgames.com/community/api/documentation/image/d6eb4422-7472-4f8c-bc6e-4cf6ca4efd04)

![How coverage settings affect terrain modifiers](https://dev.epicgames.com/community/api/documentation/image/737a24e9-85b4-4b3b-9ddd-d0372525fa3a)

### Adding Weight Channels

Most modifiers have the additional option to write data to weight channels. You can use weight channels defined in the mesh partition definition in the material setup for blending texture sets, other rendering attributes, or use them in PCG.

For example, here we show a Patch modifier writing into the Gravel weight channel defined in this specific mesh partition definition, and used by the mesh partition material to apply gravel texture on the terrain.

[Video: V_bifpyF](https://dev.epicgames.com/community/api/cms/videos/V_bifpyF/embed.html)

![Mesh terrain weight channels](https://dev.epicgames.com/community/api/documentation/image/f70f456a-f1e6-488f-9e00-8eec8bd943d3)

### Adjusting Priorities

The build priority is important to remember when crafting your terrain. The ability to layer different modifiers makes complex terrain development possible while maintaining flexibility for changes. The mesh partition definition defines a desired order that you can assign modifiers to. In addition to the **priority layers** you can also set a **sub-priority**. You can use the sub-priority to control the build order of all the modifiers set on a specific layer.

Understanding the build priority and layers can improve the development process by giving you a way to control how the world is built, meaning you can hide complex local details in a different layer from larger structural changes.

To understand priority layers, here's an egg-shaped Boolean modifier assigned to the first priority layer. Then we assigned a texture modifier using the Unreal Engine logo to a second priority layer. The order is important otherwise the texture modifier wouldn't have mesh partition geometry to affect.

![Mesh terrain modifier priority levels example](https://dev.epicgames.com/community/api/documentation/image/319ac84e-09a8-49e2-8a4f-f2f98b9c4f46)

### Controlling Mesh Resolution

Mesh terrain is not constrained to uniform resolution. There are two major concepts to remember when setting up your mesh terrain.

1. The number of sections. In general, you do not want the sections to be too large. Large sections mean that any change to a modifier can have a larger impact since the mesh terrain builder recalculates the entire section even if it is a small change.
2. The resolution of the section. The resolution you define when you create or convert to mesh terrain is the base resolution you are working with. You can modify this resolution, and it does not have to be a uniform change in resolution, meaning you can easily change resolution locally to the point of interest that needs it.

You can change the resolution in a number of ways, either directly on the base mesh if desired or more often using modifiers.

You can control local resolution using the remesh modifier, or the spline remesh modifier. Both of those modifiers have the additional ability to switch between Remesh mode and Tessellate mode.In addition to modifying the resolution with modifiers, you can adjust the number of base sections by using either the section merge tool or split tool from the edit tab.

#### Remesh vs Tessellation

You can use the remesh modifier in either Remesh mode or Tesselate mode.

Remesh generates new uniform triangles, tesselate subdivides existing triangles.

In most cases, and depending on the settings, tesselate is faster and remesh is slower.

![Image](https://dev.epicgames.com/community/api/documentation/image/b8a02960-db69-47b6-89f1-54eef1ea7f23)

##### Remesh

Remesh creates new triangles uniformly, or non-uniformly if you use a density mask. **Target Edge Length** is the main parameter to adjust in Remesh mode. It also has an additional option to use a weight channel to control the remesh density.

![Mesh partition remesh mode settings](https://dev.epicgames.com/community/api/documentation/image/cf83ab12-4954-4f7e-ae30-d14832e5a41f)

![Mesh partition remesh mode in action](https://dev.epicgames.com/community/api/documentation/image/08c91d1b-367e-49ee-9d1b-8e15111c89f4)

_Toggling a remesh modifier ON/OFF in Remesh mode._

##### Tesselate

![Mesh partition tesselate mode settings](https://dev.epicgames.com/community/api/documentation/image/3f458d66-fa41-4462-90e4-a93234d1eaab)

![Mesh partition tesselate mode in action](https://dev.epicgames.com/community/api/documentation/image/0775307c-e45b-4625-8769-8b13cf61dd62)

_Toggling a remesh modifier ON/OFF in Tesselate mode._

#### Texture Modifiers

Another way to control the mesh resolution is using a texture modifier that has an **Adaptative Tessellation** option.

![Mesh partition adaptive tesselation](https://dev.epicgames.com/community/api/documentation/image/6b3c227b-9bf3-4d58-9e8e-5716fda7e486)

![Mesh partition adaptive tesselation in action](https://dev.epicgames.com/community/api/documentation/image/fb03f6ba-ce85-4b6c-86aa-f4cb74a09be4)

_Toggling adaptative tessellation ON/OFF on the texture modifier._

## Sculpting and Painting

The **Sculpt** modifier gives you a way to both sculpt and paint the mesh partition.

![Mesh terrain sculpt modifier](https://dev.epicgames.com/community/api/documentation/image/bd0949d7-a42d-4d50-95b0-0ef7c59c1928)

Selecting a Sculpt modifier provides you access to use the Sculpt and Paint tab.

![Mesh terrain mode sculpt and paint tabs](https://dev.epicgames.com/community/api/documentation/image/0ecfe789-d097-49d4-843b-fab11d78e2cd)

[Video: V_zHnGoU](https://dev.epicgames.com/community/api/cms/videos/V_zHnGoU/embed.html)

[Video: V_ZJeghw](https://dev.epicgames.com/community/api/cms/videos/V_ZJeghw/embed.html)

Sculpt modifiers also support having local mesh layers within the modifier itself, which you can use to organize your work.

![Mesh terrain local mesh layers for sculpting.](https://dev.epicgames.com/community/api/documentation/image/8fd1e14f-def4-434b-8069-43ba2dfd4140)

#### Rendering Material Modes

Various material modes are available in the Sculpt and Paint tools.

| Existing Material | Diffuse | Grey | Soft | Normal |
| --- | --- | --- | --- | --- |
| ![Existing material rendering material mode](https://dev.epicgames.com/community/api/documentation/image/c80b02a2-f425-42fd-bb32-70b7af81a029) | ![Diffuse rendering material mode](https://dev.epicgames.com/community/api/documentation/image/3d966c3f-2dc8-4534-8bc7-05ac5f4f3be9) | ![Grey rendering material mode](https://dev.epicgames.com/community/api/documentation/image/2a0cb482-6ba3-4850-b667-7139e65b42d7) | ![Soft rendering material mode](https://dev.epicgames.com/community/api/documentation/image/357fc858-3b5a-4818-b0fc-c715d41995e6) | ![Normal rendering material mode](https://dev.epicgames.com/community/api/documentation/image/fc874fcd-5011-4008-8be5-623cb1be58d1) |

![Mesh terrain rendering material mode settings](https://dev.epicgames.com/community/api/documentation/image/702f78cf-991d-4b08-804e-9fa030de12e7)

_Custom Material Mode gives you a way to use your own material for sculpting or painting._

## Using Water Body Tools

Mesh terrain is compatible with the water system, but requires you to do a quick setup by adding a Mesh Partition component to the actor.

![Water body actors](https://dev.epicgames.com/community/api/documentation/image/2224d6f6-d548-4c83-be57-4b869aac9495)

![Adding mesh terrain to a water body actor](https://dev.epicgames.com/community/api/documentation/image/ad44ac5c-1e96-4d1d-9a8f-e8c22cc07397)

### Lake and River

When you use a **WaterBodyLake** or **WaterBodyRiver** actor, add a corresponding **LakeModifier** or **RiverModifier**, then configure the modifier component by assigning the **affected mesh partition** and setting a **priority layer**.

![Adding a water body modifier and selecting a priority layer](https://dev.epicgames.com/community/api/documentation/image/abf5a646-5313-49c7-bfef-e693d80342fb)

### Water Body Terraforming

Find the terrain section in the Water Body component to configure the terraforming effect of your lakes and rivers.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Not all the terrain carving functionality from the water landscape integration has been translated yet.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

![Water body mesh terrain settings](https://dev.epicgames.com/community/api/documentation/image/86c19938-8bda-4595-84f0-f2154237c0a8)

### Weight Channels

e Water Body tools can also affect mesh partition weight channels in order to apply materials or other effects if needed.

When you select the Water Body component, you find a **Layer Weightmap** **Settings**
section where you can add specific weight channels. Weight channels
need to be present in the mesh partition definition to be rendered.

![Water body weight channels](https://dev.epicgames.com/community/api/documentation/image/de9f2086-da17-4e46-b549-713ee70fb4c1)

![Water body weight channel settings](https://dev.epicgames.com/community/api/documentation/image/d0d9f8ff-a1c6-4675-9e11-e4bfa2d7a2bc)

#### Island

The regular Island Water Body tool is not needed for mesh partition. You can instead replace it with a regular spline modifier, as the Island doesn't affect the water itself, only the terrain.

Here is an example of how to set this up:

1. Set a Lake Water Body on the Water priority layer (defined in this specific mesh partition definition) with a sub-priority of 1.
2. Add a regular spline modifier to shape the island set on the same Water priority layer with a sub-priority of 2.

![Setting up an island water body for mesh partition](https://dev.epicgames.com/community/api/documentation/image/28b914ff-1768-4f5f-b6f9-ec04fca06746)

#### Ocean

You don't need any specific setup for the Ocean Water Body tool, it does not require any mesh terrain modifier as you don't need it to affect the terraforming. The ocean spline is only used to crop the ocean water underneath the terrain.

| ![Ocean water body](https://dev.epicgames.com/community/api/documentation/image/d4cd1bf0-3f1c-4784-babd-1b458300feb2) | ![Ocean water body spline](https://dev.epicgames.com/community/api/documentation/image/a9d4d430-77d3-4b05-907a-bc03fa3f1965) |
| --- | --- |

## Creating Terrain Holes

To create holes on the terrain, you can use a **Boolean** **modifier** set to **Trim**.

![Mesh terrain Boolean modifier](https://dev.epicgames.com/community/api/documentation/image/cf14bbc4-5d80-4dd4-8201-fd86b70418a9)

Proceed as follows:

1. Drag and drop a **Boolean** modifier on your **mesh terrain**.
2. Set **Mesh Source Mode** to **StaticMesh**.
3. Select a StaticMesh from the Content Browser (for example, EditorSphere).
4. Set **Boolean Op** to **Trim**.

![Mesh terrain create hole Boolean settings](https://dev.epicgames.com/community/api/documentation/image/dd8ecc58-d683-4149-bbca-10427dc537cd)

![Placing the static mesh for the create hole Boolean.](https://dev.epicgames.com/community/api/documentation/image/7f5ccc42-7026-4bc3-83e2-c0e4a5f8bc60)

If you get jagged triangles like in the image below, it is because these triangles are not fully within the modifier bounds.

![Mesh terrain Boolean triangle errors](https://dev.epicgames.com/community/api/documentation/image/739d0c73-188c-4ebf-85ab-88b34688010f)

To fix this, increase the value of the **Expand Operator Bounds** setting. On vertical surface cases like this example, increasing only the Z axis is sufficient, as it is the longer vertically stretched triangles that are problematic.

![Mesh terrain expand operator setting](https://dev.epicgames.com/community/api/documentation/image/73f6b07d-81be-4f09-a721-1d146fccb33f)

![Image](https://dev.epicgames.com/community/api/documentation/image/9a50fa93-5aa6-4316-8666-ee351ec7b6f4)

![Mesh terrain create hole Boolean triangles error corrected](https://dev.epicgames.com/community/api/documentation/image/76a98648-e4a6-4f8d-8b5f-a3a246d7d1d7)

## Blueprints and Mesh Terrain

You can build a wide variety of tools with Blueprints to work on mesh terrain.

![Mesh terrain Blueprint](https://dev.epicgames.com/community/api/documentation/image/1eda0992-d06d-4585-b35b-fb747f39a458)

Above is a simple example of a dynamic mesh Blueprint using a spline and a Boolean modifier. In the Blueprint event graph, the spline is used to create a dynamic mesh, then that dynamic mesh is used by the Boolean modifier.

You can use this to create either tunnels or arches. For example:

| ![Tunnel created using a mesh terrain Blueprint.](https://dev.epicgames.com/community/api/documentation/image/5a3e733d-6f4b-435c-a27b-84c967c9df00) | ![Arch created using a mesh terrain Blueprint.](https://dev.epicgames.com/community/api/documentation/image/447bc3ff-19ea-4245-926c-0ae12d1f7ebf) |
| --- | --- |
