# Shading Models

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine

> Application Version: 5.8

This document breaks down the Material Shading Models property options.

Shading Models control how your Material reflects incoming light. Or, put another way, it controls how the input data that makes up the Material is used to create the final look.

![Shading Models drop-down menu](https://dev.epicgames.com/community/api/documentation/image/5e7f44a1-b981-48c1-a035-66d0a0867089)

Unreal Engine has many **Shading Models** designed to achieve specific looks for the Materials you set up. For instance, the **Default Lit** Shading Model is a general purpose model you will likely use for most of your surfaces. Unreal Engine also includes Shading Models designed for specific surface types. For example, the **Clear Coat**, **Hair**, and **Cloth** Shading Models are tailored to provide natural results for those specific types of Materials.

## Unlit

The **Unlit** Shading Model only outputs Emissive for color, making this perfect for special effects such as fire or any light emitting object. Note that in this example, the Material is not casting light into the scene. Instead, its high Emissive value results in a glow effect, which is also picked up by the dirt mask applied to the camera. It appears to illuminate, but no lighting or shadows are cast by this object. Emissive Materials can cast light into the scene if Lumen is enabled, or with Lightmass when [Use Emissive for Static Lighting](designing-visuals-rendering-and-graphics/materials/tutorials/emissive-glow#emissivematerialswithstaticlighting) is turned on.

![Unlit example](https://dev.epicgames.com/community/api/documentation/image/2d766f0e-dcdf-40e9-bc39-85ae820325c4)

When using the Unlit Shading Model, you have access to the following inputs:

- Emissive Color
- World Position Offset
- Pixel Depth Offset

## Default Lit

**Default Lit** is the default shading model and is likely the one that you will use most often. This shading model makes use of direct and indirect lighting, as well as specularity for reflections.

![Default Lit Shading Model](https://dev.epicgames.com/community/api/documentation/image/c43cff74-73e8-4c16-a60c-fc77fe5d31c0)

When using the Default Lit Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Normal
- World Position Offset
- Ambient Occlusion
- Pixel Depth Offset

## Subsurface

The **Subsurface** Shading Model simulates the effect of subsurface scattering. This is a real-world phenomenon in which light penetrates a surface and then diffuses throughout it. Subsurface scattering is readily apparent on objects such as ice, wax candles, and skin.

The Subsurface model (as well as the Preintegrated Skin model described below) relies on the **Subsurface Color** input. This input defines the color of the matter just beneath the surface of the object. When light scatters through the surface, the Subsurface Color becomes visible.

For human skin, you can often get good results using a dark red color, which simulates blood circulating beneath the surface. In the Ice Elemental below, a dark blue-green color (with a variety of calculations based on lighting) is used to give a sense of translucent depth to the surface.

For more information, see the [Subsurface Shading Model documentation](subsurface-shading-model-in-unreal-engine.md).

![Ice subsurface scattering example](https://dev.epicgames.com/community/api/documentation/image/2c3edb7d-79c7-47e5-a812-dda9d915c9cc)

When using the Subsurface Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Subsurface Color
- Ambient Occlusion
- Pixel Depth Offset

## Preintegrated Skin

The **Preintegrated Skin** Shading Model is very similar to the Subsurface model, but prioritizes lower performance cost while sacrificing some accuracy. While not physically perfect, this Shading Model often gives nice results for human skin with better performance than the Subsurface method. In the image below, the character's flesh uses the Preintegrated Skin Shading Model.

![Infiltrator demo preintegrated skin](https://dev.epicgames.com/community/api/documentation/image/958c6775-51a9-4215-aaae-db1e57cae358)

When using the Preintegrated Skin Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Subsurface Color
- Ambient Occlusion
- Pixel Depth Offset

## Clear Coat

The **Clear Coat** Shading Model is used to better simulate multilayer Materials that have a thin translucent layer of film over the surface of a standard Material. This Shading Model was specifically designed to model smooth colored films over a non-colored metal. However, you can use this Shading Model with both metal and non-metal surfaces.

Some examples include acrylic or lacquer clear coats, and colored films over metals such as soda cans and car paint.

![Clear coat Material](https://dev.epicgames.com/community/api/documentation/image/ba5f8bda-e499-42af-b1b4-ed703eeb2fa4)

*Note that the flecks were done in the Material Editor and are not part of the Shading Model*

### Dual-Normal Clear Coat

The Clear Coat Shading Model also has an option to add a second Normal Map for the surface that is below the clear coat layer. This enables the Material to more accurately model complex Materials such as carbon fiber and car paints, which have a different geometric or reflective surface than the clear coat layer.

|   |   |
| --- | --- |
| ![Clear Coat with Bottom Normal](https://dev.epicgames.com/community/api/documentation/image/b906425d-e3ce-46a5-b0a9-0586a8183321) | ![Photograph of real-world Clear Coat Material](https://dev.epicgames.com/community/api/documentation/image/d91ce710-4d44-4b2d-b07b-54dfb8001e9f) |
| Clear Coat with Bottom Normal | Actual Photograph |

When using the Clear Coat Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Normal
- World Position Offset
- Clear Coat
- Clear Coat Roughness
- Ambient Occlusion
- Pixel Depth Offset

## Subsurface Profile

The [Subsurface Profile Shading Model](subsurface-profile-shading-model-in-unreal-engine.md) is very similar in nature to both the Subsurface and Preintegrated Skin Shading Model, but it is geared towards higher-end skin rendering. If you are trying to simulate skin, especially human skin, this is the highest quality Shading Model to use for that purpose.

![Standard Shading](https://dev.epicgames.com/community/api/documentation/image/c08acac3-a7b6-4815-a708-4e70707daaea)

_Standard Shading_

![Subsurface Profile Shading](https://dev.epicgames.com/community/api/documentation/image/8e4bfbc2-231b-4a4f-b343-5d1d51feeb7b)

_Subsurface Profile Shading_

When using the Subsurface Profile Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Ambient Occlusion
- Pixel Depth Offset

## Two Sided Foliage

The **Two Sided Foliage** Shading Model allows light transmission through the surface of the Material creating natural, uniform looking results, like light passing through the leaves of a tree. The subsurface color is used to define the amount of light transmission and is used for creating masks for things such as the stems and veins of the leaves.

The Two Sided Foliage Shading Model helps eliminate some issues present in the [Subsurface](shading-models-in-unreal-engine.md#subsurface) scattering model, which works well on skin or thicker surfaces, but is not as accurate for thin surfaces like leaves. Similarly, using the **Default Lit** shading model for foliage can lead to incorrect looking results. In the example below, the Default Lit result appears almost black on the underside surfaces because it does not simulate any sort of light transmission, which is critical for natural looking foliage.

![Default Lit](https://dev.epicgames.com/community/api/documentation/image/cd3d7687-f3e2-4fbd-a89a-57b291347a1e)

_Default Lit_

![Two Sided Foliage](https://dev.epicgames.com/community/api/documentation/image/5d5b8cf0-0c74-4cbb-b3eb-2c6d29e38ad1)

_Two Sided Foliage_

When using the Two Sided Foliage Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Normal
- World Position Offset
- Subsurface Color
- Ambient Occlusion
- Pixel Depth Offset

## Hair

The **Hair** Shading Model enables you to create natural looking hair that simulates multiple specular highlights: one representing the color of light, and another representing a mix of hair and light color.

![Hair shading model example](https://dev.epicgames.com/community/api/documentation/image/1905786d-a5e2-46f5-9755-94cddaea33dd)

When using the Hair Shading Model, you have access to the following inputs:

- Base Color
- Scatter
- Specular
- Roughness
- Emissive Color
- Tangent
- World Position Offset
- Backlit
- Ambient Occlusion
- Pixel Depth Offset

## Cloth

The **Cloth** Shading Model enables you to create Materials that mimic the properties of cloth more accurately. This includes a thin "fuzz" layer across the cloth surface, better simulating the way light interacts with these types of Materials.

![Cloth shading model](https://dev.epicgames.com/community/api/documentation/image/007b0a4b-2625-4d57-880c-d78e45eb9b48)

When using the Cloth Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Fuzz Color
- Cloth
- Ambient Occlusion
- Pixel Depth Offset

## Eye

The **Eye** Shading Model is designed to simulate the surface of an eye, exposing artistic controls for the iris shape and distance. This Shading Model is highly technical and has been developed in a way that produces very strong dependencies between the shader code, the Material, the shape of the geometry, and its UV layout.

> [!TIP]
> Building an eye Material on your own is not recommended without extensive experience in shader development. If you are interested in creating realistic humanoid eyes, Epic recommends extracting the eye geometry from the [Digital Humans](https://docs.unrealengine.com/4.27/Resources/Showcases/DigitalHumans) example project available on the Epic Games Launcher in the **Learn** tab. Use the Material assigned to the eye geometry in that project **as-is**, replacing the necessary textures to suit your purpose.

![Eye shading model example](https://dev.epicgames.com/community/api/documentation/image/acc8676d-fcd8-45e0-bed4-786d28766985)

When using the Eye Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Iris Mask
- Iris Distance
- Ambient Occlusion
- Pixel Depth Offset

## Single Layer Water

The **Single Layer Water** Shading Model enables you to achieve the effect of a transparent water surface while using an **Opaque** Blend Mode. This reduces the cost and complexity of using Materials that require the **Transparent** Blend Mode.

![Shading Model: Default Lit](https://dev.epicgames.com/community/api/documentation/image/9a5269d5-949a-4730-befe-f9f6b425f015)

_Shading Model: Default Lit_

![Shading Model: Single Layer Water](https://dev.epicgames.com/community/api/documentation/image/2aea9b50-22a8-41fc-b57a-e2417dc936a8)

_Shading Model: Single Layer Water_

When using the Single Layer Water Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Ambient Occlusion
- Refraction
- Pixel Depth Offset

> [!NOTE]
> For more information, see [Single Layer Water Shading Model](single-layer-water-shading-model-in-unreal-engine.md).

## Thin Translucent

The **Thin Translucent** Shading Model supports physically based translucent Material types, enabling you to create true tinted or colored glass that handles specular and background objects accurately.

For example, when creating a tinted glass Material, both the white specular highlight and the tinted background are needed. This Shading Model renders both in a single pass with a physically based shader that accounts for light bounces from the air into the glass, and from the glass into the air.

![Shading Model: Transparency](https://dev.epicgames.com/community/api/documentation/image/a9879a20-9dfd-4842-9b1b-9eedd6d3e5bd)

_Shading Model: Transparency_

![Shading Model: Thin Transparency](https://dev.epicgames.com/community/api/documentation/image/f0f4664a-86a7-4015-b9b4-45b3e0c706ad)

_Shading Model: Thin Transparency_

When using the Thin Translucent Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Opacity
- Normal
- World Position Offset
- Ambient Occlusion
- Pixel Depth Offset

## From Material Expression

The **From Material Expression** (or Per-Pixel) shader model is an advanced feature enabling you to combine multiple Shading Models into a single Material (or Material Instance) through logic in the Material Graph.

When the **Shading Model** is set to **From Material Expression**, the **Shading Model** input is enabled and you can use the **Shading Model** node in your Material Graph to set it.

![From Material Expression example](https://dev.epicgames.com/community/api/documentation/image/8c8a494b-7e40-4cf3-afef-6a0777f0d213)

![Blend Material attributes example](https://dev.epicgames.com/community/api/documentation/image/ed40f8d8-5d38-4db3-a28c-944a1a29b11c)

When using the From Material Expression Shading Model, you have access to the following inputs:

- Base Color
- Metallic
- Specular
- Roughness
- Emissive Color
- Normal
- World Position Offset
- Ambient Occlusion
- Pixel Depth Offset
- Shading Model

For additional information and example use cases, see [From Material Expression](from-material-expression-shading-model-in-unreal-engine.md) shading model.
