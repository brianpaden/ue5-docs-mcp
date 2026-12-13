# Capsule Shadows Overview

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/capsule-shadows-overview-in-unreal-engine

> Application Version: 5.8

An overview on using physics capsules for dynamic soft shadowing of Skeletal Meshes.

Unreal Engine supports soft shadowing for characters in lit areas with **Capsule Shadows** using a capsule representation of a Skeletal Mesh from a Physics Asset. This shadowing method grounds a character to the scene with soft area shadowing, especially in indirectly lit areas, which is not possible when using traditional shadow mapping techniques.

## Character Capsule Representation

A [Physics Asset](physics-asset-editor-in-unreal-engine.md) is used to create an approximate representation of the character to support very soft shadowing. Since the capsules are attached to the bones of the character, this
allows for the shadow to move and cast accurately within the scene.

![Character with Capsule Representation](https://dev.epicgames.com/community/api/documentation/image/587a73ad-ed0c-4cdf-b465-e32244c9be53)

_Character with Capsule Representation_

![Capsule Representation Only](https://dev.epicgames.com/community/api/documentation/image/3b62775c-6760-473f-b87a-7aa0217ee137)

_Capsule Representation Only_

> [!NOTE]
> The shadows on the ground in the Physics Asset viewport are not representative of Capsule Shadows.

## Usage

![Image](https://dev.epicgames.com/community/api/documentation/image/0ce18ec9-b1fb-480a-a274-b4a5ae1d81cd)

Open your Skeletal Mesh, and in the **Asset Details** panel, use the **Shadow Physics Asset** selection in the **Lighting** category to assign your Physics Asset that will be used for Capsule Shadows.

## Capsule Shadow Settings

These settings are on the Skeletal Mesh Component, in the advanced section of its **Lighting** category. They only take effect when the component has **Cast Shadow** enabled and its Skeletal Mesh has a **Shadow Physics Asset** assigned. **Capsule Indirect Shadow** also requires **Dynamic Shadow** to be enabled.

![Image](https://dev.epicgames.com/community/api/documentation/image/60be7f6a-2c3e-47a9-85a0-91f9150f1cdc)

| Property | Description |
| --- | --- |
| **Capsule Direct Shadow** | This will enable soft shadowing from direct lighting when the capsule representation is assigned to the Skeletal Mesh's Shadow Physics Asset slot. Not rendered for lights that use Virtual Shadow Maps. |
| **Capsule Indirect Shadow** | This will enable soft shadowing from precomputed lighting (lightmaps and skylight) when the capsule representation is assigned to the Skeletal Mesh's Shadow Physics Asset slot. |
| **Capsule Indirect Shadow Min Visibility** | This will allow artists to control how dark the capsule shadow, in indirectly lit areas, can be. |

### Capsule Indirect Shadows

When you enable **Capsule Indirect Shadow**, the capsule representation of the character will be used to cast a directional soft shadow based on the [volume lighting samples](indirect-lighting-cache-in-unreal-engine.md)
placed and computed by Lightmass during a lighting build. Capsule Indirect Shadows enables your characters to feel grounded in these areas where traditional shadow mapping will not work very well.

![Image](https://dev.epicgames.com/community/api/documentation/image/e7c718fa-da6c-4d37-9f26-1bd29ab8b9f5)

When Capsule Indirect Shadow is enabled, your character will cast a soft shadow that can ground them in areas with only bounce lighting.

![Capsule Indirect Shadow Enabled](https://dev.epicgames.com/community/api/documentation/image/feb00300-86fc-4cec-8916-c45282e51465)

_Capsule Indirect Shadow Enabled_

![Capsule Indirect Shadow Disabled](https://dev.epicgames.com/community/api/documentation/image/5424cfd3-a17b-4232-8819-4e5f814403ce)

_Capsule Indirect Shadow Disabled_

In an open area with only a Sky Light as the light source, there will be little directionality, since light is coming from all around. This produces a subtle soft "blob" shadow below
the character when using precomputed lighting.

![Indirect Capsule Shadows Enabled](https://dev.epicgames.com/community/api/documentation/image/42e75258-9c52-42b1-9a8d-8f9750ecf6f7)

_Indirect Capsule Shadows Enabled_

![Indirect Capsule Shadows Disabled](https://dev.epicgames.com/community/api/documentation/image/0e5248ec-e32d-4660-8183-26feb6547068)

_Indirect Capsule Shadows Disabled_

In an enclosed area where light is coming through an opening, the [indirect lighting cache](indirect-lighting-cache-in-unreal-engine.md) is used to
give directionality and softness to the capsule shadow by interpolating between the placed volume lighting samples as the character moves through the space. At the doorway, the character's shadow will be
less intense with little directionality, but as the character moves further away from the doorway, the shadow's intensity and directionality will increase.

[Video: 0_10j9h19y](https://dev.epicgames.com/community/api/cms/videos/0_10j9h19y/embed.html)

#### Indirect Minimum Shadow Visibility

Artists are afforded additional control by adjusting the **Capsule Indirect Shadow Min Visibility**. This enables you to adjust how dark the capsule shadow will be in indirectly lit areas, using precomputed lighting. This can be be useful to reduce any self-shadowing from a capsule in these areas, or to soften the shadow's intensity, so that it blends nicely with surrounding shadows.

![Capsule Shadow Indirect Min Visibility: 0.1 (Default)](https://dev.epicgames.com/community/api/documentation/image/e34b9d02-60b0-4c56-9753-cc03ad353f1a)

_Capsule Shadow Indirect Min Visibility: 0.1 (Default)_

![Capsule Shadow Indirect Min Visibility: 0.45](https://dev.epicgames.com/community/api/documentation/image/cfa345c8-ba75-4fb4-bb72-83b492810860)

_Capsule Shadow Indirect Min Visibility: 0.45_

### Capsule Direct Shadows

Enabling **Capsule Direct Shadow** on a Skeletal Mesh Component lets the light's settings define how soft area shadowing is for the shadow caster on a shadow receiver based on the angle of the light or the size of the light source.

![Image](https://dev.epicgames.com/community/api/documentation/image/10fee724-cbab-41ce-979c-edda88e312ef)

> [!TIP]
> Capsule Shadows for direct lighting should be used as a scalability option for cheaper shadows than rendering highly detailed polygonal Skeletal Meshes into shadowmaps. For additional information, see the sections directly below for specific mobilities required for the light source. Also, see the "Limitations" section below.

#### Light Source Angle

For a Directional Light, the **Source Angle** property enables you specify the Sun's angle in degrees to soften shadows.

> [!NOTE]
> This property works for all light mobilities (Static, Stationary, and Movable) when **Capsule Direct Shadow** is enabled.

![Light Source Angle: 1.0 (Default)](https://dev.epicgames.com/community/api/documentation/image/2cc07a8e-3cb8-4943-adcd-5260d4ef882c)

_Light Source Angle: 1.0 (Default)_

![Light Source Angle: 2.0](https://dev.epicgames.com/community/api/documentation/image/5fb56bce-7584-4ae9-a184-eaf7fbb31ee4)

_Light Source Angle: 2.0_

#### Source Radius

For Spot and Point Lights, the **Source Radius** sets the size of the light source emitting light; the larger the source the softer the shadows and smaller, the more hard the shadow contacts are.

> [!NOTE]
> Capsule Direct Shadowing requires that the light source have its mobility set to **Stationary** and that lighting has been built for the scene before the **Source Radius** on the light will have any effect.

![Source Radius: 5.0](https://dev.epicgames.com/community/api/documentation/image/baee2ae8-5133-4c2e-9bc5-60383c2fc6c9)

_Source Radius: 5.0_

![Source Radius: 15.0](https://dev.epicgames.com/community/api/documentation/image/981941c0-c3a2-487b-9826-735410277488)

_Source Radius: 15.0_

> [!NOTE]
> Once lighting has been built for your scene, you can adjust the **Source Radius** property without having to rebuild lighting. This property only affects movable actors with Capsule Shadows or Mesh Distance Fields enabled.

## Performance

The GPU performance cost of Capsule Shadows is proportional to the number of capsules used, the number of characters, and the screen size that their shadow affects.

Using a Radeon 7870 at 1080p, for example:

| GPU Cost with 10 Capsules | Time in milliseconds (ms) |
| --- | --- |
| **A single character on screen** | 0.29 ms |
| **Each additional character on screen** | 0.05 ms |

This implementation is very efficient, since it computes shadowing at half resolution with a depth-aware upsample, while using screen tile culling to reduce the amount of shadowing work to only happen where it is needed.

## Limitations

- **Capsule Direct Shadow** isn't rendered for lights that use [Virtual Shadow Maps](virtual-shadow-maps-in-unreal-engine.md), which new projects use by default. To use it, set the project's **Shadow Map Method** to **Shadow Maps**. **Capsule Indirect Shadow** is a separate pass and doesn't depend on the shadow map method.
- Requires compute shader support, because of the tiled deferred implementation. **Capsule Indirect Shadow** isn't supported on mobile platforms.
- Movable Point and Spot Lights are not currently supported.
- Self-shadowing artifacts can exist for arbitrary mesh shapes.
- Can only use Capsule (Sphyl) and Sphere bodies for capsule representation. Other body types, including Tapered Capsules, are ignored.
- When capsule shadows get so soft that they become ambient occlusion, there's an artifact in the shadowing that causes a hard line.
- Movable Point and Spot lights are not supported because it costs more to remove one object out of the whole scene shadows and do a per-object shadow for it. Stationary lights are always going to be a per-object shadows method so Capsule Direct Shadow for faster shadow rendering makes sense.
