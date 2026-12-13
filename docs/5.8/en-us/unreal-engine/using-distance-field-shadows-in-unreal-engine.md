# Using Distance Field Shadows

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-distance-field-shadows-in-unreal-engine

> Application Version: 5.8

How to set up and use Distance Field Shadowing.

When you're developing your games, you will find that there are situations where dynamic lighting is the best choice for your levels, like those with long view distances or ones where you have a large open world. In instances like this, precomputed lighting can be inefficient or too demanding on the target system's resources. **Distance Field Shadows**, also referred to as **Ray Traced Distance Field Shadows**, enables you to shadow at farther distances than traditional **Cascaded Shadow Maps** (CSM) with a [Directional Light](directional-lights-in-unreal-engine.md).

In this guide, you'll learn how to enable Distance Field Shadowing for different [Light Types](light-types-and-their-mobility-in-unreal-engine.md), including Directional, Point, Spot, and Rect Lights.

## Steps

> [!NOTE]
> This feature requires that **Generate Mesh Distance Fields** be enabled in your **Project Settings** in the **Rendering** section. See how to [enable Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) here, if you have not done so already.

1. Start by navigating to the **Place Actors** panel, then in the **Lights** tab, select and drag a **Directional**, **Spot**, or **Point** Light into the main viewport. ![Image](https://dev.epicgames.com/community/api/documentation/image/8ae3524d-8c2d-4a47-ab0c-cabc04bb881c) > [!NOTE] > To enable Distance Field Shadows on any Light component, the process is the same. The additional sections of this guide will cover specific properties for these light types.
2. With the Light selected, navigate over to its **Details** panel and set its Mobility to **Movable** or **Stationary**. ![Image](https://dev.epicgames.com/community/api/documentation/image/774cec88-5aaf-42d6-865d-c571ae158a5d)
3. In the **Details** panel under **Distance Field Shadows**, set **Distance Field Shadows** to enabled. Directional Lights have this enabled by default. | | | | --- | --- | | ![Image](https://dev.epicgames.com/community/api/documentation/image/b8aa4225-4102-4238-b9bd-51f147ce66ce) | ![Image](https://dev.epicgames.com/community/api/documentation/image/6d6bada3-6927-40a1-ae11-9487d72820cc) | | Directional Light | Spot/Point Light | > [!NOTE] > If this option is grayed out, make sure that you've first enabled the option for **Generate Mesh Distance Fields** in the Project Settings, and then check to make sure that the light's Mobility is set to **Movable** or **Stationary**, and that **Cast Shadows** and **Cast Dynamic Shadows** are enabled on the light.

## End Result

Once your Lights have been set to Movable or Stationary and **Distance Field Shadows** is enabled, your light will automatically use them for your level. For Directional Lights, Distance Field Shadowing will be enabled for any distance beyond the Cascaded Shadow Maps **Dynamic Shadow Distance** value.

![Cascaded Shadow Maps Only](https://dev.epicgames.com/community/api/documentation/image/df913d78-4e47-4841-a89b-f159b05cb8cd)

_Cascaded Shadow Maps Only_

![Cascaded Shadow Maps | and | Distance Field Shadows](https://dev.epicgames.com/community/api/documentation/image/e53901c1-96fd-4550-b2ce-feb2f9aa6af4)

_Cascaded Shadow Maps | and | Distance Field Shadows_

In this test level for Fortnite, Cascaded Shadow Map (CSM) **Dynamic Shadow Distance** is 4,500 cm (centimeters) from the camera and when Distance Field Shadowing is enabled, they handle any shadowing beyond the CSM Shadow Distance. When CSM is the only shadowing method being used, distant objects (like the Court House columns) will have light leaking because it is not within the shadow distance. Farther distance objects will also not be shadowed properly.

> [!TIP]
> When using a Directional Light, it can be helpful to set the Cascaded Shadow Map **Dynamic Shadow Distance MovableLight** slider to **0** making it possible to only see the shadows produced from Mesh Distance Fields. This is a useful way of testing your scene and diagnosing any potential Distance Field Quality issues in addition to using the visualization view modes.

## Additional Light Settings

Use the [Distance Field Reference](mesh-distance-fields-properties-in-unreal-engine.md) to learn about settings specific to [Distance Field Shadowing](distance-field-soft-shadows-in-unreal-engine.md) for [Directional Lights](mesh-distance-fields-properties-in-unreal-engine.md#directional-light) and [Point/Spot Lights](mesh-distance-fields-properties-in-unreal-engine.md#point-spot-light). These settings enable you to have artistic control over your scene where you'll be able to control the softness of shadows and the farthest distance any shadow can cast. There are also some global adjustments specific to Directional Lights that can be used to remove self-shadowing artifacts in the scene caused from LOD (Level of Detail) meshes at farther distances from the camera.
