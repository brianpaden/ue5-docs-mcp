# Distance Field Soft Shadows

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/distance-field-soft-shadows-in-unreal-engine

> Application Version: 5.8

An overview of using Mesh Distance Fields to create dynamic soft area shadowing.

Shadowing from movable light sources is provided using object Distance Fields for each rigid mesh to compute efficient area shadowing from dynamic light sources.
In Unreal Engine, this is called **Distance Field Shadows** (DFS). To calculate shadowing, a ray is traced from the point being shaded through the scene's Signed Distance Fields (SDF) toward each light.
The closest distance to an occluding object is used to approximate a cone trace for about the same cost as the ray trace. It allows for high-quality area shadowing from spherical light source shapes.

## Scene Setup

> [!NOTE]
> This feature requires that **Generate Mesh Distance Fields** be enabled in your **Project Settings** in the **Rendering** section.
> See the [Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) page for more information.

To enable Distance Field Shadowing, start by dragging a **Light** into the scene and set its Mobility to **Movable** or **Stationary**. Then, in the Light's **Details** panel, enable **Distance Field Shadows**. Directional Lights have this enabled by default.

![Enable Distance Field Shadowing](https://dev.epicgames.com/community/api/documentation/image/fa63be96-5cb0-49c7-b17e-ab3a7d44988e)

### Area Shadowing Settings

Each Light type can use Distance Fields shadows to create soft area shadows. These shadows simulate real-world shadows by retaining sharp contact shadows closer to the base and softening the farther the shadow stretches away.

![Traditional Shadow Map](https://dev.epicgames.com/community/api/documentation/image/00d03dba-68d1-4b53-a307-a9abc71a2679)

_Traditional Shadow Map_

![Distance Field Shadow](https://dev.epicgames.com/community/api/documentation/image/4974ba21-4119-4271-9c30-aa9060ba65df)

_Distance Field Shadow_

> [!NOTE]
> For additional information about Light source settings and additional examples, see the [Mesh Distance Fields Reference](mesh-distance-fields-properties-in-unreal-engine.md#light-components) page.

### Point and Spot Light Source Radius

For Point and Spot Lights, the **Source Radius** is used to determine how large shadow penumbras are on a light. Area shadows are computed with sharp contacts that get softer over long distances.
On a Point and Spot Light, it is represented by a yellow sphere.

![Source Radius representation of the Point and Spot Light in the Viewport](https://dev.epicgames.com/community/api/documentation/image/d82277e2-9606-4d0e-bae8-6939d7d33a36)

_The Editor draws the source shape of the light with yellow lines._

> [!NOTE]
> The Light's source radius sphere should not be intersecting the scene, or it will cause lighting artifacts.

![Source Radius: 0](https://dev.epicgames.com/community/api/documentation/image/021a5936-2dd6-48b6-b2c4-e31e259add9a)

_Source Radius: 0_

![Source Radius: 50](https://dev.epicgames.com/community/api/documentation/image/8275249e-5856-487c-92d8-2b3378838ac0)

_Source Radius: 50_

The Distance Field shadows are from a Point Light using a Source Radius to soften the shadows cast by the doorway, bench, and piano on the surrounding geometry.

🚩 Conversion Failed 🚩
External video block: xai0iBffUc: Youtube video fetching error

> [!NOTE]
> For additional information about Point and Spot Light settings, see the [Mesh Distance Fields Reference](mesh-distance-fields-properties-in-unreal-engine.md) page.

### Directional Light Source Angle

For Directional Lights, the **Light Source Angle** is used to determine how large shadow penumbras are on a light.
Distance Field Shadows have very few self-intersection problems and therefore avoid the leaking and over-biasing problems in the distance that traditional shadow mapping would have.

![Source Angle: 1](https://dev.epicgames.com/community/api/documentation/image/d9635ccf-b3b9-45f8-b34b-369dc7354d99)

_Source Angle: 1_

![Source Angle: 3](https://dev.epicgames.com/community/api/documentation/image/f7f04c34-8831-49a2-a8ea-62e766abad5f)

_Source Angle: 3_

*Distance Field Shadows from a Directional Light with a Light Source Angle adjusted for softer shadowing.*

In most cases, Cascaded Shadow Maps (CSM) are used to provide dynamic shadowing of a Directional Light. These require rendering the meshes in
the scene into several cascade shadow maps (levels of detail for shadowing). The cost of shadowing increases at large shadow distances because of
how many meshes and triangles are being rendered into the shadow maps.

Distance Field Shadows work much more gracefully in the distance, doing shadowing work only for visible pixels. Cascaded Shadow Maps can be used to shadow an area near
the camera while RTDF shadows will shadow farther regions up to the **Distance Field Shadow Distance** that is set.

![Cascaded Shadow Maps Only](https://dev.epicgames.com/community/api/documentation/image/b308ba6b-9eaa-4bf3-a6eb-5d71e56864f9)

_Cascaded Shadow Maps Only_

![Cascaded Shadow Maps & Distance Field Shadows](https://dev.epicgames.com/community/api/documentation/image/ea2d87c2-1b2c-4e2c-9923-33717fbae877)

_Cascaded Shadow Maps & Distance Field Shadows_

When Distance Field Shadows are enabled, anything beyond the set value for **Dynamic Shadow Distance MovableLight** (or **Dynamic Shadow Distance StationaryLight**) will be shadowed using
Distance Fields. In the comparison using both CSM and RTDF shadowing, the CSM shadow is set to 1,000 CM (centimeters), which allows for sharp
shadowing near the camera with lots of added detail. In the shadowing distance beyond 1,000 CM, RTDF shadowing is used, which shadows objects
up to 1.2 KM (kilometers) away. This enables the trees in the far distance to cast shadows when this would be too costly for Cascaded Shadow Maps.

> [!NOTE]
> For additional information about Directional Light settings, see the [Mesh Distance Fields Reference](mesh-distance-fields-properties-in-unreal-engine.md) page.

## Scene Representation

Each level that you create is made up of all these Mesh Distance Fields for your placed Actors. When Mesh Distance Fields are generate, they are done so "offline" using triangle raytracing that stores the results in a volume texture. Because of this, mesh distance field generation cannot be done at runtime. This method computes the Signed Distance Field rays in all directions to find the nearest surface and stores that information.

You can visualize the Mesh Distance Fields that represent your scene by using the viewport and selecting **Show > Visualize > Mesh Distance Fields**.

|   |   |
| --- | --- |
| ![Enabling of the Mesh Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/4aca17ce-2d8b-4ed0-9aa6-7988604965dc) | ![Example of the scene using Mesh Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/294ee649-7227-4829-aa27-44df6770f3e5) |

When you see areas that are more white than gray, it means that many steps were needed to find the intersection of the mesh surface. Rays at grazing angles to surfaces took many more steps to intersect than would have for a simpler mesh.

### Mesh Distance Field Quality

Distance Field shadow fidelity has a significant impact on shadow accuracy, more so than [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8).
Increased Mesh Distance Field resolution will improve the shadows cast by Static Meshes. Use the Mesh Distance Field Visualization to inspect the quality.

The following example shows scene with Distance Field Shadowing with different Distance Field Resolution.

![Distance Field Resolution: 1](https://dev.epicgames.com/community/api/documentation/image/10151a84-7ceb-401d-a9fe-504c3aabe787)

_Distance Field Resolution: 1_

![Distance Field Resolution: 5](https://dev.epicgames.com/community/api/documentation/image/5ae4af45-0638-4115-ad1e-93f0912f7e5e)

_Distance Field Resolution: 5_

The following example shows scene with Mesh Distance Field visualization with different Distance Field Resolution.

![Distance Field Resolution: 1](https://dev.epicgames.com/community/api/documentation/image/851ee9d4-2739-4f7b-b0b5-0e2637438c8b)

_Distance Field Resolution: 1_

![Distance Field Resolution: 5](https://dev.epicgames.com/community/api/documentation/image/2d6247f9-3835-48af-8d6f-c470036ceee7)

_Distance Field Resolution: 5_

Shadows for Mesh Distance Fields are computed at half-resolution with a depth-aware upsample. **Temporal Anti-Aliasing** (TAA) does a good job of helping reduce the flickering that can happen with half-resolution but jagged edges can still appear sometimes.

> [!NOTE]
> For additional information about Mesh Distance Field quality, see the [Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) page.

### Optimizations

Below are some things you can do or should consider to optimize Distance Fields shadowing:

- On a Directional Light, a larger **Source Angle** increases cost as more objects have to be considered for each point being shadowed.
- Larger values for **Distance Field Shadow Distance** reduce the culling efficiency.
- Shadows from meshes with **Two-Sided Distance Field Generation** (enabled in the **Build Settings**) will cost more as the resulting shadows are never fully opaque.

## Limitations

> [!NOTE]
> Distance Field Shadowing shares the general limitations of the Mesh Distance Fields technique. For more information about these limitations,
> see the [Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) page.
