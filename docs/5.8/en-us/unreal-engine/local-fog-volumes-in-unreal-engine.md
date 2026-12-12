# Local Fog Volumes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/local-fog-volumes-in-unreal-engine

> Application Version: 5.8

After applying [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8) or [Exponential Height Fog](https://dev.epicgames.com/documentation/unreal-engine/exponential-height-fog-in-unreal-engine?application_version=5.8) to a world, you can add local variations to the fog using **Local Fog Volumes**. A local fog volume is a placeable actor containing a spherical area of fog that fades out radially.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27100422,
  "caption_left": "A scene with placed local fog volumes with | atmosphere and height fog.",
  "image_right_id": 27100423,
  "caption_right": "A scene using only atmosphere and height fog.",
  "image_left": {
    "id": 27100422,
    "file_name": "lfv-withfog.png",
    "file_size": 6274363,
    "content_type": "image/png",
    "created_at": "2026-11-09T16:52:29.718+00:00",
    "height": 1190,
    "width": 2518,
    "storage_key": "b903136a-f212-49b9-8fe8-5ffe754e68b0",
    "context": "documentation"
  },
  "image_right": {
    "id": 27100423,
    "file_name": "lfv-withoutfog.png",
    "file_size": 6369424,
    "content_type": "image/png",
    "created_at": "2026-11-09T16:52:29.893+00:00",
    "height": 1190,
    "width": 2518,
    "storage_key": "d1897f64-34d9-4fbc-86b8-edf1f1e171f0",
    "context": "documentation"
  },
  "image_left_storage_key": "b903136a-f212-49b9-8fe8-5ffe754e68b0",
  "image_right_storage_key": "d1897f64-34d9-4fbc-86b8-edf1f1e171f0",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

[Volumetric Fog](https://dev.epicgames.com/documentation/unreal-engine/volumetric-fog-in-unreal-engine?application_version=5.8) can also be used to create local variation in fog, using meshes and materials instead of local fog volumes. Volumetric fog provides shadowing and lighting effects, as well as different shapes of fog, but it requires a higher performance cost and does not work on some low-end platforms. Local fog volumes work across low-end and high-end platforms with multiple scalability levels, and provide consistent visuals with other fog and lighting systems. You can also use both features together. The following table compares the two features.

| Local Fog Volumes | Volumetric Fog |
| --- | --- |
| Sphere shape, radial falloff | Any mesh shape, any falloff shape |
| Visible at any distance, voxelised when close to the camera | Visible only in a set range, voxelised anywhere in that range |
| No volumetric shadowing and lighting | Volumetric shadowing and lighting |
| Works on all platforms | Does not work on all platforms |

The order of composition when using local fog volumes with other volumetric elements is:

1. Sky Atmosphere Aerial Perspective
2. Exponential Height Fog
3. Other Local Fog Volumes
4. Volumetric Fog (when enabled)

## Using Local Fog Volumes

You can place local fog volumes anywhere in your game world. It is a sphere of participating media representing a mixture of exponential height fog combined with a radially faded out fog. Each local fog volume can be independently translated, rotated, and uniformly scaled to fit your scene.

You can add a local fog volume to your scene using the **Create** menu from the **Visual Effects** category, or you can use the **Place Actors** panel.

[Video: V_lZWLhe](https://dev.epicgames.com/community/api/cms/videos/V_lZWLhe/embed.html)

*A local fog volume is added to the scene and scaled, translated, and rotated. Non-uniform scaling is not supported.*

### Using Local Fog Volumes with Volumetric Fog

You can use local fog volumes with [Volumetric Fog](building-virtual-worlds\lighting-and-shadows\environmental-lighting\volumetric-fog), which provides volumetric shadowing and lighting within these volumes but at a higher performance cost.

To use volumetric fog with local fog volumes, check the box for the **Volumetric Fog** property in the **Exponential Height Fog** details panel. Below is an example scene with and without volumetric fog enabled.

|   |   |
| --- | --- |
| ![Local fog volume only](https://dev.epicgames.com/community/api/documentation/image/22eff9e3-5339-4858-8a5f-28efe2d49139) | ![Local fog volume with volumetric fog enabled.](https://dev.epicgames.com/community/api/documentation/image/e77881aa-a42c-48c6-9b87-2692e43ba1a5) |
| Local Fog Volume only | Local Fog Volume with Volumetric Fog enabled |

## Local Fog Volume Properties and Project Settings

Local Fog Volumes contain the following properties:

![Local Fog Volume Details Panel Settings](https://dev.epicgames.com/community/api/documentation/image/6693ef20-99ca-4d4b-8fcf-c729fc2b1a48)

| Property | Description |
| --- | --- |
| Radial Fog Distribution |   |
| **Radial Fog Density** | The density of the radial fog represents its extinction coefficient at the center of the sphere. The final look of the volume is determined by combining the “Coverage = 1 - Transmittance” of both radial and height fog in order to achieve both soft edges and height fog. |
| Height Fog Distribution |   |
| **Height Fog Density** | The density of the height fog represents its extinction coefficient at height 0 in the unit sphere. The final look of the volume is determined by combining the “Coverage = 1 - Transmittance” of both radial and height fog in order to achieve both soft edges and height fog. |
| **Height Fog Falloff** | Controls how the density decreases as height increases. Smaller values make the visible transition larger. 1.0 is the lowest value before visual artifacts are visible at the horizon. |
| **Height Fog Offset** | Height offset relative to the actor’s Z position. |
| Shading |   |
| **Scattering Distribution** | Controls the phase “G” parameter, describing the scattering within this fog volume. |
| **Fog Albedo** | Sets the albedo color of this fog volume. The albedo is the base color before any lighting has been applied. |
| **Fog Emissive** | Controls the emissive color of this fog volume. |
| **Start Distance** | The distance from the camera, in centimeters, after which this volume starts to appear. It can't be closer than the global start distance set by `r.LocalFogVolume.GlobalStartDistance`, which is 10 meters by default. |
| Sorting |   |
| **Fog Sort Priority** | The priority can be used as a way to override the sorting by distance. A lower value means the volume is considered further away. For example, it will draw behind volumes with higher priorities. |

The Project Settings contains the following properties for local fog volumes found in the **Engine > Rendering** section:

![Local Fog Volume project settings.](https://dev.epicgames.com/community/api/documentation/image/ee8fd16b-32e1-4364-8a12-8bc43d365cc4)

| Project Setting | Description |
| --- | --- |
| Translucency |   |
| **Local Fog Volume Apply on Translucent** | Enables sampling of local fog volumes on translucent elements. Only per-vertex evaluation is supported. Requires Support Local Fog Volumes and an editor restart. |
| Optimizations |   |
| **Support Local Fog Volumes** | Enables rendering support for local fog volume components. Disable it in projects that don't use local fog volumes to improve performance. Changing this setting requires an editor restart. |

### Fog Shading

You can use the **Shading** properties to define the artistic look of fog with the albedo color, emissive color, and scattering distribution.

The **Fog Albedo** defines the color of the fog when interacting with light sources, such as the sun and sky. You can use the color picker to select a color for the fog.

|   |   |   |
| --- | --- | --- |
| ![Albedo Color White](https://dev.epicgames.com/community/api/documentation/image/e5151111-79da-4306-8194-139dbe899247) | ![Albedo Color Green](https://dev.epicgames.com/community/api/documentation/image/3ec81405-37ab-4bff-966a-1464e821886f) | ![Albedo Color Brown](https://dev.epicgames.com/community/api/documentation/image/e3b8fbde-6970-46ce-92c6-7c3648463dad) |
| Albedo Color: White (Default) | Albedo Color: Green | Albedo Color: Brown |

The **Fog Emissive** defines the color of the light emitted by the fog. The emitted light follows the same density as the local fog volume. You can use the color picker to select an emissive color for the fog.

|   |   |   |
| --- | --- | --- |
| ![No emissive applied](https://dev.epicgames.com/community/api/documentation/image/e3f2e2ea-ad33-4688-9ffd-9092bb85d6fb) | ![Emissive color green](https://dev.epicgames.com/community/api/documentation/image/4e761353-6fe6-4daf-8d11-cb0234c689d0) | ![Emissive color red](https://dev.epicgames.com/community/api/documentation/image/0eae9f15-0d10-4dd3-b7ad-fcfe8b86ac0a) |
| Emissive Color: None (Default) | Emissive Color: Green | Emissive Color: Red |

The **Scattering Distribution** controls how much the incoming light scatters in various directions. Zero scatters light equally in all directions while something closer to a value of 1 scatters predominantly in the direction of the light.

```json
{
  "type": "sequence_slider",
  "caption": "Drag the slider to see Local Fog Scattering Distribution changes from low to high starting with 0, 0.25 , 0.5, 0.75, 0.98, and 0.99",
  "images": [
    {
      "image_id": 27100424,
      "storage_key": "e84ac201-4266-4dc4-9209-5372dfcd460f",
      "context": "documentation",
      "image": {
        "id": 27100424,
        "file_name": "lfv-scatteringdist-1.png",
        "file_size": 2432016,
        "content_type": "image/png",
        "created_at": "2026-11-09T16:52:30.100+00:00",
        "height": 791,
        "width": 1600,
        "storage_key": "e84ac201-4266-4dc4-9209-5372dfcd460f",
        "context": "documentation"
      }
    },
    {
      "image_id": 27100425,
      "storage_key": "cb1d2171-b2d9-4beb-acbd-1998a8937738",
      "context": "documentation",
      "image": {
        "id": 27100425,
        "file_name": "lfv-scatteringdist-2.png",
        "file_size": 2471633,
        "content_type": "image/png",
        "created_at": "2026-11-09T16:52:30.184+00:00",
        "height": 791,
        "width": 1600,
        "storage_key": "cb1d2171-b2d9-4beb-acbd-1998a8937738",
        "context": "documentation"
      }
    },
    {
      "image_id": 27100426,
      "storage_key": "5d298361-21fd-4534-ae63-e8c036a4560b",
      "context": "documentation",
      "image": {
        "id": 27100426,
        "file_name": "lfv-scatteringdist-3.png",
        "file_size": 2424937,
        "content_type": "image/png",
        "created_at": "2026-11-09T16:52:30.264+00:00",
        "height": 791,
        "width": 1600,
        "storage_key": "5d298361-21fd-4534-ae63-e8c036a4560b",
        "context": "documentation"
      }
    },
    {
      "image_id": 27100427,
      "storage_key": "ab6b3c33-b13e-4596-ba95-5e48e2db1625",
      "context": "documentation",
      "image": {
        "id": 27100427,
        "file_name": "lfv-scatteringdist-4.png",
        "file_size": 2361787,
        "content_type": "image/png",
        "created_at": "2026-11-09T16:52:30.384+00:00",
        "height": 791,
        "width": 1600,
        "storage_key": "ab6b3c33-b13e-4596-ba95-5e48e2db1625",
        "context": "documentation"
      }
    },
    {
      "image_id": 27100428,
      "storage_key": "ef6dc141-9008-46da-b91e-b3f8e774d601",
      "context": "documentation",
      "image": {
        "id": 27100428,
        "file_name": "lfv-scatteringdist-5.png",
        "file_size": 2388884,
        "content_type": "image/png",
        "created_at": "2026-11-09T16:52:30.474+00:00",
        "height": 791,
        "width": 1600,
        "storage_key": "ef6dc141-9008-46da-b91e-b3f8e774d601",
        "context": "documentation"
      }
    },
    {
      "image_id": 27100429,
      "storage_key": "57d9b05c-8c00-4b39-ae95-d15bf48f69af",
      "context": "documentation",
      "image": {
        "id": 27100429,
        "file_name": "lfv-scatteringdist-6.png",
        "file_size": 2601697,
        "content_type": "image/png",
        "created_at": "2026-11-09T16:52:30.567+00:00",
        "height": 791,
        "width": 1600,
        "storage_key": "57d9b05c-8c00-4b39-ae95-d15bf48f69af",
        "context": "documentation"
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
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To have volumetric fog light shafts, volumetric fog must be enabled and the scattering distribution needs to be closer to zero. The default scattering distribution of 0.2 is a good starting point.",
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

### Fog Distribution

The distribution of fog controls how much light passes through the fog volume with properties for density, falloff, and height offset. These properties are similar to those found in the Exponential Height Fog component.

The **Radial Fog Density** and **Height Fog Density** control the look of the volume to achieve both soft edges and height fog.

![Radial Fog and Height Fog Densities](https://dev.epicgames.com/community/api/documentation/image/83e1e72a-ba62-4d2c-8e54-f2bbb2f7417e)

*Examples of local fog volumes. (Left to Right) Fog with radial density, fog with height density, and fog with a combination of radial and height densities.*

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The phase function of a local fog volume controls the uniformity of the light within the volume. Shadows and light functions are ignored because the lighting is evaluated using fast analytical integrals.",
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

The **Height Fog Falloff** controls how the density of the fog decreases as the height increases. Smaller values make larger visible transitions, whereas larger values have smaller transitions.

|   |   |   |
| --- | --- | --- |
| ![Height Fog Falloff: 500](https://dev.epicgames.com/community/api/documentation/image/3b21c174-2926-4953-b79f-0fb088b3f24b) | ![Height Fog Falloff: 1000](https://dev.epicgames.com/community/api/documentation/image/75a56bad-027b-4df1-845d-b554a8970be3) | ![Height Fog Falloff: 2500](https://dev.epicgames.com/community/api/documentation/image/d67d9b13-8e01-43dc-8a87-305d1ebf9e12) |
| Height Fog Falloff: 500 | Height Fog Falloff: 1000 (Default) | Height Fog Falloff: 2500 |

The **Height Fog Offset** moves the center of the height fog relative to the actor’s Z (up) position within the local fog volume. Using a lower offset moves the fog down within the radial volume, whereas higher values move it vertically.

|   |   |   |
| --- | --- | --- |
| ![Height Fog Offset: -0.12](https://dev.epicgames.com/community/api/documentation/image/d999c6da-8e53-494a-8bad-56522fb2fc33) | ![Height Fog Offset: 0](https://dev.epicgames.com/community/api/documentation/image/1d0b35a9-2796-4cf8-a68d-0a71044315d9) | ![Height Fog Offset: 0.12](https://dev.epicgames.com/community/api/documentation/image/39a11858-9a44-4c2f-b9be-057525158183) |
| Height Fog Offset: -0.12 | Height Fog Offset: 0 (Default) | Height Fog Offset: 0.12 |

### Fog Sort Priority

Local fog volumes are composited on screen according to the distance of their center to the camera view. This allows you to control their sort order by applying a priority for them when they happen to overlap. When volumetric fog is enabled in the exponential height fog settings, local fog volumes are voxelized into volumetric representation — local fog volumes are not sorted, instead they are voxelized as overlapping participating media. Lighting can also cause fog when shadow casting is enabled for volumetric fog.

Below are two examples showing overlapping local fog volumes without and with volumetric fog enabled.

|   |   |
| --- | --- |
| ![Two local fog volumes with different color composited.](https://dev.epicgames.com/community/api/documentation/image/d30643d0-0379-4221-9e55-67a13a7e3073) | ![Two local fog volumes with different color composited with volumetric fog enabled.](https://dev.epicgames.com/community/api/documentation/image/9b8dd083-0be1-41c7-b82c-ebc115deec31) |
| Two local Fog Volumes of different color composited. | Two Local Fog Volumes with different color composited with Volumetric Fog enabled. |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Because volumetric fog is voxelized as participating media, and not sorted, it can result in visuals that look different. For example if the scattering distribution (Phase function) is different from that of the volumetric fog’s, the result could look different.",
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

When volumetric fog is enabled, fog is voxelized to sort appropriately. However, when local fog volumes are used without volumetric fog, you can use the **Fog Sort Priority** setting to override sorting by distance. Lower values means the volume is considered farther away — the volume will draw behind others. Larger values will consider the volume closer to the camera and thus should render on top of others.

Because you can have multiple overlapping local fog volumes, sorting is useful when you want larger ambient local fog to always be behind smaller, more intense volumes. In these situations, local fog will always mix well when viewed close up, even without volumetric fog enabled, like in the example scene below.

|   |   |
| --- | --- |
| ![Two overlapping local fog volumes viewed from ground level.](https://dev.epicgames.com/community/api/documentation/image/99e7d455-ee67-44af-adcc-4ce25ea97c86) | ![two overlapping local fog volumes viewed from above.](https://dev.epicgames.com/community/api/documentation/image/1f8f4229-6cc1-475e-8377-2feb3411f7e3) |
| Two overlapping local fog volumes viewed at ground level. | Two overlapping local fog volumes viewed from above. |

## Performance and Debugging

The following are some suggestions for improving performance and debugging content related to local fog volumes:

- Local fog volumes are culled using screen tiles — where the screen is divided into small squares called tiles — making their cost similar to dynamic lights added to the scene since their cost is related to the extent of the space on screen they use. You can visualize the extent of the cost in screen space using the console command `r.LocalFogVolume.TileDebug`. **1** shows the local fog volume count as a color per tile. **2** shows the local fog volume count as a color per tile and the effect of the pixel discard/clipping.
- On lower-end hardware, a good practice to have is to limit multiple volumes from overlapping one another. This reduces the number of volumes to process per pixel when the camera is completely inside of them.

### Local Fog Volume Tile Debug

You can visualize local fog volumes culling per screen tile using the console command `r.LocalFogVolume.TileDebug`.

Use one of the following values:

- **1** shows the local fog volume count as a color per screen tile.
- **2** shows the local fog volume count as a color per screen tile and the effect of the pixel discard/clipping.

The examples in the scene below demonstrate multiple local fog volumes, some close together and some overlapping.

![Local fog volume examples with overlapping for debugging purposes.](https://dev.epicgames.com/community/api/documentation/image/4fc343bf-3701-4e1f-a02d-f6c24981d475)

Below shows what the tile debug views look like when enabled using the example scene above.

|   |   |
| --- | --- |
| ![Tile Debug View 1](https://dev.epicgames.com/community/api/documentation/image/84c45d15-a475-4a03-a528-8ab4790daad0) | ![Tile Debug View 2](https://dev.epicgames.com/community/api/documentation/image/af4e8c21-3535-414e-886d-5c18f67bdf80) |
| r.LocalFogVolume.TileDebug 1 | r.LocalFogVolume.TileDebug 2 |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The tile debug views do not work when volumetric fog is enabled.",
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

## Useful Console Variables

| Console Variable | Description | Default Value |
| --- | --- | --- |
| `r.LocalFogVolume.ApplyOnTranslucent` | Project settings enabling the sampling of local fog volumes on translucent elements. Set this to 1 in order to have local fog volumes applied on translucent meshes. | 0 |
| `r.LocalFogVolume.RenderIntoVolumetricFog` | Sets whether to voxelize local fog volumes into the volumetric fog rendering system. Otherwise, local fog volumes will remain isolated. This is enabled by default. | 1 |
| `r.LocalFogVolume.TilePixelSize` | The pixel size of tiles on screen at which point local fog volumes are culled. | 128 |
| `r.LocalFogVolume.TileMaxInstanceCount` | Maximum number of local fog volumes to account for per view (and per tile for consistency). | 32 |
| `r.LocalFogVolume.TileDebug` | Debug the tiled rendering data complexity. 0 is disabled. 1 shows per-tile LFV count as color. 2 shows the same as one but also shows the effect of pixel discard / clipping. | 0 |
| `r.LocalFogVolume.GlobalStartDistance` | Sets the start distance (in centimeters) from the camera in which local fog volumes start to appear. | 1000 |
| `r.LocalFogVolume.HalfResolution` | This renders local fog volumes at half resolution with upsampling to full resolution later on. This only works for mobile rendering paths, when enabled. | 0 |
| `r.LocalFogVolume.MaxDensityIntoVolumetricFog` | LocalFogVolume Height fog mode can become exponentially dense in the bottom part. Volumetric fog temporal reprojection then can leak due to high density. Clamping density is a way to get that visual artifact under control. | 0.01 |
