# Lighting Channels

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-lighting-channels-in-unreal-engine

> Application Version: 5.8

An overview of using channels of a light source to light specific surfaces.

**Lighting Channels** allow dynamic lights to only affect objects when their lighting channels overlap. This is primarily intended for cinematic use to give users powerful control over how **Actors** are lit. At the moment, **Unreal Engine** supports up to 3 lighting channels.

## Usage

By default, Directional Lights, Spot Lights, Point Lights, Rect Lights, and all Actors that can be affected by lights (Static Meshes, Skeletal Meshes, etc.) have **Lighting Channel 0** enabled. If you would like a lightable **Actor** to be affected by another **Lighting Channel**, you must enable that channel on both the Actor and the light.

### Example

![Example of using Lighting Channels](https://dev.epicgames.com/community/api/documentation/image/1d4746ff-7ddc-4f46-9ade-c4559b6eb156)

In the above image, the white Directional Light can only affect **Channel 0**, which includes the mannequin on the left and the background Static Meshes, while the purple Point Light can only affect **Channel 1**, which only includes the mannequin on the right.

You can see how the properties are set here:

![Properties for setting up the Lighting Channels](https://dev.epicgames.com/community/api/documentation/image/dc4adc5a-e9ed-42f7-8f95-4f59fd660a96)

*Click for full image.*

For lights, the property can be found in the **Advanced** pulldown menu of the **Light** category in the **Details** panel. For Actors that can be lit, you can find the **Lighting Channels** properties in the advanced section of the **Lighting** category of the **Details** panel.

## Limitations

Lighting channel influence is applied dynamically. This means it won't work with Static Lights or Static Mesh Actors with Static Mobility. Static Mesh Actors with **Mobility** set to **Movable** do work, however. You'll need to use either **Stationary** or **Movable** lights. On Static lights, the **Lighting Channels** property is greyed out.

Lighting channels will only affect direct lighting on opaque materials. Translucent materials only support lighting channels when they use forward shading, not the translucency lighting volume.

## Performance

The performance impact of using **Lighting Channels** is minimal, but also non-zero. In a scene with 1 directional light, Radeon 7870, at 1080p for example:

| Lighting Channels Status | Time in ms |
| --- | --- |
| **off** | 0.42ms StandardDeferredLighting 1 draws 1 prims 3 verts |
| **on** | 0.08ms CopyStencilToLightingChannels 1 draws 1 prims 3 verts 0.45ms StandardDeferredLighting 1 draws 1 prims 3 verts |

## On Mobile

Lighting Channels work on mobile renderers with the following features supported:

- Multiple directional lights are supported in different channels.
- Each primitive can only be affected by one directional, and it will use the directional light from the first lighting channel it has set.
- CSM shadows from stationary or movable directional lights cast only on primitives with matching lighting channels.
- Dynamic point lights fully support lighting channels.
