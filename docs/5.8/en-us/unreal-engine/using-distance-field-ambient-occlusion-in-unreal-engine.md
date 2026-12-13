# Using Distance Field Ambient Occlusion

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-distance-field-ambient-occlusion-in-unreal-engine

> Application Version: 5.8

How to set up and use Distance Field Ambient Occlusion.

In your games, you may rely mostly on screen space techniques to provide dynamic Ambient Occlusion (AO) or even precomputed lighting to make objects feel grounded in the world. These techniques are very useful but have their limitations. [Screen Space Ambient Occlusion](post-process-effects-in-unreal-engine.md) (SSAO) is limited to using scene depth and can only work within the visible screen space. Precomputed methods only work for static objects in the world, which means they can't update in realtime. [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) (DFAO) is a fully dynamic AO method using [Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) for movable Static Meshes. It is also not limited to only being used in dynamically lit worlds; it can be used with precomputed lighting.

In this guide, you'll learn how to enable DFAO for your scene with a Sky Light and then explore the settings that can be adjusted.

## Steps

> [!NOTE]
> This feature requires that **Generate Mesh Distance Fields** be enabled in your **Project Settings** in the **Rendering** section. See how to [enable Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md#enabling-distance-fields) here, if you have not done so already.

1. Start by navigating to the **Place Actors** panel, then in the **Lights** tab, select and drag a **Sky Light** into the Level Viewport. ![Image](https://dev.epicgames.com/community/api/documentation/image/4e79ce90-111b-42f6-8f0b-a81cc0f9e372)
2. With the Sky Light selected, navigate over to its **Details** panel and set its **Mobility** to **Movable**. Leave **Cast Shadows** enabled, because most of the Distance Field Ambient Occlusion settings can only be edited when it is. ![Image](https://dev.epicgames.com/community/api/documentation/image/62a8bedf-fab5-44e8-a4f8-8a5ce65f9a95)

## End Result

Once the Sky Light is set to Movable, Distance Field Ambient Occlusion will automatically be enabled for your level, as long as your project isn't using Lumen Global Illumination or ray traced ambient occlusion. With either of those enabled, they handle the sky light's occlusion instead and Distance Field Ambient Occlusion isn't used.

![Sky Light | without | Distance Field Ambient Occlusion](https://dev.epicgames.com/community/api/documentation/image/0d2779aa-08de-4781-b51b-f95b14306c72)

_Sky Light | without | Distance Field Ambient Occlusion_

![Sky Light | with | Distance Field Ambient Occlusion](https://dev.epicgames.com/community/api/documentation/image/58f7e8ba-0c5c-4a13-8daf-61f6d06b1143)

_Sky Light | with | Distance Field Ambient Occlusion_

You can see in this comparison example how much of a difference adding a Sky Light to your scene can make when Distance Field Ambient Occlusion is enabled.

## Additional Sky Light Settings

Use the [Distance Field Reference](mesh-distance-fields-properties-in-unreal-engine.md#sky-light) to learn about settings specific to [Distance Field Ambient Occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) for Sky Lights. You'll find them in the Sky Light's **Distance Field Ambient Occlusion** category in the **Details** panel. These settings enable you to have artistic control over your scene, like controlling the accuracy of the occlusion, its tint and contrasts, and more.
