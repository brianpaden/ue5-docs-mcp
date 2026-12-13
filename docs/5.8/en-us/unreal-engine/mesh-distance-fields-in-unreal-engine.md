# Mesh Distance Fields

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mesh-distance-fields-in-unreal-engine

> Application Version: 5.8

An overview of Mesh Distance Fields and its available features that you can use when developing your games.

**Unreal Engine** leverages the power of **Distance Fields** to have dynamic ambient occlusion and shadowing for Static Mesh Actors in your games. In addition to that, the Mesh Distance Field representation of an Actor can be used for other features like GPU particle collision or even with the Material Editor to create dynamic flow maps and much more. Lumen Global Illumination and Reflections also uses Mesh Distance Fields for Software Ray Tracing.

Continue reading below to learn how Mesh Distance Fields work and some of the ways you can use it in your games.

## How Does It Work?

To represent a Static Mesh's surfaces, a **Signed Distance Field** (SDF) is used. It works by storing the distance to the nearest surface in a volume texture. For every point on the exterior of the mesh is considered positive distance and any point inside the mesh stores a negative distance. In the example below, the positive distances are being traced and stored to represent the tree later on.

![Example of the storing distance to the nearest surface](https://dev.epicgames.com/community/api/documentation/image/e8181175-06b8-4114-8238-69e65228a8f0)

The first property of SDF that make them useful is that when tracing a ray, you can safely skip through empty space as the distance to the nearest surface is already known (this is sometimes called Sphere Tracing). This allows the intersections to be determined with a small number steps. By ray tracing a distance field, a visibility result is produced, meaning that if the ray intersects the mesh, the light will then be shadowed.

![Example of the sphere tracing principle](https://dev.epicgames.com/community/api/documentation/image/930d695a-6b05-4c6b-9e09-892310bc9500)

The second property that makes SDF useful is that when you trace a ray, by tracking the closest distance a ray passed by an occluding object, an approximate cone intersection can be computed with no extra cost. This approximation makes it possible to do very soft area shadows and sky occlusion using distance fields. This property is key to features like [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) as a small number of cones can compute a soft visibility for the entire hemisphere of a receiver point.

![Example of the tracking the closest distance a ray passed by an occluding object](https://dev.epicgames.com/community/api/documentation/image/28e77808-c2e8-46dc-84b2-bbdd3db54ca1)

> [!NOTE]
> You can read further about [using Distance Fields for Lighting](http://iquilezles.org/www/articles/raymarchingdf/raymarchingdf.htm) here.

## Scene Representation

Each level that you create is made up of all these Mesh Distance Fields for your placed Actors. When Mesh Distance Fields are generate, they are done so "offline" using triangle raytracing that stores the results in a volume texture. Because of this, mesh distance field generation cannot be done at runtime. This method computes the Signed Distance Field rays in all directions to find the nearest surface and stores that information.

You can visualize the Mesh Distance Fields that represent your scene by using the viewport and selecting **Show > Visualize > Mesh Distance Fields**.

|   |   |
| --- | --- |
| ![Enabling of the Mesh Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/4aca17ce-2d8b-4ed0-9aa6-7988604965dc) | ![Example of the scene using Mesh Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/294ee649-7227-4829-aa27-44df6770f3e5) |

When you see areas that are more white than gray, it means that many steps were needed to find the intersection of the mesh surface. Rays at grazing angles to surfaces took many more steps to intersect than would have for a simpler mesh.

### Quality

The quality of a Mesh Distance Field representation is controlled by its volume texture resolution. This can be modified using **Distance Field Resolution Scale** in the [Build Settings](mesh-distance-fields-properties-in-unreal-engine.md) of the **Static Mesh Editor**.

![Mesh Distance Field Visualization quality settings](https://dev.epicgames.com/community/api/documentation/image/b4017b7e-09fb-456c-91f2-c6dc3f6dac04)

The Mesh Distance Field quality will be best for levels that are built out of meshes with similar size, as large meshes tend to create errors. For example, meshes in [Fortnite](https://www.epicgames.com/fortnite) either conform to a grid or are props placed around parts of the level, which gives the best results with few errors. Landscapes are handled separately by [heightfields](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) and are not affected by Distance Field resolution.

|   |   |   |
| --- | --- | --- |
| ![Original Mesh](https://dev.epicgames.com/community/api/documentation/image/ae3bd2f5-e74c-428f-bfba-e0c8d083fae0) | ![Mesh Distance Field visualization with low resolution](https://dev.epicgames.com/community/api/documentation/image/d883f1fa-500e-49ba-a5df-33a879f74d57) | ![Mesh Distance Field visualization with increased resolution](https://dev.epicgames.com/community/api/documentation/image/cf8c3673-f689-4e94-ba6b-7bca843a6c8f) |

The resolution of your Mesh Distance Field should be adjusted enough to capture the important features. As you increase the resolution of the mesh, the memory footprint of the Mesh Distance Field will increase as well. In the Static Mesh Editor, you can see the Mesh Distance Field size listed on the top left of the Viewport, including how much of it is always loaded and how much is streamed. You can also preview the Mesh Distance Field there by enabling **Visualize Distance Field** in the viewport's **Show** menu.

![Mesh Distance Field size listed in the Viewport of the Static Mesh Editor](https://dev.epicgames.com/community/api/documentation/image/11b60bb4-4b94-45d7-9fea-54d3d4641577)

When the Mesh Distance Field is generated, corners are rounded off based on resolution. This can be offset by increasing its resolution, but in most cases, should not be an issue depending on the complexity of the mesh. By default, the highest resolution any single mesh's distance field can have is 256 voxels along each axis.

|   |   |   |
| --- | --- | --- |
| ![Rounded corners based on the resolution 1](https://dev.epicgames.com/community/api/documentation/image/a3cd50b7-aad3-4ad1-841a-591d9df4a9c1) | ![Rounded corners based on the resolution 2](https://dev.epicgames.com/community/api/documentation/image/b00c5a09-0481-47f4-a22f-4652d78e9603) | ![Rounded corners based on the resolution 3](https://dev.epicgames.com/community/api/documentation/image/1e08e5e8-dbc1-4b86-a00b-20aab87897f2) |

For thin surfaces, they can only be represented with a negative texel inside the mesh, which is necessary for finding its root. Increasing the resolution can capture the larger detail more accurately here, but in cases where you're only using [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) and the surfaces aren't represented properly. Occlusion further from the surface will be accurate, so it's often not noticeable with sky occlusion.

![Thin serfaces representation with Mesh Distance Field visualization](https://dev.epicgames.com/community/api/documentation/image/12aad58e-b84b-49f3-985a-ac01652f4a25)

### Global Distance Field

The Global Distance Field is a low-resolution Distance Field that uses Signed Distance Fields occlusion in your levels while following the camera. It creates a cache of the per-object Mesh Distance Fields and composites them into a few volume textures centered around the camera, called clipmaps. Only newly visible areas or those affected by the scene modification need to be updated, so composition doesn't cost much.

The lower resolution of the object Distance Field means that it can be used for everything, but when computing cone traces for sky occlusion, they are sampled near the point of being shaded while the Global Distance Field is sampled further away.

You can visualize the Global Distance Field in the viewport by clicking **Show > Visualize > Global Distance Field**.

![Thin surfaces are represented with a negative texel inside the mesh](https://dev.epicgames.com/community/api/documentation/image/0082dcfc-2945-44c1-bbdc-6bca1ad3cd4d)

Below is a comparison of the per-object Mesh Distance Field visualization in comparison to the Global Distance Field visualization that combines them into clipmaps based on the camera view and distance.

![Mesh Distance Fields Visualization](https://dev.epicgames.com/community/api/documentation/image/82292af1-34d6-40a0-bf95-d80666909abb)

_Mesh Distance Fields Visualization_

![Global Distance Fields Visualization](https://dev.epicgames.com/community/api/documentation/image/ee5d1a3e-142c-458b-9a3a-39c01350de10)

_Global Distance Fields Visualization_

> [!NOTE]
> For more information, visit the [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) page.

### Foliage

Foliage assets can also leverage the Distance Fields making it possible to have dynamic occlusion or even have distance shadowing beyond what Cascaded Shadow Maps can shadow.

Below are some options you should consider when using any foliage assets in your games to get the most out of performance and quality.

#### Two-Sided Distance Field

For high-density meshes (like trees) where you have surface that are usually made up of a masked material that represents many holes for leaves or branches, these cannot adequately be represented as a solid surface. For this reason, you can enable the [Build Setting](mesh-distance-fields-properties-in-unreal-engine.md#build-settings) for **Two-Sided Distance Field Generation** in the **Static Mesh Editor**. This option will work well for foliage but does come at a higher ray marching cost.

![Enabling the Two-Sided Distance Field](https://dev.epicgames.com/community/api/documentation/image/c889acef-98b4-4522-9d49-aade172566a6)

Look at the example below. The tree on the left is using a default opaque Mesh Distance Field representation. The one on the right has **Two-Sided Distance Field Generation** enabled. You'll notices that the two-sided mesh distance field is more white than it is gray and the surfaces are now translucent. This means that many more steps were needed to find the intersection of the mesh when generating the volume texture than the opaque one and will come at a higher cost.

|   |   |
| --- | --- |
| ![Two-Sided Distance Field Generation Disabled](https://dev.epicgames.com/community/api/documentation/image/e9deb712-68fd-47d3-8bf3-35fe96c9463a) | ![Two-Sided Distance Field Generation Enabled](https://dev.epicgames.com/community/api/documentation/image/2248a313-d9b5-45fd-b394-d5a2d5d78f42) |

#### Foliage Tool Settings

In the [Foliage Tool](procedural-foliage-tool-in-unreal-engine.md), you must enable each foliage type that you want to use Distance Field lighting features for ambient occlusion and shadowing. By default, this setting is disabled because some foliage assets (like grass) where you would have thousands or tens of thousands of instances would overflow the tile culling buffer. When this happens, you can unsightly artifacts. So, only enable **Affect Distance Field Lighting** for the foliage assets that you need.

![Enable Affect Distance Field Lighting](https://dev.epicgames.com/community/api/documentation/image/c9ff5568-28fe-4224-bacc-05ee50a4174b)

### Enabling Distance Fields

To enable Mesh Distance Fields for your project, click **Edit** on the **Main** menu and select **Project Settings**.

![Open Project Settings](https://dev.epicgames.com/community/api/documentation/image/e60391a4-316a-4fc7-a726-761da05070cc)

Navigate to the **Engine** section and select **Rendering**. Under the **Software Ray Tracing** category, toggle the checkbox next to **Generate Mesh Distance Fields**.

![Enable Generate Mesh Distance Field](https://dev.epicgames.com/community/api/documentation/image/9c626603-89db-4abc-aecc-690af898c58c)

When you enable this, you will be prompted to restart your project.

![Restart Editor to apply new settings](https://dev.epicgames.com/community/api/documentation/image/693853c6-d424-4c17-a051-678ed7b24773)

Once completed, you can visualize the Mesh Distance Fields in the viewport by clicking **Show** \> **Visualize** \> **Mesh DistanceFields**. You should see a similar view to this.

![Scene View](https://dev.epicgames.com/community/api/documentation/image/508e070b-1717-4080-9be6-0df638300d36)

_Scene View_

![Mesh Distance Fields Visualization](https://dev.epicgames.com/community/api/documentation/image/1cce2865-98b2-46b9-8c88-49b9b41c429f)

_Mesh Distance Fields Visualization_

*The entirety of this level is represented by instanced Distance Fields that are stored in volume textures.*

### Limitations

**Limitations of the Distance Fields technique:**

- Support for feature level 5 platforms only (DX-11 and above)
- Only casts shadows from rigid meshes. For Skeletal Meshes, you can use [Capsule Shadows](capsule-shadows-in-unreal-engine.md) for indirectly lit areas with Distance Field Ambient Occlusion (DFAO) and soft direct shadowing.
- Materials that deform the mesh through World Position Offset or displacement may cause self-shadowing artifacts, as the Distance Field representation is generated offline and does not know about these deformations.

**Limitations of the current implementation but can be improved in the future:**

- Non-uniform scaling cannot be handled correctly (although, mirroring is ok). Scaling the mesh by two times or less is not generally noticeable.
- Only supports Static Mesh, Instanced Static Mesh, Foliage, and Landscape (Heightfield). Foliage must be enabled with **Affect Distance Field Lighting** from the Foliage Tool settings.

### References

- [Quilez,Inigo. "Raymarching Distance Fields." N.p, 2008](http://iquilezles.org/www/articles/raymarchingdf/raymarchingdf.htm)

## Essentials

- [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) — An overview of using Mesh Distance Fields to create dynamic ambient occlusion for SkyLights.
- [Distance Field Soft Shadows](distance-field-soft-shadows-in-unreal-engine.md) — An overview of using Mesh Distance Fields to create dynamic soft area shadowing.
- [Using Distance Field Shadows](using-distance-field-shadows-in-unreal-engine.md) — How to set up and use Distance Field Shadowing.
- [Using Distance Field Ambient Occlusion](using-distance-field-ambient-occlusion-in-unreal-engine.md) — How to set up and use Distance Field Ambient Occlusion.
- [Using Distance Field Indirect Shadows](using-distance-field-indirect-shadows-in-unreal-engine.md) — How to setup and use Distance Field Indirect Shadows.
- [Mesh Distance Fields Properties](mesh-distance-fields-properties-in-unreal-engine.md) — A reference page for all the Mesh Distance Field settings that can be found in the Project Settings, Light Components, Static Mesh Editor, and individual Actors.
