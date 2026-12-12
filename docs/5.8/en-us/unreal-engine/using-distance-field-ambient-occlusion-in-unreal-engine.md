# Using Distance Field Ambient Occlusion

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-distance-field-ambient-occlusion-in-unreal-engine

> Application Version: 5.8

In your games, you may rely mostly on screen space techniques to provide dynamic Ambient Occlusion (AO) or even precomputed lighting to make objects feel grounded in the world. These techniques are very useful but have their limitations. [Screen Space Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8) (SSAO) is limited to using scene depth and can only work within the visible screen space. Precomputed methods only work for static objects in the world, which means they can't update in realtime. [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) (DFAO) is a fully dynamic AO method using [Mesh Distance Fields](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8) for movable Static Meshes. It is also not limited to only being used in dynamically lit worlds; it can be used with precomputed lighting.

In this guide, you'll learn how to enable DFAO for your scene with a Sky Light and then explore the settings that can be adjusted.

## Steps

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This feature requires that <strong>Generate Mesh Distance Fields</strong> be enabled in your <strong>Project Settings</strong> in the <strong>Rendering</strong> section. See how to <a data-anchor-id=\"25896\" data-document-id=\"4987116\" href=\"https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8#enabling-distance-fields\">enable Mesh Distance Fields</a> here, if you have not done so already.",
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

1. Start by navigating to the **Place Actors** panel, then in the **Lights** tab, select and drag a **Sky Light** into the Level Viewport. ![Image](https://dev.epicgames.com/community/api/documentation/image/4e79ce90-111b-42f6-8f0b-a81cc0f9e372)
2. With the Sky Light selected, navigate over to its **Details** panel and set its **Mobility** to **Movable**. Leave **Cast Shadows** enabled, because most of the Distance Field Ambient Occlusion settings can only be edited when it is. ![Image](https://dev.epicgames.com/community/api/documentation/image/62a8bedf-fab5-44e8-a4f8-8a5ce65f9a95)

## End Result

Once the Sky Light is set to Movable, Distance Field Ambient Occlusion will automatically be enabled for your level, as long as your project isn't using Lumen Global Illumination or ray traced ambient occlusion. With either of those enabled, they handle the sky light's occlusion instead and Distance Field Ambient Occlusion isn't used.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104359,
  "caption_left": "Sky Light | without | Distance Field Ambient Occlusion",
  "image_right_id": 27104360,
  "caption_right": "Sky Light | with | Distance Field Ambient Occlusion",
  "image_left": {
    "id": 27104359,
    "file_name": "NoDFAOScene.png",
    "file_size": 2264358,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:16:35.908+00:00",
    "height": 893,
    "width": 1716,
    "storage_key": "0d2779aa-08de-4781-b51b-f95b14306c72",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104360,
    "file_name": "DFAOEnabledScene.png",
    "file_size": 2000507,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:16:35.987+00:00",
    "height": 893,
    "width": 1716,
    "storage_key": "58f7e8ba-0c5c-4a13-8daf-61f6d06b1143",
    "context": "documentation"
  },
  "image_left_storage_key": "0d2779aa-08de-4781-b51b-f95b14306c72",
  "image_right_storage_key": "58f7e8ba-0c5c-4a13-8daf-61f6d06b1143",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

You can see in this comparison example how much of a difference adding a Sky Light to your scene can make when Distance Field Ambient Occlusion is enabled.

## Additional Sky Light Settings

Use the [Distance Field Reference](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-properties-in-unreal-engine?application_version=5.8#sky-light) to learn about settings specific to [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) for Sky Lights. You'll find them in the Sky Light's **Distance Field Ambient Occlusion** category in the **Details** panel. These settings enable you to have artistic control over your scene, like controlling the accuracy of the occlusion, its tint and contrasts, and more.
