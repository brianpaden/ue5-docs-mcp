# Rigging with Control Rig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/rigging-with-control-rig-in-unreal-engine

> Application Version: 5.8

Start rigging by creating a Control Rig Asset and learning about its various features.

In order to animate characters in Unreal Engine, you must first create controls for it. Control Rig contains various features and tools to create unique rigs for characters of all shapes and sizes.

This page provides an overview of creating Control Rigs, and the primary features of rigging.

## Create Control Rig Asset

You can view the **Control Rig Editor** when you open a **Control Rig Asset** from the [Content Browser](https://dev.epicgames.com/documentation/404). This Asset can be created in the following ways.

In the first method you can right-click on your Skeletal Mesh Asset and select **Create > Control Rig**. This creates a Control Rig Asset in the same directory with the postfix `_CtrlRig`. Double click the Asset to open it.

![create control rig](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/66a9442a-82dd-453a-ad1c-464da660eb58/createcontrolrig.png)

The second method is to create a Control Rig manually. You can do this by clicking in the Content Browser and selecting **Animation > Control Rig**. Next, in the pop-up window, select **ControlRig** and click **Create**. Double click the Asset to open it.

![create control rig](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/37731880-a60d-4254-a356-dcbca0474aae/createcontrolrig2.png)
> [!NOTE]
>
> If you create a Control Rig this way, you will need to manually assign the Skeletal Mesh to your Control Rig Asset after opening. This is done by clicking **Import Hierarchy** in the **Rig Hierarchy** tab, then specifying your Skeletal Mesh.
>
> ![import hierarchy](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/008421d2-8bb7-49ce-8df7-687dc9a694c2/importhierarchy.png)

Refer to the [Control Rig Editor](control-rig-editor-in-unreal-engine.md) page to learn more about the Control Rig Editor's interface and features.

## Rigging Features

The following features are available to help you rig your Control Rig in Unreal Engine.

- [Control Rig Editor](control-rig-editor-in-unreal-engine.md) — Learn about the various tools and areas in the Control Rig Editor.

- [Modular Control Rigs](modular-control-rigs-in-unreal-engine.md) — Use Modular Rigging tools to quickly rig characters in Unreal Engine.

- [Controls, Bones, and Nulls](controls-bones-and-nulls-in-control-rig-in-unreal-engine.md) — Learn about the primary Rig Elements you can use for constructing Control Rigs.

- [Solve Directions](control-rig-forwards-solve-and-backwards-solve-in-unreal-engine.md) — Learn about the different solve directions in Control Rig and the features they enable.

- [Full-Body IK](control-rig-full-body-ik-in-unreal-engine.md) — Build Full Body IK systems for your character.

- [Spline Rigging](control-rig-spline-rigging-in-unreal-engine.md) — Utilize Splines in your Control Rig to achieve easier procedural animation on long joint chains.

- [Pose Caching](control-rig-pose-caching-in-unreal-engine.md) — Save bone poses and states to reference in your Control Rig graph.

- [Control Shapes and Control Shape Library](control-shapes-and-control-shape-library-in-unreal-engine.md) — Customize your controls using different control shapes from the Control Shape Library.

- [Control Rig Component](control-rig-in-blueprints-in-unreal-engine.md) — Use Control Rig in Blueprints using the Control Rig Component.

- [Control Rig Function Libraries](control-rig-function-libraries-in-unreal-engine.md) — Construct and reference public Control Rig functions to speed up your rigging workflows.

- [Python Scripting for Rigging with Control Rig](control-rig-python-scripting-in-unreal-engine.md) — Extend and customize the Control Rig Rigging process using Python scripting.

- [Control Rig Debugging](control-rig-debugging-in-unreal-engine.md) — Find and fix issues inside the Control Rig graph using Control Rig Debugging tools.
