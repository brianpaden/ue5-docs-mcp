# Lumen Global Illumination and Reflections

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine

> Application Version: 5.8

Lumen is Unreal Engine's fully dynamic global illumination and reflections system that is designed for next-generation consoles, and it is the default global illumination and reflections system. Lumen renders diffuse interreflection with infinite bounces and indirect specular reflections in large, detailed environments at scales ranging from millimeters to kilometers.

## Getting Started with Lumen

Newly-created projects have Lumen Global Illumination and Reflections enabled by default, as well as their dependencies like [Generate Mesh Distance Fields](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8). New projects also enable **Support Hardware Ray Tracing**, so Lumen uses Hardware Ray Tracing on supported hardware. Existing projects converted from Unreal Engine 4 to Unreal Engine 5 will **not** automatically enable Lumen features. This prevents breaking or changing any lighting paths within those projects.

Lumen is enabled from the Project Settings under **Engine > Rendering**, in the **Global Illumination** and **Reflections** categories.

![Image](https://dev.epicgames.com/community/api/documentation/image/f9e967fe-7ac6-4040-a3e2-c0177268e7b1)

Global Illumination and Reflections can be set independently. In each category, set the following to enable Lumen:

- Dynamic Global Illumination Method: **Lumen**
- Reflection Method: **Lumen**

Lumen Global Illumination replaces [Distance Field Ambient Occlusion (DFAO)](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8). Lumen Reflections replace Screen Space Reflections.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When Lumen is enabled for a project, precomputed static lighting contributions are disabled and all lightmaps are hidden.",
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

## Lumen Lighting Features

Lumen brings robust dynamic global illumination to Unreal Engine and integrates well with other supporting systems in Unreal Engine 5, such as Nanite, World Partition, and Virtual Shadow Maps.

### Lumen Global Illumination

Lumen Global Illumination solves diffuse indirect lighting. For example, light bouncing diffusely off a surface picks up the color of that surface and reflects the colored light onto other nearby surfaces — creating an effect called color bleed. Meshes in the scene also block indirect lighting, which also produces indirect shadowing.

![Image](https://dev.epicgames.com/community/api/documentation/image/6fc470d8-ca61-4020-a207-c3e5bc8b874c)

Lumen provides infinite diffuse bounces, which are important in scenes with bright diffuse materials like the white paint in the apartment below.

![Image](https://dev.epicgames.com/community/api/documentation/image/883ae0c9-8c38-4f9d-93bd-b4fe4cccbd33)

Unreal Engine 5's [Nanite Virtualized Geometry](https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.8) allows for geometry to be much more detailed than ever before. Lumen achieves full-resolution shading, while computing indirect lighting at a much lower resolution for real-time performance.

![Image](https://dev.epicgames.com/community/api/documentation/image/58193cf0-d628-49fc-954d-9a76c813db44)

### Lumen with Sky Lighting

Sky lighting is solved as part of Lumen's **Final Gather** process. It includes sky shadowing, allowing indoor spaces to be much darker than outdoor lighting, providing a much more natural effect.

![Image](https://dev.epicgames.com/community/api/documentation/image/d4b22f77-346a-4a2e-b64e-5b5787c6d663)

Lumen also provides lower-quality global illumination for [Lit Translucency](https://dev.epicgames.com/documentation/unreal-engine/using-transparency-in-unreal-engine-materials?application_version=5.8) and [Volumetric Fog](https://dev.epicgames.com/documentation/unreal-engine/volumetric-fog-in-unreal-engine?application_version=5.8).

![Image](https://dev.epicgames.com/community/api/documentation/image/22a63d87-a1f5-4018-b614-2f944479b046)

### Lumen and Emissive Materials

Emissive materials propagate light through Lumen's Final Gather with no additional performance cost. However, there's a limit to how small and bright emissive areas can be before they begin to cause noise artifacts to appear. It is inherently much more difficult to solve than manually placed light sources.

![Image](https://dev.epicgames.com/community/api/documentation/image/20ce08f8-0985-45dd-8a7e-5d8f2233b369)

### Lumen Reflections

Lumen solves indirect specular, or reflections, for the full range of material roughness values.

![Image](https://dev.epicgames.com/community/api/documentation/image/0ecdf624-7631-4770-8431-fdc7fee0e6bf)

Diffuse global illumination and shadowed skylight can be seen in all reflections. Lumen Reflections also support Clear Coat materials, like the car example below.

![Image](https://dev.epicgames.com/community/api/documentation/image/5ccbba80-e0f9-40d4-b132-39f8ace2c654)

Lumen provides glossy reflections on translucency, like the car windows in the example below.

![Image](https://dev.epicgames.com/community/api/documentation/image/bea19e59-f7d3-49c8-9c22-1a2eb05dbdcb)

When the project has **High Quality Translucency Reflections** enabled, Lumen Reflections provide mirror reflections on the frontmost layer of translucent surface materials.

![Mirror reflections using High Quality Translucent Reflectoions for the project.](https://dev.epicgames.com/community/api/documentation/image/9213c0cb-929b-4882-bb4c-e90f5ccb09b1)

Lumen Reflections support **Single Layer Water** materials, with reflections forced to mirror.

![Water material using Single Layer Water with Lumen Reflections.](https://dev.epicgames.com/community/api/documentation/image/94763e18-e271-4782-8cb3-588624f5c248)

### Lumen Two-Sided Foliage

The **Two-Sided Foliage** shading model is solved by gathering lighting from the backface and scattering it through the leaf, attenuated by the material's **Subsurface Color**.

![Comparison example of two-sided foliage lit by Lumen.](https://dev.epicgames.com/community/api/documentation/image/0797c080-7915-48d7-b2af-03d3b047bd80)

![Example scene with tree canopy's lit by Lumen.](https://dev.epicgames.com/community/api/documentation/image/f735b5c1-d782-4521-9f86-0a4f5167e7ce)

### Supported Light Types and Other Features

At a high level, Lumen supports the following:

- All [Light Types](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) are supported, which includes Directional, Sky, Point, Spot, and Rect Lights.
- [Light Functions](https://dev.epicgames.com/documentation/unreal-engine/using-light-functions-in-unreal-engine?application_version=5.8) are supported on all types of lights.
- Lights with their [Mobility](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) set to **Static** are not supported because Static Lights are stored completely in lightmaps and their contribution is disabled when Lumen is enabled.

## Lumen Settings

Settings for Lumen are found in two places: **Project Settings** and the **Post Process Volume**.

### Lumen Project Settings

All Project Settings that are for, or affect, Lumen are found in the **Engine > Rendering** section. Project Settings contains all the default settings for Lumen for the project.

![Image](https://dev.epicgames.com/community/api/documentation/image/3674766a-a418-4d30-b546-24c6d77dfafa)

Below is a listing of all settings that are needed by, or affect, Lumen:

| Property Name | Description |
| --- | --- |
| Global Illumination |   |
| **Dynamic Global Illumination Method** | Choose the type of dynamic global illumination you want to use in your project. |
| Reflections |   |
| **Reflection Method** | Choose the type of dynamic reflections you want to use in your project. |
| Lumen |   |
| **Use Hardware Ray Tracing when available** | Uses Hardware Ray Tracing for Lumen features when supported by the video card, RHI, and operating system. Lumen will fall back to Software Ray Tracing otherwise. Hardware Ray Tracing has significant scene update costs for scenes with more than 100,000 instances. See [Ray Tracing Performance Guide](https://dev.epicgames.com/documentation/unreal-engine/ray-tracing-performance-guide-in-unreal-engine?application_version=5.5) for information. |
| **Ray Lighting Mode** | Controls how Lumen Reflection rays are lit when Lumen is using Hardware Ray Tracing. By default, Lumen uses **Surface Cache** for best performance, but can be set to **Hit Lighting for Reflections** for higher quality. **Hit Lighting** evaluates lighting at the hit point for global illumination as well as reflections, which gives the highest quality at a much higher GPU cost. |
| **High Quality Translucency Reflections** | Whether to use high quality mirror reflections on the front layer of translucent surfaces. Other layers will use the lower quality Radiance Cache method that can only produce glossy reflections. This increases GPU cost when enabled from the Post Process Volume settings. |
| **Software Ray Tracing Mode** | Controls which tracing method Lumen uses when ray tracing the scene. **Detail Tracing** traces against individual mesh's Distance Fields for the highest quality. **Global Tracing** traces against the lower detail Global Distance Field for fastest traces. |
| **Screen Tracing Source** | Which Scene Color texture Lumen's Screen Traces read from. **Scene Color** doesn't contain translucency and can make small emissive elements noisier, but it leaks less. **Anti-aliased Scene Color, with Translucency** reads the anti-aliased (TSR) output, which reduces noise from small emissive elements and includes translucency in front of the opaque surfaces that screen traces hit. |
| **Ray Traced Translucent Refractions** | Whether Lumen traces refraction rays through translucent surfaces when using Hardware Ray Tracing with hit lighting. Changing it recompiles shaders, and it increases GPU cost when enabled. The number of refraction events is set by **Max Refraction Bounces** in the Post Process Volume. |
| Hardware Ray Tracing |   |
| **Support Hardware Ray Tracing** | Enables ray tracing from supported operating systems, RHI, and video cards for higher quality results. |
| **Generate Ray Tracing Proxies** | Whether to generate dedicated ray tracing proxies for Nanite meshes by default, instead of using the Nanite fallback mesh. This guarantees that static meshes have multiple ray tracing LODs to support streaming. Enabled for new projects. Requires restarting the editor. |
| Software Ray Tracing |   |
| **Generate Mesh Distance Fields** | Whether to build distance fields of Static Meshes. This is needed for Software Ray Tracing with Lumen and Distance Field Ambient Occlusion which is used to implement Movable Sky Light shadows and ray-traced distance field shadows on Directional Lights. Enabling this increases build times, memory usage and disk size of Static Meshes. |
| **Distance Field Voxel Density** | Determines how the default scale of a mesh converts into Distance Field Voxel dimensions. Changing this causes all distance fields to be rebuilt. Large values consume memory very quickly. |

### Post Process Settings

Post Process Volumes contain overrides and artist-controlled properties for Lumen. The settings are found in the **Global Illumination** and **Reflections** categories. Each category has a **Method** setting, which overrides the project's global illumination or reflection method inside the volume.

![Image](https://dev.epicgames.com/community/api/documentation/image/ba53479c-31f1-4707-bae9-0177f9611806)

Below is a listing of all settings for Lumen found in the Post Process Volume:

| Property Name | Description |
| --- | --- |
| Global Illumination: Lumen Global Illumination |   |
| **Ray Lighting Mode** | When Hardware Ray Tracing with Lumen is used, it overrides the project's Ray Lighting Mode. **Surface Cache** reuses the Surface Cache for cheap lighting. **Hit Lighting for Reflections** calculates lighting at reflection ray hits for higher quality. **Hit Lighting** also does this for global illumination, at a much higher GPU cost. |
| **Lumen Scene Lighting Quality** | Larger scales cause Lumen Scene to be calculated with a higher fidelity, which can be visible in reflections, but at a higher GPU cost. |
| **Lumen Scene Detail** | Controls the size of instances that can be represented in Lumen Scene. Larger values ensure small objects are represented, but increase GPU cost. |
| **Lumen Scene View Distance** | Sets the maximum view distance of the scene that Lumen maintains for ray tracing against. Larger values increase the effective range of sky shadowing and global illumination, but increase GPU cost. |
| **Final Gather Quality** | Increases the quality of Lumen Global Illumination and reduces noise being rendered, but increases the GPU cost of rendering it. |
| **Screen Traces** | Whether to use screen space traces for Lumen Global Illumination. Screen space traces bypass Lumen Scene and instead sample Scene Depth and Color. This improves quality, as it bypasses Lumen Scene, but causes view-dependent lighting. |
| **Max Trace Distance** | Controls the maximum distance that Lumen should trace while solving lighting. Values that are too small cause lighting to leak into large areas, such as caves. Large values increase the GPU cost to render the scene. |
| **Lumen Surface Cache Resolution** | Scale factor for Lumen Surface Cache resolution. Smaller values save GPU memory, at a cost in quality. Defaults to 0.5 for Scene Captures if not overridden. This should be set on the Scene Capture component in its Post Process Settings. |
| Global Illumination: Lumen Global Illumination: Advanced Properties |   |
| **Lumen Scene Lighting Update Speed** | Controls how much Lumen Scene is allowed to cache lighting results to improve performance. Larger scales cause lighting changes to propagate faster, but increase GPU cost. |
| **Final Gather Lighting Update Speed** | Controls how much Lumen Final Gather is allowed to cache lighting results to improve performance. Larger scales cause lighting changes to propagate faster, but increase GPU cost. |
| **Diffuse Color Boost** | Allows brightening indirect lighting by calculating material diffuse color as pow(DiffuseColor, 1/DiffuseColorBoost). Values above 1 (original diffuse color) are not physically correct, but they can be useful as an art direction knob to increase the amount of bounced light in the scene. It works best to keep the value below 2 as it also causes reflections to be brighter than the scene. |
| **Ambient Occlusion Intensity** | Controls the strength of Lumen's short-range ambient occlusion, from 0 to 1. |
| **Skylight Leaking** | Controls what fraction of the Sky Light intensity should be allowed to leak. This is useful as an art direction knob (non-physically based) to keep indoor areas from going fully black. |
| **Skylight Leaking Tint** | Color tint for the leaked skylight set by Skylight Leaking. |
| **Full Skylight Leaking Distance** | Controls the distance from a receiving surface where skylight leaking reaches its full intensity. Smaller values make the skylight leaking flatter, while larger values create an Ambient Occlusion effect. |
| Reflections: Lumen Reflections |   |
| **Quality** | Increases the quality of Lumen Reflections on surfaces, and reduces noise being rendered, but increases the GPU cost of rendering them. |
| **Screen Traces** | Whether to use screen space traces for Lumen Reflections. Screen space traces bypass Lumen Scene and instead sample Scene Depth and Color. This improves quality, as it bypasses Lumen Scene, but causes view-dependent lighting. |
| **High Quality Translucency Reflections** | Whether to use high quality mirror reflections on the front layer of translucent surfaces. Other layers will use the lower quality Radiance Cache method that can only produce glossy reflections. This increases GPU cost when enabled. Requires that the Project Setting **High Quality Translucency Reflections** be enabled first. |
| **Max Roughness To Trace** | Sets the maximum roughness value for which Lumen still traces dedicated reflection rays. Higher values improve reflection quality but greatly increase GPU cost. |
| **Max Reflection Bounces** | Sets the maximum number of recursive reflection bounces. The default is 1, which means a single reflection ray with no secondary reflections in mirror-like surfaces. 2 or more bounces can prevent black areas in reflections when there is enough performance budget to allow it. This post process setting can be up to 8 bounces. You can use the `r.Lumen.Reflections.MaxBounces` to override the post process settings to allow up to 64 reflection bounces. Requires [Hardware Ray Tracing with Hit Lighting for reflections](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.8) to be enabled in the project settings. |
| **Max Refraction Bounces** | The maximum count of refraction events to trace. When hit lighting is used, Translucent meshes are traced when Lumen Max Refraction Bounces are greater than 0, making the reflection tracing more expensive. Requires the **Ray Traced Translucent Refractions** project setting. |

## Additional Notes

The following are some additional considerations to keep in mind while working with Lumen features in your projects.

### Lumen Lighting Update Speed

Lumen uses a number of caches to achieve real-time performance. While local lighting changes propagate quickly, global lighting changes, like disabling the Sun, can take multiple seconds to propagate. Projects can use the **Lumen Scene Lighting Update Speed** and **Final Gather Lighting Update Speed** [controls in the Post Process Volume](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.8) to work around this delay at the cost of increased GPU cost.

### Disabling Static Lighting for the Project

Precomputed lighting from Static lighting is removed when Lumen is enabled. You can disable precomputed lighting entirely for your project from the Project Setting under the **Engine > Rendering** section by disabling **Allow Static Lighting**.

Disabling Static lighting also saves some static lighting overhead with shader permutations. It also allows [Material Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/material-inputs-in-unreal-engine?application_version=5.8) to work with Lumen Global Illumination.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Projects that already use Static Lighting will have their lightmaps loaded into memory and on disk until <strong>Force No Precomputed Lighting</strong> is enabled in the <strong>World Settings</strong> of an already loaded Level. You then need to rebuild the lighting and save the Level to remove lightmap data.",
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

### Using Lumen Reflections with Baked Static Lighting

Lumen Reflections can be used without Lumen Global Illumination. This is most beneficial for games and projects which use static lighting but want to scale up in reflection quality beyond the capabilities of placed reflection captures. Standalone Lumen Reflections require [Lumen Hardware Ray Tracing mode](https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.8#hardware-ray-tracing) to be enabled, which enables hit lighting for reflections automatically.

### Clear Coat Materials

Lumen supports clear coat materials (with dual normals), but with some limitations. These are:

- Only the top layer can have low roughness values. The bottom layer is assumed to have a rough value, leading to glossy results. This limitations comes from the fact that a single reflection ray is cast per pixel, preventing both the top and bottom layers from casting sharp reflections.
- When the clear coat amount reaches 0, the above limitation still applies. This means that despite having a single (bottom) layer, the reflection continues to look glossy/rough even with low roughness values.

### Material Ambient Occlusion

Lumen Global Illumination supports [Material Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/material-inputs-in-unreal-engine?application_version=5.8), which provides reliable self-occlusion on Skeletal Meshes.

To use Material Ambient Occlusion with Lumen:

- Disable **Allow Static Lighting** in the Project Setting to create space in the GBuffer.
- Set the Material to output to **Ambient Occlusion**.

![Lumen Material Ambient Occlusion](https://dev.epicgames.com/community/api/documentation/image/c9f3e861-70b8-46a1-acd2-6c43b4f93671)

_Left, Lumen GI on a Skeletal Mesh with only Screen Traces (Software Ray Tracing); Right, Material Ambient Occlusion._

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Material Ambient Occlusion is not visible when using the Buffer Visualization <strong>Ambient Occlusion</strong> view mode.",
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

Lumen Global Illumination supports Material [Bent Normal Maps](https://dev.epicgames.com/documentation/unreal-engine/bent-normal-maps-in-unreal-engine?application_version=5.8). However, these are significantly more expensive than Material Ambient Occlusion with little visual improvement.

To use Bent Normal Maps with Lumen:

- Set `r.GBufferDiffuseSampleOcclusion=1` in the `[SystemSettings]` section of your project's DefaultEngine.ini configuration file and restart the editor.
- Set up the Material to output to the **Bent Normal** custom output node.
