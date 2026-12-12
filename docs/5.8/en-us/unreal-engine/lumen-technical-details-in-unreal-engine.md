# Lumen Technical Details

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-technical-details-in-unreal-engine

> Application Version: 5.8

Lumen uses multiple ray-tracing methods to solve Global Illumination and Reflections. Screen Traces are done first, followed by a more reliable method. Lumen supports two different ray tracing methods: Hardware Ray Tracing and Software Ray Tracing through signed distance fields. Hardware ray tracing provides higher quality and is enabled by default, but it requires dedicated video card support and is more expensive.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Lumen's Global Illumination and Reflections primary shipping target is to support large, open worlds running at 60 frames per second (FPS) on next-generation consoles. The engine's <strong>High</strong> scalability level contains settings for Lumen targeting 60 FPS.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Lumen's secondary focus is on clean indoor lighting at 30 FPS on next-generation consoles. The engine's <strong>Epic</strong> scalability level produces around 8 milliseconds (ms) on next-generation consoles for global illumination and reflections at 1080p internal resolution, relying on <a data-document-id=\"3225866\" href=\"https://dev.epicgames.com/documentation/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.8\">Temporal Super Resolution</a> to output at quality approaching native 4K.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You can read more about Lumen performance in the <a data-document-id=\"3224919\" href=\"https://dev.epicgames.com/documentation/unreal-engine/lumen-performance-guide-for-unreal-engine?application_version=5.5\">Lumen Performance Guide</a>.",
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

## Surface Cache

Lumen generates an automatic parameterization of the nearby scene's surface called the **Surface Cache**. It is used to quickly look up lighting at ray hit points in the scene. Lumen captures the material properties for each mesh from multiple angles. These capture positions (called **Cards**) are generated offline for each mesh.

Cards can be visualized with the console command `r.Lumen.Visualize.CardPlacement 1`.

