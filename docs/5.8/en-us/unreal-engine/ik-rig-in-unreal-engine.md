# IK Rig Editor

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ik-rig-in-unreal-engine

> Application Version: 5.8

The **IK Rig editor** is where you set up IK Rigs and retargeting for characters. With it, you can create different Solvers, adjust Bone settings, and preview your results.

This page provides an overview of this editor and how to create IK Rig Assets.

#### Prerequisites

- IK Rigs require a [Skeletal Mesh](https://dev.epicgames.com/documentation/unreal-engine/skeletal-mesh-actors-in-unreal-engine?application_version=5.8) in your project.

## Create IK Rig

To start creating IK Rigs, you must create an **IK Rig Asset**. To do this, click **Add (+)** in the **Content Browser**, then select **Animation > IK Rig**. A dialog window will open where you select the Skeletal Mesh you want to create the IK Rig for.

![create ik rig](https://dev.epicgames.com/community/api/documentation/image/48b7346d-faee-4baa-a539-3f2782678396)

After selecting the Skeletal Mesh, the IK Rig Asset will be created. Double-click it in the **Content Browser** to open it.

## Editor and Feature Overview

The IK Rig editor contains the following tools and options:

![ik rig editor](https://dev.epicgames.com/community/api/documentation/image/2f94f875-7643-4bc5-b06d-85f23401ba7d)

1. The **Reset** button, which resets [IK Goals](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8#ik-goals) to their default position.
2. **Hierarchy**, which displays your Bones, IK Goals, and settings.
3. **Solver Stack**, which displays the [IK Solvers](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-solvers-in-unreal-engine?application_version=5.8) being used on this Skeletal Mesh.
4. **Viewport**, where you can select your Bones and manipulate IK Goals to preview the IK behavior.
5. **IK Rig Output Log**, which displays debug information about your IK Rig. It displays warnings and errors indicating the current status of the rig.
6. The **Details** panel displays properties for your selected item. **Preview Scene Settings** is where you can change the ambient viewport environment, such as lighting and background.
7. The **Asset Browser** displays a list of [Animation Sequences](https://dev.epicgames.com/documentation/unreal-engine/animation-sequences-in-unreal-engine?application_version=5.8) that you can preview along with your IK behavior to test its effects. **IK Retargeting** is where you specify Bone chains for use with an IK Retargeter asset if you are [retargeting](animating-characters-and-objects/SkeletalMeshAnimation/AssetsFeatures/IKRig/IKRetargeting) this character using IK Rig.

### IK Goals

IK Goals are the manipulation and effector points for your IK chains, which you create in the IK Rig Editor. IK Goals are used in conjunction with [Solvers](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-solvers-in-unreal-engine?application_version=5.8) to modify an incoming pose to reach the goal locations.

To create IK Goals, first select the ending Bones in the IK chain you want to create. Typically, these would be the hand or foot Bones if you are creating IK along the arms or legs.

![create ik goal](https://dev.epicgames.com/community/api/documentation/image/4b8f794c-2e23-43d9-a0ed-9387fe2caafc)

Next, click **Add (+)** in the Hierarchy panel and select **New IK Goal**. If your IK Rig does not already have a Solver, then a dialog window will appear where you can select a Solver to associate with the new goal. For common IK setups, you can select **Limb IK**, then click **OK**.

![new ik goal](https://dev.epicgames.com/community/api/documentation/image/8f07900e-b150-496d-b9a4-928855bba758)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can also right-click Bones in the Hierarchy panel to access the <strong>Add (+)</strong> menu.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26838069,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 26838069,
        "file_name": "Goal2b.png",
        "file_size": 50547,
        "content_type": "image/png",
        "created_at": "2026-04-13T16:28:12.624+00:00",
        "height": 267,
        "width": 455,
        "storage_key": "cca508a7-736d-4118-b791-03f39ddabe29",
        "context": "documentation"
      },
      "storage_key": "cca508a7-736d-4118-b791-03f39ddabe29",
      "context": "documentation",
      "width": null,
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

The goal and Solver-specific settings will now be created and be visible in the Viewport and Hierarchy.

![ik goal](https://dev.epicgames.com/community/api/documentation/image/ba60d32d-8cbc-4dc3-8837-3a954269871d)

#### IK Goal Properties

When you select an IK Goal, you will see the following properties in the **Details** panel:

![ik goal details](https://dev.epicgames.com/community/api/documentation/image/7b8d531f-7288-4b8d-9b86-2219ad4a0ea9)

| Name | Description |
| --- | --- |
| **Goal Name** | The name of the IK Goal object. |
| **Bone Name** | The name of the end Bone that the IK Goal is acting as the effector for. |
| **Position Alpha** | Blends the final location of the IK Goal from the position of the Goal bone in the input pose (**0**) to the Goal's own position (**1**). ![position alpha](https://dev.epicgames.com/community/api/documentation/image/b3f9c821-c34a-49e3-99f1-ff50ca9ee72f) |
| **Rotation Alpha** | Blends the final rotation of the IK Goal from the rotation of the Goal bone in the input pose (**0**) to the Goal's own rotation (**1**). ![rotation alpha](https://dev.epicgames.com/community/api/documentation/image/2056943c-3b51-4114-b54e-586c492b9b47) |
| **Preview Mode** | Previews (in editor only) the goal in either **Additive** or **Absolute** modes. **Additive** is used when you want to ensure the IK behavior is relative to any incoming animation, whereas **Absolute** overwrites any incoming animation along the chain. Additive goal behavior can be achieved at runtime by setting your goals to **Manual Input** and **Additive** on the [IK Rig Anim Graph node](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-animation-blueprints-in-unreal-engine?application_version=5.8). ![preview mode](https://dev.epicgames.com/community/api/documentation/image/0a4708ca-7b19-4133-9361-d8ad5728098f) |
| **Transforms** | Contains the current transform information for the selected IK Goal. |
| **Size Multiplier** | Multiplies the size of the IK Goal relative to its base size from the [viewport settings](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8#viewport-settings). Increase this if you have larger, non-human characters. ![size multiplier](https://dev.epicgames.com/community/api/documentation/image/9f9dc775-46c2-4764-9c03-4b80d7853233) |
| **Thickness Multiplier** | Multiplies the line thickness of the IK Goal relative to its base thickness from the [viewport settings](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8#viewport-settings) You may want to increase this if you have increased the **Size Multiplier**. ![thickness multiplier](https://dev.epicgames.com/community/api/documentation/image/91025c77-8a69-4d24-8147-b9b92ef2a77f) |
| **Expose Position** | Exposes position pins on the [IK Rig Animation Blueprint Node](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-animation-blueprints-in-unreal-engine?application_version=5.8) in order to affect the position of the IK Goal in [Animation Blueprints](https://dev.epicgames.com/documentation/unreal-engine/animation-blueprints-in-unreal-engine?application_version=5.8). |
| **Expose Rotation** | Exposes rotation pins on the [IK Rig Animation Blueprint Node](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-animation-blueprints-in-unreal-engine?application_version=5.8) in order to affect the rotation of the IK Goal in [Animation Blueprints](https://dev.epicgames.com/documentation/unreal-engine/animation-blueprints-in-unreal-engine?application_version=5.8). |

### Solvers

Different IK behaviors can be added to your IK Rig, which are called **Solvers**. Using Solvers, you can create a wide variety of IK effects, from simple three-bone chains to full-body multi-limb IK systems.

Visit the [Solvers](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-solvers-in-unreal-engine?application_version=5.8) page to learn more about the different Solvers you can add, and how to use them in your IK Rigs.

%animating-characters-and-objects/SkeletalMeshAnimation/AssetsFeatures/IKRig/IKEditor/IKSolvers:Role%

### Viewport Settings

When nothing is selected in the IK Rig editor, the **Details** panel will display the following Viewport settings:

![ik rig viewport settings](https://dev.epicgames.com/community/api/documentation/image/a69f0bf0-e50a-4b8a-909c-e6b6d2254fdc)

| Name | Description |
| --- | --- |
| **Preview Skeletal Mesh** | The Skeletal Mesh to run the IK solve on. You can change the assigned Skeletal Mesh here and the IK Rig system will attempt to run on the replacement. If the new Skeletal Mesh contains incompatible bone names or hierarchies, then the IK Rig will not function. You can reference the **IK Rig Output Log** for more information on any incompatibilities. |
| **Draw Goals** | Shows or hides [IK Goals](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8#ik-goals) in the viewport. |
| **Goal Size** | The base size of IK Goals. |
| **Goal Thickness** | The base thickness of IK Goals. |

## IK Rig Example Setup

A common use-case for IK in Unreal Engine is to control foot alignment to uneven terrain, which requires manipulating the feet and hips of a character. The example below will walk you through setting up this IK Rig system for a humanoid character.

### Create Solvers

Start by creating a new Solver. To do this, click **Add New Solver** in the Solver Stack panel, then add the following Solvers:

- **Set Transform**.
- **Limb IK**.
- **Limb IK** again.

![add new solver](https://dev.epicgames.com/community/api/documentation/image/5fc06229-91ae-478b-9fa1-aa021547cf8f)

The order in which you add the Solvers matters, because Solvers execute in sequence according to the number displayed next to their name. For this IK system, Limb IK should evaluate last.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can drag Solvers within the Solver stack to change their order if needed.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26838079,
      "caption": "",
      "alt_text": "change solver order",
      "image": {
        "id": 26838079,
        "file_name": "Tut2.gif",
        "file_size": 136927,
        "content_type": "image/gif",
        "created_at": "2026-04-13T16:28:14.710+00:00",
        "height": 155,
        "width": 315,
        "storage_key": "86f3279f-7427-4de0-a532-d214b1266df5",
        "context": "documentation"
      },
      "storage_key": "86f3279f-7427-4de0-a532-d214b1266df5",
      "context": "documentation",
      "width": null,
      "autoplay": true,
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

### Create Goals

Due to the Solver types being used for this IK system, you will need to create [IK Goals](https://dev.epicgames.com/documentation/unreal-engine/ik-rig-in-unreal-engine?application_version=5.8#ik-goals) for each Solver. To do this, select the pelvis and feet bones, right-click them, and select **New IK Goal**. Goals will be created at the location of each of these bones.

![create ik goal](https://dev.epicgames.com/community/api/documentation/image/c0faa8d8-a4f1-4db9-99cf-38b88b9adbcf)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can optionally adjust the goals so they appear more prominently in the viewport by selecting them and editing their <strong>Size </strong>and <strong>Thickness Multiplier</strong> properties.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26838081,
      "caption": "",
      "alt_text": "ik goal size",
      "image": {
        "id": 26838081,
        "file_name": "Tut4.png",
        "file_size": 104203,
        "content_type": "image/png",
        "created_at": "2026-04-13T16:28:15.252+00:00",
        "height": 213,
        "width": 558,
        "storage_key": "a66108ed-4c0d-4fe4-ba2a-9b2dcf6a7c53",
        "context": "documentation"
      },
      "storage_key": "a66108ed-4c0d-4fe4-ba2a-9b2dcf6a7c53",
      "context": "documentation",
      "width": null,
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

### Connect Goals to Solvers

Each IK Goal must be connected to a Solver for it to correctly act as the effector for that Solver.

To do this, select both the **Solver** and the **IK Goal**, right-click the goal, and select **Connect Goal to Selected Solver**.

![connect goal to selected solver](https://dev.epicgames.com/community/api/documentation/image/0b789eb1-f590-4482-b4e8-e4a483f79761)

Repeat this action for each goal and Solver so that all your goals are connected to their respective Solvers.

![connect goal to selected solver](https://dev.epicgames.com/community/api/documentation/image/4cd27d63-3e8b-484e-873f-d03afaaae213)

### Set Solver Root

For some Solvers, like Limb IK, you must specify both a **goal** and a **root**. The root is typically the starting Bone of the IK chain. In this example, the **thigh** will be the root.

To set the root for a Solver, select both the **Solver** and the **Bone**, right-click the Bone, and select **Set Root Bone on Selected Solver**.

![set root bone on selected solver](https://dev.epicgames.com/community/api/documentation/image/e5c11fe6-6310-4ff1-800a-1b56f4d57105)

Repeat this action for both Limb IK Solvers so that both of them have their respective thigh Bones set as the root.

![set root bone on selected solver](https://dev.epicgames.com/community/api/documentation/image/7f977746-8706-4e49-afee-054639d017f3)

### Final Result

You can now preview your IK system in the viewport by selecting IK Goals and manipulating them. Clicking **Reset** restores your Goals to their initial state.

[Video: V_fEV3Ua](https://dev.epicgames.com/community/api/cms/videos/V_fEV3Ua/embed.html)
