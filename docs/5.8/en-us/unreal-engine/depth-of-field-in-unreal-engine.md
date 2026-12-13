# Depth of Field

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/depth-of-field-in-unreal-engine

> Application Version: 5.8

Using in-editor tools to simulate the distance between near and far objects to blur parts, not in focus.

Similar to what happens with real-world cameras, **Depth of Field** (DOF) applies a blur to a scene based on the distance in front of, or behind, a focal point. The effect can be used to draw the viewer's attention to a specific subject of the shot based on depth and adds an aesthetic to make the rendering appear more like a photograph, or film.

## Depth of Field Types

There are several methods of performing depth of field effects in Unreal Engine that you can use. These have been broken into two categories:

* **Cinematic:** This method provides a cinematic and filmic look to a depth of field effects. Adjustments for this method align more with common camera options available in photography and cinematography. This option works for Desktop and Console platforms.
* **Mobile:** This method provides optimized and lower-cost DOF options that work for Mobile platforms.

Select from the methods below to learn more about their features:

- [Cinematic Depth of Field](cinematic-depth-of-field-in-unreal-engine.md) — Setting up and using depth of field on desktop and console platforms.

- [Mobile Depth of Field](mobile-depth-of-field-in-unreal-engine.md) — Setting up and using depth of field on mobile platforms.

## Implementation

Depth of Field is broken up into three layers (or region); Near, Far, and Focal Region. Each of these is processed separately and then later composited together to achieve the final image effect. Objects in the Near and Far layers are always fully blurred. They are blended with the non-blurred scene to achieve the final result.

![Depth Of Field Implementation](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/f2b042c1-353a-4220-88d2-91b8f6128302/ue5_1-depth-of-field-layer-implementation-1.png)

* Objects within the **Focal Region** (Black) use the non-blurred scene layer. This layer can be very narrow—like here, where it is only focused on the character— or very wide, encompassing more of the scene's foreground and background.
* Objects in the **Near** (Green) or **Far** (Blue) that are outside any transition areas between the Focal Region and the Near or Far regions are fully blended to the blurred layer meaning they are out-of-focus.
* Objects within the transition area—like the area to the left of the car—are blended linearly between the non-blurred scene layer (for Near and Far) and their blurred layer based on their position within the transition of the Focal Region.

### Visualizing Depth of Field

These layers, including transition regions, can be visualized using the **Depth of Field Layers** show flag in the Level Viewport under **Show** \> **Visualize**.

![Scene](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/dcd844d8-b9e7-4a3d-8648-c2d895834f03/ue5_1-1-depth-of-field-visualization-scene-view.png)

![Layer Visualization](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/446c6d48-fca3-4680-a98c-b5f33da9e212/ue5_1-1-depth-of-field-visualization.png)

Visualizing the **Depth of Field Layers** also includes useful information relevant to the DOF method being used, such as values that are currently set or when moving the mouse around the scene, the distance from the camera to the Actor is displayed next to the mouse cursor.

![Visualizing Depth Of Field](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/e416314e-5ac2-4ed5-a3a6-e7206bfc257d/ue5_1-depth-of-field-visualization-stats.png)

### Using Depth of Field in the Editor

Using Depth of Field in Unreal Editor can be done in a few different ways; by placing a [Post Process Volume](post-process-effects-in-unreal-engine.md), using a [Camera Actor](cinematic-cameras-in-unreal-engine.md). Each of these has access to DOF properties via the [Post Process Volume and Camera](cinematic-depth-of-field-in-unreal-engine.md#postprocessvolumeandcameraactor). For [Cine Camera](cinematic-depth-of-field-in-unreal-engine.md#cinematiccamera), there are some additional industry-standard settings for cameras and lenses.

The majority of settings used can be accessed under the **Lens** tab in the **Camera** and **Depth of Field** sections.

![Properties](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/be75b9c0-9c40-4998-bc56-965b6ac51e9f/ue5_1-depth-of-field-properties.png)

Click the image for full size.

When using a [Cine Camera Actor](cinematic-cameras-in-unreal-engine.md), replacing properties that affect depth of field can be found under the **Current Camera Settings** in the **Lens Settings** section.

![Lens Settings Section](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/4d908030-bf06-4f8e-857e-1422accb7403/ue5_1-depth-of-field-properties-cine-camera-actor.png)

Click the image for full size.

If you're using a Camera or Cine Camera Actor, you can inhabit them using Actor Piloting in the Level Viewport by selecting the **Perspective** and choosing from one of the placed **Cameras** in the scene.

![Actor Piloting](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/bdbb8d92-f8cb-481a-a141-33bf0a74fb9f/ue5_1-depth-of-field-pilot-camera.png)

Click the image for full size.

The Level Viewport will snap to the camera's view and indicate that you are piloting and viewing what that camera sees.

![Level Viewport](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/a18fcb65-4cc9-451c-b0b2-e50e896052c8/ue5_1-depth-of-field-pilot-camera-status.png)

Any properties that are changed in the Camera or Post Process Volume (if the Camera is within it) will immediately take effect in the viewport.

To achieve similar results as the shot above, the key is to use a low **Aperture (F-stop**) to get a large Bokeh shape, move the camera or viewport position closer to an object and change the **Field of View** (FOV) to be lower. Then, adjust the **Focus Distance** to get some scene content to be out of focus in front and behind the focus plane.

### Using Cinematic Camera's Debug Focus Plane

While using the [Cine Camera Actor](cinematic-cameras-in-unreal-engine.md), enable **Draw Debug Focus Plane** to see where the focus is placed in your level.

![Camera And Depth Of Field Sections](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/1536b5f2-0215-479f-9b55-ce203fd2ede8/ue5_1-properties-cine-camera-actor-draw-focus-plane.png)

Click the image for full size.

When enabled, the focus plane will be drawn at the currently set **Manual Focus Distance** from the camera. In this case, the character is the focal point where everything is sharp and in focus. Anything in front or behind the focus plane will be out of focus.

![Draw Debug Focus Plane: Disabled](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/16ffedc3-f989-49fc-825b-5db4693ab3ca/ue5_1-debug-focus-plane-disabled.png)

![Draw Debug Focus Plane: Enabled](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/d82d1f5f-d4ac-479b-9168-8205d98ca975/ue5_1-debug-focus-plane-enabled.png)

> [!NOTE]
>
> Use **Debug Focus Plane Color** to customize the RGBA color values for the focus plane being drawn. This is helpful in scenes where it may be hard to see the focus plane being drawn.
