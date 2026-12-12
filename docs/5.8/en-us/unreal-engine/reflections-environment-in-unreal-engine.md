# Reflections Environment

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/reflections-environment-in-unreal-engine

> Application Version: 5.8

Reflections are an important aspect of bringing environments to life by allowing light to ground objects in the scene. In real-time 3D, reflections start with how the [Materials](designing-visuals-rendering-and-graphics/materials) are set up. Materials with low roughness values make surfaces more or less reflective. This can be the difference between creating a mirror-like surface or like brushed metal.

Unreal Engine provides several dedicated reflection systems to use for your projects. Some of these can be used in conjunction with one another or on their own, deprioritizing any other reflection methods. Choosing what types of reflections you enable for your project primarily comes down to the quality you want to achieve and the platforms you're targeting to release on. Some reflection systems may be too costly to performance, only supported on certain platforms, or may have hardware restrictions.

## Types of Reflections

When developing your project, you'll want to consider whether your project needs dynamic reflections, the level of quality it should achieve, and if the target platform you want to release on supports them or not.

For example, using a combination of static Reflection Captures with a dynamic Screen Space Reflections post process effect works well for most platforms and is fast to render but has rendering artifacts due to their nature. However, using Lumen Global Illumination and Reflections emulates light and reflections more accurately to ground objects in the scene, but comes at a higher rendering cost and is not supported on all platforms.

The available reflection systems support the following types of reflections and platforms:

| Reflection System | Type of Reflections | Supported Platforms |
| --- | --- | --- |
| **Lumen Reflections** | Dynamic | High-end Desktop PCs and Next-Gen Consoles |
| **Screen Space Reflections** | Dynamic | Desktop and Consoles |
| **Reflection Captures** | Static | All Platforms |
| **Planar Reflections** | Dynamic | All Platforms |

### Lumen Reflections

**Lumen Reflections** are part of the Lumen Global Illumination and Reflection system which uses either software or hardware-based ray tracing to generate reflections for the scene. Lumen uses a combination of methods to accurately represent the scene through screen traces when using software ray tracing mode. When hardware ray tracing mode is enabled, it will leverage the existing ray tracing architecture for reflections but requires a graphics card that supports hardware ray tracing.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27102134,
  "caption_left": "Lumen Global Illumination and Reflections",
  "image_right_id": 27102135,
  "caption_right": "Screen Space Reflections",
  "image_left": {
    "id": 27102134,
    "file_name": "1-lumen-reflections.png",
    "file_size": 3355627,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:18.442+00:00",
    "height": 902,
    "width": 1912,
    "storage_key": "d6131377-b930-4529-8354-4f336465b37c",
    "context": "documentation"
  },
  "image_right": {
    "id": 27102135,
    "file_name": "1-ssr.png",
    "file_size": 3449598,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:18.718+00:00",
    "height": 902,
    "width": 1912,
    "storage_key": "269d6603-b982-4705-aae6-22330d9aa429",
    "context": "documentation"
  },
  "image_left_storage_key": "d6131377-b930-4529-8354-4f336465b37c",
  "image_right_storage_key": "269d6603-b982-4705-aae6-22330d9aa429",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

For more information, see [Lumen Global Illumination and Reflections](building-virtual-worlds/lighting-and-shadows/global-illumination/lumen).

### Lumen Ray Traced Reflections

To get hardware ray traced reflections, enable **Support Hardware Ray Tracing** and **Use Hardware Ray Tracing when available** in the Project Settings under **Engine > Rendering**. Lumen Reflections then trace against the hardware ray tracing scene. For the highest reflection quality, set Lumen's **Ray Lighting Mode** to **Hit Lighting for Reflections**, which evaluates the full material and lighting at each reflection hit.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27102136,
  "caption_left": "Screen Space Reflections",
  "image_right_id": 27102137,
  "caption_right": "Ray Traced Reflections",
  "image_left": {
    "id": 27102136,
    "file_name": "RTR_SSROnly.png",
    "file_size": 1538114,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:18.828+00:00",
    "height": 782,
    "width": 1391,
    "storage_key": "e33f5952-d18a-4331-aca3-83efbb9a87a9",
    "context": "documentation"
  },
  "image_right": {
    "id": 27102137,
    "file_name": "RTR_MultipleBounces.png",
    "file_size": 1597316,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:18.927+00:00",
    "height": 782,
    "width": 1391,
    "storage_key": "48b094da-dbd0-456a-bed7-e814beee069a",
    "context": "documentation"
  },
  "image_left_storage_key": "e33f5952-d18a-4331-aca3-83efbb9a87a9",
  "image_right_storage_key": "48b094da-dbd0-456a-bed7-e814beee069a",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

For more information, see [Hardware Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8).

### Screen Space Reflections

**Screen Space Reflections** (SSR) are a dynamic post process effect that is limited to only reflecting what is visible on the screen. Objects off screen or occluded by objects on screen are not able to be represented in screen space reflections, which can cause rendering artifacts in the reflections.

When Lumen Reflections are enabled, which is the default for new projects, they replace SSR. SSR is used when the project's **Reflection Method** is set to **Screen Space**. It's also the fallback when scalability turns Lumen Reflections off, as the Medium reflection quality level does.

