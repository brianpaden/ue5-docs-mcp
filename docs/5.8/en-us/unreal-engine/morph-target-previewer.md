# Morph Target Previewer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/morph-target-previewer

> Application Version: 5.8

User guide for the editing modes available in the Animation Editor.

The **Morph Target Previewer** previews any **Morph Targets** (sometimes called "morphs" or "blend shapes") that are applied to a **Skeletal Mesh**. Each **Morph Target** is additively blended into the existing **Skeletal Mesh** geometry. Multiple morph targets can be combined to create a complex vertex-driven animation, which is often ideal for such things as facial expressions.

[Video: 1_ljdoq6cp](https://dev.epicgames.com/community/api/cms/videos/1_ljdoq6cp/embed.html)

The **Morph Target Previewer** window is visible by default whenever any [Animation Editor](animating-characters-and-objects/SkeletalMeshAnimation/Persona) is open.

## Interface

The **Morph Target Previewer** panel has two main sections:

![Image](https://dev.epicgames.com/community/api/documentation/image/b0fb5e02-aa2d-4a6c-b175-c1711973e10d)

1. Search Bar
2. Morph Target List

The Search Bar filters the list of **Morph Targets** to quickly find the one you need. Type the first few letters of the desired target and the list will begin filtering.
You can also right-click on a **Morph Target**, which will pop-up a dialog box with additional actions, such as **Delete** or **Copy Morph Target Names**.

![Image](https://dev.epicgames.com/community/api/documentation/image/6966d0b9-b1f6-4775-92b3-e5f8a8315252)

## Creating Morph Targets

You can import **Morph Targets** as a part of a **Skeletal Mesh**, as well as independently (from a given mesh). This is supported via the FBX file format.

> [!NOTE]
> For more information on the setup procedure, as well as how to import Morph Targets into Unreal Engine, please see .

## Using Morph Targets

Once your Morph Targets are in place, you will need to set up your [Animation Blueprint](animation-blueprints-in-unreal-engine.md) to utilize them. This is done within your Event Graph via the **Set Morph Target** node.

![Image](https://dev.epicgames.com/community/api/documentation/image/6dc71a0a-46a4-4575-a3b0-e6502f450143)

| Pin | Description |
| --- | --- |
| Input Pins |   |
| Execution | An execution wire to trigger the effect of the node. |
| Target | The target **Skeletal Mesh**. For most circumstances, this will point to "self". |
| Morph Target Name | The name of the **Morph Target** being edited. |
| Value | A float value (between 0.0 and 1.0) used to set the value of the **Morph Target** being edited. |
| Output Pins |   |
| Execution | Passes execution on to the next node. |

## Morph Target Debug View Mode

You can enable this view mode to easily see what vertices are affected by each Morph Target.

[Video: 0_wzlwc3mr](https://dev.epicgames.com/community/api/cms/videos/0_wzlwc3mr/embed.html)

1. In the viewport window, click on **Show** > **Mesh Overlay** >, and then **Selected MorphTarget Vertices**.
2. Now select any **Morph Target** from the **Morph Target Preview** panel to see the debug view.

## Optimization

For target platforms that support Shader Model 5, you can enable the GPU calculation of morph targets. This means that the CPU does not have to perform the calculations if your game is CPU bound, and you have GPU processing to spare. This feature can be activated in the **Project Settings**, as follows:

1. On the file menu, go to **Edit** > **Project Settings**.
2. Open the **Rendering** section of **Project Settings**.
3. In the **Optimizations** category, find the **Use GPU for computing morph targets** checkbox and enable it.

![Image](https://dev.epicgames.com/community/api/documentation/image/0bc0eafd-5e66-4162-b3c3-425af1c5bdc5)

*Click for full image.*
