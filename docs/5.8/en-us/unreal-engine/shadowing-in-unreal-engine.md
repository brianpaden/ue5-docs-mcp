# Shadowing

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/shadowing-in-unreal-engine

> Application Version: 5.8

Shadows make objects feel grounded in the world. They give the viewer a sense of depth and space. Shadowing is supported by all available [types of lights](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) and determined by a light's mobility.

## Supported Shadowing Methods

The type of shadowing used by a light is determined by what its Mobility is set to: **Static**, **Stationary**, or **Movable**. Mobility is the primary guiding factor in whether a light should cast a precomputed shadow baked into a texture called a lightmap, a dynamic shadow generated in real-time, or one that uses a combination of precomputed and dynamic shadowing.

A Light's Mobility can be set independently of other lights in the Level, meaning that you can use any combination of mobilities to light the scene.

The following shadowing methods are available to use:

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Some require Project Settings to be enabled, or additional properties to be enabled on the Light to work.",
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

- Shadow Mapping The conventional shadowing method that renders geometry into shadow depth maps. It's used when the project's **Shadow Map Method** is set to **Shadow Maps**. This shadowing method works for all platforms that support dynamic shadowing, but it requires manual setup of shadowing distances and only culls per-component, causing poor performance with high polygon scenes. Also, it does not support [Nanite](https://dev.epicgames.com/documentation/unreal-engine/nanite-in-unreal-engine?application_version=5.8) geometry.
- [Virtual Shadow Maps](https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.8) This shadowing method renders geometry into virtualized shadow depth maps. It provides high quality shadows for next-gen projects with simplified setup, and it's the default for new projects. It has high culling efficiency when used with [Nanite](https://dev.epicgames.com/documentation/unreal-engine/nanite-in-unreal-engine?application_version=5.8) geometry.
- [Ray-traced Shadows](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) This method traces a set number of samples per pixel using [Hardware Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) with denoising algorithms to render high quality ray-traced shadows in real-time.
- [Distance Field Shadows](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8) This method uses signed distance fields per Static Mesh and is used by [Lumen Software Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.8) for dynamic soft area shadows.
- [Precomputed Shadows with Lightmass](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.8) This method uses lighting data from the scene to generate lightmap textures that are applied to Static geometry in the Level. Geometry requires additional setup with proper lightmap UVs. Precomputing lighting for the scene can vary depending on machine specifications, scene complexity, and other factors when determining how long a light build will take.
- [MegaLights](https://dev.epicgames.com/documentation/unreal-engine/megalights-in-unreal-engine?application_version=5.8) Renders many shadow-casting lights at a consistent, low cost. Lights that use MegaLights are shadowed with ray tracing or Virtual Shadow Maps, as set by the light's **MegaLights Shadow Method**, instead of the methods above.
- [Capsule Shadows](https://dev.epicgames.com/documentation/unreal-engine/capsule-shadows-in-unreal-engine?application_version=5.8) Very soft shadows for Skeletal Meshes, cast from a capsule representation of the character that's built from a Physics Asset.

## Static and Stationary Light Preview Shadowing

When editing a Light with its Mobility set to **Stationary** or **Static** the light is considered *un-built*. **Preview Shadowing** is enabled to give you an idea of what the shadows will look like when lighting is rebuilt, but they are not representative of the final, baked result.

To indicate what are actually preview shadows, shadows from these lights are shown in the Level Editor with the text **Preview**.

![Image](https://dev.epicgames.com/community/api/documentation/image/17ddbb51-c51f-4712-8288-e26bf74c3fb4)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Preview text over shadows is visible only while working in the Level Editor. If you launch your project in Play-In-Editor (PIE) or Standalone Game modes, no text will appear over unbuilt shadows.",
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

To resolve any preview shadows, you will need to build lighting. Use the Main Menu to select **Build > Build All Levels** to kick off a lighting build.

|   |   |
| --- | --- |
| ![built scene shadows](https://dev.epicgames.com/community/api/documentation/image/ca888a75-4b38-48ea-a6be-42eb3e3fefaf) | ![preview shadows](https://dev.epicgames.com/community/api/documentation/image/81d596fa-ea1c-48ad-af18-f7ab92798727) |
| Built Scene Shadows | Preview Shadows |

Preview shadows can be disabled while working in the Editor by unchecking the **Preview Shadows Indicator** under the Level Viewport **Show > Visualize** menu.

## Configuring Shadowing Properties of Lights

The following properties can be found on the available [Types of Lights](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8).

The properties are accessible through the Level's **Details** panel when a Light is selected.

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| ![directional light properties](https://dev.epicgames.com/community/api/documentation/image/4d74f3bc-5841-4405-9960-8293c77ef7f9) | ![sky light properties](https://dev.epicgames.com/community/api/documentation/image/f9f469ba-3aca-4592-99e6-41bf5610b0f8) | ![point light properties](https://dev.epicgames.com/community/api/documentation/image/3b9f0091-f128-4f9b-804f-271c709ff105) | ![spot light properties](https://dev.epicgames.com/community/api/documentation/image/0053d8d4-de3b-45d5-a0c4-dc3e21ec2359) | ![rect light properties](https://dev.epicgames.com/community/api/documentation/image/66c9719d-d289-483f-93e8-57d35b1ff41d) |
| Directional Light | Sky Light | Point Light | Spot Light | Rect Light |

*Click images for full size.*

### Source Angle, Radius, Height and Width

Each type of light has an option to set the angle, radius, or height and width of its light source to control the size and shape of the shadows it casts. Larger angles, radii, heights, and widths soften shadows for objects the light affects.

In the examples below, the left Spot Light has no source radius specified and produces sharp shadows. The right Spot Light has a moderate source radius specified, which softens the shadows of that light depending on the distance of the objects from it.

![source radius example](https://dev.epicgames.com/community/api/documentation/image/e05eaec0-dc1a-498b-9b0a-c513aefc3e49)

When looking at the Spot Lights in the Level Editor viewport, you can see the Source Radius of the light is represented by the yellow sphere on the Spot Light on the right side.

![source radius editor example](https://dev.epicgames.com/community/api/documentation/image/ca4f4ed2-f7b5-4964-a7a7-d0475c407353)

Point, Spot, and Rect Lights all have a visible source size that updates in real-time while being edited.

![point, spot, rect light source sizes](https://dev.epicgames.com/community/api/documentation/image/23dd38cb-9d73-4da1-ac84-e44d8b20d4a1)

Point Lights and Spot Lights have an additional option to control length of the Source Radius with the **Source Length** property, making it possible to create cylindrical light shapes like a tube light.

![point and spot light source length](https://dev.epicgames.com/community/api/documentation/image/40205f11-323d-4b90-910b-fc53d189c2ac)

### Attenuation Radius

The **Attenuation Radius** of Point, Spot, and Rect Lights enable you to set a bounding area that this light will affect. While this is not physically accurate, it is important to clamp the bounds of dynamic shadowing-casting lights for performance.

In the examples below, the left Spot Light has a smaller attenuation radius than the one on the right. Notice how the light only affects the area within the farthest point of its radius.

![light attenuation radius example](https://dev.epicgames.com/community/api/documentation/image/b1071c9d-a20e-4c13-aa5d-001e268076b6)

When the lights are selected, you can see how the distance of the attenuation radius affects the objects within its area and doesn't shadow objects outside of its reach.

![light attenuation radius editor view](https://dev.epicgames.com/community/api/documentation/image/3d9f8ef1-db79-4c2c-bd8c-e0f8de582f76)

### Casting Shadows

**Cast Shadows** controls whether the selected light should contribute shadows to the scene.

![shadow casting on and off](https://dev.epicgames.com/community/api/documentation/image/12fe6fc0-7e88-441c-86c2-914b0f45774b)

*Left, shadow casting enabled; Right, shadow casting disabled.*

### Volumetric Shadowing

The **Volumetric Scattering Intensity** scales the fog intensity and light color when enabled. It enables a light to contribute more to fog without having to directly increase its intensity.

Lights contribute to [Volumetric Fog](https://dev.epicgames.com/documentation/unreal-engine/volumetric-fog-in-unreal-engine?application_version=5.8) when enabled for the scene.

You can control the contribution of individual lights to Volumetric Fog with **Volumetric Scattering Intensity**. Volumetric shadows are enabled by default on Directional Lights and Sky Lights, and disabled on Point, Spot, and Rect Lights. You can change this with **Cast Volumetric Shadow** in the advanced section of the light's **Light** category.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104743,
  "caption_left": "Volumetric Shadow: Disabled (default)",
  "image_right_id": 27104744,
  "caption_right": "Volumetric Shadow: Enabled",
  "image_left": {
    "id": 27104743,
    "file_name": "volumetric-shadow-off.png",
    "file_size": 1633305,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:36:52.499+00:00",
    "height": 722,
    "width": 1011,
    "storage_key": "efc50f8a-3f1a-45fd-adab-e2141312c861",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104744,
    "file_name": "volumetric-shadow-on.png",
    "file_size": 1622678,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:36:52.574+00:00",
    "height": 722,
    "width": 1011,
    "storage_key": "0c1b5718-a653-470e-b772-e95349d5b2b7",
    "context": "documentation"
  },
  "image_left_storage_key": "efc50f8a-3f1a-45fd-adab-e2141312c861",
  "image_right_storage_key": "0c1b5718-a653-470e-b772-e95349d5b2b7",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

### Global Illumination Indirect Lighting

[Global Illumination](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.8) provides indirect lighting for a scene from light that hits a surface and bounces within a space. It provides fill lighting and soft area shadowing for surfaces to ground objects within the space. Unreal Engine supports indirect lighting with precomputed baked global illumination from Lightmass, and dynamically with [Lumen](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.8) and [Screen Space Global Illumination](building-virtual-worlds/lighting-and-shadows/global-illumination/screen-space-global-illumination).

The Mobility of a light determines which method a light should contribute to (in some cases).

![lumen-global-illumination example scene](https://dev.epicgames.com/community/api/documentation/image/5c24534c-8fae-4325-9398-6e70bb055754)

*Scene showing real-time indirect lighting with Lumen dynamic global illumination.*

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Some dynamic global illumination methods are not able to be combined with precomputed ones, such as Lumen with baked global illumination. However can work together, such as using <a data-document-id=\"4987128\" href=\"https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8\">Hardware Ray Tracing</a> with baked global illumination.",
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

### Shadow Bias

When using conventional shadow maps, the shadow maps generated to shadow assets in the Level are set per-light to maintain a balance between performance and shadowing quality. Shadow maps have some limitations, such as faceting on curved geometric surfaces or self-shadowing artifacts, that can be adjusted using **Shadow Biasing** properties found on lights.

Shadow bias is a per-light set of properties that help improve accuracy of self-shadowing and contact hardening from a light source. Biasing settings are useful for finding a trade-off between accuracy in one area while reducing self-shadowing artifacts in another.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "These biasing settings apply only to conventional shadow maps. Lights that use Virtual Shadow Maps don't use them.",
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
  "image_left_id": 27104745,
  "caption_left": "Default Shadow Bias Settings",
  "image_right_id": 27104746,
  "caption_right": "Adjusted Shadow Bias Settings",
  "image_left": {
    "id": 27104745,
    "file_name": "shadow-bias-default.png",
    "file_size": 1508432,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:36:52.640+00:00",
    "height": 839,
    "width": 897,
    "storage_key": "e5d0d226-619d-41a7-b3cf-a9492fa356f3",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104746,
    "file_name": "shadow-bias-adjusted.png",
    "file_size": 1510595,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:36:52.704+00:00",
    "height": 839,
    "width": 897,
    "storage_key": "590b518c-b322-4781-b0fd-6b70f1c5c6cc",
    "context": "documentation"
  },
  "image_left_storage_key": "e5d0d226-619d-41a7-b3cf-a9492fa356f3",
  "image_right_storage_key": "590b518c-b322-4781-b0fd-6b70f1c5c6cc",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

For more information, see [Movable Lights](https://dev.epicgames.com/documentation/unreal-engine/movable-light-mobility-in-unreal-engine?application_version=5.8).

### Contact Shadows

[Contact Shadows](https://dev.epicgames.com/documentation/unreal-engine/contact-shadows-in-unreal-engine?application_version=5.8) are a per-light additive feature to use on top of other shadowing methods employed by lights. It is a screen space effect that draws rays from a pixel's position toward the light source through the scene's depth buffer. Thus, it helps improve contact hardening and accuracy of shadows in some cases, but is limited by what is visible within the current camera view.

Use **Contact Shadow Length** property to define their length whereby a value of 1 is equal to the entire screen, 0.5 is half the screen, and 0 is disabled. If **Contact Shadow Length In World Space Units** is enabled, the length is in world units instead. Lower values produce less noise and may appear more accurate depending on the scene.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104747,
  "caption_left": "Contact Shadows Disabled",
  "image_right_id": 27104748,
  "caption_right": "Contact Shadows Enabled",
  "image_left": {
    "id": 27104747,
    "file_name": "contact-shadows-off.png",
    "file_size": 1923156,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:36:52.791+00:00",
    "height": 762,
    "width": 1197,
    "storage_key": "1cb190a3-bf1b-4f1f-9b3a-779375016ac1",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104748,
    "file_name": "contact-shadows-on.png",
    "file_size": 1936877,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:36:52.860+00:00",
    "height": 762,
    "width": 1197,
    "storage_key": "f4a97d72-8982-4e98-ac58-82583d9600f4",
    "context": "documentation"
  },
  "image_left_storage_key": "1cb190a3-bf1b-4f1f-9b3a-779375016ac1",
  "image_right_storage_key": "f4a97d72-8982-4e98-ac58-82583d9600f4",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

### Lightmass Settings

The **Lightmass** settings on a light affect precomputed lighting when the [Light Mobility](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) is set to **Static** or **Stationary** and a lighting build has been completed.

These settings control the baked softness of the shadow with [Source Angle](https://dev.epicgames.com/documentation/unreal-engine/shadowing-in-unreal-engine?application_version=5.8#source-angle-radius-height-and-width) for Directional Lights, how much this light's saturation affects indirect lighting, and the fall off of shadow penumbras with a shadow exponent.

### Shadowing with Materials and Textures

Lights can use [Light Functions](https://dev.epicgames.com/documentation/unreal-engine/using-light-functions-in-unreal-engine?application_version=5.8) and [IES Light Profiles](https://dev.epicgames.com/documentation/unreal-engine/using-ies-light-profiles-in-unreal-engine?application_version=5.8) to further define aspects of lights and their shadows.

**Light Functions** are a Material type that can be applied to non-lightmapped lights, like **Movable Lights** and the direct lighting of **Stationary Lights** to filter a light's intensity, but not its color. It can also be used to apply an animated texture to the light source. For example, simulating moving cloud shadows from a Directional Light.

![light function on a spot light](https://dev.epicgames.com/community/api/documentation/image/a49d69fa-d781-4fe1-9869-3f7bf0e7d31d)

**IES Light Profiles** are textures which describe a light's distribution from a light source using real-world measured data. They are a lighting industry standard method of diagramming the brightness and fall off of lights as it exists in a particular light fixture.

![ies profile examples](https://dev.epicgames.com/community/api/documentation/image/4643034d-98d5-422a-85f4-8a4c8ed1598a)

### Distance Field Shadowing

[Mesh Distance Fields](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8) have a variety of uses from shadowing to creating interactive materials and dynamic indirect lighting and reflections with [Lumen](https://dev.epicgames.com/documentation/unreal-engine/lumen-global-illumination-and-reflections-in-unreal-engine?application_version=5.8).

A mesh distance field representation of a Static Mesh is used to produce soft shadowing from a **Movable** light source when the **Distance Field Shadows** property is enabled.

This method of shadowing is similar to other methods, like [Hardware Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) and [Virtual Shadow Maps](https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.8) where the [Source Angle, Radius, or Size](https://dev.epicgames.com/documentation/unreal-engine/shadowing-in-unreal-engine?application_version=5.8#source-angle-radius-height-and-width) control penumbra of shadow.

![shadow maps versus distance field shadows](https://dev.epicgames.com/community/api/documentation/image/cd4f08f7-4f4e-43c4-9645-327e17971695)

*Left, shadows maps; Right, shadows from mesh distance fields.*

### Directional Light

[Directional Lights](https://dev.epicgames.com/documentation/unreal-engine/directional-lights-in-unreal-engine?application_version=5.8)

contain unique settings relevant to this light source to simulate large world lighting.

#### Cloud and Atmosphere Shadowing

In the Light's **Atmosphere and Clouds** section, there are settings and properties that affect how this light source will interact with [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8) and [Volumetric Clouds](https://dev.epicgames.com/documentation/unreal-engine/volumetric-cloud-component-in-unreal-engine?application_version=5.8), such as having the sun affect the atmosphere and clouds, casting shadows from or onto clouds, and shadow quality, to name a few.

![cloud and atmosphere shadowing](https://dev.epicgames.com/community/api/documentation/image/71668fbb-26da-44cd-abb9-0a4a4a45fb0e)

#### Cascaded Shadow Maps

Cascaded Shadow Maps split the camera view frustum into different cascades (or shadow levels of detail) for whole scene dynamic shadowing. This optimizes shadows over larger distances to provide quality where it's needed: higher quality closer to the camera position, lower quality farther away from the camera position.

The settings found under the **Cascaded Shadow Maps** section specify the number of cascades to use, their maximum distance, where to distribute quality, and where the transition between each cascade should be.

Cascaded shadow maps are only used when the project's **Shadow Map Method** is set to **Shadow Maps**. With Virtual Shadow Maps, the Directional Light doesn't render cascades.

[Video: V_wLFiHL](https://dev.epicgames.com/community/api/cms/videos/V_wLFiHL/embed.html)

Cascaded shadow maps have a maximum distance you specify. But when you need shadowing on larger objects beyond this, you can use the **Far Shadow Cascades** to enable shadowing at farther distances. However, the one difference here is that you have to enable specified assets that you want to have shadowing at this distance. You can do this by selecting an Actor in the Level and enabling **Far Shadow** on that asset.

![directional light far shadow enabled (left) versus disabled (right)](https://dev.epicgames.com/community/api/documentation/image/23b3d1e7-89ce-4c25-b2e8-c846c0939d2d)

## Shadow Performance and Optimization Options

Performance of shadows can largely depend on the [shadowing method being employed](https://dev.epicgames.com/documentation/unreal-engine/shadowing-in-unreal-engine?application_version=5.8#supported-shadowing-methods) for your project.

The properties mentioned in this section are starting points for optimizing lighting within a scene, especially for dynamic lights where some methods of shadowing are more expensive, like the default shadow mapping.

- **Attenuation Radius** for Point, Spot, and Rect Lights is important to control not only where light is within the scene but to limit the number of objects that have to be shadowed, which can make them expensive for some shadowing methods, especially the default shadow mapping method.
- Disabling **Cast Shadows** on dynamic lights can improve performance if the shadows are not contributing a lot to the scene, the light affects a lot of objects with a large attenuation radius, or assets have a lot of geometric detail. This mostly affects methods lit using traditional shadow mapping, but it's important to consider any dynamic light to reduce frame cost.
- Setting a **Max Draw Distance** on a light will limit its dynamic shadowing contribution up to that point. For scenes where you have a lot of small to medium-sized lights affecting an area, this can help reduce frame cost. Using **Max Distance Fade Range** in addition to the max draw distance will fade that light out over time so that it doesn't abruptly appear and disappear.
- The Shadow Map shadowing method is a product of balancing quality with performance. Sometimes, you want to trade performance for a bit of quality. The **Shadow Resolution Scale** property, in the advanced section of the light's **Light** category, enables you to scale the shadow map resolution of the selected light to trade quality for performance. It doesn't affect Virtual Shadow Maps.
- When using [Hardware Ray Tracing Shadows](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) you can adjust the **Samples Per Pixel** property under the **Ray Tracing** section to apply more samples to the light's ray-traced shadows. Fewer samples reduce quality and improve performance, while more samples improve quality (to a point with the denoising algorithm) but cost more.
