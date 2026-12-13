# Skeletal Meshes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletal-mesh-assets-in-unreal-engine

> Application Version: 5.8

Create characters in Unreal Engine using Skeletal Mesh assets.

Characters in **Unreal Engine** are created using multiple unique assets that render the visual geometry, play animations, and construct logic that control the character's behaviors in real time. The foundational asset for characters in Unreal Engine is the **Skeletal Mesh** asset, which contains the character's visual mesh, or geometric model render of the character, and the character's [skeleton](skeletons-in-unreal-engine.md) that contains bone data, which is used to animate the character.

A Skeletal Mesh asset is created in external **Digital Content Creation** (**DCC**) software and exported as an `.fbx` file. FBX files are then [imported into Unreal Engine](importing-skeletal-meshes-using-fbx-in-unreal-engine.md) projects. After importing a character into Unreal Engine, you can view and edit the components of the Skeletal Mesh asset in the [Skeletal Mesh Editors](animation-editors-in-unreal-engine.md), such as the characters [Mesh](skeletal-mesh-editor-in-unreal-engine.md), [Skeleton](skeleton-editor-in-unreal-engine.md), [physics asset](physics-asset-editor-in-unreal-engine.md) and [animation sequence](animation-sequence-editor-in-unreal-engine.md) properties.

For more information about importing character FBX files into Unreal Engine, refer to the following documentation:

- [Importing Skeletal Meshes Using FBX](importing-skeletal-meshes-using-fbx-in-unreal-engine.md) — Learn how to import skeletal meshes.

FBX files imported into Unreal Engine as Skeletal Mesh assets will contain the character's model, and skeleton. The character's skeleton will be imported as an additional asset called a [Skeleton asset](skeletons-in-unreal-engine.md), which you can view and edit in the [Skeleton Editor](skeleton-editor-in-unreal-engine.md).

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/b3d98715-44ec-4bf5-a800-4edcb5f85c7d)

_ImageAltText_

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/a66c1356-1294-49fc-823e-096ae4ac2ecf)

_ImageAltText_

FBX files can also contain animations for the character, and are imported along with the character model, as [Animation Sequence assets](animation-sequences-in-unreal-engine.md). Animation Sequences can be viewed and edited using the [Animation Sequence Editor](animation-sequence-editor-in-unreal-engine.md). Animation Sequence assets can be dynamically played on a characters using [Character](characters-in-unreal-engine.md) and [Animation Blueprints](animation-blueprints-in-unreal-engine.md) at runtime, as well as used in authored cinematics using [Sequencer](cinematics-and-movie-making-in-unreal-engine.md).

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/0ada8a59-3d5c-4437-a3bf-b8de581e395c)

After importing a character's Skeletal Mesh asset, along with its accompanying Skeleton asset and Animation Sequences, you can add the Skeletal Mesh asset directly into a level. In order to control a Skeletal Mesh asset, as a Character or other non-playable characters and objects, you must create a Character blueprint and add the Skeletal Mesh as a [Mesh component](anatomy-of-a-blueprint-in-unreal-engine.md) to build game and animation logic to govern its behaviors and assemble its parts.

## Create a Character Blueprint

There are many ways a Character Blueprint can be built depending on your character and projects needs, here you can follow an example workflow of building a simple character blueprint to apply animations to your character in a level.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/a3af51fa-0b5c-4dce-9bc8-88d5730a4f5e)

To create a character blueprint navigate in the **Content Browser** and use (**+**) **Add** to select **Blueprint Class**.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/57f79945-7ae8-4acb-bba2-e5516f3d598c)

Then Select the Character class option and select create.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/62991f7f-a4a1-43e0-a797-aa42ac48a8c8)

In the **Content Bowser**, **name** and **open** your Character Blueprint asset.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/bb5c4077-e700-49f5-9c27-a463abe63dd3)

In the blueprint's **Components** panel, select the **Mesh** component, and navigate in the **Details** panel to the **Skeletal Mesh** property.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/6e39d593-d247-4d19-b929-74602274e6aa)

Using the drop-down menu, select your **Skeletal Mesh** asset.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/84858710-447b-4b7b-893d-fa51df806d62)

Position your Skeletal Mesh in the **Viewport** panel to align with the **Arrow** and **Capsule** components..

[Video: V_FiKFhu](https://dev.epicgames.com/community/api/cms/videos/V_FiKFhu/embed.html)

After saving and compiling your blueprint, you can then add the Character Blueprint to your level.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/df44e268-f204-4207-be8e-1ff9e38a1d2a)

You can create gameplay controls and behaviors using the Character Blueprint's **Event Graph** and functions.

For more information about setting up a character in Unreal Engine, refer to the following documentation:

- [Setting Up a Character](setting-up-a-character-in-unreal-engine.md) — A high-level overview of how to set up a basic character or Skeletal Mesh in Unreal Engine.

### Modular characters

Some characters are built using multiple skeletal meshes that represent pieces of a character, and are assembled in the level. This is common when creating characters that may change outfits or appearances, or have dynamic elements that depend on gameplay sineros, or player achievements.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/771ef4bb-c98d-41d0-bd30-13baac4fe7c4)

For more information about creating modular characters in Unreal Engine, see the following documentation:

- [Working with Modular Characters](working-with-modular-characters-in-unreal-engine.md) — Create characters by combining multiple skeletal mesh components.

## Animating Skeletal Meshes

Animation Sequences can be played on a Skeletal Mesh's Skeleton asset. You can play animations by assigning a Character Blueprint's Mesh component's **Animation Mode** property to **Use Animation Asset** and then selecting an Animation Sequence asset in the **Anim to Play** property's drop-down menu.

[Video: V_Cmatef](https://dev.epicgames.com/community/api/cms/videos/V_Cmatef/embed.html)

After saving and compiling the blueprint, this animation will play on the character blueprint in the level.

### Animation Blueprints

Using an [animation blueprint](animation-blueprints-in-unreal-engine.md), you can create animation logic, such as [blend spaces](blend-spaces-in-unreal-engine.md), to play animation sequence on the character model in the level.

To create an Animation Blueprint for a Skeletal Mesh, open the content browser, and select **Add** (**+**) > **Animation** > **Animation Blueprint**, and select the skeleton asset imported with your skeletal mesh.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/c8288c15-aad8-4a37-ae41-745510d733aa)

You now have access to an [Anim Graph](animation-workflow-guides-and-examples-in-unreal-engine.md) that can dynamically select Animation Sequences to play back on the character based on blueprint logic.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/7133c2ef-1df3-4631-87eb-e0bab42f58d5)

### Animating Compatible Skeletal Meshes

Multiple Skeletal Meshes assets can be linked when they share the same or very similar skeleton structures. Skeleton compatibility can be manually set when skeletons share a similar structure using identical naming conventions.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/a2f30018-b66c-4f83-a1e6-76756488db8a)

For more information about skeleton compatibility and sharing animations across multiple meshes, refer to the [Sharing Skeletons section of the Skeleton Asset](skeletons-in-unreal-engine.md#sharing-skeletons) documentation.

### Non-Skeleton Animation

In addition to Animation Sequences, you can animate the mesh of Skeletal Mesh assets using deformer animation techniques. Deformers transform the geometry of the mesh rather than the bones, to create more intricate animations, such as facial expressions, skin, clothing, or muscle movement.

For more information about animating Skeletal Meshes using deformers, see the following documentation:

- [Morph Target Previewer](morph-target-previewer.md) — User guide for the editing modes available in the Animation Editor.