![screen space reflections](https://dev.epicgames.com/community/api/documentation/image/c256d92b-460d-4241-b9af-a0412cdfb7b2)

For more information, see [Screen Space Reflections](https://dev.epicgames.com/documentation/unreal-engine/screen-space-reflections-in-unreal-engine?application_version=5.8).

### Reflection Capture Actors

**Reflection Capture** Actors are a low-cost, static capture of the area the reflection probe is placed. Many of these can be placed around the Level with no performance impact since they are calculated before runtime.

![sphere reflection capture](https://dev.epicgames.com/community/api/documentation/image/110c764d-8d1d-45b3-9557-e74d2ea80ee1)

There are two types of Reflection Captures to choose from: a **Box** and a **Sphere** shape. They work by capturing an image of the surrounding environment from their center and then mapping that to the reflection capture shape. Reflection Captures can overlap and blend with one another and are often placed with a large one to encompass an area and smaller ones for more defined static reflections on surfaces.

Reflection Captures are a fallback in projects that use Lumen. When Lumen Global Illumination is enabled, Lumen provides all of the indirect specular lighting, and Reflection Captures don't contribute. They're used when Lumen is off, for example at lower scalability settings or in projects that use static lighting.

For more information, see [Reflection Capture Actors](https://dev.epicgames.com/documentation/unreal-engine/reflections-captures-in-unreal-engine?application_version=5.8).

### Planar Reflections

**Planar Reflections** is an Actor that can be placed along surfaces to create accurate, dynamic reflections of the scene whereby it renders the level again from the direction of the reflection. This method of reflection can be costly, but provides accurate reflections and is supported on all platforms.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Planar Reflections are composited in the same pass as Reflection Captures, which the renderer skips when Lumen Global Illumination and Reflections are enabled.",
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
  "type": "comparison_slider",
  "image_left_id": 27102138,
  "caption_left": "Screen Space Reflections",
  "image_right_id": 27102139,
  "caption_right": "Planar Reflections",
  "image_left": {
    "id": 27102138,
    "file_name": "PlanarReflections_Disabled.png",
    "file_size": 1064593,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:19.056+00:00",
    "height": 636,
    "width": 1200,
    "storage_key": "d92ac8d3-6d5c-4503-8d43-23f1f0341696",
    "context": "documentation"
  },
  "image_right": {
    "id": 27102139,
    "file_name": "PlanarReflections_Enabled.png",
    "file_size": 1063161,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:19.147+00:00",
    "height": 636,
    "width": 1200,
    "storage_key": "744a5de4-59d8-4949-acc6-88e135548ec3",
    "context": "documentation"
  },
  "image_left_storage_key": "d92ac8d3-6d5c-4503-8d43-23f1f0341696",
  "image_right_storage_key": "744a5de4-59d8-4949-acc6-88e135548ec3",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

For more information, see [Planar Reflection](https://dev.epicgames.com/documentation/unreal-engine/planar-reflections-in-unreal-engine?application_version=5.8).

## High Quality Reflections

Default reflection quality settings strike a good balance between performance and visual quality. However, for projects that are less concerned about performance and want to push the quality of reflections even higher, you can use the **High Precision Normals** GBuffer to do so.

An important factor in achieving high quality reflections is how accurately the vertex normal and tangent can be represented. High density meshes may lead to adjacent vertices quantizing to the same vertex normal and tangent values, which leads to blocky jumps in normal orientation. Encoding the normals and tangents as 16 bits per channel enables developers to make the trade off between higher quality and how much additional memory is used encoding vertex buffers.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27102140,
  "caption_left": "GBuffer: Default",
  "image_right_id": 27102141,
  "caption_right": "GBuffer: High Precision Normal On",
  "image_left": {
    "id": 27102140,
    "file_name": "SM_HP_Vertex_Normals_Off.png",
    "file_size": 1424076,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:19.217+00:00",
    "height": 1160,
    "width": 1164,
    "storage_key": "250ac509-2eb2-4963-948e-ac27e398b716",
    "context": "documentation"
  },
  "image_right": {
    "id": 27102141,
    "file_name": "SM_HP_Vertex_Normals_On.png",
    "file_size": 1422175,
    "content_type": "image/png",
    "created_at": "2026-11-09T18:21:19.291+00:00",
    "height": 1160,
    "width": 1164,
    "storage_key": "08a176b6-4099-4ec3-bc15-b5776b184508",
    "context": "documentation"
  },
  "image_left_storage_key": "250ac509-2eb2-4963-948e-ac27e398b716",
  "image_right_storage_key": "08a176b6-4099-4ec3-bc15-b5776b184508",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

The following settings are required to enable High Precision Normals for reflections:

- In the Project Settings under **Engine > Rendering > Optimizations** change the **GBuffer Format** to **High Precision Normals**. ![project setting high precision normals](https://dev.epicgames.com/community/api/documentation/image/d57c0a1c-c903-4911-af8c-214bfae1b88f)
- Open any Static Mesh Asset and use the **Details** panel in the Static Mesh Editor, under **LOD 0 > Build Settings** enable **Use High Precision Tangent Basis**. ![static mesh high precision tangent basis setting](https://dev.epicgames.com/community/api/documentation/image/32e37014-af3e-4b0f-a5f0-c4f0223f6a09)
