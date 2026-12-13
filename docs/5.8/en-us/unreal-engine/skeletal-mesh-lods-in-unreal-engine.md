# Skeletal Mesh LODs

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-mesh-lods-in-unreal-engine

> Application Version: 5.8

Generate and modify LODs for Skeletal Meshes using the Skeletal Mesh Reduction Tool

In **Unreal Engine**, you can generate Skeletal Mesh [LOD (Level of Detail)](creating-and-using-lods-in-unreal-engine.md) model variants to optimize gameplay. In the following document you can read about using the LOD generation tool and the **Skeletal Mesh Reduction Tool** features to tweak the LOD generation to retain details and more precisely optimize **Skeletal Meshes**.

#### Prerequisites

- Your project contains a [Skeletal Mesh](working-with-content/SkeletalMeshes).
- Your project has the Skeletal Mesh Reduction Plugin enabled.

First open in the **Project Settings** window by clicking **Edit > Project Settings** in the **Menu Bar**. In the Project Settings window, navigate to the **Skeletal Mesh Reduction Simplification** category and ensure the **Skeletal Mesh Reduction Plugin** property is set to **SkeletalMeshReduction**.

![skeletal mesh simplification plugin](https://dev.epicgames.com/community/api/documentation/image/bf7b9a86-0398-4454-b726-cb507dca1907)

## Creating LODs

With your Skeletal Mesh, you can use the LOD Generation tool to create LOD variants of the model for use in your project.

> [!NOTE]
> In some cases, LODs for a Skeletal Mesh are created in an external DCC (digital content creation) software. The Skeletal Mesh Reduction Tool can be used in cases where externally created LODs are present, but any regenerated LOD will overwrite any existing LOD, even LODs imported from an external source.

### Generate LODs

First, open the Skeletal Mesh you wish to generate LODs for. In the **Asset Details** panel of the [Skeletal Mesh Editor](animating-characters-and-objects\SkeletalMeshAnimation\Persona\MeshDetails), navigate to the **LOD Settings** section.

With the **Number of LODs**  property you can define how many LODs you wish to generate.

Generating 4 LODs, would result in a total of 4 LODs for the Character. LOD 0 being the highest quality Mesh imported into Unreal Engine. Beginning with LOD 1, each increasing LOD is a step down in quality for the Skeletal Mesh, with LOD 3 being the lowest quality mesh.

Click **Apply Changes** to generate the new LODs for your Skeletal Mesh.

![define the number of lods and select apply changes to generate lods](https://dev.epicgames.com/community/api/documentation/image/ebf9458d-8c58-4566-91c3-373a352a318e)

You will be prompted to select a location to save a LODSettings file, this can be saved in the same location as your Skeletal Mesh and any related files.

The generated LODs will now be visible in the LOD menu option within the Viewport.

_Skeletal Mesh LODs_

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/f07cbac0-fb3d-4985-b98b-25d2ae47125d)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/492cd808-6ed0-4031-9603-b4bc6c854fe1)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/6c7c4ddd-b949-4b52-ae55-09ad79564ef7)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/ba3ad085-b82e-4200-b144-98a7ddd2e88c)

> [!NOTE]
> Depending on the complexity of your Skeletal Mesh and the power of your hardware, the LOD generation process may take some time to complete.

LODs can be individually modified and regenerated at any time by selecting **Regenerate LOD** from within an Individual LODs **Reduction Settings**, or the entire set can be modified and regenerated with **Apply Changes** from the base LOD's (LOD 0) **LOD Settings**.

