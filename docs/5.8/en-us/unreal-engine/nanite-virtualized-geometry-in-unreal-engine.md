# Nanite Virtualized Geometry Overview

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/nanite-virtualized-geometry-in-unreal-engine

> Application Version: 5.8

Nanite is Unreal Engine's virtualized geometry system which uses an internal mesh format and rendering technology to render pixel scale detail and high object counts. It intelligently does work on only the detail that is visible on-screen and no more. Nanite's data format is also highly compressed and supports fine-grained streaming with automatic level of detail.

![Example Scenes with Nanite](https://dev.epicgames.com/community/api/documentation/image/fa3c3c0a-8291-43a1-a956-04db7d4646b2)

## Benefits of Nanite

- Multiple orders of magnitude increase in geometry complexity, higher triangle and objects counts than has been possible before in real-time
- Frame budgets are no longer constrained by polycounts, draw calls, and mesh memory usage
- Now possible to directly import film-quality source arts, such as ZBrush sculpts and photogrammetry scans
- Use high-poly detailing rather than baking detail into normal map textures
- Level of Detail (LOD) is automatically handled and no longer requires manual setup for individual mesh's LODs
- Loss of quality is rare or non-existent, especially with LOD transitions

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Although the advantages can be game-changing, practical limits still remain. For example, instance counts, triangles per mesh, material complexity, output resolution, and performance should be carefully measured for any combination of content and hardware. As Nanite continues to mature, we will expand its capabilities and improve performance.",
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

## Differences Between a Nanite Mesh and Static Mesh

Nanite meshes are just Static Meshes that have Nanite enabled on them, but there are some key differences you should be aware of:

- **Nanite meshes are triangle meshes.** A mesh that has Nanite enabled is essentially still a triangle mesh at its core, only with a lot of level of detail and compression applied to its data. Nanite uses a system for rendering that data format in an extremely efficient way when compared to traditional rendering of mesh data.
- **Requires a flag to be set on the mesh itself.** Authoring content for Nanite is no different than traditional meshes, except that Nanite can handle orders of magnitude more triangles and instances than is possible for traditionally rendered geometry — move the camera close enough and Nanite will draw the original source triangles that were imported.
- **Supports multiple UVs and vertex colors.** Materials are assigned to sections of the mesh such that those materials can use different shading models and dynamic effects, which can be done in the shaders. Material assignments can be swapped dynamically, just like any other mesh geometry, and Nanite doesn’t require any process to bake down materials. [Virtual textures](https://dev.epicgames.com/documentation/unreal-engine/virtual-texturing-in-unreal-engine?application_version=5.8) are not required for use with Nanite, but they are highly recommended. Virtual textures are an orthogonal Unreal Engine feature with similar goals for texture data that Nanite achieves with mesh data.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Working with Nanite should be familiar to workflows for Static Meshes, but there are many things not yet supported. See the <a data-document-id=\"3225913\" href=\"https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5\">Supported Features</a> section of this page for more details.",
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

## How does Nanite work?

Nanite integrates as seamlessly as possible into existing engine workflows while using a novel approach to storing and rendering mesh data.

- During import, meshes are analyzed and broken down into hierarchical clusters of triangle groups.
- During rendering, clusters are swapped on the fly at varying levels of detail based on the camera view and connect perfectly without cracks to neighboring clusters within the same object. Data is streamed in on demand so that only visible detail needs to reside in memory. Nanite runs in its own rendering pass that completely bypasses traditional draw calls. You can use various Nanite visualization modes to inspect the Nanite pipeline.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Since Nanite relies on the ability to rapidly stream mesh data from disk on demand, we recommend solid state drives (SSDs) for runtime storage.",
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

## What Types of Meshes Should Nanite Be Used For?

Nanite should generally be enabled wherever possible on platforms that support it. Any mesh that has it enabled will typically render faster, and take up less memory and disk space.

More specifically, a mesh is an especially good candidate for Nanite if it:

- Contains many triangles, or has triangles that will be very small on screen
- Has many instances in the scene
- Acts as a major occluder of other Nanite geometry
- Casts shadows using [Virtual Shadow Maps](https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.5)

An example of an exception to these rules is something like a sky sphere; its triangles will be large on screen, it doesn't occlude anything, and there is only one in the scene. Typically, these exceptions are rare and performance loss for using Nanite with them is fairly minimal so don't be overly concerned about where Nanite shouldn't be enabled if Nanite supports the use case.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Some use cases are not supported by Nanite currently. See the <a data-document-id=\"3225913\" href=\"https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5\">Supported Features</a> section of this page for more details.",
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

## Enabling Nanite Support on Meshes

Nanite can be enabled on supported geometry in the following ways:

- [On import](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5)
- [Using individual mesh editors](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5)
- [Batched selection in the Content Browser](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Converting geometry to Nanite requires some processing time for each mesh. On large projects, use of a shared Derived Data Cache (DDC) is especially helpful if there are many Nanite Assets. <br><br>For more information, see <a data-document-id=\"3234030\" href=\"https://dev.epicgames.com/documentation/unreal-engine/using-derived-data-cache-in-unreal-engine?application_version=5.8\">Shared DDC</a> .",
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

### Importing a Mesh

When importing a mesh intended for us with Nanite, check the box for **Build Nanite**.

![Nanite FBX Import Options](https://dev.epicgames.com/community/api/documentation/image/f531becc-9ad3-4bda-adbc-d586bf549762)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When not using precomputed (built) lighting with <a data-document-id=\"3224866\" href=\"https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.5\">Lightmass for global illumination</a>, we recommend disabling Generate Lightmap UVs. When Build Nanite is enabled, highly detailed geometry adds significant time to importing and building static mesh data. This property also adds an additional UV channel, which includes a significant amount of data for very dense meshes. If your project doesn't require baked lighting, there's no need to incur either cost.",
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

### Enabling Nanite on Assets

In cases where you already have your project populated with assets that you want to enable to use Nanite, there are two options:

- Batch-enabled through the Content Browser.
- Enabled per-mesh.

#### Enable Nanite on Meshes in Batches

For batches of Static or Skeletal Mesh Assets that you want to enable Nanite for, use the **Content Browser** to select them all. **Right-click** and choose **Nanite > Enable** from the context menu.

![Enable Nanite on Batches of Asset in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/3558d56b-9cfa-4f02-b3d0-caf66e1d5a95)

#### Enable Nanite on Individual Meshes

For any mesh that supports Nanite (such as a static mesh, skeletal mesh, or geometry collection), open its asset editor and enable Nanite through its Details panel.

In the Static Mesh Editor, locate the **Nanite Settings** and check the box for **Enable Nanite Support**.

![Enable Nanite in the Static Mesh Editor](https://dev.epicgames.com/community/api/documentation/image/38714e44-b101-403b-be1e-d0346fb22c5f)

In the Skeletal Mesh Editor, locate the **Nanite Settings** and check the box for **Enable Nanite Support**.

![Image](https://dev.epicgames.com/community/api/documentation/image/27e7dbce-7092-4075-8b2e-3eadce09c8fd)

In the Geometry Collections Editor, locate the **Nanite** section and check the box for **Enable Nanite**.

![Enable Nanite on Geometry Caches](https://dev.epicgames.com/community/api/documentation/image/6bbc1576-bdf5-4b25-a247-35280b7e1e10)

## Features of Nanite

These are some features of Nanite that you can use

### Nanite Static Mesh

![Image](https://dev.epicgames.com/community/api/documentation/image/f3d062a4-d84e-428c-98b6-117985f547ac)

Nanite for static meshes uses no LODs, scaling dynamically the number of polygons they use based on the resolution of the screen being used. Nanite static meshes fully support Lumen global illumination and reflections, and virtual shadow maps to have highly detailed scenes with lots of instances.

For more information, see [Working with Nanite-Enabled Content](https://dev.epicgames.com/documentation/unreal-engine/working-with-naniteenabled-content?application_version=5.8).

### Nanite Skeletal Mesh

![Image](https://dev.epicgames.com/community/api/documentation/image/4f985549-5ab6-447b-813b-0d63f13b6b3f)

Nanite Skeletal Meshes include support for:

- A Skeletal Mesh API making it simpler to achieve rendering them.
- One draw call for an entire mesh.
- Shadowing from Virtual Shadow Maps.
- No geometry LODs. Nanite Skeletal Mesh uses animation LODs.
- Instancing with animation banks.

For more information, see [Working with Nanite-Enabled Content](https://dev.epicgames.com/documentation/unreal-engine/working-with-naniteenabled-content?application_version=5.8).

### Nanite with Landscapes

![Image](https://dev.epicgames.com/community/api/documentation/image/f77a7bee-373d-445b-be0a-7366afbfb1f0)

Nanite can be enabled for landscape terrain to improve performance with Nanite rendering, especially when used in conjunction with [Virtual Shadows](https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.5).

For more information, see [Using Nanite with Landscapes](https://dev.epicgames.com/documentation/unreal-engine/using-nanite-with-landscapes-in-unreal-engine?application_version=5.8).

### Nanite Foliage

[Video: V_sZwDvF](https://dev.epicgames.com/community/api/cms/videos/V_sZwDvF/embed.html)

Nanite Foliage is a set of integral systems using Nanite's virtualized geometry rendering to achieve dense, highly detailed foliage at scale by making use of old and new techniques to render these types of large open vistas at higher quality and at a fraction of the original frame cost. It uses a combination of instancing, skinned meshes, voxelization, animation, and material characteristics to achieve lifelike animated foliage.

For more information, see [Nanite Foliage](https://dev.epicgames.com/documentation/unreal-engine/nanite-foliage?application_version=5.8).

### Nanite Splines

Spline meshes are used for deforming meshes along the shape of a spline, such as roads and paths over a landscape terrain. Nanite-enabled meshes support splines by default and can be created as [Landscape Splines](https://dev.epicgames.com/documentation/unreal-engine/landscape-splines-in-unreal-engine?application_version=5.8) and [Blueprint Splines](https://dev.epicgames.com/documentation/unreal-engine/blueprint-splines-in-unreal-engine?application_version=5.8).

![Nanite Spline Example](https://dev.epicgames.com/community/api/documentation/image/b686f97c-33ce-40bd-b65a-778d63d96cd4)

_Example scene with Nanite mesh in foreground and Nanite Spline. This scene shows the Lit and Nanite Triangles visualization._

For more information, see [Working with Nanite-Enabled Content](https://dev.epicgames.com/documentation/unreal-engine/working-with-naniteenabled-content?application_version=5.8).

### Nanite Static Displacement Mapping

The Static Mesh Editor includes an option to add detail to Nanite-enabled meshes through an offline adaptive tessellator. The tessellator generates an optimized Nanite mesh using displacement maps baked into it. This texture-driven approach is non-destructive and allows you to control the amount of tessellation and displacement through scalar parameters.

![Examples with and without Nanite Static Displacement mapping](https://dev.epicgames.com/community/api/documentation/image/13d2f287-2828-42d4-b99b-b6d3c75e47d2)

For more information, see [Working with Nanite-Enabled Content](https://dev.epicgames.com/documentation/unreal-engine/working-with-naniteenabled-content?application_version=5.8).

### Nanite Tessellation

|   |   |
| --- | --- |
| ![With Nanite Tessellation](https://dev.epicgames.com/community/api/documentation/image/d1c26635-b941-422f-abac-fb822a78f461) | ![Without Nanite Tessellation](https://dev.epicgames.com/community/api/documentation/image/c4649dfd-4b00-4a52-8953-418088001837) |
| With Nanite Tessellation | Without Nanite Tessellation |

Nanite tessellation is dynamic programmable displacement that allows for Nanite meshes to be modified at runtime using a displacement map or procedural material.

The benefits of Nanite tessellation include:

- Using source meshes that include less detail in the authoring pipeline.
- Material-driven and animated displacement.
- Creating detailed Nanite landscapes.

For more information, see [Working with Nanite-Enabled Content](https://dev.epicgames.com/documentation/unreal-engine/working-with-naniteenabled-content?application_version=5.8).

## Supported Features of Nanite

This section describes how best to work with Nanite in an Unreal Engine project with details on what is and is not supported and possible limitations.

### Geometry

Nanite can be enabled on Static Meshes and [Geometry Collections](https://dev.epicgames.com/documentation/unreal-engine/geometry-collections-user-guide?application_version=5.8).

A Nanite-enabled mesh can be used with the following Component types:

- Static mesh
- Skeletal mesh
- Instanced static mesh
- Spline mesh
- Hierarchical instanced static mesh
- Geometry collection
- Foliage painter
- Landscape grass

Some additional notes about geometry with Nanite:

- Maximum number of Nanite instances in a scene The maximum number of instances that can be present in the scene is hard-locked to 16 million instances, which includes all instances that are streamed in, not just those enabled for use with Nanite. Only instances streamed in are counted towards this total.
- Per-Vertex Tangents Per-vertex tangents are not stored from the static mesh when it is enabled for Nanite. Instead, tangent space is implicitly derived in the pixel shader. Tangent data is not stored in order to reduce data size. This difference in tangent space using this approach could cause discontinuities at edges. However, this particular issue has not shown to be significant, and there are plans to support vertex tangents in a future release.

#### Mesh Deformation

Nanite has limited support for the deformation of rigid meshes. Nanite supports dynamic translation, rotation, and non-uniform scaling of these meshes, whether it is dynamic or static. This means moving any position of a Nanite-enabled mesh in a way that is more complex than can be expressed in a single 4x3 matrix multiply, uniformly applied to the entire mesh.

While deformation with **World Position Offset** (WPO) in a material is supported, it is limited.

- Nanite meshes using WPO displacement are split into smaller clusters whereby each of those clusters have their own individual bounds and are culled individually on the GPU. You must clamp the amount of displacement in order to manage how many clusters of the Nanite mesh are culled.
- Foliage using WPO is less problematic because the foliage is filled with holes and cannot really occlude itself.

Deformation with **Morph Targets** is not supported with Nanite.

### Materials

Nanite supports materials that have their **Blend Mode** set to **Opaque** and **Masked**. When an unsupported material type is detected, a default material is assigned to the mesh along with a warning showing up in the Output Log with additional contextual information.

Additional material features notes:

- Nanite-enabled meshes can receive decals projected onto their surfaces but do not support [Mesh Decals](https://dev.epicgames.com/documentation/unreal-engine/using-mesh-decals-in-unreal-engine?application_version=5.8), which require materials to use a **Translucent** Blend Mode.
- **Wireframe** checkbox is not supported.
- The **Vertex Interpolator** node and **Custom UVs** are supported but will be evaluated three times per pixel. However, Custom UV0 and 1 are hardware interpolated in hardware rasterization.
- **Custom** expression nodes, or any nodes that use them (such as the `ParallaxOcclusionMapping` material function) might result in artifacts with Nanite. This is expected since Nanite doesn't yet have analytic derivative support yet.

### Rendering

The following rendering features are not currently supported:

- View-specific filtering of objects using: Minimum Screen Radius Distance culling
- Forward Rendering
- Stereo rendering for Virtual Reality
- Multisampling Anti-Aliasing (MSAA)
- Lighting Channels
- Ray-tracing against Nanite meshes The Fallback Mesh is used for Nanite-enabled meshes by default. Lower the **Fallback Relative Error** parameter in the Static Mesh Editor to use more of the source mesh's triangles. (Experimental) Initial support for native ray-tracing of Nanite meshes is enabled with the console variable `r.RayTracing.Nanite.Mode 1`. This preserves all detail while using significantly less GPU memory than zero-error Fallback Meshes.
- Some visualization view modes do not yet support displaying Nanite meshes

### Supported Platforms

Nanite supports current console and desktop platforms with graphics cards using the latest drivers with DirectX 12 with Shader Model 6 (SM6).

For additional information about hardware and software specifications recommended by Epic Games, see [Hardware and Software Specifications](https://dev.epicgames.com/documentation/unreal-engine/hardware-and-software-requirements-for-container-deployments-in-unreal-engine?application_version=5.8).

## Nanite Project Settings

Settings for Nanite can be found in the **Project Settings** under the **Engine > Rendering** category under the Nanite section.

![Image](https://dev.epicgames.com/community/api/documentation/image/59f7a500-932f-44c0-a0d4-7708cfc9d60b)

Asset editors that support Nanite, such as the static and skeletal meshes will have their own Nanite settings to configure in their Details panels.

For more information on these settings, see [Nanite Technical Details](https://dev.epicgames.com/documentation/unreal-engine/nanite-technical-details?application_version=5.8).
