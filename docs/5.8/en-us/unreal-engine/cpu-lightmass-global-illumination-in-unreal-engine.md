# CPU Lightmass Global Illumination

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/cpu-lightmass-global-illumination-in-unreal-engine

> Application Version: 5.8

![Banner image](https://dev.epicgames.com/community/api/documentation/image/04e35fba-d160-422d-a728-ab754db65f41)

```json
{
  "type": "include",
  "excerpt_id": 2977,
  "excerpt_assignment_id": 4452,
  "blocks": [
    {
      "type": "paragraph",
      "content": "<strong>Lightmass</strong> creates lightmaps with complex light interactions like area shadowing and diffuse interreflection.  It is used to precompute portions of the lighting contribution of lights with stationary and static mobility.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "17WG",
  "settings": {
    "is_hidden": false
  }
}
```

Communication between the Editor and Lightmass is handled by the **Swarm Agent**, which manages the lighting build locally and can also distribute the lighting build to remote machines. The Swarm Agent, which opens minimized by default, also tracks lighting build progress and keeps you up to date with which machines are working for you, what they are working on, and how many threads each one is using.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To build lighting with Lightmass, your project needs <strong>Allow Static Lighting</strong> enabled in <strong>Project Settings &gt; Engine &gt; Rendering</strong>. Projects created without a template have it disabled.",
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

A sample image of the Swarm Agent is pictured below (the bar near the bottom shows how much of the build is complete).

![Example of the Swarm Agent](https://dev.epicgames.com/community/api/documentation/image/abeaae8f-6cce-4986-a528-687df60a6985)

## Features for Static and Stationary lights

### Diffuse Interreflection

**Diffuse Interreflection** is by far the most visually important global illumination lighting effect. Light bounces by default with Lightmass, and the BaseColor term of your material controls how much light (and what color) bounces in all directions. This effect is sometimes called Color Bleeding. Diffuse Interreflection is incoming light reflecting equally in all directions, which means that it is not affected by the viewing direction or position.

Here is a scene built by Lightmass with a single Directional Light and only direct lighting shown. The areas that are not directly visible to the light are black. This is the result without global illumination.

![The scene with the single Directional Light and only direct lighting](https://dev.epicgames.com/community/api/documentation/image/cdedf675-1676-42db-b96b-da854efaa403)

This is what the first diffuse global illumination bounce looks like. Notice the shadow behind the chair on the left, this is called an Indirect Shadow because it is the shadow of the indirect light. The brightness and color of the diffuse bounce depends on the incoming light and the diffuse term of the material that the light interacts with. Each bounce is darker than the previous, since some of the light gets absorbed by surfaces instead of being reflected. The pillar bases get more indirect light than other surfaces because they are closer to the areas in direct light.

![The scene with the first diffuse illumination bounce](https://dev.epicgames.com/community/api/documentation/image/a675bd39-6005-46e5-9412-48f6e2ed07d4)

This is the second diffuse bounce. The light has become much more attenuated and evenly distributed.

![The scene with the second diffuse illumination bounce](https://dev.epicgames.com/community/api/documentation/image/d7bb98e2-3b48-44da-af16-e204af8df1b2)

And here is the scene with four diffuse bounces combined. Simulating global illumination creates much more detailed and realistic lighting than manually placing fill lights. Indirect shadows in particular are not possible with fill lights.

![The scene with four diffuse bounces combined](https://dev.epicgames.com/community/api/documentation/image/efb0d77e-b2b3-4133-96b2-b1de955f1416)

Bounced lighting picks up the diffuse color of the underlying material, as you can see below. This is where the term Color Bleeding comes from. Color Bleeding is most noticeable with highly saturated colors. You can exaggerate the effect by raising **Diffuse Boost** on the Primitive, Material, or Level.

|   |   |
| --- | --- |
| ![Diffuse bounce T](https://dev.epicgames.com/community/api/documentation/image/76b899f0-e90e-417c-aae0-e969f88c3578) | ![Diffuse bounce L](https://dev.epicgames.com/community/api/documentation/image/4f795f76-0de1-4b00-8a54-76ca698be93d) |

### Character lighting

Lightmass places samples in a uniform 3d grid inside the [Lightmass Importance Volume](https://dev.epicgames.com/documentation/unreal-engine/cpu-lightmass-global-illumination-in-unreal-engine?application_version=5.8#lightmass-importance-volume) at a low resolution, and also on top of upward facing surfaces that characters are likely to walk on, at a higher resolution. Each lighting sample captures indirect lighting from all directions, but not direct lighting.

The first image is a debug visualization of lighting samples placed above the floor, the second image is the same scene in Lit mode. Notice how the samples above the red tapestry picked up the red bounced light. The samples are visualized as a single color, but they really capture lighting from all directions.

|   |   |
| --- | --- |
| ![Debug visualization of lighting samples placed above the floor](https://dev.epicgames.com/community/api/documentation/image/5b369f66-c77b-4472-90a1-b7bb42bfa945) | ![Debug visualization of lighting samples placed above the floor in Lit mode](https://dev.epicgames.com/community/api/documentation/image/81bcfea0-cc85-4011-b5b6-d481814ec5d3) |

The Indirect Lighting Cache then interpolates the indirect lighting for a movable object using these lighting samples. The indirect lighting affects the color of the light environment shadow, but not the direction. Use **Show > Visualize > Volume Lighting Samples** to preview these in your Viewport.

![Enabling Volume Lightning Samples in the Viewport](https://dev.epicgames.com/community/api/documentation/image/7f0cc4e0-19c1-416d-b9c4-fcd3b531b940)

For more information, see the [Indirect Lighting Cache](https://dev.epicgames.com/documentation/unreal-engine/indirect-lighting-cache-in-unreal-engine?application_version=5.8) documentation.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This section describes the <strong>Sparse Volume Lighting Samples</strong> method. By default, levels use Volumetric Lightmaps instead, which place samples throughout the Lightmass Importance Volume and interpolate them on the GPU. You can change the method with the <strong>Volume Lighting Method</strong> in World Settings.",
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

#### Limitations

*The default settings for volume sample placement will result in a large number of samples in a large map. This will cause Indirect Lighting Cache interpolation times to be very large. Use Static Lighting Level Scale to reduce the sample count in large maps.* Movable objects outside the Lightmass Importance Volume will have black indirect lighting.

### Ambient Occlusion

Lightmass calculates detailed indirect shadows automatically, but it can be useful to exaggerate indirect shadows for artistic purposes or to enhance the perception of proximity in a scene.

**Ambient occlusion** is the indirect shadowing you would get from a uniformly bright upper hemisphere, like an overcast sky. Lightmass supports calculating ambient occlusion, applying it to direct and indirect illumination, and then baking it into lightmaps. Ambient occlusion is enabled by default, and can be disabled by unchecking **Use Ambient Occlusion** in the Lightmass Settings in World Settings.

In the first image is a scene with indirect lighting but no ambient occlusion. In the second image is the same scene with ambient occlusion applied to both the direct and indirect lighting, note the darkening where objects come together.

|   |   |
| --- | --- |
| ![Scene with indirect lighting and No Ambient Occlusion](https://dev.epicgames.com/community/api/documentation/image/de7fdaf3-9a2f-4127-9339-cf925a1d38af) | ![Scene with indirect lighting and Ambient Occlusion](https://dev.epicgames.com/community/api/documentation/image/0a8a11ed-547a-46d8-ad2c-906c3e6599ca) |
| No Ambient Occlusion | Ambient Occlusion |

#### Ambient Occlusion Settings

| Property | Description |
| --- | --- |
| **Visualize Ambient Occlusion** | Overrides lightmaps with just the occlusion factor when lighting is built. This is useful for seeing exactly what the occlusion factor is, and comparing the effects of different settings. |
| **Max Occlusion Distance** | Maximum distance for an object to cause occlusion on another object. |
| **Fully Occluded Samples Fraction** | Fraction of samples taken that must be occluded in order to reach full occlusion. Note that there is also a per-primitive FullyOccludedSamplesFraction, which allows controlling how much occlusion an object causes on other objects. |
| **Occlusion Exponent** | Higher exponents increase contrast. |

|   |   |   |   |
| --- | --- | --- | --- |
| ![Default AO settings](https://dev.epicgames.com/community/api/documentation/image/7f0c0454-cc8e-4aa5-91a8-0e6aafe4c42c) | ![MaxOcclusionDistance of 5](https://dev.epicgames.com/community/api/documentation/image/dca51a81-562d-4c32-aa8a-7e94a8caf839) | ![Fully Occluded Samples Fraction of 0.8](https://dev.epicgames.com/community/api/documentation/image/480ada6d-99bf-4d62-8ccd-9be8b0d720b9) | ![Occlusion Exponent of 2](https://dev.epicgames.com/community/api/documentation/image/8da1d9f6-3082-465f-8d1b-749a510d8b57) |
| Default AO settings (MaxOcclusionDistance of 200, FullyOccludedSamplesFraction of 1.0, OcclusionExponent of 1.0). | MaxOcclusionDistance of 5. Low frequency occlusion is removed, only occlusion in corners is left. | FullyOccludedSamplesFraction of 0.8. Occlusion is shifted darker across all ranges, any areas that were at 80% occluded or above saturate to black. | OcclusionExponent of 2. The shadowing caused by occlusion darkens from midrange to saturated dark much more quickly, occlusion is pushed into corners. |

Ambient occlusion is nearly free as far as lighting build time goes when Num Indirect Lighting Bounces is greater than 0.

#### Limitations

*Ambient occlusion requires a fairly high lightmap resolution to look good, since it changes quickly in corners.* Preview quality builds do not do a very good job at previewing ambient occlusion, since AO requires pretty dense lighting samples (just like indirect shadows).

### Masked shadows

Lightmass takes the opacity mask of BLEND\_Masked Materials into account when calculating shadows. The part of the material that gets clipped in the editor viewports also does not cause any shadowing, which allows much more detailed shadowing from trees and foliage.

|   |   |
| --- | --- |
| ![Masked shadows](https://dev.epicgames.com/community/api/documentation/image/752bd956-c7a2-4b8e-b15c-55a9d5f35ef1) | ![Masked shadows L](https://dev.epicgames.com/community/api/documentation/image/af772c41-9dd5-4d95-b160-197ec4ba39ef) |

## Features for Stationary Lights Only

### Bent Normal sky occlusion

Lightmass generates directional occlusion in the form of a bent normal whenever a [Sky Light](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8) with Stationary Mobility is enabled.

### Distance field shadowmaps

Lightmass computes distance field shadowmaps for [Stationary Lights](https://dev.epicgames.com/documentation/unreal-engine/stationary-light-mobility-in-unreal-engine?application_version=5.8). Distance field shadow maps maintain their curvy shape very well even under lower resolutions; however they do not support area shadowing or translucent shadows.

## Features for Static Lights Only

### Area lights and shadows

With Lightmass, all lights with Static Mobility are area lights by default. The shape used by Point and Spot Light sources is a sphere, whose radius is set by the light's **Source Radius** in the **Light** category. Directional Light sources use a disk, positioned at the edge of the scene. Light source size is one of the two factors controlling shadow softness, as larger light sources will create softer shadows. The other factor is distance from the receiving location to the shadow caster. Area shadows get softer as this distance increases, just like in real life.

In the first image is a Static Directional Light with only static lighting, the penumbra size is the same everywhere. In the second image, Lightmass calculated area shadows whose sharpness is controlled by both the light source size and occluder distance. Notice how the shadow of the pillar is much sharper close to where the pillar meets the ground.

|   |   |
| --- | --- |
| ![Scene with the Static Directional Light with only static lighting](https://dev.epicgames.com/community/api/documentation/image/542924e2-52a4-479d-9101-5c7ce33f3580) | ![Sharpness of shadows is controlled by the light source size and occluder distance](https://dev.epicgames.com/community/api/documentation/image/198ac513-6b49-4638-8ba5-1f3b8a100a6f) |

The light source radius for Point and Spot Lights is drawn in yellow wireframe, while the influence radius is drawn in teal. In most cases, you will want to make sure the light source does not intersect any shadow casting geometry, or the light will be emitting on both sides of that geometry.

![The light source areas](https://dev.epicgames.com/community/api/documentation/image/b2915781-640d-420c-b599-42c43743111d)

### Translucent shadows

Light passing through a translucent material that is applied to a static shadow casting mesh will lose some energy, resulting in a translucent shadow.

![Translucent shadow example](https://dev.epicgames.com/community/api/documentation/image/12e25c05-db82-44a5-ae01-7c27e8d593e5)

#### Translucent shadow color

The amount of light passing through the material is called Transmission, and ranges between 0 and 1 for each color channel. A value of 0 would be fully opaque, and a value of 1 would mean that the incident light passes through unaffected. There is no material input for Transmission, so currently it is derived from the other material inputs as follows:

- Lit materials BLEND\_Translucent and BLEND\_Additive: Transmission = Lerp(White, BaseColor, Opacity) BLEND\_Modulate: Transmission = BaseColor
- Unlit materials BLEND\_Translucent and BLEND\_Additive: Transmission = Lerp(White, Emissive, Opacity) BLEND\_Modulate: Transmission = Emissive

This means that at an opacity of 0, the material will not filter out incident lighting and there will be no translucent shadow. At an opacity of 1, incident lighting will be filtered by the material's emissive or Base Color (depending on whether it is lit). Note that indirect lighting will sometimes wash out the translucent shadows and make them less saturated than the emissive or diffuse of the translucent material.

#### Translucent shadow sharpness

There are several factors controlling translucent shadow sharpness.

In the first image, a large light source was used (directional light with a Light Source Angle of 5) and in the second, a small light source was used (Light Source Angle of 0).

|   |   |
| --- | --- |
| ![Using of the large light source](https://dev.epicgames.com/community/api/documentation/image/e6884836-7328-430c-8d93-1ae7ce993d68) | ![Using of the small light source](https://dev.epicgames.com/community/api/documentation/image/ca805348-5190-4a51-b792-4f6da078a8ab) |

In the first image, a small light source was used, but the lightmap resolution was too low to capture the sharp translucent shadows. In the second image, the material was exported at too low of a resolution (controlled by Export Resolution Scale in the Material Editor) to capture the sharp shadows.

|   |   |
| --- | --- |
| ![Small light source with a low resolution](https://dev.epicgames.com/community/api/documentation/image/5e51a1c0-c165-455e-b969-9f8db7b8f1d3) | ![Material was exported of a resolution controlled by Export Resolution Scale feature](https://dev.epicgames.com/community/api/documentation/image/531ed5b9-2007-4e0c-92b3-a6077d473256) |

Indirect light is also affected by Translucent Materials. The window in this image filters incoming light based on its Transmission, and that light then bounces around the scene with its color modified.

![The window filters incoming light based on its Transmission](https://dev.epicgames.com/community/api/documentation/image/e56bd8ad-95b5-4db0-96d0-443a767c7e92)

#### Limitations

***Translucent Materials** currently do not scatter light, so they will not bleed color onto objects around them.* The first diffuse bounce is currently not affected by translucent shadows. This means that first bounce indirect light passing through a translucent material will not be filtered by the material's **Transmission**.
\* Refraction (caustics from transmission) is currently not supported.

## Getting the Best Quality with Lightmass

### Making lighting noticeable

#### Diffuse Textures

During rendering, lit pixel color is determined as BaseColor \* Lighting, so base color directly affects how visible the lighting will be. High contrast or dark diffuse textures make lighting difficult to notice, while low contrast, mid-range diffuse textures let the lighting details show through.

Compare the lighting clarity between the scene in the first image built with mid-range diffuse textures, to the scene in the second image also built with Lightmass but with noisy, dark diffuse textures. Only the most high-frequency changes are noticeable in the scene in the second image, like the shadow transitions.

|   |   |
| --- | --- |
| ![Scene build with mid-range diffuse textures](https://dev.epicgames.com/community/api/documentation/image/5a187f13-6693-4e62-8f5c-48d69ed8ed4a) | ![Scene build with dark diffuse textures](https://dev.epicgames.com/community/api/documentation/image/4e86a08c-1700-4e47-83bd-15d204f7ad70) |

The **Unlit** view mode is useful for viewing the Diffuse term. The scene in the first image looks flatter and more monotone in the Unlit view mode, which means the lighting is doing all the work and variations in final pixel color are mostly due to lighting differences. (To get good lighting, your scene should look flat and boring in the Unlit view mode.) Baking lighting and macro features into the diffuse textures will counteract the lighting.

|   |   |
| --- | --- |
| ![Using Unlit view mode for mid tone Diffuse term](https://dev.epicgames.com/community/api/documentation/image/dab88ca1-0524-41fd-9a6e-b43a2859f620) | ![Using Unlit view mode for dark tone Diffuse term](https://dev.epicgames.com/community/api/documentation/image/09a1607d-195e-4915-a8f6-ecf70015b4ff) |

Using the editor's color picker on several parts of the unlit image, we can see that the scene in the first image has diffuse values around 0.5, while the scene in the second image has diffuse values around 0.08. Looking at the histogram of these unlit images in Photoshop gives a good idea of the distribution of the diffuse textures.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Photoshop shows you color values in gamma space, so a value of 186 (.73) is actually halfway between black and white, NOT a value of 127 (.5).* The first image shows what the histogram should look like to get noticeable lighting.",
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

![Histogram](https://dev.epicgames.com/community/api/documentation/image/e09b0fc4-e33a-4a95-a4a7-e438ddf9d0bb)

![Histogram](https://dev.epicgames.com/community/api/documentation/image/fb957a48-e627-431c-94d0-a07c51e751e9)

#### Lighting Setup

*Avoid ambient lighting! Ambient lighting like the Ambient cubemap adds a constant ambient term to your level, which reduces contrast in indirectly lit areas.* Setup lights so that there is high contrast between the directly lit areas and indirectly lit areas. The contrast will make it easier to pick out where shadow transitions are and will give your level a better sense of depth.
\* Setup lights so that the bright areas are not too bright, and the dark areas are not completely black, but still have detail noticeable. It is important to check out the dark areas on the final target display.

### Improving lighting quality

#### Lightmap resolution

Using texture lightmaps with high resolution is the best way to get detailed, quality lighting. Using high lightmap resolution has the downsides of taking up more texture memory and increasing build times, so it is a tradeoff. Ideally, most of the lightmap resolution in your scene should be allocated around the high visual impact areas and in places where there are high frequency shadows.

#### Lightmass Solver quality

**Lightmass Solver** settings are automatically set based on what quality of build is requested under **Build > Lighting Quality**. Production should give good enough quality that the artifacts are not clearly noticeable with a diffuse texture applied.

## Getting the Best Lighting Build Times

There are several ways to improve your Lightmass build times:

*Only have high resolution lightmaps in areas that have high-frequency (quickly changing) lighting. Reduce the lightmap resolution for Brush surfaces and Static Meshes that are not in direct lighting or affected by sharp indirect shadows. This will give you high resolution shadows in the areas that are most noticeable.* Surfaces that are never visible to the player should be set to the lowest possible lightmap resolution.
 *Use a [Lightmass Importance Volume](https://dev.epicgames.com/documentation/unreal-engine/cpu-lightmass-global-illumination-in-unreal-engine?application_version=5.8#lightmass-importance-volume) to contain the areas that are most important (just around the playable area).* Optimize the lightmap resolutions across the map so that build time for meshes is more even. The lighting build can never be faster than the slowest single object, regardless of how many machines are doing the distributed build. Avoid large continuous meshes that surround a large part of the level and with high lightmap resolution. You will get better build times if you break these up into more modular pieces, especially on machines with many cores.
\* Meshes with a lot of self-occlusion will take longer to build, for example a rug with many layers parallel to each other will take much longer to build than a flat floor.

The **Lighting Build Info** dialog is a very important tool for improving lighting build times. First, build lighting in the level that you want to see stats for. Then, open the dialog under **Build > Lighting Info > Lighting StaticMesh Info**. Change the drop down to **Lighting Build Info**. This will show a sorted list of meshes and how long they took to compute lighting for.

![Lightning Static Mesh Statistic window](https://dev.epicgames.com/community/api/documentation/image/4820912d-1fad-49f4-be36-2c590ef2805e)

## Lightmass Settings

### Lightmass Importance Volume

```json
{
  "type": "include",
  "excerpt_id": 2978,
  "excerpt_assignment_id": 4453,
  "blocks": [
    {
      "type": "paragraph",
      "content": "Many maps have meshes out to the edge of the grid in the editor, but the actual playable area that needs high quality lighting is much smaller. Lightmass emits photons based on the size of the level, so those background meshes will greatly increase the number of photons that need to be emitted, and lighting build times will increase. The Lightmass Importance Volume controls the area that Lightmass emits photons in, allowing you to concentrate it only on the area that needs detailed indirect lighting. Areas outside the importance volume get only one bounce of indirect lighting at a lower quality.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "gXv9",
  "settings": {
    "is_hidden": false
  }
}
```

An overhead wireframe view of a multiplayer map is shown in the first image. The actual playable area that needs high quality lighting is the small green blob at the center.

In the second image, a close-up of the playable area of the multiplayer map is shown, with the correctly setup **Lightmass Importance Volume** selected. The Lightmass Importance Volume reduced the radius of the region to light from 80,000 units to 10,000 units, which is 64x less area to light.

|   |   |
| --- | --- |
| ![An overhead wireframe view of a multiplayer map](https://dev.epicgames.com/community/api/documentation/image/612dcf6f-8f30-431c-afd9-1cbf9454da27) | ![A close-up of the playable area of the multiplayer map](https://dev.epicgames.com/community/api/documentation/image/9fe3f49a-d6af-4f4a-84da-a1ded33837f2) |

```json
{
  "type": "include",
  "excerpt_id": 2979,
  "excerpt_assignment_id": 4454,
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can add a Lightmass Importance Volume to a level by dragging a <strong>Lightmass Importance Volume</strong> object from the <strong>Volumes</strong> tab of the <strong>Place Actors</strong> panel into the level then scaling it to the needed size.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27102753,
      "caption": "",
      "alt_text": "Adding a Lightmass Importance Volume to a level",
      "image": {
        "id": 27102753,
        "file_name": "37-lightmass-global-illum-add-lightmass-volume.png",
        "file_size": 304855,
        "content_type": "image/png",
        "created_at": "2026-11-09T21:52:09.214+00:00",
        "height": 400,
        "width": 900,
        "storage_key": "9d2edac5-2226-497c-9995-c691d9018078",
        "context": "documentation"
      },
      "storage_key": "9d2edac5-2226-497c-9995-c691d9018078",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You can also convert a Brush into a Lightmass Importance Volume by clicking the <strong>Convert Actor</strong> drop down box inside the <strong>Details</strong> panel under <strong>Actor</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27102754,
      "caption": "",
      "alt_text": "Convert a Bush into a Lightmass Importance Volume",
      "image": {
        "id": 27102754,
        "file_name": "38-lightmass-global-illum-convert-brush-actor.png",
        "file_size": 29177,
        "content_type": "image/png",
        "created_at": "2026-11-09T21:52:09.493+00:00",
        "height": 410,
        "width": 450,
        "storage_key": "6c3a4af3-5dc2-48db-85b1-81875937daa7",
        "context": "documentation"
      },
      "storage_key": "6c3a4af3-5dc2-48db-85b1-81875937daa7",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "After clicking the drop down box, a menu will appear where you can select the type of Actor to replace the Brush with.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27102755,
      "caption": "",
      "alt_text": "The drop down box of convert settings",
      "image": {
        "id": 27102755,
        "file_name": "39-lightmass-global-illum-convert-dropdown.png",
        "file_size": 21119,
        "content_type": "image/png",
        "created_at": "2026-11-09T21:52:09.568+00:00",
        "height": 494,
        "width": 280,
        "storage_key": "32ca1b3d-7514-4f18-9c4c-da8deb5c2945",
        "context": "documentation"
      },
      "storage_key": "32ca1b3d-7514-4f18-9c4c-da8deb5c2945",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you place multiple Lightmass Importance Volumes, most of the lighting work will be done with a bounding box that contains all of them.  However, Volume Lighting Samples are only placed inside the smaller volumes.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "Mg7o",
  "settings": {
    "is_hidden": false
  }
}
```

### World Settings

Lightmass settings can be adjusted inside the **World Settings** panel under the **Lightmass** section.

![Lightmass settings in the **World Settings** panel](https://dev.epicgames.com/community/api/documentation/image/08a80373-fc23-4175-a27d-746c67ccf250)

To open **World Settings**, go to **Window > World Settings**.

![Enabling the **World Settings** panel](https://dev.epicgames.com/community/api/documentation/image/92f006ef-f08f-4687-80c5-3612bb6a5500)

| Property | Description |
| --- | --- |
| **Static Lighting Level Scale** | Scale of the level relative to the scale of the engine, which is 1 Unreal Unit = 1cm. This is used to decide how much detail to calculate in the lighting and smaller scales will greatly increase build times. For a huge level, larger scales around 2 or 4 can be used to lower build times. |
| **Num Indirect Lighting Bounces** | Number of times light is allowed to bounce off surfaces, starting from the light source. **0** is direct lighting only, **1** is one bounce, etc. Bounce **1** takes the most time to calculate, followed by bounce **2**. Successive bounces are nearly free, but also do not add very much light, as light attenuates at each bounce. |
| **Num Sky Lighting Bounces** | Number of times light from Sky Lights and emissive surfaces is allowed to bounce. Lightmass uses a radiosity method for these bounces that can't be distributed, so build time increases with each bounce. |
| **Indirect Lighting Quality** | Scales the sample counts used by the Lightmass GI solver. Higher settings result in fewer solver artifacts (noise, splotchiness) at much increased build times. Note that this will not affect artifacts due to using lightmaps (texture seams, compression artifacts, texel shapes). |
| **Indirect Lighting Smoothness** | Higher values cause the indirect lighting to be smoothed more, which can hide solver noise, but also causes detailed indirect shadows and Ambient Occlusion to be lost. It can be useful to lower this somewhat (.66 or .75) when increasing **Indirect Lighting Quality** for highest quality. |
| **Environment Color** | Color that rays which miss the scene will pick up. The environment can be visualized as a sphere surrounding the level, emitting this color of light in each direction. |
| **Environment Intensity** | Scales Environment Color to allow an HDR environment color. |
| **Diffuse Boost** | Scales the diffuse contribution of all materials in the scene. Increasing DiffuseBoost is an effective way to increase the intensity of the indirect lighting in a scene. The diffuse term is clamped to 1.0 in brightness after DiffuseBoost is applied, in order to keep the material energy conserving (meaning light must decrease on each bounce, not increase). If raising **Diffuse Boost** does not result in brighter indirect lighting, the diffuse term is being clamped and the Light's **Indirect Lighting Scale** should be used to increase indirect lighting instead. |
| **Volume Lighting Method** | Technique to use for providing precomputed lighting at all positions inside the Lightmass Importance Volume. |
| **Use Ambient Occlusion** | Enables static Ambient Occlusion to be calculated by Lightmass and built into your lightmaps. |
| **Generate Ambient Occlusion Material Mask** | Enables generating textures storing the AO computed by Lightmass. These can be accessed through the **Precomputed AO Mask** material node, which is useful for blending between material layers on environment assets. Be sure to set **Direct Illumination Occlusion Fraction** and **Indirect Illumination Occlusion Fraction** to **0** if you only want the Precomputed AO Mask! |
| **Visualize Material Diffuse** | Override normal direct and indirect lighting with just the material diffuse term exported to Lightmass. This is useful when verifying that the exported material diffuse matches up with the actual diffuse. |
| **Visualize Ambient Occlusion** | Override normal direct and indirect lighting with just the AO term. This is useful when tweaking ambient occlusion settings, as it isolates the occlusion term. |
| **Compress Lightmaps** | Enables compressing lightmap textures. Disabling lightmap texture compression will reduce artifacts but increase memory and disk size by 4x. Use caution when disabling this. |
| **Volumetric Lightmap Detail Cell Size** | Size of a Volumetric Lightmap voxel at the highest density (used around geometry), in world space units. This setting has a large impact on build times and memory, use with caution. Halving the **Detail Cell Size** can increase memory by up to a factor of 8x. |
| **Volumetric Lightmap Maximum Brick Memory Mb** | Maximum amount of memory to spend on Volumetric Lightmap Brick data. High density bricks will be discarded until this limit is met, with bricks furthest from geometry discarded first. |
| **Volumetric Lightmap Spherical Harmonic Smoothing** | Controls how much smoothing should be done to Volumetric Lightmap samples during Spherical Harmonic de-ringing. Whenever highly directional lighting is stored in a Spherical Harmonic, a ringing artifact occurs which manifests as unexpected black areas on the opposite side. Smoothing can reduce this artifact. Smoothing is only applied when the ringing artifact is present. **0** = no smoothing, **1** = strong smooth (little directionality in lighting). |
| **Volume Light Sample Placement Scale** | Scales the distances at which volume lighting samples are placed. Volume lighting samples are computed by Lightmass and are used for GI on movable components. Using larger scales results in less sample memory usage and reduces Indirect Lighting Cache update times, but less accurate transitions between lighting areas. |
| **Direct Illumination Occlusion Fraction** | How much of the AO to apply to direct lighting. |
| **Indirect Illumination Occlusion Fraction** | How much of the AO to apply to indirect lighting. |
| **Occlusion Exponent** | Higher exponents increase contrast. |
| **Fully Occluded Samples Fraction** | Fraction of samples taken that must be occluded in order to reach full occlusion. |
| **Max Occlusion Distance** | Maximum distance for an object to cause occlusion on another object. |
| **Force No Precomputed Lighting** | This essentially deactivates Lightmass' ability to produce light and shadowmaps, forcing the level to only use dynamic lighting. World Partition levels enable this by default. |
| **Force Volumetric Lightmaps Only** | Forces all precomputed lighting in the level to use only Volumetric Lightmaps, instead of lightmap textures. |
| **Packed Light and Shadow Map Texture Size** | Maximum size of textures for packed light and shadow maps. |

### Light Settings

Below are Lightmass settings that can be adjusted inside the properties of a light under the **Lightmass** section.

![Lightmass settings for the Lights](https://dev.epicgames.com/community/api/documentation/image/2a0fa1b7-cf2e-48b3-82e0-7c4401c84a93)

| Property | Description |
| --- | --- |
| **Light Source Angle** | For **Directional Lights Only**, determining the angle that the light's emissive surface extends relative to a receiver, affects penumbra sizes. |
| **Indirect Lighting Saturation** | **0** will result in indirect lighting being completely desaturated, **1** will be unchanged. |
| **Shadow Exponent** | Controls the falloff of shadow penumbras, or how fast areas change from fully lit to fully shadowed. |
| **Use Area Shadows for Stationary Light** | Whether to use area shadows for stationary light precomputed shadowmaps. Area shadows get softer the further they are from shadow casters, but require higher lightmap resolution to get the same quality where the shadow is sharp. |

### Primitive Component Settings

Below are Lightmass settings that can be adjusted on a **Brush** added from the **Geometry** tab of the **Place Actors** panel. These options are found under the **Details** panel of the **Brush**. Static Mesh components have the same settings under **Lighting > Lightmass Settings**.

![Lightmass settings for the Primitives](https://dev.epicgames.com/community/api/documentation/image/31a17302-da0e-43dd-a852-6834a91af4e4)

| Property | Description |
| --- | --- |
| **Use Two Sided Lighting** | If checked, this object will be lit as if it receives light from both sides of its polygons. |
| **Shadow Indirect Only** | If checked, this object will only shadow indirect lighting. This is useful for grass, since the geometry that is rendered is just a representation of the actual geometry and does not necessarily cast accurately shaped shadows. It is also useful for grass because the resulting shadows would be too high frequency to be stored in precomputed lightmaps. |
| **Use Emissive for Static Lighting** | If true, allow using the emissive for static lighting. |
| **Use Vertex Normal for Hemisphere Gather** | Typically the triangle normal is used for hemisphere gathering which prevents incorrect self-shadowing from artist-tweaked vertex normals. However in the case of foliage whose vertex normal has been set up to match the underlying terrain, gathering in the direction of the vertex normal is desired. |
| **Emissive Boost** | Scales the emissive contribution of all materials applied to this object |
| **Diffuse Boost** | Scales the diffuse contribution of all materials applied to this object. |
| **Fully Occluded Samples Fraction** | Fraction of AO samples taken from this object that must be occluded in order to reach full occlusion on other objects. This allows controlling how much occlusion an object causes on other objects. |

### Base Material Settings

Below are the Lightmass settings that can be adjusted inside a Material for the Base Node under the **Details** panel.

For more information on the Material Editor, see the [Material Editor User Guide](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-material-editor-user-guide?application_version=5.8).

![Lightmass settings for the Materials](https://dev.epicgames.com/community/api/documentation/image/f4dbea41-2e3a-4e3c-ac8b-6f03c0480f2b)

| Property | Description |
| --- | --- |
| **Diffuse Boost** | Scales the diffuse contribution of this material to static lighting. |
| **Export Resolution Scale** | Scales the resolution that this material's attributes are exported at. This is useful for increasing material resolution when details are needed. |
| **Cast Shadow as Masked** | For translucent materials, treat the material as if it is masked for the purposes of shadow casting. |