> [!NOTE]
> LODs that have been generated using Unreal Engine, will have a note next to their property section in the Asset Details panel, indicating that it has been **[generated]**.
>
> ![generating tag on generate lods in the asset details](https://dev.epicgames.com/community/api/documentation/image/494278dc-fdf4-4067-8450-31fe0f4f3e85)

## Skeletal Mesh Reduction Tool

When generating LODs in Unreal Engine, there may be some cases where the Mesh reduction can eliminate key or important details of the Mesh. Using the **Skeletal Mesh Reduction Tool**, you can more precisely define how LODs are generated, and control the reduction effect.

### Bones to Prioritize

Within an individual LOD's set of properties in the **Asset Details** panel, you can use the **Bones to Prioritize** property to preserve the associated skinned geometry quality.

![LOD 3 Hand](https://dev.epicgames.com/community/api/documentation/image/0080be99-25d8-4ba0-86c7-4b443ab52424)

_LOD 3 Hand_

![LOD 6 Hand](https://dev.epicgames.com/community/api/documentation/image/cb0d55da-fd02-488d-8112-feb3016e837f)

_LOD 6 Hand_

First, in the **Asset Details** panel locate the **LOD Picker** section and enable the **Custom** property. This will allow you to see each LOD's set of properties in the **Asset Details** panel.

![lod picker properties in the asset details panel](https://dev.epicgames.com/community/api/documentation/image/c393d818-a349-4b10-9311-e0b5ecee6266)

Next, in an Individual LODs properties, Navigate to **LOD Info > Bones to Prioritize** and click **(+)** to add a new element to the array.

![add element in the bones to prioritize property](https://dev.epicgames.com/community/api/documentation/image/6c0c2174-c9fe-4299-a5dc-ed501b3939a8)

To preserve a structure in the Skeletal Mesh, select each bone within the structure from the drop down menu. Defining an individual bone in each array element.

![example of bones defined in the bones to prioritize property](https://dev.epicgames.com/community/api/documentation/image/6a485250-2047-4db6-addb-2fdd3e98dc85)

Once you have defined all the bones of a structure you wish to preserve, set a high value for the **Weight Of Prioritization** property under **LOD Info,** for example 5,000, and then select **Regenerate LOD**.

![regenerate lods by selecting regenerate lod](https://dev.epicgames.com/community/api/documentation/image/ec2220bc-9052-4821-aef0-9a8a9bf4ff4c)

Here is an example of a mesh with defined bones to prioritize when generating a LOD.

![LOD 6 with no defined Bones to Prioritize](https://dev.epicgames.com/community/api/documentation/image/59b1072e-76f5-4cc7-bac5-f12f945b33b6)

_LOD 6 with no defined Bones to Prioritize_

![LOD 6 with hand bones defined as Bones to Prioritize](https://dev.epicgames.com/community/api/documentation/image/601a0cca-5764-499c-8178-a3fa5a432410)

_LOD 6 with hand bones defined as Bones to Prioritize_

### Lock Mesh Edges

Another method of controlling the LOD generation process to reduce any visual errors using the **Lock Mesh Edges** feature. Lock Mesh Edges will lock mesh **Vertices** in place which will attempt to maintain the structure of the simplified mesh at mesh **edges** at the cost of more **triangles**. This property can be helpful when vertices are disconnected from the mesh, causing visual errors along the mesh edges.

To enable the Lock Mesh Edges property, expand a LOD's properties in the **Asset Details** panel. Under the **Reduction Settings**, enable **Lock Mesh Edges** and then select **Regenerate LOD**.

![lock mesh edged property in the asset detail panel](https://dev.epicgames.com/community/api/documentation/image/1ee14ccf-13b7-463d-814a-e7602a241c8d)

## Termination Criterion

With the **Termination Criterion** properties you can control the amount and the method used to calculate what mesh geometry is retained at each individual LOD level during the LOD generation process. When generating or regenerating LOD meshes for your project's Skeletal Meshes you can choose to specify the number, or percentage, of **triangles** or **vertices** thresholds that must be met when optimizing a set of LODs or an individual LOD level.

> [!NOTE]
> Generally speaking, the memory cost of a Skeletal Mesh is related to the number of **vertices** in the mesh geometry, while certain rendering costs are more closely tied to the number of **triangles**.

Select the highest quality LOD (**LOD 0**) of your Skeletal Mesh and then expand its **Reduction Settings**.

![termination criterion properties in the asset details panel](https://dev.epicgames.com/community/api/documentation/image/3df9fefe-6364-4ece-9a06-c99c9f65aee8)

In the **Termination Criterion** property you can select what method by which to optimize the Mesh during the LOD generation process. From the drop down you can select your desired optimization method.

Depending on the optimization method chosen, additional properties will be accessible that you can use to fine tune the LOD generation method to fit your project's needs. For a full list of the Termination Criterion properties, with accompanying descriptions, please see the [Skeletal Mesh Reduction Tool](skeletal-mesh-lods-in-unreal-engine.md#skeletal-mesh-reduction-tool) section of the [Properties Reference](skeletal-mesh-lods-in-unreal-engine.md#properties-reference).

After these properties are defined, select **Apply Changes** to generate or regenerate the Skeletal Mesh's set of LODs or **Regenerate LOD** if modifying the **Termination Criterion** for an individual LOD level.

### Volumetric Correction

**Volumetric Correction** controls space occupied by the optimized Skeletal Mesh when compared to its source. When disabled (with a value of **zero**), the simplification process will flatten and deflate rounded surfaces. You can slightly increase (with values greater than 1) or decrease (with values less than 1) the volume of the Skeletal Mesh LOD by adjusting the **Volumetric Correction**  property.

> [!NOTE]
> Typically the default setting (a value of **1.0**) will give the best results.

You can apply volumetric correction to an entire set of LODs with the **Volumetric Correction** property that can be accessed in the LOD 0 **Reduction Settings**, and then selecting **Apply Changes**.

![volumetric correction property in the asset details panel](https://dev.epicgames.com/community/api/documentation/image/2d613017-95cc-4dfa-b70f-06ad56250852)

Volumetric Correction can be applied to each individual LOD's **Reduction Settings** and selecting **Regenerate LOD**.

## Reducing Bones

When working with Skeletal Mesh LODs there may be situations where you want to reduce the amount of Bones in a Skeletal Mesh's [Skeleton Asset](animating-characters-and-objects\SkeletalMeshAnimation\AssetsFeatures\Skeleton) alongside the reduction in the Mesh. Unlike the LOD generation workflow, this process requires the manual definition of the bones you wish to remove.

Within the desired LOD's **LOD Info** properties, navigate to the **Bones to Remove** property. Using the **(+)**, add an array element and select a bone you wish to remove in the drop down menu.

![bones to remove property in the asset details panel](https://dev.epicgames.com/community/api/documentation/image/6b7859ea-61ac-426a-bfd5-8b3e91ceab9e)

Add a new array element and define a bone for each individual bone you wish to remove at the selected LOD level.

![select bones to remove in the asset details panel](https://dev.epicgames.com/community/api/documentation/image/d478b4cd-0556-4d3f-a558-b17142e6a850)

After defining each bone you wish to remove, select **Regenerate LOD**.

When a Skeletal Mesh's LOD has had bones removed from its skeleton, the Bones will still be visible in the Skeleton Tree of the LOD, however they will be indicated with a dot icon rather than the usual bone icon.

![examples of removed bones in the skeleton tree](https://dev.epicgames.com/community/api/documentation/image/1bebc4c1-2e90-4ee7-b58a-7612892bd14f)

## Properties Reference

Here you can reference properties relevant to Skeletal Mesh LODs while working in the Skeletal Mesh Editor's **Asset Details** panel.

![asset details panel](https://dev.epicgames.com/community/api/documentation/image/00c0ae58-8d1e-4616-8ea7-7ac44a2b93f7)

### LOD Picker

In the **LOD Picker** property section you can choose which LOD's properties will be accessible in the **Asset Deteails** panel.

| Property | Description |
| --- | --- |
| **LOD** | From the drop down you can toggle which LODs properties are visible in the **Asset Details** panel. By default only one LODs properties are visible at a time. |
| **Custom** | When toggled you can use the **Advanced** property drop down menu to toggle which LODs properties will be visible, enabling multiple LOD property sets to be visible at once. |
| **Advanced** | Toggle each individual LOD's property set to be visible in the Asset Details panel. |

### LOD Info

For each LOD variant associated with a Skeletal Mesh, a set of the following properties will be accessible, after switching to the individual LOD in the **Viewport**, or by selecting the LODs you wish to view in the **LOD Picker** property section.

| Property | Description |
| --- | --- |
| **LOD Hysteresis** | This value is used to avoid 'flickering' when crossing a LOD threshold. Only taken into account when transitioning from a complex to a simple LOD. Higher values will increase the hysteresis, or lag, of the perceived model, which can smooth transitions between radically different LODs. |
| **Bones to Prioritize** | While the Skeletal Mesh Reduction tool is effective at reducing the triangle count of Skeletal Meshes, there can be instances where the reduction is too aggressive. To provide more control over what is optimized and what is not, the Bones to Prioritize array makes sure that any geometry skinned to the bones in the list will not be optimized. Listed here is an array of Bones which should be prioritized to retain quality. Use the **Weight of Prioritization** property below to control the value at which these are prioritized. |
| **Sections to Prioritize** | Similar to the Bones to Prioritize property above, this property is an array of Sections, or Material Slots, which should be prioritized to retain quality. Use the **Weight of Prioritization** property below to control the value at which these are prioritized. |
| **Weight of Prioritization** | Listed here is the value that determines how much consideration to give the Bones to Prioritize and Sections to Prioritize properties. The weight is an additional vertex simplification penalty where 0 means nothing. Higher values increase the weight of prioritization for listed Bones and Sections, while lower values reduce the weight of prioritization. |
| **Source Import Filename** | Listed is the source file directory, for the base mesh FBX file, and any separated associated custom LOD source files. |
| **Skin Cashe Usage** | This drop down menu will set the LODs behavior in using the skin cache feature. Options are as follows: **Auto** defers to the default project global option established in the project settings. **Disabled** means the Mesh will not use the skin cache. **Enabled** means the mesh to use the Skin Cache. If the **Support Ray Tracing** property is enabled on the mesh, it implies **Enabled** by default. |
| **Morph Target Position Error Tolerance** | The property value is displayed in microns. Larger values result in better compression and lower memory footprint, but also lower quality. |
| **Bake Bose** | Select a single frame of animation to bake into a pose. This is useful when automatic LOD generation is removing bones for lower detail LODs but you want to retain a finer detail that has been removed. For more information, refer to the [Pose Asset](animation-pose-assets-in-unreal-engine.md) page. |
| **Bake Pose Override** | Overrides the Bake Pose property. The source Bake Pose can be disabled if some LOD settings are in use. For more information, refer to the [Pose Asset](animation-pose-assets-in-unreal-engine.md) page. |
| **Bones to Remove** | An array of Bones to be removed from the skeleton for this LOD level. |

### Skeletal Mesh Reduction Tool

Here you can reference a list and description of the Skeletal Mesh Reduction Tool properties you can use to tailor the LOD generation process for your Skeletal Mesh.

| Property | Description |
| --- | --- |
| **Termination Criterion** | The Termination Criterion option in the Skeletal Mesh Reduction tool gives you the ability to change the way the simplifier reduces the Skeletal Mesh asset in LOD generation. For example, you can specify the number (or percentage) of vertices, instead of triangles, to provide more control to better fit memory or performance targets. The available options for reduction technique are as follows: **Triangles**: Relying on the **Percent of Triangles** property, the Reduction Tool targets a percentage of triangles of the base mesh to generate a LOD. **Vertices**: Relying on the **Percent of Vertices** property, the Reduction Tool targets a percentage of vertices of the base mesh to generate a LOD. **First Percent Simplified**: This option will generate a simplified LOD by factoring both Percent of Triangles and Percent of Vertices, completing the LOD with whichever factor is achieved first. **Max Triangles**: This option will generate a LOD using an established maximum number of triangles, in the **Max Triangle Count** property. **Max Vertices**: This option will generate a LOD using an established maximum number of vertices, in the **Max Vertex Count** property. **First Max Satisfied**: This option will generate a simplified LOD by factoring both **Max Triangles** and **Max Vertices**, completing the LOD with whichever factor is achieved first. Depending on which Termination Criterion is selected the following options will dynamically change to the relevant properties. |
| **Percent of Triangles** | This property is a target percentage value of triangles to generate a simplification of the source mesh for a new LOD. |
| **Percent of Vertices** | This property is a target percentage value of vertices to generate a simplification of the source mesh for a new LOD. |
| **Max Triangles Count** | The maximum number of triangles to retain when using the percentage criterion. A maximum value to limit the automatic generation. |
| **Max Vertices Count** | The maximum number of vertices to retain when using the percentage criterion. A maximum value to limit the automatic generation. |
| **Max Triangles Count** | The maximum triangles to retain when using the Max Triangle criterion. |
| **Max Vertex Count** | The maximum vertices to retain when using the Max Vertices criterion. |
| **Remap Morph Targets** | Remaps the existing morph targets from the base LOD to the reduced LOD selected. |
| **Max Bone Influence** | The maximum number of bones that are assigned to each vertex. |
| **Enforce Bone Boundaries** | If enabled, Unreal Engine will penalize edge collapses between vertices that have different major bones attached. This helps articulated segments like tongues, but can lead to undesirable results under extreme simplification. |
| **Merge Coincident Vertices Bones** | If enabled, the same location, for example UV boundaries, always has the same bone weights. This can fix bone merge errors when the characters are animated. |
| **Volumetric Correction** | A slider to determine the Volumetric Correction implemented at this LOD level. The default value of 1 attempts to preserve volume. Smaller values will lose volume by flattening curved surfaces, and larger values will accentuate curved surfaces. |
| **Lock Mesh Edges** | If enabled, cuts in the mesh's surface are preserved by locking vertices in one place. This increases the quality of the simplified mesh at edges, at the cost of more triangles. |
| **Lock Vertex Color Boundaries** | If enabled, edges that connect two vertex colors are locked. This increases the quality of the simplified mesh at edges at the cost of more triangles. |
| **Regenerate** | If pressed, Unreal Engine will regenerate the current LOD with the applied Reduction Tool properties above. |

## Console Commands

Here is a reference to helpful console commands you can use while working with Skeletal Mesh LODs.

| Command | Description |
| --- | --- |
| **FORCESKELLOD LOD=X** | Forces a Skeletal Mesh to render at the assigned LOD level, where X is any available LOD number for the Skeletal Mesh. |
| **a.VizualizeLODs** | To draw LODs during runtime. |
