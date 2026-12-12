# Using Distance Field Shadows

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-distance-field-shadows-in-unreal-engine

> Application Version: 5.8

When you're developing your games, you will find that there are situations where dynamic lighting is the best choice for your levels, like those with long view distances or ones where you have a large open world. In instances like this, precomputed lighting can be inefficient or too demanding on the target system's resources. **Distance Field Shadows**, also referred to as **Ray Traced Distance Field Shadows**, enables you to shadow at farther distances than traditional **Cascaded Shadow Maps** (CSM) with a [Directional Light](https://dev.epicgames.com/documentation/unreal-engine/directional-lights-in-unreal-engine?application_version=5.8).

In this guide, you'll learn how to enable Distance Field Shadowing for different [Light Types](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8), including Directional, Point, Spot, and Rect Lights.

## Steps

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This feature requires that <strong>Generate Mesh Distance Fields</strong> be enabled in your <strong>Project Settings</strong> in the <strong>Rendering</strong> section. See how to <a data-document-id=\"4987116\" href=\"https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8\">enable Mesh Distance Fields</a> here, if you have not done so already.",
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

1. Start by navigating to the **Place Actors** panel, then in the **Lights** tab, select and drag a **Directional**, **Spot**, or **Point** Light into the main viewport. ![Image](https://dev.epicgames.com/community/api/documentation/image/8ae3524d-8c2d-4a47-ab0c-cabc04bb881c)
2. With the Light selected, navigate over to its **Details** panel and set its Mobility to **Movable** or **Stationary**. ![Image](https://dev.epicgames.com/community/api/documentation/image/774cec88-5aaf-42d6-865d-c571ae158a5d)
3. In the **Details** panel under **Distance Field Shadows**, set **Distance Field Shadows** to enabled. Directional Lights have this enabled by default.

## End Result

Once your Lights have been set to Movable or Stationary and **Distance Field Shadows** is enabled, your light will automatically use them for your level. For Directional Lights, Distance Field Shadowing will be enabled for any distance beyond the Cascaded Shadow Maps **Dynamic Shadow Distance** value.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104339,
  "caption_left": "Cascaded Shadow Maps Only",
  "image_right_id": 27104340,
  "caption_right": "Cascaded Shadow Maps | and | Distance Field Shadows",
  "image_left": {
    "id": 27104339,
    "file_name": "CSMOnly.png",
    "file_size": 2650521,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:13:54.618+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "df913d78-4e47-4841-a89b-f159b05cb8cd",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104340,
    "file_name": "CSMAndDF.png",
    "file_size": 2671537,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:13:54.744+00:00",
    "height": 923,
    "width": 1741,
    "storage_key": "e53901c1-96fd-4550-b2ce-feb2f9aa6af4",
    "context": "documentation"
  },
  "image_left_storage_key": "df913d78-4e47-4841-a89b-f159b05cb8cd",
  "image_right_storage_key": "e53901c1-96fd-4550-b2ce-feb2f9aa6af4",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In this test level for Fortnite, Cascaded Shadow Map (CSM) **Dynamic Shadow Distance** is 4,500 cm (centimeters) from the camera and when Distance Field Shadowing is enabled, they handle any shadowing beyond the CSM Shadow Distance. When CSM is the only shadowing method being used, distant objects (like the Court House columns) will have light leaking because it is not within the shadow distance. Farther distance objects will also not be shadowed properly.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When using a Directional Light, it can be helpful to set the Cascaded Shadow Map <strong>Dynamic Shadow Distance MovableLight</strong> slider to <strong>0</strong> making it possible to only see the shadows produced from Mesh Distance Fields. This is a useful way of testing your scene and diagnosing any potential Distance Field Quality issues in addition to using the visualization view modes.",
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

## Additional Light Settings

Use the [Distance Field Reference](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-properties-in-unreal-engine?application_version=5.8) to learn about settings specific to [Distance Field Shadowing](https://dev.epicgames.com/documentation/unreal-engine/distance-field-soft-shadows-in-unreal-engine?application_version=5.8) for [Directional Lights](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-properties-in-unreal-engine?application_version=5.8#directional-light) and [Point/Spot Lights](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-properties-in-unreal-engine?application_version=5.8#point-spot-light). These settings enable you to have artistic control over your scene where you'll be able to control the softness of shadows and the farthest distance any shadow can cast. There are also some global adjustments specific to Directional Lights that can be used to remove self-shadowing artifacts in the scene caused from LOD (Level of Detail) meshes at farther distances from the camera.
