# Stationary Light Mobility

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/stationary-light-mobility-in-unreal-engine

> Application Version: 5.8

Lights that have their Mobility set to **Stationary** are lights that are intended to stay in one position, but are able to change in other ways, such as their brightness and color. This is the primary way they differ from [Static Lights](https://dev.epicgames.com/documentation/unreal-engine/static-light-mobility-in-unreal-engine?application_version=5.8), which cannot change in any way during gameplay.

Of the three light mobilities to choose from, Stationary lights have the highest quality, medium mutability, and medium performance cost.

Stationary Lights use both dynamic and static lighting to achieve its result, with indirect lighting and shadowing being stored within lightmaps for the Level. Direct shadows are stored within shadow maps. These lights make use of Distance Field Shadows, meaning that their shadows can remain crisp even with fairly low lightmap resolutions on lit objects.

## Stationary Direct Lighting

Stationary Lights use both dynamic direct lighting and static indirect lighting to achieve its result. The indirect lighting and shadowing is stored in lightmaps, while direct shadowing is stored in shadow maps. Because Stationary Lights are rendered dynamically using deferred shading, their brightness and color is able to change at runtime, and also support [Light Functions](building-virtual-worlds\lighting-and-shadows\features-of-lights\light-functions) and [IES Profiles](https://dev.epicgames.com/documentation/unreal-engine/using-ies-light-profiles-in-unreal-engine?application_version=5.8) in the same way.

Stationary Lights also have high quality analytical specular, like [Movable Lights](https://dev.epicgames.com/documentation/unreal-engine/movable-light-mobility-in-unreal-engine?application_version=5.8).

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101613,
  "caption_left": "Stationary Directional Light | with Movable objects",
  "image_right_id": 27101614,
  "caption_right": "Static Directional Light | with Movable objects",
  "image_left": {
    "id": 27101613,
    "file_name": "stationary-light-with-movable-objects.png",
    "file_size": 3211189,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:58:35.386+00:00",
    "height": 1040,
    "width": 1849,
    "storage_key": "86f919e6-8c51-4c84-b8c6-f1ed30ac40cc",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101614,
    "file_name": "static-light-with-movable-objects.png",
    "file_size": 3197458,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:58:35.475+00:00",
    "height": 1040,
    "width": 1849,
    "storage_key": "e0dfa607-91df-4785-a0af-85a6ae8c49ec",
    "context": "documentation"
  },
  "image_left_storage_key": "86f919e6-8c51-4c84-b8c6-f1ed30ac40cc",
  "image_right_storage_key": "e0dfa607-91df-4785-a0af-85a6ae8c49ec",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Stationary Light Shadowing

Only four or fewer shadow-casting Stationary Lights can overlap one another or any single piece of geometry in the Level, meaning that in some cases you will have fewer Stationary lights that can overlap in some parts of your Level. Shadowing cannot affect the overlap test, so the Directional Light typically requires a channel from the entire Level it is in, even areas that may be underground or hidden by other geometry. Once the channel limit is reached, any further overlapping lights use dynamic whole scene shadows instead, which brings with it considerable performance cost.

When more than four Stationary Lights overlap, the light icon will change to one with a **Red X** over the offending light until the overlap limit is resolved. There is a **Stationary Light Overlap** visualization mode that highlights offending lights in red until the overlap is resolved.

Enable the **Stationary Light Overlap** visualization from the Level Editor **View Mode > Optimization Viewmodes** dropdown selection.

![level editor menu stationary light overlap visualization](https://dev.epicgames.com/community/api/documentation/image/c542fead-fb81-4ea0-933a-453b75432ecb)

### Stationary Indirect Lighting on Opaque Materials

[Lightmass](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.8) generates distance field shadow maps for Stationary Lights on Static objects during the lighting build process. Distance field shadow maps provide accurate shadow transitions, even at lower resolutions, and incur very little runtime cost. Note that lightmaps require uniquely unwrapped UVs on all meshes that have their mobility set to Static and have indirect lighting from a Static or Stationary light source.

![Image](https://dev.epicgames.com/community/api/documentation/image/535538df-d407-47f2-9a37-0810c319fe23)

_Accurate shadowing of a Static Mesh Actor onto opaque surfaces._

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Lighting must be built to display shadows from Stationary or Static light sources, otherwise dynamic shadows are used.",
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

### Stationary Indirect Lighting on Translucent Materials

Translucency receives shadowing at low cost with Stationary Lights since Lightmass precomputes a shadow depth map from Static geometry in the Level. That shadow depth is applied to translucency at runtime. This form of shadowing is fairly coarse and only captures shadowing in meters.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101616,
  "caption_left": "Unshadowed Translucency",
  "image_right_id": 27101619,
  "caption_right": "Translucency receiving static shadowing | from a Directional Light",
  "image_left": {
    "id": 27101616,
    "file_name": "1OriginalCropped.png",
    "file_size": 1328833,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:58:35.576+00:00",
    "height": 960,
    "width": 1412,
    "storage_key": "901ff5ab-a09f-477c-ba39-880df8a74820",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101619,
    "file_name": "1ShadowedCropped.png",
    "file_size": 1288125,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:58:35.654+00:00",
    "height": 960,
    "width": 1412,
    "storage_key": "79f86862-0f2c-4583-a357-9bc34370eb33",
    "context": "documentation"
  },
  "image_left_storage_key": "901ff5ab-a09f-477c-ba39-880df8a74820",
  "image_right_storage_key": "79f86862-0f2c-4583-a357-9bc34370eb33",
  "context": "documentation",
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
      "content": "The resolution of the static shadow depth map is controlled with <code>StaticShadowDepthMapTransitionSampleDistanceX</code> and <code>StaticShadowDepthMapTransitionSampleDistanceY</code> in the <code>BaseLightmass.ini</code> configuration file. It has a default value of 100, meaning one texel every meter.",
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

### Stationary Light Dynamic Shadowing

Dynamic objects, such as Static Meshes with their Mobility set to Movable and Skeletal Meshes, must integrate into the world from shadow maps, which is accomplished with per object shadows. Each Movable object creates two dynamic shadows from a given Stationary Light: a shadow to handle the static world *onto the movable object*, and a shadow to handle the movable object *casting onto the world*.

With this setup, the only shadowing cost for Stationary Lights comes from the Movable objects it affects. It also means the cost can vary from very little to a large amount depending on how many Movable objects there are. With enough Movable objects being affected, it's actually more efficient to use a light with its Mobility set to Movable.

In the example scene below, a Stationary Directional Light is used to light the scene. The spheres have their Mobility set to **Movable** with the rest of the scene set to **Static**. Lighting has been built for the scene. The per object shadow frustums of each Movable sphere integrates seamlessly with the scene by receiving shadows from the objects behind and casting their own shadows that blend with the ones on the ground.

![Image](https://dev.epicgames.com/community/api/documentation/image/b8b0b398-2698-448b-9116-429efd12e487)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Per object shadows used by Movable components apply a shadow map to the object's bounds, therefore the bounds of the object must be accurate. For Skeletal Meshes, this means they should have a Physics Asset. For Particle Systems, a fixed bounding box must be large enough to contain all particles it generates.",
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

#### Stationary Directional Light Dynamic Shadowing

Directional Stationary Lights are special in that they support whole scene shadows through **Cascaded Shadow Maps** at the same time as precomputed static shadowing. This is useful in scenes with lots of animating foliage where you want to have moving shadows around the player but do not want to pay the cost of having many levels of cascaded shadow maps covering a large view range at a larger cost.

A Directional Stationary Light uses Cascaded Shadow Maps for direct shadowing near the player within a specified range with **Dynamic Shadow Distance StationaryLight** (in the **Cascaded Shadow Maps** category). Any shadows beyond this distance fades into precomputed static shadows stored in lightmaps. By default, all Directional Stationary Lights start with a value of 0, meaning there is no dynamic shadowing taking place.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To save performance when you have a lot of Movable objects in the scene but want to use a smaller dynamic shadow distance, keep <strong>Inset Shadows For Movable Objects</strong> enabled (it's on by default). It allows for movable objects to have a shadow even when they are outside of the cascaded shadow maps range and reduces shadowing cost significantly if there are many movable objects in the scene.",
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

### Stationary Light Indirect Shadowing

Stationary Lights store their indirect lighting in lightmaps when lighting is built for the Level, just like Static Lights do. Indirect Lighting cannot be modified without invalidating lighting and needing to be rebuilt with exception to changing the Light's **Intensity** and **Light Color**. However, this does not affect the intensity or colors of the baked shadows.

A **Post Process Volume** does enable indirect shadows intensity and color to be changed using the **Global Illumination** category properties for **Indirect Lighting Color** and **Indirect Lighting Intensity**.

If your project uses Lumen Global Illumination, the indirect lighting baked into lightmaps isn't used. Lumen calculates a Stationary light's bounce lighting at runtime instead, so it follows changes to the light.

#### Use Area Shadows for Stationary Lights

By default, Static Lights automatically use area shadows — crisp, hard shadowing near surface contacts with softer shadows the farther surfaces are apart from one another — when building lighting. For Stationary Lights, the property **Use Area Shadows for Stationary Light** enables soft area shadowing for any Static geometry in the scene affected by this light.

This property is enabled on Stationary Lights under the **Lightmass** section in the Light's **Details** panel.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27101621,
  "caption_left": "Default Stationary Shadows | for Static Geometry",
  "image_right_id": 27101622,
  "caption_right": "Area Shadows Enabled | for Static Geometry",
  "image_left": {
    "id": 27101621,
    "file_name": "UniformPenumbraSharp.png",
    "file_size": 702682,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:58:35.741+00:00",
    "height": 539,
    "width": 931,
    "storage_key": "5d5bb878-c55c-47c7-8590-cc333e57e92c",
    "context": "documentation"
  },
  "image_right": {
    "id": 27101622,
    "file_name": "AreaShadows.png",
    "file_size": 693437,
    "content_type": "image/png",
    "created_at": "2026-11-09T17:58:35.806+00:00",
    "height": 533,
    "width": 921,
    "storage_key": "bbcecd4b-f241-41c9-ad82-d989ba5ce713",
    "context": "documentation"
  },
  "image_left_storage_key": "5d5bb878-c55c-47c7-8590-cc333e57e92c",
  "image_right_storage_key": "bbcecd4b-f241-41c9-ad82-d989ba5ce713",
  "context": "documentation",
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
      "content": "<strong>Use Area Shadows for Stationary Light</strong> is only available on Stationary Lights and require higher lightmap resolutions for good results.",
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
