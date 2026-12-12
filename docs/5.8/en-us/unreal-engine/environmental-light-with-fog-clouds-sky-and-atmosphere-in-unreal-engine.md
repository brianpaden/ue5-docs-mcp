# Environmental Light with Fog, Clouds, Sky and Atmosphere

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/environmental-light-with-fog-clouds-sky-and-atmosphere-in-unreal-engine

> Application Version: 5.8

Unreal Engine provides a set of components that allow for designers and artists to create immersive worlds with physically based lighting at large — or even small — scale while working efficiently to do so. These environment lighting components for atmosphere, clouds, fog, and lighting all work seamlessly together to create a unified experience that supports fully dynamically lit worlds.

The tools and features in this page will help you get started with creating your own worlds.

## Light Mixer

The **Light Mixer** is a dockable editor window where you can add, edit, and reference properties of Directional, Point, Spot, and Rect Lights in your Level.

For artists and designers, this window simplifies and can speed up your workflow by having them available and editable in one location. This includes lights that are components of scene Actors or of Blueprints. You can use Collections to organize them as well.

![Light Mixer Panel](https://dev.epicgames.com/community/api/documentation/image/1e8ac9e3-84b1-4ded-84ea-c649d4b66cf1)

For more information, see [Light Mixer](https://dev.epicgames.com/documentation/unreal-engine/using-the-light-mixer-in-unreal-engine?application_version=5.8).

## Environment Light Mixer

The **Environment Light Mixer** is a dockable editor window where you can add, edit, and reference properties of environment lighting components for sky, clouds, atmosphere lights, a sky light, and height fog.

For artists and designers, this window simplifies and can speed up your workflow by having them all available in one location.

![Image](https://dev.epicgames.com/community/api/documentation/image/8ebf2cd9-acf7-45d9-b8d0-2b760fb4dfde)

For more information, see [Environment Light Mixer](https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.8).

## Fog Effects

Fog effects are useful for adding ambiance to the world and setting the mood for environments. This includes creating multi-layered fog for high and low-lying areas, and volumetric effects for light shafts.

![volumetric fog](https://dev.epicgames.com/community/api/documentation/image/4c052ed9-d873-4b47-a5fd-9d632bbf34a7)

The [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8) includes its own scattering and height fog simulation, but also works well with the Exponential Height Fog to support all types of lights in the scene.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27100313,
  "caption_left": "Sky Atmosphere's Height Fog",
  "image_right_id": 27100315,
  "caption_right": "Sky Atmosphere | with Exponential Height Fog",
  "image_left": {
    "id": 27100313,
    "file_name": "SkyAtmos_HeightFog.png",
    "file_size": 2924348,
    "content_type": "image/png",
    "created_at": "2026-11-09T16:50:29.604+00:00",
    "height": 1014,
    "width": 1916,
    "storage_key": "49ca714e-6ea3-41df-8a34-ee551a98ed2f",
    "context": "documentation"
  },
  "image_right": {
    "id": 27100315,
    "file_name": "ExpoHeightFog_2.png",
    "file_size": 2744450,
    "content_type": "image/png",
    "created_at": "2026-11-09T16:50:29.694+00:00",
    "height": 1014,
    "width": 1916,
    "storage_key": "37f66ea6-2f40-44fb-b596-d740e801b020",
    "context": "documentation"
  },
  "image_left_storage_key": "49ca714e-6ea3-41df-8a34-ee551a98ed2f",
  "image_right_storage_key": "37f66ea6-2f40-44fb-b596-d740e801b020",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

When the Project Setting **Support Sky Atmosphere Affecting Height Fog** is enabled, any contribution from Exponential Height Fog is additive. The Sky Atmosphere's height fog is applied on top of the Exponential Height Fog colors. However, should the **Fog Inscattering Color** and **Directional Inscattering Color** be set to black, the Sky Atmosphere will directly affect and influence the coloring of any Exponential Height Fog in the scene.

Additionally, you can use locally placed fog volumes, called Local Fog Volumes, to create fog effects in large or small areas of your scene. These local fog volumes support all platforms and volumetric fog effects when enabled.

![Placed Local Fog Volumes in a scene.](https://dev.epicgames.com/community/api/documentation/image/6f5eeabb-3500-4211-944c-9b47a912547b)

### Fog Effects Topics

- [Related Document](en-us/unreal-engine/exponential-height-fog-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/local-fog-volumes-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/volumetric-fog-in-unreal-engine.md)

## Atmosphere, Cloud, and World Lighting Effects

The lighting components for Sky Atmosphere, Volumetric Clouds, Directional Lights, and Sky Light make up the majority of your environment lighting. These components all work seamlessly together to make dynamically lit large worlds possible.

![environment lighting components](https://dev.epicgames.com/community/api/documentation/image/df83f6ac-93d4-40e0-ad72-fe4c4611a93a)

In your Levels, you can use the following components:

- Up to two Directional Lights for the sun and moon, two suns, or any combination.
- A single Sky Light with optional real-time capturing.
- A Sky Atmosphere with its own height fog.
- Volumetric Clouds with or without a sky dome mesh.

With **Real Time Capture** enabled on the Sky Light, use the keyboard shortcut **Right Ctrl + L** (first Directional Light) or **Right Ctrl + Right Shift + L** (second Directional Light) in combination with moving the mouse to change lighting dynamically and see the results instantly.

[Video: 1_mranvqz3](https://dev.epicgames.com/community/api/cms/videos/1_mranvqz3/embed.html)

### Atmosphere, Clouds, and World Lighting Topics

- [Related Document](en-us/unreal-engine/sky-atmosphere-component-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/volumetric-cloud-component-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/directional-lights-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/sky-lights-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/heterogeneous-volumes-in-unreal-engine.md)

### Atmosphere, Clouds, and World Lighting Properties Reference

- [Related Document](en-us/unreal-engine/sky-atmosphere-component-properties-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/volumetric-cloud-component-properties-in-unreal-engine.md)

## Material and Sparse Volume Texture Assets

- [Related Document](en-us/unreal-engine/sparse-volume-textures-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/volumetric-cloud-material-in-unreal-engine.md)
