# Mesh Distance Fields Properties

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mesh-distance-fields-properties-in-unreal-engine

> Application Version: 5.8

The [Mesh Distance Fields](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8) system in Unreal Engine can be used with various different systems that can be enabled or disabled. You can use these settings and properties to obtain a specific style for your Project, or use them for optimization purposes.

Below you'll find the details about the available menu systems and settings you can use that are specific to Mesh Distance Fields.

## Project Settings

The **Project Settings** panel contains the settings to enable Mesh Distance Field generation for the assets in your Project, as well as some optimization options you can enable to make the use of them more efficient in some cases.

Click **Edit** on the **Main** menu and select **Project Settings** to open it.

![Open Project Settings](https://dev.epicgames.com/community/api/documentation/image/da5522ee-9387-4503-b8e6-81a4becc0313)

Settings for adjusting of the Mesh Distance Fields you can find by clicking  **Rendering > Software Ray Tracing**. The table below details the settings available.

![Project Settings for Mesh Distance Field](https://dev.epicgames.com/community/api/documentation/image/602579fb-7676-4419-9859-60257193b264)

*Click image for full size.*

| Property | Description |
| --- | --- |
| **Generate Mesh Distance Fields** | This determines whether the system will build Static Mesh Distance Fields, which Lumen needs for Software Ray Tracing, and which can be used with Distance Field Shadows and Distance Field Ambient Occlusion. Enabling this will increase mesh build times and memory usage, and also requires you to restart the Unreal Editor for it to take effect. |
| **Distance Field Voxel Density** | Determines how the default scale of a mesh converts into distance field voxel dimensions. The value can range from 0.05 to 0.4. Changing this will cause all distance fields to be rebuilt. Large values can consume memory very quickly! Changing this setting requires restarting the editor. |

## Light Components

Below are the available [Mesh Distance Field](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8) settings and properties that can be set for each [Light Type](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) available.

### Directional Light

Below are the **Directional Light** settings that affect [Distance Field Shadowing](https://dev.epicgames.com/documentation/unreal-engine/distance-field-soft-shadows-in-unreal-engine?application_version=5.8).

![Directional Light settings that affect DFS](https://dev.epicgames.com/community/api/documentation/image/f3dce25c-66a1-4961-a62b-d2f2de1a552e)

| Property | Description |
| --- | --- |
| Light |   |
| **Source Angle** | This is the light source's angle in degrees and is used to support soft area shadows for dynamic shadowing methods using Distance Fields or Capsule Shadows. |
| Distance Field Shadows |   |
| **DistanceField Shadow Distance** | This is the farthest distance that will have Distance Field Shadowing. Distance Field Shadows will also cover the distance between this value and the **Dynamic Shadow Distance MovableLight** for CSM shadows. |
| **Distance Field Shadows** | This will toggle Distance Field Shadows on for the light source. It's enabled by default on Directional Lights. |
| Distance Field Shadows Advanced Properties |   |
| **DistanceField Trace Distance** | This sets a distance in world units for how far shadows can cast from their shadow caster. When using larger values, you will increase the shadowing cost for the scene. |
| **Ray Start Offset Depth Scale** | This controls how large an offset there is for tracing shadows are from the receiving surface as the camera gets further away. This can be used to hide self-shadowing artifacts from low-resolution distance fields on large Static Meshes. |

#### Light Source Angle

The **Light Source Angle** softens or sharpens shadows based on the rotational angle of the light and the value entered. This allows for very soft shadowing to happen for points of the mesh that are farther away from the shadow receiving surface. Shadows closer to the mesh and the receiving surface will be sharper.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104449,
  "caption_left": "Light Source Angle: | 1 (Default)",
  "image_right_id": 27104450,
  "caption_right": "Light Source Angle: | 2",
  "image_left": {
    "id": 27104449,
    "file_name": "04-mdf-properties-source-angle-1.png",
    "file_size": 1746332,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.205+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "397679a6-37ae-4fe4-a3f0-739afc0a5730",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104450,
    "file_name": "05-mdf-properties-source-angle-2.png",
    "file_size": 1738011,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.279+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "d68eda99-56c7-43fa-b7cc-34481b2cb997",
    "context": "documentation"
  },
  "image_left_storage_key": "397679a6-37ae-4fe4-a3f0-739afc0a5730",
  "image_right_storage_key": "d68eda99-56c7-43fa-b7cc-34481b2cb997",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

The further the shadows stretch away from the mesh, or the farther that they are from the shadow receiving surface, the softer the shadow will become.

#### Cascaded Shadow Maps VS Distance Field Shadows

**Cascaded Shadow Maps** provide very detailed shadowing, but don't work well across extended view distances. **Distance Field Shadows** can cast shadow over a much greater distance more efficiently, but its quality relies heavily on the resolution of the volume texture generated for the Mesh Distance Field. [Mesh Distance Field quality](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8#quality) may require a higher resolution to capture important details that would normally show up with shadow mapping. For this reason, it is recommended to use a combination of Cascaded Shadow Maps for areas close to the camera, and Distance Field Shadowing for farther distances.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104451,
  "caption_left": "Cascaded Shadow Maps",
  "image_right_id": 27104452,
  "caption_right": "Distance Field Shadows",
  "image_left": {
    "id": 27104451,
    "file_name": "06-mdf-properties-cascaded-shadow-maps.png",
    "file_size": 1742064,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.423+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "ffd70d7a-b1f6-4b39-b454-5c6909d274a6",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104452,
    "file_name": "07-mdf-properties-distance-field-shadow.png",
    "file_size": 1749957,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.515+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "4cd77e33-cead-4019-aee9-41d8ac70de94",
    "context": "documentation"
  },
  "image_left_storage_key": "ffd70d7a-b1f6-4b39-b454-5c6909d274a6",
  "image_right_storage_key": "4cd77e33-cead-4019-aee9-41d8ac70de94",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Despite the distance of all points of the lift from the ground, the shadow remains crisp and detailed when using Cascaded Shadow Mapping. Distance Field Shadows allow for softening of the shadow, based on the **Source Angle** and the distance of the shadow being cast from the surface, which provides a natural look.

#### Distance Field Trace Distance

The **Distance Field Trace Distance** controls how far Distance Field Shadowing can extend for any mesh that is casting shadows. Because shadows can extend along receiving surfaces for very long distances, this can cause Distance Field Shadows to increase performance cost for densely populated scenes. Lowering the Distance Field Trace Distance limits how far any one point of the Distance Field Shadow can be cast from a particular mesh without using a shorter **Distance Field Shadow Distance**.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104453,
  "caption_left": "Distance Field Trace Distance: | 10000 (Default)",
  "image_right_id": 27104454,
  "caption_right": "Distance Field Trace Distance: | 5000",
  "image_left": {
    "id": 27104453,
    "file_name": "08-mdf-properties-distance-trace-10k.png",
    "file_size": 1735943,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.586+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "69796607-1bc8-4847-8b34-76bd72527add",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104454,
    "file_name": "09-mdf-properties-distance-trace-1k.png",
    "file_size": 1728700,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.729+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "0c8a5ca1-e772-4383-976a-cc5c14c81867",
    "context": "documentation"
  },
  "image_left_storage_key": "69796607-1bc8-4847-8b34-76bd72527add",
  "image_right_storage_key": "0c8a5ca1-e772-4383-976a-cc5c14c81867",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In this example, a very tall tree is being lit by a Directional Light with a shallow angle (like at sunrise or sunset). Lowering the Distance Field Trace Distance limits the top of the tree from casting indefinitely.

### Point/Spot Light

Below are the **Point** and **Spot Light** settings that affect [Distance Field Shadowing](https://dev.epicgames.com/documentation/unreal-engine/distance-field-soft-shadows-in-unreal-engine?application_version=5.8). Rect Lights have the same Distance Field Shadows settings, and use their **Source Width** and **Source Height** in place of **Source Radius** for the size of the light.

![Point and Spot Light settings that affect DFS](https://dev.epicgames.com/community/api/documentation/image/e2b725e7-6d9a-42eb-b891-c4fccc7cea7d)

| Property | Description |
| --- | --- |
| Light |   |
| **Source Radius** | This is used as the size of the light source sphere. When you use larger values, you get a larger penumbra, but it can cause slightly lower performance. |
| Distance Field Shadows |   |
| **Distance Field Shadows** | This controls whether to use Distance Field area shadows. |
| Distance Field Shadows Advanced Properties |   |
| **Ray Start Offset Depth Scale** | This controls how large of an offset Distance Field Shadows have from the receiving surface as the camera gets further away. This can be useful to hide self-shadowing artifacts from low-resolution distance fields on large Static Meshes. |

#### Source Radius

The Light's **Source Radius** is used to soften or sharpen area shadowing by adjusting the size representation of the light source itself. Like the Directional Light's [Light Source Angle](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-properties-in-unreal-engine?application_version=5.8), the shadows will soften as the shadowed point gets farther from a receiving surface.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104455,
  "caption_left": "Source Radius: | 0 (Default)",
  "image_right_id": 27104456,
  "caption_right": "Source Radius: | 50",
  "image_left": {
    "id": 27104455,
    "file_name": "11-mdf-properties-source-radius-0.png",
    "file_size": 1654312,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.811+00:00",
    "height": 923,
    "width": 1715,
    "storage_key": "9165efbc-9c6c-44c5-9b24-5ad736768b92",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104456,
    "file_name": "12-mdf-properties-source-radius-50.png",
    "file_size": 1646194,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.877+00:00",
    "height": 923,
    "width": 1715,
    "storage_key": "e628e8c0-2433-4ebb-ba33-a82a31395fa1",
    "context": "documentation"
  },
  "image_left_storage_key": "9165efbc-9c6c-44c5-9b24-5ad736768b92",
  "image_right_storage_key": "e628e8c0-2433-4ebb-ba33-a82a31395fa1",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In this demonstration, the default value of 0 uses a hard-coded Source Radius of 20, to automatically provide soft area shadowing. The larger light source radius of 50 has much softer shadows.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The default Source Radius of 0 has a set hard-coded value of 20. When using a value greater than 0 and less than 20, the area shadows will sharpen accordingly.",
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

#### Traditional Shadow Maps VS Distance Field Shadows

The shadow maps for Point and Spot Lights are very detailed and sharp, similar to Cascaded Shadow Maps for Directional Lights. The quality of Ray Traced Distance Field Shadows relies heavily on the resolution of the volume texture generated for the Mesh Distance Field. [Mesh Distance Field quality](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8#quality) may require a higher resolution to capture important details that would normally show up in a shadow map.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104457,
  "caption_left": "Traditional Shadow Map",
  "image_right_id": 27104458,
  "caption_right": "Distance Field Shadow",
  "image_left": {
    "id": 27104457,
    "file_name": "13-mdf-properties-shadow-maps.png",
    "file_size": 1660534,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:27.960+00:00",
    "height": 923,
    "width": 1715,
    "storage_key": "0e7f0f86-b5c7-4d5b-b5d0-49597a0681f3",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104458,
    "file_name": "14-mdf-properties-distance-field-shadow.png",
    "file_size": 1654312,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.044+00:00",
    "height": 923,
    "width": 1715,
    "storage_key": "14f71565-73a8-4a4e-94c7-138aacf167f6",
    "context": "documentation"
  },
  "image_left_storage_key": "0e7f0f86-b5c7-4d5b-b5d0-49597a0681f3",
  "image_right_storage_key": "14f71565-73a8-4a4e-94c7-138aacf167f6",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Despite the distance of all points of the lift from the ground, the shadow remains crisp and detailed when using shadow mapping. Distance Field Shadows allow for softening of the shadow based on the **Source Radius** and the distance of the shadow being cast from the surface, which provides a natural look.

#### Ray Start Offset Depth Scale

The **Ray Start Offset Depth Scale** controls the ray starting point for the Distance Field Shadows for a receiving surface, as the camera moves farther away. It helps to prevent self-shadowing artifacts that appear from low-resolution Mesh Distance Fields, or from meshes that have complex geometry which can't be reasonably captured in a volume texture.

In some cases, adjusting the [Mesh Distance Field quality](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8#quality) can reduce or remove these artifacts, without adjusting where the ray starts. Keep in mind that you may not want to pay the higher memory cost the generated volume texture would require. Ray Start Offset Depth Scale can help curb that cost for this light.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104459,
  "caption_left": "Ray Start Offset Depth Scale: | 0.003 (Default)",
  "image_right_id": 27104460,
  "caption_right": "Ray Start Offset Depth Scale: | 0.007",
  "image_left": {
    "id": 27104459,
    "file_name": "15-mdf-properties-ray-start-offset-003.png",
    "file_size": 2570808,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.128+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "ed91001c-a641-44a4-a8db-4eec198fa575",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104460,
    "file_name": "16-mdf-properties-ray-start-offset-007.png",
    "file_size": 2540973,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.211+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "24f49170-6291-4c78-9aca-9e3a7149d3eb",
    "context": "documentation"
  },
  "image_left_storage_key": "ed91001c-a641-44a4-a8db-4eec198fa575",
  "image_right_storage_key": "24f49170-6291-4c78-9aca-9e3a7149d3eb",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Some self-shadowing artifacts are present in the rock face where it has some crevices and the resolution of the Distance Field doesn't capture that amount of detail. Adjusting the **Ray Start Offset Depth Scale** a minimal amount will change where the shadow trace should begin by moving it inward.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This setting should only be adjusted by small amounts, as this can affect shadowing for any mesh that casts shadows from the light source which has been adjusted. When adjusting this setting, be cautious, and check different areas of your level. This check is especially important for Directional Lights and distance objects where it could have the most impact on visual quality.",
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

### Sky Light

Below are the **Sky Light** settings that affect [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) (DFAO). These settings provide the most artistic control of DFAO in your levels. They're in the Sky Light's **Distance Field Ambient Occlusion** category. Most of them can only be edited when the Sky Light is Movable and **Cast Shadows** is enabled. When Lumen Global Illumination is enabled, Lumen computes the sky light's occlusion itself and these settings have no effect.

![Sky Light settings that affect DFS](https://dev.epicgames.com/community/api/documentation/image/d884c1f4-9490-4b45-b080-5acc79759970)

| Property | Description |
| --- | --- |
| **Occlusion Max Distance** | This is the maximum distance from an occluder to compute occlusion contribution. Raising this value will increase the cost of Distance Field AO, but will allow occlusion from further away. |
| **Occlusion Contrast** | This can be used to raise the contrast of the computed occlusion. |
| **Occlusion Exponent** | This is an exponent applied to AO. Values lower than 1 will brighten the occlusion without losing contact shadows. |
| **Min Occlusion** | This is useful to prevent the occlusion from going fully black when desired. This is also useful to simulate multi-bounce lighting, which would have prevented any areas from going fully black in real life. |
| **Occlusion Tint** | This is constant color used to color the occlusion. This should be black to be physically correct; other values can provide artistic stylization. |
| **Occlusion Combine Mode** | This controls how occlusion from Distance Field Ambient Occlusion is combined with Screen Space Ambient Occlusion: **OCM Minimum**: This takes the minimum occlusion value. This is effective for avoiding over-occlusion from multiple methods, but can result in the indoors looking too flat. **OCM Multiply**: This takes the occlusion values from Distance Field Ambient Occlusion and Screen Space Ambient Occlusion and multiplies them. It gives a good sense of depth everywhere, but it can cause over-occlusion. Screen Space Ambient Occlusion should be tweaked to be less strong compared to Minimum. |

#### Occlusion Max Distance

The **Occlusion Max Distance** controls the maximum distance between two points, where occlusion of one point can affect another. When you adjust the Occlusion Max Distance, it also adjusts the accuracy that DFAO will have with other objects in the scene, which means you're increasing the performance cost of it as well.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104461,
  "caption_left": "Occlusion Max Distance: | 1000 (Default)",
  "image_right_id": 27104462,
  "caption_right": "Occlusion Max Distance: | 500",
  "image_left": {
    "id": 27104461,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.330+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "1df5e7bd-3a0d-48a2-a4f4-efeca8d0a0b3",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104462,
    "file_name": "19-mdf-properties-max-distance-500.png",
    "file_size": 2413929,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.420+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "98f192f9-4d61-45b7-961d-0a955b5f1fde",
    "context": "documentation"
  },
  "image_left_storage_key": "1df5e7bd-3a0d-48a2-a4f4-efeca8d0a0b3",
  "image_right_storage_key": "98f192f9-4d61-45b7-961d-0a955b5f1fde",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Lowering the Occlusion Max Distance means that shadowing detail can't be captured for occlusion, since the distance between these points will not cause them to affect the other.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104463,
  "caption_left": "Occlusion Max Distance: | 1000 (Default)",
  "image_right_id": 27104464,
  "caption_right": "Occlusion Max Distance: | 1500",
  "image_left": {
    "id": 27104463,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.519+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "bb4da468-88ea-47b5-b655-df38121f3bcc",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104464,
    "file_name": "20-mdf-properties-max-distance-1500.png",
    "file_size": 2185030,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.600+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "d96bd00c-61c9-440b-9c92-40212f331e75",
    "context": "documentation"
  },
  "image_left_storage_key": "bb4da468-88ea-47b5-b655-df38121f3bcc",
  "image_right_storage_key": "d96bd00c-61c9-440b-9c92-40212f331e75",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Increasing the Occlusion Max Distance will increase the accuracy of occlusion, because more points can be considered for shadowing, but it does come at a higher performance cost.

#### Occlusion Contrast

The **Occlusion Contrast** controls the difference in brightness between objects affected by DFAO.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104465,
  "caption_left": "Occlusion Contrast: | 0 (Default)",
  "image_right_id": 27104466,
  "caption_right": "Occlusion Contrast: | 0.65",
  "image_left": {
    "id": 27104465,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.685+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "5dc4f99f-3249-4c85-a108-781e9b53e766",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104466,
    "file_name": "21-mdf-properties-contrast-065.png",
    "file_size": 2058536,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.759+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "6a5f4de4-6e3c-475f-9214-4e946f96a027",
    "context": "documentation"
  },
  "image_left_storage_key": "5dc4f99f-3249-4c85-a108-781e9b53e766",
  "image_right_storage_key": "6a5f4de4-6e3c-475f-9214-4e946f96a027",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Increasing the value for Contrast darkens a lot of the crevices and areas that are heavily occluded in this scene.

#### Occlusion Exponent

The **Occlusion Exponent** controls the power of the value being applied to the ambient occlusion. Lower values will brighten up the occlusion shadows, without losing the details for any contact shadowing near surfaces.

The Occlusion Exponent uses a default middle-ground value that works well for most scenes. Below are some comparisons of lower and higher range values.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104467,
  "caption_left": "Occlusion Exponent: | 1 (Default)",
  "image_right_id": 27104468,
  "caption_right": "Occlusion Exponent: | 0.6",
  "image_left": {
    "id": 27104467,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.827+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "72593fc4-5e3b-4b5e-8c15-7517fa41508f",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104468,
    "file_name": "22-mdf-properties-exponent-06.png",
    "file_size": 2484447,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.901+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "e04c36d4-9b60-47bc-9e46-45c1f279040e",
    "context": "documentation"
  },
  "image_left_storage_key": "72593fc4-5e3b-4b5e-8c15-7517fa41508f",
  "image_right_storage_key": "e04c36d4-9b60-47bc-9e46-45c1f279040e",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

With the lower value, occlusion for the scene becomes lighter anywhere that is shadowed using DFAO.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104469,
  "caption_left": "Occlusion Exponent: | 1 (Default)",
  "image_right_id": 27104470,
  "caption_right": "Occlusion Exponent: | 1.6",
  "image_left": {
    "id": 27104469,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:28.980+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "a62a8a1f-f7cb-46c3-9bb4-1c3229825e95",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104470,
    "file_name": "23-mdf-properties-exponent-16.png",
    "file_size": 2079660,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.058+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "6dd45385-5d30-4c25-8ddb-4fb4337c8310",
    "context": "documentation"
  },
  "image_left_storage_key": "a62a8a1f-f7cb-46c3-9bb4-1c3229825e95",
  "image_right_storage_key": "6dd45385-5d30-4c25-8ddb-4fb4337c8310",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

With the higher value, occlusion for the scene becomes darker anywhere that is shadowed using DFAO.

#### Min Occlusion

The **Min Occlusion** controls how dark any fully occluded areas can get in your level. It gives artists extra control over helping DFAO in the occluded areas look. This setting works well when used with **Occlusion Contrast**. Where occluded areas are darkened too much with Occlusion Contrast, you can then use Min Occlusion to lighten the shadowing a bit.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104471,
  "caption_left": "Min Occlusion: | 0 (Default",
  "image_right_id": 27104472,
  "caption_right": "Min Occlusion: | 1",
  "image_left": {
    "id": 27104471,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.130+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "6b5e31c4-f112-4bf4-b7d9-eefbe2d3d037",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104472,
    "file_name": "24-mdf-properties-min-occlusion-05.png",
    "file_size": 2584512,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.212+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "98e47222-ce56-4ae6-bfe3-f2e99b31fdce",
    "context": "documentation"
  },
  "image_left_storage_key": "6b5e31c4-f112-4bf4-b7d9-eefbe2d3d037",
  "image_right_storage_key": "98e47222-ce56-4ae6-bfe3-f2e99b31fdce",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Here, Min Occlusion brightens up the DFAO occluded areas of the scene.

#### Occlusion Tint

The **Occlusion Tint** affords artists the most control over the look of DFAO by enabling the color for occluded areas to be adjusted.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104473,
  "caption_left": "Occlusion Tint Color: | Black (Default)",
  "image_right_id": 27104474,
  "caption_right": "Occlusion Tint Color: | Purple",
  "image_left": {
    "id": 27104473,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.294+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "8d5d919b-d6ce-4c6e-9080-c6d4beb22fa4",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104474,
    "file_name": "25-mdf-properties-tint-purple.png",
    "file_size": 2480658,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.393+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "f52cc443-d5a3-4992-b77b-0080609aed1a",
    "context": "documentation"
  },
  "image_left_storage_key": "8d5d919b-d6ce-4c6e-9080-c6d4beb22fa4",
  "image_right_storage_key": "f52cc443-d5a3-4992-b77b-0080609aed1a",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Only occluded areas that are shadowed by DFAO will be tinted based on the color values used.

#### Occlusion Combine Mode

The **Occlusion Combine Mode** enables you to choose to combine Screen Space Ambient Occlusion with Distance Field Ambient Occlusion in the scene.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104475,
  "caption_left": "Occlusion Combine Mode: | OCM Minimum",
  "image_right_id": 27104476,
  "caption_right": "Occlusion Combine Mode: | OCM Multiply",
  "image_left": {
    "id": 27104475,
    "file_name": "18-mdf-properties-default-view.png",
    "file_size": 2229086,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.474+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "87c21fcc-a561-4b16-a4a0-9b6f87faad64",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104476,
    "file_name": "26-mdf-properties-comb-mode-multiply.png",
    "file_size": 2262379,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.591+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "e11ec571-2673-4407-8172-7e09f980db9a",
    "context": "documentation"
  },
  "image_left_storage_key": "87c21fcc-a561-4b16-a4a0-9b6f87faad64",
  "image_right_storage_key": "e11ec571-2673-4407-8172-7e09f980db9a",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Static Mesh Editor

The **Static Mesh Editor** contains several settings that affect every instance of this Static Mesh placed in your Levels. These settings are within the **Build Settings** and **General Settings** sections of the **Details** panel in the Static Mesh Editor.

![Actor-specific settings in the Static Mesh Editor](https://dev.epicgames.com/community/api/documentation/image/4f2f9531-3fcb-4a65-b942-379188a313b5)

*Click image for full size.*

### Build Settings

The **Build Settings** enable you to control the quality of your Mesh Distance Field, to enable two-sided generation for objects like foliage, and even to assign the Distance Field of another mesh to the current one.

![Build settings that affect DFS](https://dev.epicgames.com/community/api/documentation/image/d3784f12-7f86-4171-9b2a-701dadd84a11)

| Property | Description |
| --- | --- |
| **Distance Field Resolution Scale** | This enables you to adjust the quality of this Actor's generated Mesh Distance Field. This setting has an impact on the size of the volume texture that is created. The default of 1 assumes the mesh is placed in the world unscaled. |
| **Two-Sided Distance Field Generation** | This enables you to control whether the generated Mesh Distance Field should be two-sided or not. This allows for soft shadows in instances where there are multiple planes that would overlap, but it comes at a higher performance cost. It also stops the distance field from being discarded when the mesh isn't closed, but lowers Distance Field Ambient Occlusion quality. |
| **Distance Field Replacement Mesh** | This enables you to select the Distance Field of another Static Mesh to use in place of the current Actor's own Mesh Distance Field. |

Each material section in a LOD's section list also has an **Affect Distance Field Lighting** checkbox. Clear it to leave that section out of the generated Mesh Distance Field.

### General Settings

In the **General Settings**, you can enable options that are not quality-related. It includes the ability to generate a Mesh Distance Field for a particular mesh, without requiring Mesh Distance Fields to be enabled for the entire project. You can also control the self-shadowing that can occur with Static Meshes that are animated, or that move their vertices inside of the Distance Field.

![General settings that affect DFS](https://dev.epicgames.com/community/api/documentation/image/97e238de-4ea5-453c-b2a7-1b81b9665f27)

| Property | Description |
| --- | --- |
| **Generate Mesh Distance Field** | This controls whether to generate a Distance Field for this mesh, which can be used with [Distance Field Indirect Shadows](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8). This is ignored if the Project Setting for **Generate Mesh Distance Fields** is enabled. |
| **Distance Field Self Shadow Bias** | This is used for reducing self-shadowing from Distance Field methods when using World Position Offset to animate the mesh's vertices. |

## Actor Components

Below are the available Distance Field settings that can be toggled or overridden for individual Actors placed in your Levels. They're in the advanced section of the **Lighting** category in a Static Mesh component's **Details** panel.

![Actor settings that affect DFS](https://dev.epicgames.com/community/api/documentation/image/f5529dd9-4f2a-4d1d-a10e-ea6e3e517b08)

| Property | Description |
| --- | --- |
| **Distance Field Indirect Shadow** | This controls whether to use the Mesh Distance Field representation (when present) for shadowing indirect lighting on movable components (such as from lightmaps or skylight). This works like [Capsule Shadows](https://dev.epicgames.com/documentation/unreal-engine/capsule-shadows-in-unreal-engine?application_version=5.8) on Skeletal Meshes, except it uses the Mesh Distance Field, so no physics asset is required. The Static Mesh must have **Generate Mesh Distance Field** enabled in the Build Settings, or the project must have **Generate Mesh Distance Fields** enabled in order for this feature to work. |
| **Override Distance Field Self Shadow Bias** | This controls whether to override the Distance Field Self Shadow Bias setting of the Static Mesh Asset, replacing it with the Distance Field Shadow Bias of this component. |
| **Distance Field Indirect Shadow Min Visibility** | This controls how dark the Distance Field Indirect Shadow can be. |
| **Distance Field Self Shadow Bias** | This is useful for reducing self-shadowing from Distance Field methods when using World Position Offset to animate the mesh's vertices. |
| **Affect Distance Field Lighting** | This controls whether the primitive should affect dynamic Distance Field Lighting methods. This flag also requires that Cast Shadow be enabled. |

#### Distance Field Indirect Shadow Min Visibility

When using [Distance Field Indirect Shadows](https://dev.epicgames.com/documentation/unreal-engine/using-distance-field-indirect-shadows-in-unreal-engine?application_version=5.8), the shadow's tone can be adjusted using the **Distance Field Indirect Shadow Min Visibility** setting. It gives artists more control over how dark these shadows can be, enabling the indirect shadows to blend with the surrounding static shadowing.

![Setting up the Distance Field Indirect Shadow Min Visibility](https://dev.epicgames.com/community/api/documentation/image/6b12a39b-ec2e-44b5-b224-05fd03eac0e9)

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104477,
  "caption_left": "Min Visibility: 0.1",
  "image_right_id": 27104478,
  "caption_right": "Min Visibility: 0.6",
  "image_left": {
    "id": 27104477,
    "file_name": "32-mdf-properties-dfis-min-visibility-1.png",
    "file_size": 335416,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.671+00:00",
    "height": 375,
    "width": 700,
    "storage_key": "2f8fd235-1dd2-4768-b393-13148af6977a",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104478,
    "file_name": "33-mdf-properties-dfis-min-visibility-2.png",
    "file_size": 340422,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:19:29.738+00:00",
    "height": 375,
    "width": 700,
    "storage_key": "7fa0f92c-a297-47a7-903b-be6facf3b690",
    "context": "documentation"
  },
  "image_left_storage_key": "2f8fd235-1dd2-4768-b393-13148af6977a",
  "image_right_storage_key": "7fa0f92c-a297-47a7-903b-be6facf3b690",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## World Settings

The **World Settings** panel has two per-level settings that control how far distance field lighting reaches. You'll find them in the **Rendering** category.

| Property | Description |
| --- | --- |
| **Default Max DistanceField Occlusion Distance** | The maximum occlusion distance used by Mesh Distance Fields. A Movable Sky Light's **Occlusion Max Distance** overrides it. |
| **Global DistanceField View Distance** | How far from the camera the Global Distance Field extends. |
