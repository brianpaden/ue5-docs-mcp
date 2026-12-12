# Light Functions

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-light-functions-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "include",
  "excerpt_id": 184,
  "excerpt_assignment_id": 4367,
  "blocks": [
    {
      "type": "paragraph",
      "content": "Light functions are materials that can be applied to lights to mask out and filter the light’s intensity. This is a material-driven approach that means you can have animated effects that work with lights when applied to opaque meshes. They also support shadowing with volumetric fog, making lighting functions most useful for creating lighting variations, such as caustics in water, clouds, and projected stencils.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "4aj",
  "settings": {
    "is_hidden": false
  }
}
```

[Video: V_mQ33H6](https://dev.epicgames.com/community/api/cms/videos/V_mQ33H6/embed.html)

*Light function from Content Examples project demonstrating material-driven animation using a light function with volumetric fog.*

Light functions can only be applied to lights with their mobility set to **Movable** or **Stationary** and cannot be baked into lightmaps. On Static lights, the Light Function properties are greyed out. Light functions follow the same expensive rendering passes as lights that cast dynamic shadows, because the light function contribution needs to be accumulated in screen space first. The light function's second pass then evaluates the lighting in screen space. This is a sequential operation that happens on the GPU, and it takes more time due to resource synchronizations and cache flushes that happen.

Below are some examples of light functions used with different light types.

| [Video: V_U8ry3c](https://dev.epicgames.com/community/api/cms/videos/V_U8ry3c/embed.html) | ![Spot light with animated caustics light function.](https://dev.epicgames.com/community/api/documentation/image/7a77654e-066f-4bcd-8bc6-b941d4d06e3c) | ![Spot and Point Light with Colored light function with volumetric fog.](https://dev.epicgames.com/community/api/documentation/image/66562fc1-07f3-410d-90f1-27d53563b623) |
| --- | --- | --- |
| Directional Light with Cloud Shadows Light Function | Spot Light with Caustics Light Function | Spot and Point Light with Colored Light Function with Volumetric Fog |

## Creating a Light Function

You can create a light function in a material by setting the **Material Domain** to **Light Function**. All nodes feed into the **Emissive Color** input on the main material node.

![Setting material domain in a material.](https://dev.epicgames.com/community/api/documentation/image/7301edc1-bcb8-4191-9b3d-405cfa796842)

## Applying a Light Function to a Light

To use a light function material with a light, assign it to a light’s **Light Function Material** slot using the light’s **Details** panel. Directional, Point, Spot, and Rect Lights support light functions. Sky Lights don't.

![Light details panel with light function material assignment slot.](https://dev.epicgames.com/community/api/documentation/image/49e83ef1-96a0-4ed4-bcac-58083f4b7482)

Once a light function has been assigned to a light, it does not require **Cast Shadows** to be enabled to display the light function material.

Light functions include the following properties on Lights:

![Light actor’s light function properties.](https://dev.epicgames.com/community/api/documentation/image/b65e98f1-8089-467f-b5cc-da952c68d062)

| Property | Description |
| --- | --- |
| **Light Function Material** | The slot to apply a light function material to this light. |
| **Light Function Scale** | Scales the light function being projected. X and Y scale the directions perpendicular to the light’s direction. Z scales along the light direction. |
| **Fade Distance** | Sets a distance at which the light function should be completely faded to the **Disabled Brightness** value. This is useful for hiding aliasing from light functions applied in the distance. |
| **Disabled Brightness** | Brightness factor applied to the light when the light function is specified but disabled, such as in scene captures that uses a view that have shadows disabled. This should be set to the average brightness of the light function material’s emissive input, which should be between 0 and 1. |
| **Light Function Cone Angle** | Rect Lights only. The cone angle used to project the light function material, from 0 to 89 degrees. A value of 0 uses an orthographic projection instead of a perspective one. Requires a **Light Function Material**. |

## Light Function Atlas

Light functions use the same expensive rendering passes as lights casting dynamic shadows. Light function contribution needs to be accumulated first in screen space, and then have a second pass that evaluates the lighting in screen space. This sequential operation on the GPU takes more time due to resource synchronization and cache flushes.

To mitigate the expensive GPU cost during this process, the **Light Function Atlas** is a process used to bake animated light functions into tiles (or 2D textures) that make up the atlas. These 2D textures are stored and then projected onto the scene. To get a better sense of this operation, you can use the light function atlas visualization to see how each light function in the scene is stored in the atlas as a tile.

The example scene below contains four light functions that have been baked into 2D texture tiles and stored in the atlas.

![Example scene using Light Function Atlas visualization.](https://dev.epicgames.com/community/api/documentation/image/af58cc76-3a42-451e-8535-1798e7f6a356)

_Example scene using the light function atlas visualization to demonstrate how light functions are baked into the light function atlas._

The process of baking light functions into the Atlas 2D texture is a fully parallel process done on the GPU, and the result is shared between all views of a scene. Then, during the **Light Pass**, all lights having a light function material on them with no shadow casting enabled can be accumulated in parallel on screen. This can result in significant savings of GPU time. For example, the [Talisman Environment Template](https://dev.epicgames.com/documentation/uefn/talisman-environment-template-in-unreal-editor-for-fortnite) in Unreal Engine Fortnite Editor (UEFN) measured a GPU time reduction of more than 2 milliseconds (ms).

![Light function gpu timeline diagram.](https://dev.epicgames.com/community/api/documentation/image/3799e20f-567e-44dd-a1af-094ec89f3e9e)

Unlike legacy light functions, the light function atlas can support grayscale or colored light function materials.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27100796,
  "caption_left": "Light Functions using Legacy Pipeline and Passes",
  "image_right_id": 27100798,
  "caption_right": "Light Function Atlas with 8 Bit Gray Scale (and with Reduced GPU Cost)",
  "image_left": {
    "id": 27100796,
    "file_name": "lf-comparison-legacy.png",
    "file_size": 825984,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:18:46.898+00:00",
    "height": 1078,
    "width": 1408,
    "storage_key": "5f176dc5-2ce9-496a-84d4-1f033689234f",
    "context": "documentation"
  },
  "image_right": {
    "id": 27100798,
    "file_name": "lf-comparison-atlas.png",
    "file_size": 897690,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:18:46.983+00:00",
    "height": 1078,
    "width": 1408,
    "storage_key": "66a6818b-6293-4d56-8660-0b58a36bcf24",
    "context": "documentation"
  },
  "image_left_storage_key": "5f176dc5-2ce9-496a-84d4-1f033689234f",
  "image_right_storage_key": "66a6818b-6293-4d56-8660-0b58a36bcf24",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

### Light Function Atlas Restrictions

Light function materials have some restrictions in order for them to be valid and baked into a light function atlas. Consider the following when enabling the light function atlas for your project:

- You cannot sample the depth buffer or world position.
- You cannot sample the GBuffer.
- To sample a texture, UVs should not be manipulated. However, if you do this, it’s important that the UV manipulation be aligned to the texture space edges of the light function. Otherwise, the atlas slot is not repeatable.
- Directional Lights are currently forced to not sample the atlas.

When these restrictions are met, a light function can be baked into the light function atlas for the fast lighting evaluation passes. Light functions are automatically detected and routed in and out of the light function atlas. If you know a material is safe to use with the atlas, you can also enable **Compatible With Light Function Atlas** in the material's **Details** panel to force it into the atlas.

### Light Function Atlas Visualization

You can visualize which light functions have been included or excluded from the light function atlas using the command `ShowFlag.VisualizeLightFunctionAtlas 1`, or from the Level Viewport's **Show > Visualize** menu.

![Light function atlas visualization.](https://dev.epicgames.com/community/api/documentation/image/6cbb4a43-7ead-4705-88d0-c1df8ac60f29)

_This is an example of a light function atlas visualization. It includes a single light function being reported as non-compatible._

In this visualization, the following information is displayed:

1. The **Light Function Atlas** shows all light functions that are a part of its atlas.
2. Information about light functions in the scene: The number of **Light Functions in atlas**. The number of **Local Lights sampling atlas**.
3. A color chart linking the number of lights affecting a light function in the atlas.
4. A list of light functions which are not compatible with the light function atlas.

### Light Function Atlas Project Settings

The following properties can be found in the Project Settings window under **Engine > Rendering** in the **Light Function Atlas** category:

![Light function project settings.](https://dev.epicgames.com/community/api/documentation/image/360e3b11-13b4-4c76-8f43-1f07aed02f16)

| Property | Description | Default State |
| --- | --- | --- |
| **Light Function Atlas Format** | Select the format of the light function atlas texture. | 8 bits Gray Scale |
| **Volumetric Fog Uses Light Function Atlas** | Enable support for light function on volumetric fog when the light function atlas is enabled. | Enabled |
| **Deferred Lighting Uses Light Function Atlas** | Enable support for light function on deferred lighting (multi-pass and clustered) when the light function atlas is enabled. | Enabled |
| **Single Layer Water Uses Light Function Atlas** | Enable support for light function on single layer water when the light function atlas is enabled. | Disabled |
| **Translucent Uses Light Function Atlas** | Enable support for light function on translucent materials using forward shading mode when the light function atlas is enabled. | Disabled |

### Setting Light Function Atlas Format

By default, the light function atlas uses grayscale for light functions, but you can change this in the project settings by setting the **Light Function Atlas Format** to **8 bits RGB Color** to have them use color. Colored light functions work with volumetric fog, Lumen global illumination and reflections, and with materials set to translucent or single layer water.

| ![Light Function Atlas set to 8 Bits Gray Scale.](https://dev.epicgames.com/community/api/documentation/image/11551f32-293d-47f9-916c-de2886db90b1) | ![Light Function Atlas set to 8 Bits RGB Color.](https://dev.epicgames.com/community/api/documentation/image/195fe694-6008-4171-b871-d466c08d3dcc) |
| --- | --- |
| Light Function Atlas Format: 8 bits Gray Scale (Default) | Light Function Atlas Format: 8 bits RGB Color |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Colored light functions require the project setting <strong>Deferred Lighting Uses Light Function Atlas</strong> to be enabled. This setting is on by default when using the light function atlas.",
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

### Light Function Atlas on Translucent and Single Layer Water Materials

By default, the light function atlas is used for deferred lighting, [volumetric fog](https://dev.epicgames.com/documentation/unreal-engine/volumetric-fog-in-unreal-engine?application_version=5.8), and [Lumen global illumination and reflections](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.8). You can further increase the fidelity of your project with light functions by enabling them to support sampling on translucent and [single layer water](https://dev.epicgames.com/documentation/unreal-engine/single-layer-water-shading-model-in-unreal-engine?application_version=5.8) materials.

You can toggle on support for translucent and single layer water materials in the project settings under **Engine > Rendering** in the **Light Function Atlas** category with **Translucent Uses Light Function Atlas** and **Single Layer Water Uses Light Function Atlas**.

| ![Without Translucent Uses Light Function Atlas.](https://dev.epicgames.com/community/api/documentation/image/859d45f8-4854-46d1-99db-4b234780c484) | ![With Translucent Uses Light Function Atlas.](https://dev.epicgames.com/community/api/documentation/image/a680d4e9-e806-41b1-b8c1-c84326dbf64a) |
| --- | --- |
| Translucent Uses Light Function Atlas: Disabled | Translucent Uses Light Function Atlas: Enabled |

When **Translucent Uses Light Function Atlas** is enabled, any translucent material that has its **Lighting Mode** set to **Surface ForwardShading** can receive a light function on its surface. While light will cast onto the surface of a translucent material, the light function is only visible (in grayscale or color) on the surface when the material is set up to do so.

| ![Translucent material with lighting mode set to Surface TranslucencyVolume.](https://dev.epicgames.com/community/api/documentation/image/880fdaff-1826-404c-9e81-29222c329147) | ![Translucent material with lighting mode set to Surface ForwardShading.](https://dev.epicgames.com/community/api/documentation/image/155dca52-3604-49a6-b730-566aec3739ca) |
| --- | --- |
| Translucent Material with Lighting Mode set to “Surface TranslucencyVolume”. | Translucent Material with Lighting Mode set to “Surface ForwardShading”. |

When **Single Layer Water Uses Light Function Atlas** is enabled, a water body using a single layer water material will receive light functions cast from a light source. The [absorption coefficients](https://dev.epicgames.com/documentation/unreal-engine/single-layer-water-shading-model-in-unreal-engine?application_version=5.8) and [scattering coefficients](https://dev.epicgames.com/documentation/unreal-engine/single-layer-water-shading-model-in-unreal-engine?application_version=5.8) of the single layer water material affect the look of the light function below the water’s surface. These properties affect how light travels through the medium, with blue light scattering by default causing colors in the red spectrum to become muted.

| ![Custom water body without single layer water support for light function atlas.](https://dev.epicgames.com/community/api/documentation/image/4d6ebb97-6170-482c-8a2b-6c893a09afa5) | ![Custom water body with single layer water support for light function atlas.](https://dev.epicgames.com/community/api/documentation/image/d7eab947-7810-4190-a4e7-7a1a00dc7b9c) |
| --- | --- |
| Single Layer Water Uses Light Function Atlas: Disabled | Single Layer Water Uses Light Function Atlas: Enabled |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you’re using the default single layer water material with a water body, you can adjust the roughness to make the light function more or less visible.",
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

### Additional Light Function Atlas Notes

These are some additional notes and console variables you can use when working with the light function atlas:

- Light functions in the texture atlas will tile and fade out properly according to the parameters set up on the light component.
- An instanced light function material will use its own slot independently from the material it instances.
- For colored light functions, when the format is set to 8 Bits Gray Scale, an R8 texture format is used. When set otherwise, an R8G8B8 texture format is used.
- Useful console variables: `r.LightFunctionAtlas`: Use this to enable / disable the light function atlas and use legacy light functions. `r.LightFunctionAtlas.SlotResolution`: Sets the resolution at which a light function material is baked. You can see the resolution in the light function atlas visualization. `r.LightFunctionAtlas.Size`: Sets the size of the light function atlas. A value of 4 (4x4) means there will be maximum room for 16 light function materials baked into the atlas. You can see the atlas size in the light function atlas visualization.
