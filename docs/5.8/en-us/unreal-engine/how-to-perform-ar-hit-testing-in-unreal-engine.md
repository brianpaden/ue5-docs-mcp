# How To Perform AR Hit Testing

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/how-to-perform-ar-hit-testing-in-unreal-engine

> Application Version: 5.8

How to do hit testing of tracked geometry in augmented reality.

![Image](https://dev.epicgames.com/community/api/documentation/image/6fa3a7e0-ad7e-45f8-a681-8df7a90a8382)

> [!NOTE]
> For this guide, we are using the **Handheld AR** template.

In the following How To, we will take a look at how the example project created by the **Handheld AR** template demonstrates standard hit testing and tracked object hit testing. Hit testing (line tracing) is not new to Unreal Engine, or Blueprints. However, it's important to recognize that hit testing in the Unreal Engine world, and augmented reality require different approaches. The example project contains a standard pattern for hit testing in the Unreal Engine world, and in augmented reality on handheld devices.

> [!TIP]
> Other AR devices, such as AR headsets, will require a different approach than discussed in the below How To.

## Steps

### Create a New Handheld AR Project

1. Open the Project Browser and create a new **Handheld AR** Blueprint project, or open an existing augmented reality project. If you need assistance creating a new augmented reality project, see the [Handheld AR Template Quickstart](handheld-ar-template-quickstart-in-unreal-engine.md) documentation.
2. Open the **BP\_ARPawn** Blueprint class.
3. Select the **Event Graph** tab.

### Hit Testing Against Tracked Geometry vs World Objects

The example project demonstrates the use of **Line Trace For Objects** and **Line Trace Tracked Objects** in the context of a normal workflow. **Line Trace For Objects** is being used to check for a hit against Unreal World objects, while **Line Trace Tracked Objects** is being used to check for a hit against tracked objects (augmented reality tracked geometry). Line tracing is not new to Unreal Engine, but the new **Line Trace Tracked Objects** function allows the detection of the additional tracked geometry in the world.

> [!TIP]
> As the below example shows, we check for world objects first. We do this because spawned world objects are often rendered closer to the origin of the line trace, so the user will see them before the tracked geometry. If we tested tracked geometry first, we'd miss the thing we were trying to touch every time.

![Image](https://dev.epicgames.com/community/api/documentation/image/452db000-116b-44c6-8fd9-27b85cb093ec)

*Click for full image.*

- **Test If User Touched World Object** This is the standard use of the **Line Trace For Objects** function (in **World Hit Test**), checking against an array of potential Unreal Engine world objects, and returning "true" or "false". In this case, if the return value is "true", **AR Hit Result** is called, updating one of **Debug Menu** items. If the return value is "false", then the execution path moves along to new augmented reality function **Line Trace Tracked Objects**. ![Image](https://dev.epicgames.com/community/api/documentation/image/99dfa5be-f410-489b-b84d-69ae9b0ae4b5) *Click for full image.* ![Image](https://dev.epicgames.com/community/api/documentation/image/0c47ade1-5c68-4890-9125-d64a01b792ef) *Click for full image.*
- **Test If User Touched Tracked Geometry, Spawn Object** **Line Trace Tracked Objects** is a new augmented reality function for line trace testing against tracked objects (geometry perceived by the augmented reality tracking system). **Line Trace Tracked Objects** returns a list of results sorted by distance from camera. In this case, if the return value is *greater than 0* (we hit a tracked object), then **AR Hit Result** is called, updating one of the **Debug Menu** items, and **Spawn Actor BP Placeable** is called, creating a pawn at the *tracked* location that was hit. If the return value contains no hit results (we did not hit a tracked object), **AR Hit Result** is called, updating one of the **Debug Menu** items. ![Image](https://dev.epicgames.com/community/api/documentation/image/6da9570f-8065-477b-809f-4c6a0de1e65d) *Click for full image.*

> [!TIP]
> Although many of this project's actions end up updating the app's **Debug Menu**, that is specific to this particular project. You can, of course, use the hit data from a line trace in any manner that's required. The difference here is that **Line Trace Tracked Object** provides the ability to detect and react to the augmented reality tracked geometry.

### Explore Other AR Functions

Exploring a project based on the **Handheld AR** Blueprint template provides an opportunity to examine the actual use of the various augmented reality functions in context. There are dozens of new augmented reality functions, so take some time to dig into the project and explore the implementation details.

> [!TIP]
> A good place to start exploring the project and the new augmented reality functions is to open the **Content Browser**, navigate to **Content\HandheldARBP\Blueprints\UI** and open the **BP\_DebugMenu** asset in the **Blueprint Editor**.