![Lumen Card Placement Visualization](https://dev.epicgames.com/community/api/documentation/image/ddcf1b77-afb8-48cb-ba13-d0b81df4e4aa)

By default, Lumen only places 12 Cards on a mesh, but you can increase that amount by setting **Max Lumen Mesh Cards** in the **Build Settings** of the Static Mesh Editor. Adjusting the number of cards is useful for more complex interiors or single meshes with irregular shapes.

![Static Mesh Editor Build Setting Max Lumen Mesh Cards](https://dev.epicgames.com/community/api/documentation/image/957a1286-f297-4d03-8737-6fcdc33eaf8d)

Areas that don't have Surface Cache coverage are colored pink in the **Surface Cache** View Mode of the Level Editor.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "These areas will not bounce light and will appear black in reflections. Issues like this can be fixed by increasing the number of Cards used with <b>Max Lumen Mesh Cards</b>, but that may not solve all issues. Alternatively, breaking the mesh into less complex pieces can resolve these types of issues as well.",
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

| ![View Mode Lumen Surface Cache](https://dev.epicgames.com/community/api/documentation/image/841c54d4-14f2-438a-ac9a-67a501173489) | ![Lumen Surface Cache Visualization Example](https://dev.epicgames.com/community/api/documentation/image/d1fd58fd-fe90-4de9-b6f1-e9fa3302db34) |
| --- | --- |
| View Mode > Lumen > Surface Cache | Lumen Surface Cache Visualization of Complex Mesh |

Surface cache support for skeletal meshes is enabled by default (`r.MeshCardRepresentation.SkeletalMesh`). Unlike static meshes, they don’t have offline generated cards due to their dynamic nature. Instead, six cards are placed around their pre-skinned bounding boxes when they are added to scenes. As a result, surface cache coverage and quality are fairly limited for skeletal meshes, especially during animations that deform the meshes a lot.

Surface cache support for spline meshes has been improved. Since each spline mesh instance can deform the mesh differently, instead of generating offline cards for each instance, a new mesh cards bounds is computed for the post-deformed mesh and cards from the pre-deformed mesh are refitted to the new bounds. It should still provide reasonable coverage but expect coverage and quality to degrade as the meshes go through greater deformation.

Materials with view-dependent logic, such as Pixel Depth, Camera Position, or Camera Vector may appear incorrectly in Lumen Surface Cache view mode. Materials that use these nodes can use the **Ray Tracing Quality Switch** node to provide a version of the Material that works with Lumen Surface Cache, or to optimize Surface Cache captures for complex materials.

![ray tracing quality switch material node](https://dev.epicgames.com/community/api/documentation/image/544d2209-db4a-474b-9006-2b48dbf224cc)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more information about using the Ray Tracing Quality Switch node, see <a data-document-id=\"3225131\" href=\"https://dev.epicgames.com/documentation/unreal-engine/ray-tracing-performance-guide-in-unreal-engine?application_version=5.5\">Ray Tracing Performance Guide</a>.",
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

Nanite accelerates the mesh captures used to keep Surface Cache in sync with the triangle scene. High polygon meshes in particular, need to be using [Nanite](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5) to have efficient captures. Foliage and Instanced Static Mesh Components can only be supported if the mesh is using Nanite.

After the Surface Cache is populated with material properties, Lumen calculates direct and indirect lighting for these surface positions. These updates are amortized over multiple frames, providing efficient support for many dynamic lights and multiple bounce global illumination.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unreal Engine provides visualization modes for Surface Cache and Cards representation. See the <a data-document-id=\"4787846\" href=\"https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.8\">Lumen Visualization Options</a> section of this page for more details.",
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
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Only meshes with simple interiors can be supported — walls, floors, and ceilings should all be separate meshes. Importing an entire room, which includes furniture, in a single mesh is not expected to work with Lumen.",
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

## Screen Tracing

Lumen features trace rays against the screen first (called **Screen Tracing** or Screen Space Tracing), before using a more reliable method if no hit is found, or the ray passes behind a surface. Screen tracing supports any geometry type and is useful for covering up mismatches between the Lumen Scene and triangle scene.

The disadvantage in using screen traces is that they greatly limit controls for art direction, which would only apply to indirect lighting, like lighting properties for Indirect Lighting Scale or Emissive Boost. Setting a large Indirect Lighting Scale on a light will cause view-dependent global illumination, as Screen Traces cannot support it correctly.

The example scene below uses Screen Traces first before falling back to other, more costly tracing options. When disabling Screen Traces for global illumination and reflections, it is possible to see only the Lumen Scene produced by Software Ray Tracing. Screen Traces help resolve the mismatch that can happen between the triangle scene and Lumen Scene.

You can perform this type of comparison by disabling Screen Traces from the Level Viewport's **Show > Lumen** menu and removing the check next to **Screen Traces**, or disable the setting for **Screen Traces** in the **Post Process Volume** under **Lumen Global Illumination** and **Lumen Reflections** categories.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101153,
  "caption_left": "Screen Traces Enabled | (Default)",
  "image_right_id": 27101154,
  "caption_right": "Screen Traces Disabled | Using Surface Cache",
  "image_left": {
    "id": 27101153,
    "file_name": "screen-traces-enabled.jpg",
    "file_size": 446308,
    "content_type": "image/jpeg",
    "created_at": "2026-11-09T17:35:15.007+00:00",
    "height": 858,
    "width": 1526,
    "storage_key": "7bafb4ef-2290-403a-82c2-0b3f087608e5",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101154,
    "file_name": "screen-traces-disabled.jpg",
    "file_size": 444687,
    "content_type": "image/jpeg",
    "created_at": "2026-11-09T17:35:15.131+00:00",
    "height": 858,
    "width": 1526,
    "storage_key": "0301bd64-3c17-404a-b873-e18ae3698429",
    "context": "documentation"
  },
  "image_left_storage_key": "7bafb4ef-2290-403a-82c2-0b3f087608e5",
  "image_right_storage_key": "0301bd64-3c17-404a-b873-e18ae3698429",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Lumen Ray Tracing

Lumen provides two methods of ray tracing the scene: Software Ray Tracing and Hardware Ray Tracing.

- **Software Ray Tracing** uses Mesh Distance Fields to operate on the widest range of hardware and platforms but is limited in the types of geometry, materials, and workflows it can effectively use.
- **Hardware Ray Tracing** supports a larger range of geometry types for high quality by tracing against triangles and to evaluate lighting at the ray hit instead of the lower quality Surface Cache. It requires supported video cards and systems to operate.

Software Ray Tracing is the only performant option in scenes with many overlapping instances, while Hardware Ray Tracing is the only way to achieve high quality mirror reflections on surfaces.

### Software Ray Tracing

Lumen uses Software Ray Tracing against Signed Distance Fields when Hardware Ray Tracing isn't enabled or available. This tracing representation is supported on any hardware supporting Shader Model 6 (SM6), and only requires that **Generate Mesh Distance Fields** be enabled in the Project Settings. The renderer merges Mesh Distance Fields into a Global Distance Field to accelerate tracing. By default, Lumen traces only the merged Global Distance Field.

Projects with extreme overlapping instances can control the method Lumen uses with the project setting **Software Ray Tracing Mode**. Lumen provides two options to choose from:

- **Detail Tracing** involves tracing against the individual mesh's signed distance field for the highest quality. The first two meters are used for accuracy and the Global Distance Field for the rest of each ray. This method has extremely high cost in levels built with kitbashing.
- **Global Tracing** traces against the Global Distance Field for each ray for the fastest traces. This is the engine default.

Mesh Distance Fields are streamed in and out based on distance as the camera moves through the world. They are packed into a single atlas to allow ray tracing.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Use the command <code>r.DistanceFields.LogAtlasStats 1</code> to output mesh distance field statistics to the log.",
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

The quality of Lumen's Software Ray Tracing depends on the quality of the mesh's distance field representation. There are two visualization options, one for **Mesh DistanceFields** and the other for **Global DistanceField**. These visualization modes are found under the viewport's **Show > Visualize** menu.

![Show Visualization menu selections for Mesh Distance Fields and Global Distance Field](https://dev.epicgames.com/community/api/documentation/image/ef45d8ef-39da-4f3c-8eab-22d553225a7d)

| ![Lumen Scene View](https://dev.epicgames.com/community/api/documentation/image/1ef0a9ab-20eb-441e-ae9b-c9debed9056a) | ![Mesh Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/5ed3ce89-0bc8-4304-8662-e4372d1b139a) | ![Global Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/f88113a7-f9e5-4184-87dc-c6d63da0ab49) |
| --- | --- | --- |
| Scene View | Mesh Distance Fields Visualization | Global Distance Field Visualization |

For some meshes, thin surfaces may not have a good distance field representation and could cause issues with light leaking. The Mesh Distance Field visualization can help you spot these types of issues. Pay particular attention to the quality of window meshes, these can have a huge impact on the brightness of the room’s interior.

![Image](https://dev.epicgames.com/community/api/documentation/image/1bfc6084-a13b-4a45-892e-e734b6e2249e)

*(Left to Right) Triangle Mesh, Distance Field Resolution Scales 1.0 (Default), 1.5, 2.0*

There are two ways to go about improving a meshes distance field representation:

| ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/08f0762b-0bd4-4bc5-bdfb-2d574742b9b7) | ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/bd48f828-9207-4fb0-b74b-810bb989d464) |
| --- | --- |
| Project Settings: Distance Field Voxel Density | Static Mesh Editor: Distance Field Resolution Scale |

- Projects can globally increase mesh distance field quality using the **Distance Field Voxel Density** found in the Project Settings.
- Increase the **Distance Field Resolution Scale** of individual meshes that need more quality from the Static Mesh Editor **Build Settings**.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Increasing Distance Field resolution or density will increase the disk size of the project.",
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

#### Limitations of Software Ray Tracing

Software Ray Tracing has some limitations relating to how you should work with it in your projects and what types of geometry and materials it currently supports.

**Geometry Limitations:**

- Only Static Meshes, Instanced Static Meshes, Hierarchical Instanced Static Meshes, and Landscape terrain are represented in the Lumen Scene.
- Foliage must be enabled with the setting **Affect Distance Field Lighting** found in the Foliage Tool settings.

**Material Limitations:**

- World Position Offset (WPO) is not supported.
- Translucent materials are added as a lumen card so they can receive diffuse global illumination when using **Hit Lighting for Reflections** with Lumen.
- Distance fields are built off of properties of the material assigned to the Static Mesh Asset rather than the override component. Overriding with a material that has a different Blend Mode or that has Two-Sided property enabled will cause a mismatch between the triangle representation and the mesh's distance field representation.

**Workflow Limitations:**

- Software Ray Tracing requires that levels be composed of modular geometry. Things like walls, floors, and ceilings should be separate meshes. Large single meshes, such as a mountain or multi-story building, will have a poor distance field representation that can cause self-occlusion artifacts to appear.
- Walls should be no thinner than 10 centimeters (cm) to avoid light leaking.
- Distance Fields cannot represent extremely thin features, or one-sided meshes seen from behind. Avoid these types of artifacts by ensuring the viewer doesn't see the triangle back faces of one-sided meshes or only use closed geometry.
- Mesh Distance Field resolution is assigned based on the imported scale of the Static Mesh. A mesh that is imported very small and then scaled up on the component **will not** have sufficient distance field resolution. Instead, set the distance field resolution from the Static Mesh Editor's Build Settings if you use scaling on placed instances in a Level.

### Hardware Ray Tracing

Hardware Ray Tracing supports a larger range of geometry types than Software Ray Tracing, in particular it supports tracing against skinned meshes. Hardware Ray Tracing also scales up better to higher qualities — it intersects against the actual triangles and has the option to evaluate lighting at the ray hit instead of the lower quality Surface Cache.

To use high quality hit lighting, the following must be enabled in the Project Settings under the **Engine > Rendering** section:

![Lumen Project Settings for High Quality](https://dev.epicgames.com/community/api/documentation/image/e72f593a-8c72-4521-9175-e485116e1d60)

- Support Hardware Ray Tracing: **Enabled**
- Use Hardware Ray Tracing when available: **Enabled**
- Ray Lighting Mode: **Hit Lighting for Reflections**

While Hardware Ray Tracing provides the highest quality of the two ray tracing methods, it also has the highest setup cost in large scenes causing tracing to become expensive with many overlapping meshes. Dynamically deforming meshes, like skinned meshes, also incur a large cost to update the Ray Tracing acceleration structures each frame, proportional to the number of skinned triangles. You can learn more about the setup and cost of Hardware Ray Tracing in the [Ray Tracing Performance Guide](https://dev.epicgames.com/documentation/unreal-engine/ray-tracing-performance-guide-in-unreal-engine?application_version=5.5).

For static meshes that have Nanite enabled, Hardware Ray Tracing mode can use the Nanite geometry or the **Fallback Mesh**. This is the mesh that is generated by **Fallback Relative Error** property to be used when the full detail mesh cannot be. If **Generate Ray Tracing Proxies** is enabled in the Project Settings (the default for new projects), Nanite meshes use a dedicated ray tracing proxy instead of the Fallback Mesh. You can see the mesh Lumen traces by disabling **Show > Nanite > Meshes** in the level viewport.

Screen Traces are used to cover the mismatch between the full triangle meshes rendered by Nanite and the Fallback Mesh being ray-traced by Lumen. However, there are some cases where the mismatch is too large to be hidden. In these cases, raising the Fallback Relative Error can reduce incorrect self-intersection artifacts.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101155,
  "caption_left": "Full-detail Triangle Mesh",
  "image_right_id": 27101156,
  "caption_right": "Nanite Generated Fallback Mesh",
  "image_left": {
    "id": 27101155,
    "file_name": "sme-naniteproxymesh1.png",
    "file_size": 1629126,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:15.251+00:00",
    "height": 908,
    "width": 1349,
    "storage_key": "3b544be0-1f81-4614-bc02-78a0e79569ca",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101156,
    "file_name": "sme-naniteproxymesh2.png",
    "file_size": 1669041,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:15.413+00:00",
    "height": 908,
    "width": 1349,
    "storage_key": "87a876aa-7ba0-4734-8d92-fcc3ed27b9d1",
    "context": "documentation"
  },
  "image_left_storage_key": "3b544be0-1f81-4614-bc02-78a0e79569ca",
  "image_right_storage_key": "87a876aa-7ba0-4734-8d92-fcc3ed27b9d1",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Lumen will use Hardware Ray Tracing when:

- The project has **Support Hardware Ray Tracing** and **Use Hardware Ray Tracing when available** enabled. Changing the first setting requires restarting the engine.
- The project is running on a supported operating system, RHI, and video card that supports inline ray tracing. Currently only the following platforms support performant Hardware Ray Tracing: Windows 10+ with DirectX 12 Video cards must be NVIDIA RTX-2000 series and higher, or AMD RX 6000 series and higher. PlayStation 5 Xbox Series S / X Switch 2

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "A project using Hardware Ray Tracing for Lumen may also want to fallback to Software Ray Tracing when needed, but not pay the memory costs and scene update costs of both at the same time. In these cases, you should add the following console variable to your <code>DefaultEngine.ini</code> configuration file:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "cpp_programming",
      "title": "",
      "code_preview": "r.DistanceFields.SupportEvenIfHardwareRayTracingSupported=0",
      "lines_of_code": 1,
      "id": 233639,
      "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM2MzksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTozOTo0MyswMDowMCJ9--797f3b14b7c7b0dd03e438812da1b343e09d3b20b681debf2ab9e11f57a63b57",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "With this setting disabled, it is no longer possible to toggle <strong>Use Hardware Ray Tracing when available</strong> at runtime.",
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

## Large Worlds

Lumen Scene operates on the world around the camera, enabling large worlds and streaming. Lumen relies on Nanite's Level of Detail (LOD) and Multi-View rasterization for fast scene captures to maintain the Surface Cache, with all operations throttled to prevent hitches from occurring. Lumen does not require Nanite to operate, but Lumen's scene capturing becomes very slow in scenes with lots of high polygon meshes that have not enabled Nanite. This is especially true in scenes if the assets do not have good LODs set up for them.

Fast camera movement will cause Lumen Scene updating to fall behind where the camera is looking, causing indirect lighting to pop in as it catches up.

When Lumen is using Software Ray Tracing, Lumen Scene only covers 200 meters (m) from the camera position, but can be increased up to 800 m with the **Lumen Scene View Distance** setting in the Post Process Volume. Past the highest Lumen Scene distance, only Screen Traces are active for global illumination.

### Far Field

Lumen Hardware Ray Tracing implements **Far Field** traces, which extend Lumen Global Illumination and Reflections to 10 kilometers from the camera by default.

[Far Field](https://dev.epicgames.com/documentation/unreal-engine/ray-tracing-performance-guide-in-unreal-engine?application_version=5.5) traces are enabled by the console variable `r.LumenScene.FarField=1` in the `DefaultEngine.ini` configuration file, and requires the use of [World Partition's Hierarchical Level of Detail](https://dev.epicgames.com/documentation/unreal-engine/world-partition-hierarchical-level-of-detail-in-unreal-engine?application_version=5.8) (HLOD). Far Field requires the use of HLOD1 to be built.

When Far Field is enabled, it is traced beginning at the **Max Trace Distance** (default is 200m) and continues to `r.LumenScene.FarField.MaxTraceDistance` (default is 10 kilometers). Since objects can be culled from ray tracing using `r.RayTracing.Culling.Radius`, your projects will likely want the culling radius and max trace distance to match. Otherwise, the near-field (objects from the camera to the Max Trace Distance) may be culled before the far-field traversal point, which will leave a gap in coverage.

![Lumen Far Field Global Illumination and Reflections](https://dev.epicgames.com/community/api/documentation/image/eb7c040b-99bb-4850-b8dc-1984d6e8a9ca)

_The Unreal Engine 5 technical demo "The Matrix Awakens" demonstrates large-world global illumination using Far Field traces._

## General Limitations of Lumen Features

- Lumen Global Illumination cannot be used with [Static Lighting](https://dev.epicgames.com/documentation/unreal-engine/static-light-mobility-in-unreal-engine?application_version=5.8) in lightmaps. Lumen Reflections can be used with global illumination from lightmaps, which provides a way to further scale up render quality for projects using Static lighting techniques.
- Lumen is **not** compatible with [Forward Shading](https://dev.epicgames.com/documentation/unreal-engine/forward-shading-renderer-in-unreal-engine?application_version=5.8).

## Lumen Platform Support

- Lumen **does not** support previous-generation consoles, such as PlayStation 4 and Xbox One.
- Projects that rely on dynamic lighting can use a combination of [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) on those platforms and legacy PC hardware.
- Lumen is developed for next-generation consoles (PlayStation 5, Xbox Series S / X and Switch 2) and high-end PCs. Lumen has two ray tracing modes, each with different requirements.
- Software Ray Tracing Requirements: Video cards using DirectX 12 with support for Shader Model 6 (SM6)
- Lumen is supported on **Android Vulkan** when using the desktop renderer (Vulkan SM5). The Mobile Renderer doesn't support Lumen. Games using dynamic lighting on mobile platforms that are not supported need to use unshadowed [Sky Light](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8).
- Lumen **does not** currently support Virtual Reality (VR) systems. While VR can be supported, the high frame rates and resolutions required by VR make dynamic global illumination a poor fit.
- Hardware Ray Tracing Requirements: Windows 10 with DirectX 12, or Linux with Vulkan. Video cards must be NVIDIA RTX-2000 series or higher, or AMD RX-6000 series or higher.

## Lumen Visualization Options

Lumen provides several ways of visualizing data in the Unreal Editor that can be helpful in inspecting and troubleshooting how Lumen is lighting the scene.

The primary Lumen view modes are found in the Level Viewport under the View Modes menu:

| ![lumen viewmodes menu](https://dev.epicgames.com/community/api/documentation/image/924bfa67-73dd-4071-b59e-8f9d1dcb5f55) | ![lumen overview viewmode](https://dev.epicgames.com/community/api/documentation/image/388a75bc-2530-4430-bb15-8ba1d4d4cb36) |
| --- | --- |
| Lumen View Modes Options | Lumen Overview Visualization |

- **Overview** shows three of Lumen's visualizations as small tiles over the rendered scene.
- **Performance Overview** shows Lumen's performance visualizations as tiles over the rendered scene.
- **Lumen Scene** shows Lumen's version of the scene, in the highest quality available: Surface Cache or Hardware Ray Tracing.
- **Geometry Normals** shows the normals of geometry making it easier to spot issues with the global distance field (for software ray tracing) or Nanite fallback meshes (for hardware ray tracing).
- **Reflection View** shows the scene as Lumen Reflections see it, including limited tracing distances used by reflections.
- **Surface Cache** is the same as Lumen Scene except that areas of meshes that were too complex to be covered are color highlighted in pink, and meshes that were culled from the Surface Cache are highlighted in yellow.
- **Dedicated Reflection Rays** show which pixels trace dedicated Lumen Reflection rays because their roughness is below the **Max Roughness To Trace** threshold. Foliage is shown in green and other pixels in red.

Additional visualizations are found in the Level Viewport's **Show > Visualize** menu.

![Show Visualization menu selections for Mesh Distance Fields and Global Distance Field](https://dev.epicgames.com/community/api/documentation/image/bbbcef3e-324f-4845-afd0-80b4c37c33f9)

| ![Lumen Scene View](https://dev.epicgames.com/community/api/documentation/image/459b638c-8dee-4981-9f55-f31ebb275db0) | ![Mesh Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/91b5c2b6-07ef-48b3-9e97-7d90d6fb7455) | ![Global Distance Field Visualization](https://dev.epicgames.com/community/api/documentation/image/abac9f16-b267-4793-969d-8a1a49b0f3c5) |
| --- | --- | --- |
| Scene View | Mesh Distance Fields Visualization | Global Distance Field Visualization |

- **Mesh Distance Fields** shows the individual mesh's Signed Distance Field representations that make up the scene.
- **Global Distance Field** shows the lower detail distance field that has been merged of individual mesh distance fields. There are also some console commands you can use to visualize other data used for Lumen:
- Lumen's **Card Placement** looks at how capture positions (called **Cards**) are used in the scene. These Cards are generated offline for each mesh, and are used to capture the material properties of each mesh from multiple angles. Enable this visualization mode using `r.Lumen.Visualize.CardPlacement 1`.
- Hardware Ray Tracing uses the **Nanite Fallback Mesh**, which is generated from the **Fallback Relative Error** property of the Static Mesh Asset. The fallback mesh is used to cover mismatches between Screen Traces and the Nanite ray-traced scene in Lumen Reflections. Use **Show > Nanite > Meshes** to disable Nanite rendering and see the fallback mesh used by Lumen.

## Troubleshooting Topics

When troubleshooting any Lumen-related issues in your scene, a good place to start is with the **Lumen Overview** view mode.

Lumen Scene should match the main scene view in ways that have noticeable impact on indirect lighting. Significant pink areas in Lumen Surface Cache view mode should be solved by raising the **Max Lumen Mesh Cards** in the Static Mesh settings, or splitting the mesh into multiple parts.

![Image](https://dev.epicgames.com/community/api/documentation/image/676a96da-dfc3-48d2-b2eb-ffc874882b08)

### Problem-Causing Meshes

In cases where you have problem-causing meshes contributing to indirect lighting, they can be removed from Lumen Scene using by using the Level instance's **Details** panel to disable one of the following:

- For **Software Ray Tracing**, unchecking the box for **Affect Distance Field Lighting** removes them.
- For **Hardware Ray Tracing**, unchecking the box for **Visible in Ray Tracing** removes them.

#### Problem: Splotchy Artifacts seen in Mirror Reflections Indoors

Splotchy artifacts seen in mirror reflections happen because Lumen uses very low quality settings to calculate multi-bounce global illumination as there is not much budget for it. In the Post Process settings, increase the **Lumen Scene Lighting Quality** to reduce artifacts.

| ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/4f307bbc-8d14-42a5-9cd3-e8b6f6ee8687) | ![Click image for full size.](https://dev.epicgames.com/community/api/documentation/image/0a8f2a91-a769-48fe-a17a-71eacb877fd0) |
| --- | --- |
| Lumen Scene View Mode | Improved Lumen Scene Lighting Quality to 4 |

#### Problem: Small Meshes are Black in Mirror Reflections

Small meshes appear black in mirror reflections because Lumen culls small objects from Lumen Scene for performance. In the **Post Process** Setting, increasing the **Lumen Scene Detail** will capture smaller meshes over farther distances.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101157,
  "caption_left": "Lumen Scene View Mode",
  "image_right_id": 27101158,
  "caption_right": "Lumen Scene Detail Increased",
  "image_left": {
    "id": 27101157,
    "file_name": "troubleshooting-topic-black-meshes-1.png",
    "file_size": 1651326,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:15.645+00:00",
    "height": 962,
    "width": 1600,
    "storage_key": "02717476-1511-494b-8571-9c98462d5f83",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101158,
    "file_name": "troubleshooting-topic-black-meshes-2.png",
    "file_size": 1859537,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:15.805+00:00",
    "height": 962,
    "width": 1600,
    "storage_key": "b5519776-d235-40ba-adaf-05f391ba21f3",
    "context": "documentation"
  },
  "image_left_storage_key": "02717476-1511-494b-8571-9c98462d5f83",
  "image_right_storage_key": "b5519776-d235-40ba-adaf-05f391ba21f3",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

#### Problem: Sky Occlusion and Global Illumination Disappears at 200 Meters

Sky occlusion and global illumination are only maintained in the Lumen Scene for the first 200 meters. In the Post Process settings, increase the **Lumen Scene View Distance** to maintain Lumen Scene over farther distances.

#### Problem: Light Leaking in Large Cave-like Areas

In cave-like, or enclosed areas, if light leaking is happening, it is because Lumen limits how far rays are traced to improve performance, but missing an occluder causes light leaking.

In the **Post Process** Setting, raise the **Lumen Scene Detail** and the **Max Trace Distance**.

For example, the mesh below is an enclosed box with no holes viewed from the outside.

![Image](https://dev.epicgames.com/community/api/documentation/image/c06cc7dd-0a97-4500-91d8-22d21fc191f4)

Inside the box, you can see that skylighting is leaking throughout the scene.

![Image](https://dev.epicgames.com/community/api/documentation/image/27c606b4-cce7-4733-9d78-c6cd2e6b27f9)

Raise the following values:

- Lumen Scene View Distance
- Max Trace Distance

The light leaking should now be fixed.

![Image](https://dev.epicgames.com/community/api/documentation/image/bf9f3e5e-6276-453f-baf9-f2f5b6d8ef2c)

#### Problem: Lighting Changes Propagate too Slowly to Global Illumination

When changing or toggling Lumen Global Illumination off, the lighting in the scene changes too slowly causing it to fade rather than quickly turn on or off.

For example, toggling the Sky Light off in the following scene, you see the lighting slowly fade out.

![Image](https://dev.epicgames.com/community/api/documentation/image/2d4bf28e-1a18-4ab5-8bf3-6648165a013b)

You can improve the speed at which Lumen Global Illumination changes by increasing the **Post Process Volume** setting for **Final Gather Lighting Update Speed**.

Notice how the skylighting turns off more quickly than before.

![Image](https://dev.epicgames.com/community/api/documentation/image/35853668-0d79-4aa7-8584-f7b3f05beb8e)

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Remember to turn these settings back to defaults after the change to get back to cheaper lighting.",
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

#### Problem: Small Emissive Meshes Do Not Light the Scene Consistently

Small objects are culled from Lumen Scene leaving only the Screen Traces to pick up small emissive meshes. This leads to inconsistency in their lighting in the scene. Set the Level instances **Emissive Light Source** from the **Details** panel.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101159,
  "caption_left": "Lumen Scene View Mode",
  "image_right_id": 27101160,
  "caption_right": "Emissive Light Source Property Enabled",
  "image_left": {
    "id": 27101159,
    "file_name": "troubleshooting-topic-emissive-1.png",
    "file_size": 415147,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:15.964+00:00",
    "height": 966,
    "width": 1076,
    "storage_key": "42fa71a9-d925-4f15-a0f4-9df9488f8d31",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101160,
    "file_name": "troubleshooting-topic-emissive-2.png",
    "file_size": 556912,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:16.082+00:00",
    "height": 965,
    "width": 1083,
    "storage_key": "58381591-e319-4435-b861-c9a172f32fae",
    "context": "documentation"
  },
  "image_left_storage_key": "42fa71a9-d925-4f15-a0f4-9df9488f8d31",
  "image_right_storage_key": "58381591-e319-4435-b861-c9a172f32fae",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

#### Problem: Wanting Highest Quality Mirror Reflections Even if Not Performant

Lumen uses its Surface Cache for lighting reflection rays by default since it is significantly faster to render. However, lighting can be configured to evaluate at the ray hit by setting one of the following:

- In the Project Settings, set **Ray Lighting Mode** to **Hit Lighting for Reflections**.
- This changes lighting for the entire project.
- In the Post Process Volume, set **Ray Lighting Mode** to **Hit Lighting for Reflections**. Ideal for individual changes where you only need it for a single shot or viewpoint.

In the example scene below, notice how the specular highlights on the wall and stairs are missing in the reflection.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101161,
  "caption_left": "Lumen Surface Cache",
  "image_right_id": 27101162,
  "caption_right": "Lumen Hit Lighting for Reflections",
  "image_left": {
    "id": 27101161,
    "file_name": "troubleshooting-topic-reflection-quality-1.png",
    "file_size": 1687420,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:16.204+00:00",
    "height": 955,
    "width": 1600,
    "storage_key": "32d87c89-8325-4650-85a4-5ec85a86a737",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101162,
    "file_name": "troubleshooting-topic-reflection-quality-2.png",
    "file_size": 1688050,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:35:16.364+00:00",
    "height": 952,
    "width": 1600,
    "storage_key": "9f6be808-6491-470b-ac02-44277ea9c715",
    "context": "documentation"
  },
  "image_left_storage_key": "32d87c89-8325-4650-85a4-5ec85a86a737",
  "image_right_storage_key": "9f6be808-6491-470b-ac02-44277ea9c715",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```
