# Using Distance Field Indirect Shadows

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-distance-field-indirect-shadows-in-unreal-engine

> Application Version: 5.8

When your game relies on precomputed lighting with indirectly lit areas, it can be a challenge to blend movable objects because they will not have soft area shadowing. Sometimes you would need to fake this type of effect to blend dynamic objects with the rest of the scene by using complex material setups or even decals. **Distance Field Indirect Shadows** (DFIS) enables you to generate a [Mesh Distance Fields](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8) for single Static Meshes for area shadowing in these indirectly lit areas where traditional shadow mapping techniques wouldn't work well.

Distance Field Indirect Shadowing works similarly to [Capsule Shadows](https://dev.epicgames.com/documentation/unreal-engine/capsule-shadows-in-unreal-engine?application_version=5.8) for Skeletal Meshes by using precomputed lighting samples generated during a lighting build. The lighting samples use [Volumetric Lightmaps](https://dev.epicgames.com/documentation/unreal-engine/volumetric-lightmaps-in-unreal-engine?application_version=5.8) to determine the directionality and intensity of the indirect lighting.

In this guide, you'll learn how to enable Distance Fields for individual meshes that can then be used in your levels for area shadowing in areas lit with static indirect lighting so that you see results similar to this:

[Video: V_1TmiF7](https://dev.epicgames.com/community/api/cms/videos/V_1TmiF7/embed.html)

## Steps

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unlike other <a data-document-id=\"4987116\" href=\"https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-in-unreal-engine?application_version=5.8\">Mesh Distance Fields</a> features, DFIS does not require <strong>Generate Mesh Distance Fields</strong> to be enabled for the entire project. It can be enabled per-mesh, as explained in the steps below.",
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

1. In the **Content Browser**, start by selecting any **Static Mesh** asset and double-clicking to open the **Static Mesh Editor**. ![Open Static Mesh asset in the Static Mesh Editor](https://dev.epicgames.com/community/api/documentation/image/d36223e0-a5f0-432d-9178-373b9bc5bc85)
2. In the Static Mesh Editor, navigate to the **Details** panel. In the **General Settings** section, set **Generate Mesh Distance Field** to enabled. After enabling this, you can **save** and **close** the Static Mesh Editor. ![Enable generating of the Mesh Distance Field](https://dev.epicgames.com/community/api/documentation/image/54b51cfe-f1e9-4604-9d2f-b411fc09233d) *Click for full image.*
3. From the **Content Browser** select the **SM\_MatPreviewMesh\_01** mesh and drag it into the Level **Viewport**. ![Drag Static Mesh asset into the Level Viewport](https://dev.epicgames.com/community/api/documentation/image/3dac5c77-51fe-41ec-a08f-1e4135c21790)
4. With the Actor selected in the Level, go to the **Details** panel and set its **Mobility** to **Movable**. ![Set Mobility of the Static Mesh asset to Movable](https://dev.epicgames.com/community/api/documentation/image/098cdb6c-19e0-4896-a79b-fb36f63eee2e)
5. Then, in the **Lighting** category, expand the advanced section and enable **Distance Field Indirect Shadow**. It can only be enabled when the component's **Cast Shadow** and **Dynamic Shadow** settings are on. ![Enable Distance Field Indirect Shadow of the Static Mesh asset](https://dev.epicgames.com/community/api/documentation/image/450b6e6b-b6a8-426b-b7d2-bf47601ef75a)
6. If your scene has not already had its lighting built, click the **Build** on the **Main** menu and select **Build Lighting Only** to build your lighting for the scene. ![Build lighting for the scene](https://dev.epicgames.com/community/api/documentation/image/74336690-6c3b-447c-84b2-a18358d33ea2)

## End Result

In your indirectly lit areas that get a good amount of bounce light, you should see that your movable Static Mesh can cast a soft shadow in indirectly lit areas whereas before there would be no shadow cast.

![Image](https://dev.epicgames.com/community/api/documentation/image/a131851f-37d0-4148-9240-e3a6379c7272)

Keep in mind that indirect shadows will be practically non-existent in areas that are directly lit or areas that are brightly lit. You can control how dark the indirect shadow can get with the component's **Distance Field Indirect Shadow Min Visibility** setting.

## Additional Settings

Use the [Distance Fields Reference](https://dev.epicgames.com/documentation/unreal-engine/mesh-distance-fields-properties-in-unreal-engine?application_version=5.8#actor-components) to learn about settings specific to Distance Field Indirect Shadows for Static Mesh Actors.
