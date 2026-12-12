# Sky Lights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-lights-in-unreal-engine

> Application Version: 5.8

The Sky Light captures the distant parts of your level and applies that to the scene as a light. That means the sky's appearance and its lighting/reflections will match, even if your sky is
coming from the atmosphere, or layered clouds on top of a skybox, or distant mountains. You can also manually specify a cubemap to use. To light and preview a scene with an HDR image, see [HDRI Backdrop Visualization Tool](https://dev.epicgames.com/documentation/unreal-engine/hdri-backdrop-visualization-tool-in-unreal-engine?application_version=5.8).

## Scene Capture

The Sky Light will only capture the scene under certain circumstances:

- For **Static Sky Lights**, updates automatically happen when building lighting.
- For **Stationary** or **Movable Sky Lights**, updates happen once on load and only updates further when **Recapture** is called unless the [Real Time Capture](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8) feature is enabled. Both are accessible via the **Details** panel, and you can call the **Recapture Sky** Blueprint node in-game. Changing any Sky Light property in the editor also recaptures it. ![Image](https://dev.epicgames.com/community/api/documentation/image/659e83c5-af32-49a8-b594-b6677fa95f95) *Details panel Sky Light Recapture button*

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you change the texture that the skybox is using, it will not automatically know to update. You'll be required to use one of the methods above for it to update.",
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

A Sky Light should be used instead of the Ambient Cubemap to represent the sky's light because Sky Lights support local shadowing, which prevents indoor areas from getting lit by the sky.

## Mobility

Similarly to other [Light Types](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8), the Sky Light can be set to one of the following **Mobilities**:

![Image](https://dev.epicgames.com/community/api/documentation/image/17be716e-1323-44d0-8c8b-512d72f37593)

| Mobility | Description |
| --- | --- |
| **Static** | Lighting cannot be changed while in game. This is the fastest method for rendering and allows for baked lighting. |
| **Stationary** | When lighting is built, shadowing and light bounces will only be captured from static geometry. All other lighting will be dynamic. This setting also allows for the light to change color, intensity, and the cubemap in-game, but it does not move and allows for partially baked lighting. |
| **Movable** | Lighting can be moved and changed in-game as needed. |

## Static Sky Light

A Sky Light set to **Static** will be baked completely into the lightmap for static objects in the level and therefore costs nothing. When edits are made to the light's properties, the changes will not be visible
until lighting has been rebuilt for the level.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When using a Static Sky Light, only Actors and Lights in the level that have their mobility set to <strong>Static</strong> or <strong>Stationary</strong> will be captured and used for lighting. Furthermore, only the emissive contribution\nof Materials can be captured with a Static Sky Light in order to avoid a feedback loop. For this reason, make sure any skybox has a Material that is set to <strong>Unlit</strong>. If your project supports ray tracing or mesh distance fields, a Static Sky Light is still captured at runtime, because Lumen and ray tracing effects use it.",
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

### Stationary Skylight

A Sky Light with **Stationary Mobility** gets baked shadowing from **Lightmass**. Once you place a Stationary Sky Light in your level, you have to rebuild lighting once to get the baked shadowing. You can then change the sky light as much as you want without rebuilding. The Sky Light shadowing that **Lightmass** bakes stores directional occlusion information in what is called a [Bent Normal](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8). Stationary Sky Lights require **Support Stationary Skylight** to be enabled in the Project Settings, which it is by default.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Only components and lights with <strong>Static</strong> or <strong>Stationary Mobility</strong> will be captured and used for lighting with a Stationary Sky Light.",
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

Like all types of **Stationary Lights**, the color of the direct lighting can be changed at runtime through **Blueprint** or **Sequencer**. However the indirect lighting is baked into the lightmap and cannot be modified at runtime. The amount of indirect lighting can be controlled by **Indirect Lighting Intensity**.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104161,
  "caption_left": "Direct Lighting Only",
  "image_right_id": 27104162,
  "caption_right": "Direct Lighting and Diffuse GI computed for a Stationary Sky Light",
  "image_left": {
    "id": 27104161,
    "file_name": "0Original.jpg",
    "file_size": 561351,
    "content_type": "image/jpeg",
    "created_at": "2026-11-09T23:03:05.826+00:00",
    "height": 929,
    "width": 1367,
    "storage_key": "a84480dd-a3af-4e51-9336-f1b0c982c12b",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104162,
    "file_name": "0SkyLightGI.jpg",
    "file_size": 568928,
    "content_type": "image/jpeg",
    "created_at": "2026-11-09T23:03:05.899+00:00",
    "height": 929,
    "width": 1367,
    "storage_key": "bd699b32-a7a5-4af0-adfa-b02406fbe0e0",
    "context": "documentation"
  },
  "image_left_storage_key": "a84480dd-a3af-4e51-9336-f1b0c982c12b",
  "image_right_storage_key": "bd699b32-a7a5-4af0-adfa-b02406fbe0e0",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

### Movable Sky Light

A Sky Light set to **Movable** does not use any form of precomputation. It captures components and lights of any mobility when setup to capture the scene.

#### Distance Field Ambient Occlusion

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This feature requires that <a data-document-id=\"4987116\" href=\"https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8\">Mesh Distance Fields</a> be enabled in the project settings.",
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

Shadowing for a Movable Sky Light is provided by [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) from Signed Distance Field Volumes
that are generated around each rigid object. Distance Field Ambient Occlusion supports dynamic scene changes where the rigid meshes can be moved or hidden, and it will affect the occlusion. Its settings are in the Sky Light's **Distance Field Ambient Occlusion** category. Most of them are only editable when the Sky Light is Movable and **Cast Shadows** is enabled. When Lumen Global Illumination is enabled, Lumen computes the sky light's occlusion itself and Distance Field Ambient Occlusion isn't used.

![Image](https://dev.epicgames.com/community/api/documentation/image/7c7ed8f0-ecce-44d0-830b-e84f60e392e2)

*Click image for full size.*

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Check out the <a data-document-id=\"4987167\" href=\"https://dev.epicgames.com/documentation/unreal-engine/using-distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8\">How to use Distance Field Ambient Occlusion</a> page for more information and examples.",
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

## Precomputed (Static or Stationary) Sky Light

When using baked lighting with a Static or Stationary Sky Light, the lighting and shadowing data will be stored in lightmaps. Baked lighting requires **Allow Static Lighting** to be enabled in the Project Settings. The sections below discuss some of these features supported by
[Lightmass](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.8).

### Improved Static Sky Light Directionality

Prior to Unreal Engine 4.18, Static Sky Lights used to be represented by Lightmass with a 3rd Order Spherical Harmonic which didn't capture the detail that could be present in a sunrise or sunset.
A filtered cubemap is used now which results in a higher resolution by default. Lightmass will also select the appropriate mip of the cubemap texture based on the size of the Final Gather rays to avoid any aliasing.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To see an example of this type of interaction, go to <strong>Engine Content</strong> &gt; <strong>MapTemplates</strong> &gt; <strong>Sky</strong> and select <strong>SunsetAmbientCubemap</strong> as it will show a great example.",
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
  "image_left_id": 27104163,
  "caption_left": "Third Order Spherical Harmonic | (Before)",
  "image_right_id": 27104164,
  "caption_right": "Filtered Cubemap | (After)",
  "image_left": {
    "id": 27104163,
    "file_name": "SkyLight_2.png",
    "file_size": 749048,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:03:05.965+00:00",
    "height": 605,
    "width": 1121,
    "storage_key": "55228c85-dcd8-4d1d-abc1-3d11d72dedb9",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104164,
    "file_name": "SkyLight_1.png",
    "file_size": 725258,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:03:06.049+00:00",
    "height": 605,
    "width": 1121,
    "storage_key": "d9c3a246-d8ed-4711-87e1-4a6019d89eed",
    "context": "documentation"
  },
  "image_left_storage_key": "55228c85-dcd8-4d1d-abc1-3d11d72dedb9",
  "image_right_storage_key": "d9c3a246-d8ed-4711-87e1-4a6019d89eed",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

The biggest difference can be seen in heavily occluded scenes with a Sky Light cubemap that has a lot of brightness and color variations.

#### Camera Obscura

With the improved directionality of Static Sky Lights, it is now possible to recreate a pinhole camera effect ([Camera Obscura](https://en.wikipedia.org/wiki/Camera_obscura)) with a small enough opening.
The smaller the opening, the more directional sky lighting will become.

|   |   |
| --- | --- |
| [REGION:lightbox] [/REGION] | [REGION:lightbox] [/REGION] |
| Sky Light Source Cubemap | Resulting Light Build |
| *Click image for full size.* | *Click image for full size.* |

### Bent Normal for Stationary Sky Lights

For Stationary Sky Lights, static and stationary lighting is baked separately from movable using Lightmass to store directional information in what is called a **Bent Normal**. This is
the direction from the texel to the most un-occluded source of ambient light. Areas that are mostly occluded use this direction for sky lighting instead of the surface normal, which improves quality in cracks.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104165,
  "caption_left": "Static Sky Light Ambient Occlusion Only",
  "image_right_id": 27104166,
  "caption_right": "Stationary Sky Light with Bent Normal",
  "image_left": {
    "id": 27104165,
    "file_name": "1SkyLightAOOnly.png",
    "file_size": 1142710,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:03:06.118+00:00",
    "height": 1000,
    "width": 1346,
    "storage_key": "d3a0420c-7cb3-4e12-a716-59d49d7bd4ed",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104166,
    "file_name": "1SkyLightBentNormal.png",
    "file_size": 1108068,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:03:06.192+00:00",
    "height": 1000,
    "width": 1346,
    "storage_key": "764d0f9b-ed4d-42a7-9a12-ca40620a32ea",
    "context": "documentation"
  },
  "image_left_storage_key": "d3a0420c-7cb3-4e12-a716-59d49d7bd4ed",
  "image_right_storage_key": "764d0f9b-ed4d-42a7-9a12-ca40620a32ea",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

*The first image shows Sky Light with Ambient Occlusion only. The second image shows Sky Light with Bent Normal occlusion. Notice how surfaces in cracks 'agree' on where the lighting is coming from.*

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For additional information visit the <a data-document-id=\"3226769\" href=\"https://dev.epicgames.com/documentation/unreal-engine/bent-normal-maps-in-unreal-engine?application_version=5.8\">Bent Normal Map</a> page.",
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

### Multiple Light Bounces

Multiple bounces of indirect light from Sky Lights is supported by adjusting the **Num Sky Lighting Bounces** setting in **World Settings** > **Lightmass**.

![Image](https://dev.epicgames.com/community/api/documentation/image/fe621f77-99ee-459c-bf3e-2ff9aa253ae6)

*Setting for the number of sky light bounces to use.*

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104167,
  "caption_left": "Number of Bounces: 1",
  "image_right_id": 27104168,
  "caption_right": "Number of Bounces: 10",
  "image_left": {
    "id": 27104167,
    "file_name": "SkyLight_4.png",
    "file_size": 697189,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:03:06.282+00:00",
    "height": 635,
    "width": 1089,
    "storage_key": "10711dab-1b72-49eb-8f8d-8a358e0218fd",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104168,
    "file_name": "SkyLight_3.png",
    "file_size": 775906,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:03:06.351+00:00",
    "height": 635,
    "width": 1089,
    "storage_key": "0812f1b1-5c64-42fd-89c2-886d3c667973",
    "context": "documentation"
  },
  "image_left_storage_key": "10711dab-1b72-49eb-8f8d-8a358e0218fd",
  "image_right_storage_key": "0812f1b1-5c64-42fd-89c2-886d3c667973",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

For multiple Sky Light bounces to be noticeable, your Materials need to have a high diffuse value in most cases. For example, with a diffuse value of .18 (18% grey), the second sky light bounce will only contribute
18^3 = 0.006 of the light's emitted energy, which is very subtle. With a diffuse value of 0.5, the second skylight bounce will contribute 0.125 of the light's emitted energy and be noticeable.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Each added bounce increases non-distributed build times, so use with care when not using <a data-document-id=\"4987158\" href=\"https://dev.epicgames.com/documentation/unreal-engine/unreal-swarm-in-unreal-engine?application_version=5.8\">Swarm distribution</a>.",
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

## Real Time Capture

The **Real Time Capture** mode provides dynamic and specular environment lighting, making possible dynamic time-of-day simulations with real-time reflections on scene elements.

[Video: 1_a3xqemsc](https://dev.epicgames.com/community/api/cms/videos/1_a3xqemsc/embed.html)

This mode is available when the Sky Light's mobility is set to Stationary or Movable and when **Real Time Capture** is enabled from the Sky Light component **Details** panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/bf062531-2151-4c85-86f0-21c05da9d1d8)

This mode supports the following components for captured reflections and shadowing:

- [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8)
- [Volumetric Clouds](https://dev.epicgames.com/documentation/unreal-engine/volumetric-cloud-component-in-unreal-engine?application_version=5.8)
- [Exponential Height Fog](https://dev.epicgames.com/documentation/unreal-engine/exponential-height-fog-in-unreal-engine?application_version=5.8)
- Sky Dome Meshes with an unlit material tagged as **IsSky**

These are some additional things to keep in mind when using this mode:

- Volumetric Fog is not supported.
- Requires a **Sky Atmosphere** component, a **Volumetric Cloud** component, or a mesh with a material tagged as **IsSky** in the scene. Otherwise the sky lighting is black.
- It's possible to render meshes only in real time capture mode by disabling them from rendering in the main view.
- It's possible to have a different sky dome mesh for the main view as compared to the reflection of the real time capture when enabling **Visible in Real Time Sky Captures** on individual actors.
- Real Time Capture mode allows for ambient shadowing from Volumetric Clouds to be cast onto the world when **Cloud Ambient Occlusion** is enabled.
- Real Time Capture mode is faster and more efficient than the **Recapture Sky** Blueprint node because all the computations stay on the GPU without any use of CPU processing that can cause pauses, or slowdowns in gameplay.
- If you are using the volumetric clouds, performance can vary a lot depending on the complexity of the cloud material you're using. You can control the performance tradeoff—while respecting visuals in your scene—by adjusting the Volumetric Cloud component's **Reflection Sample Count Scale** and **Shadow Reflection Sample Count Scale** values.

### Reflection Quality

The quality of reflections captured by the Sky Light is set by the property **Cubemap Resolution**. It uses power of two values (such as, 64, 128, 256, and so on) to specify a texture resolution for the captured scene.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Keep in mind that higher resolution values increase quality at the cost of performance. The specified value is applied to the highest cubemap mip (a texture's level of detail).",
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
  "type": "include",
  "excerpt_id": 2981,
  "excerpt_assignment_id": 4464,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see decreased (64), default (128), and increased (256) skylight cubemap resolutions being used.",
      "images": [
        {
          "image_id": 27102936,
          "storage_key": "9aa15077-fcd0-4fd6-a154-58292e3fd6c3",
          "context": "documentation",
          "image": {
            "id": 27102936,
            "file_name": "SL_CuebmapQuality_64.png",
            "file_size": 563910,
            "content_type": "image/png",
            "created_at": "2026-11-09T21:56:43.771+00:00",
            "height": 542,
            "width": 1000,
            "storage_key": "9aa15077-fcd0-4fd6-a154-58292e3fd6c3",
            "context": "documentation"
          }
        },
        {
          "image_id": 27102937,
          "storage_key": "06239a7d-2d7a-4f36-9a8c-0d76ec3a0084",
          "context": "documentation",
          "image": {
            "id": 27102937,
            "file_name": "SL_CuebmapQuality_128.png",
            "file_size": 598923,
            "content_type": "image/png",
            "created_at": "2026-11-09T21:56:44.030+00:00",
            "height": 542,
            "width": 1000,
            "storage_key": "06239a7d-2d7a-4f36-9a8c-0d76ec3a0084",
            "context": "documentation"
          }
        },
        {
          "image_id": 27102938,
          "storage_key": "fa3d0da3-2890-4e5f-b5af-bc298f2a8385",
          "context": "documentation",
          "image": {
            "id": 27102938,
            "file_name": "SL_CuebmapQuality_256.png",
            "file_size": 598294,
            "content_type": "image/png",
            "created_at": "2026-11-09T21:56:44.142+00:00",
            "height": 542,
            "width": 1000,
            "storage_key": "fa3d0da3-2890-4e5f-b5af-bc298f2a8385",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "Jgvq",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Note that <a data-document-id=\"4987174\" href=\"https://dev.epicgames.com/documentation/unreal-engine/screen-space-reflections-in-unreal-engine?application_version=5.8\">Screen Space Reflections</a> (SSR) has been disabled in these shots. Reflections are only the result of the Sky Light.",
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

### Time Slicing Optimization

Real Time Capture mode utilizes a performance optimization called **Time Slicing** to distribute the captured scene over several frames rather than performing a full scene process every frame. This optimization reduces the per frame cost that would make a full process real time capture every frame too expensive for use on some platforms.

Distributing a single frame's capture over multiple frames has the benefit of keeping real time skylight capture within an affordable budget for your project, because time slicing is only as expensive as its most costly frame. It also means you can look for opportunities to push quality in other areas, such as the quality of the sky or clouds, because you have a little bit of room in the frame budget.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Time slicing is enabled by default, but can be set using the console variable <code>r.SkyLight.RealTimeReflectionCapture.TimeSlice</code>.",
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

## Shadowing from Movable Objects

Soft shadowing from movable objects onto the environment can be achieved using [Capsule Shadows](https://dev.epicgames.com/documentation/unreal-engine/capsule-shadows-in-unreal-engine?application_version=5.8) for Skeletal Meshes or
[Distance Field Indirect Shadowing](https://dev.epicgames.com/documentation/unreal-engine/using-distance-field-indirect-shadows-in-unreal-engine?application_version=5.8) for rigid meshes. These require a separate setup to work properly.

## Properties

Most Sky Light properties are in the **Light** category, which mixes settings specific to Sky Lights with settings common to all lights. The table below lists those two groups separately, followed by the **Atmosphere and Cloud**, **Distance Field Ambient Occlusion**, and **Ray Tracing** categories. These can be accessed from the Actor **Details** panel. Sky Light properties are specific to Sky Light Actors, while Light properties are common to all Light Actors. Certain properties are only accessible by expanding the Advanced section, indicated in the table below.

![Image](https://dev.epicgames.com/community/api/documentation/image/ce2e5352-1bb1-4197-a13b-be3b13bd50e9)

| Property | Description |
| --- | --- |
| Sky Light |   |
| **Real Time Capture** | When enabled, the sky will be captured and convolved to achieve dynamic diffuse and specular lighting. SkyAtmosphere, VolumetricCloud Components as well as sky domes with Sky materials are taken into account. Only available on Stationary and Movable Sky Lights. |
| **Source Type** | Whether to capture the distant scene and use it as the light source or to use the specified cubemap. When capturing the scene, anything further than Sky Distance Threshold from the Sky Light position will be included: **SLS Captured Scene**: Construct the sky light from the captured scene. Anything further than Sky Distance Threshold from the sky light position will be included. **SLS Specified Cubemap**: Construct the sky light from the specified cubemap. You can't change **Source Type** while **Real Time Capture** is enabled. |
| **Cubemap** | Specify the Cubemap to use for sky lighting if Source Type is set to SLS Specified Cubemap. |
| **Source Cubemap Angle** | The angle to rotate the source cubemap when Source Type is set to SLS Specified Cubemap. |
| **Cubemap Resolution** | Maximum resolution for the very top processed cubemap MIP. The value is rounded up to a power of 2. |
| **Sky Distance Threshold** | Distance from the Sky Light at which any geometry should be treated as part of the sky (also used by Reflection Captures). |
| **Capture Emissive Only** | Only capture emissive Materials. Skips all lighting making the capture cheaper. Advanced. |
| **Lower Hemisphere Is Solid Color** | Whether all lighting from the lower hemisphere should be set to **Lower Hemisphere Color**. Enabling this is accurate when the ground blocks the sky. Disabling it can approximate bounce lighting from the ground. Advanced. |
| **Lower Hemisphere Color** | Use the color picker to select the color for the lower hemisphere. Requires **Lower Hemisphere Is Solid Color**. Advanced. |
| Light |   |
| **Intensity Scale** | The total energy that the light emits. When **Real Time Capture** is enabled and **Source Type** is **SLS Specified Cubemap**, this property is labeled **Intensity** and is in cd/m². |
| **Light Color** | Filter color of the light. Note that this can change the light's effective intensity. |
| **Affects World** | Whether the light can affect the world, or whether it is disabled. |
| **Cast Shadows** | Whether the light should cast any shadows. |
| **Indirect Lighting Intensity** | Scales the indirect lighting contribution from this light. A value of 0 disables any global illumination (GI) from this light. |
| **Volumetric Scattering Intensity** | Intensity of the volumetric scattering from this light. This scales Intensity and Light Color. |
| **Casts Static Shadows** | Whether the light should cast shadows from static objects. Also, requires Cast Shadows to be set to True. Advanced. |
| **Casts Dynamic Shadows** | Whether the light should cast shadows from dynamic objects. Also, requires Cast Shadows to be set to True. Advanced. |
| **Affect Translucent Lighting** | Whether the light affects translucency or not. Disabling this can save GPU time when there are many small lights. Advanced. |
| **Transmission** | Whether light from the skylight transmits through surfaces with subsurface scattering profiles. Requires the light to be movable. Advanced. |
| **Cast Volumetric Shadow** | Whether the light shadows Volumetric Fog. Advanced. |
| **Cast Deep Shadow** | Whether the light should cast high quality hair-strands self shadowing. When this option is enabled, an extra GPU cost is applied to this light. Advanced. |
| **Cast Ray Traced Shadows** | Whether the light shadows are computed with shadow mapping or ray tracing (when available). Only editable when ray tracing is enabled for the project. Advanced. |
| **Affect Ray Tracing Reflections** | Whether the light affects objects in reflections when ray traced reflection is enabled. Advanced. |
| **Affect Ray Traced Global Illumination** | Whether the light affects global illumination when ray traced global illumination is enabled. Advanced. |
| **Deep Shadow Layer Distribution** | Change the deep shadows layer distribution. 0: linear (uniform layer distribution), 1: exponential (more details on near small shadows). Requires Cast Deep Shadow to be enabled. Advanced. |
| Atmosphere and Cloud |   |
| **Cloud Ambient Occlusion** | Whether the cloud should occlude sky contribution within the atmosphere (progressively fading out multiple scattering) or not. |
| **Cloud Ambient Occlusion Strength** | The strength of the ambient occlusion. Higher values will block more light. |
| **Cloud Ambient Occlusion Extent** | The world space radius of the cloud ambient occlusion map around the camera in kilometers (km). |
| **Cloud Ambient Occlusion Map Resolution Scale** | Scales the cloud ambient occlusion map resolution. The base resolution is 512, and the result is clamped by `r.VolumetricCloud.SkyAO.MaxResolution`. |
| **Cloud Ambient Occlusion Aperture Scale** | Controls the cone aperture angle over which the sky occlusion due to volumetric clouds is evaluated. A value of 1 takes the entire hemisphere into account, resulting in blurry occlusion. A value of 0 takes a single direction of occlusion (vertical) into account, resulting in sharp occlusion. |
| Distance Field Ambient Occlusion |   |
| **Occlusion Max Distance** | Maximum distance at which one point can occlude another. Higher values increase the cost of Distance Field Ambient Occlusion exponentially. |
| **Occlusion Contrast** | Contrast S-curve applied to the computed occlusion. A value of 0 adds no contrast, while 1 adds a lot. |
| **Occlusion Exponent** | Exponent applied to the computed occlusion. Values lower than 1 brighten occlusion overall without losing contact shadows. |
| **Min Occlusion** | Controls how dark a fully occluded area can get. This tends to destroy contact shadows, so use **Occlusion Contrast** or **Occlusion Exponent** instead. |
| **Occlusion Tint** | Tint color for occluded areas, for artistic control. |
| **Occlusion Combine Mode** | How occlusion from Distance Field Ambient Occlusion is combined with Screen Space Ambient Occlusion: **OCM Minimum**: Uses the lower occlusion value. This avoids over-occlusion, but indoor areas can look flat. **OCM Multiply**: Multiplies the two values together. This gives a good sense of depth, but can over-occlude. |
| Ray Tracing |   |
| **Samples Per Pixel** | Number of samples per pixel used when the sky light is ray traced. |

## Limitations

These features would be useful with SkyLights but are not yet implemented:

- Soft shadowing from movable objects (characters) onto the environment is not integrated with Sky Light and currently requires implementing separate features at additional rendering cost.
- The **Recapture Sky** Blueprint function can be used, however it has a high processing cost and requires at least 120 ms, leading to a pause or slowdown in gameplay.
