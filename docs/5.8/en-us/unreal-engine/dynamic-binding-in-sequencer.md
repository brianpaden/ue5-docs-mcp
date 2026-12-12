# Custom Binding

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/dynamic-binding-in-sequencer

> Application Version: 5.8

In Sequencer, you can bind actors and objects to tracks using binding types. The default binding types include the following:

- **Possessable**: Possess an existing actor in a level and use it in the sequence both in editing and runtime.
- **Spawnable**: Spawn a new actor and use it in the sequence both in editing and runtime.
- **Replaceable**: Create and use a preview actor when editing the sequence, then at runtime, dynamically bind to an existing in-game actor.

You can also create **custom binding** types using Blueprints or custom classes to override the default binding type behaviors and to dynamically bind objects to Sequencer tracks at runtime.

## Prerequisites

- You understand [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-sequencer-movie-tool-overview?application_version=5.8) and its [interface](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-editor-unreal-engine?application_version=5.8).
- You know how to create and use [tracks](https://dev.epicgames.com/documentation/unreal-engine/sequencer-track-list-in-unreal-engine?application_version=5.8).
- You understand [spawnables and possessables](https://dev.epicgames.com/documentation/unreal-engine/spawn-temporary-actors-in-unreal-engine-cinematics?application_version=5.8).
- You understand [Blueprints](https://dev.epicgames.com/documentation/unreal-engine/introduction-to-blueprints-visual-scripting-in-unreal-engine?application_version=5.8).

## Create a Custom Binding

You can create custom bindings in the following ways:

- Create a new custom binding endpoint in the level sequence director Blueprint
- Create a custom replaceable binding class

## Create Custom Binding Endpoint In Director Blueprint

To create a custom binding endpoint in the director Blueprint, follow these steps:

1. In **Sequencer**, right-click the track you want to create a custom binding for.
2. Go to **Convert Selected Binding(s) To…** and click one of the following: **Spawnable from Director Blueprint…** > **Create New Binding Endpoint** **Replaceable from Director Blueprint…** > **Create New Binding Endpoint**

Creating a new binding endpoint creates a pair of custom Blueprint nodes: a binding node and a return node. In between these nodes you can add your own logic for how the binding happens. The binding node name includes the name of the object being bound, followed by "Dynamic Binding". For example, if you made a Dynamic Binding from a generic cube, the binding name would be "Cube Dynamic Binding".

![A binding node and return node](https://dev.epicgames.com/community/api/documentation/image/b6f57380-7d22-416a-8a50-9fb3923c45c8)

Using the return node, you can set which object is returned, and whether the object is possessed or spawned. Right-click the blue input pin for **Return Value** and click **Split Struct Pin**. After the pin is split, you can select which object is returned from the **Return Value Object** dropdown menu. Check **Return Value Is Possessed Object** for the object to be possessed, and uncheck it to spawn the object instead.

![A return node with a split struct pin](https://dev.epicgames.com/community/api/documentation/image/8dad7f22-390c-4291-9d41-2a82cbbd6d4b)

## Create Custom Replaceable Binding Class

The default replaceable binding works by spawning a preview object when you are editing a sequence, and then dynamically binding to an existing object at runtime. A custom replaceable binding class works the same way, except you can add custom logic to determine which object is bound at runtime.

To create a custom replaceable binding class, follow these steps:

1. In **Sequencer**, right-click a track you want to create a custom binding for.
2. Click **Convert Selected Binding(s) To…** > **Custom Bindings** > **Create new Replaceable Binding Class**.

Creating a new replaceable binding class creates a pair of Blueprint nodes: a **Resolve Runtime Binding** node and a return node. Between these nodes you can add custom logic for the binding.

The **Resolve Runtime Binding** node is called at runtime and the return node returns the bound object based on your custom logic. In the editor, instead of showing the bound object, Sequencer spawns a preview object, as it would with a default replaceable binding.

## Quick Bind

You can use **Quick Bind** to create custom bindings using existing functions in the level sequence director Blueprint.

To assign an existing custom binding, follow these steps:

1. In Sequencer, right-click a track you want to change the binding for.
2. From the list, select the function you want to use to bind the track.
3. Go to **Convert Selected Binding(s) To…** and then go to one of the following: **Replaceable from Director Blueprint…** > **Quick Bind** **Spawnable from Director Blueprint…** > **Quick Bind**

This creates a binding endpoint in the level sequence director Blueprint that uses the selected function as the binding logic.

### Resolve to Player Pawn

There is a default Quick Bind option called **Resolve to Player Pawn**. This creates a binding endpoint in the level sequence director Blueprint that uses the **Resolve to Player Pawn** function to dynamically bind the player pawn to the track.

![A custom binding endpoint with the Resolve to Player Pawn function](https://dev.epicgames.com/community/api/documentation/image/0893ccbd-4066-4824-95ba-e5910383a5ae)

## Remove a Custom Binding

To remove a custom binding from a track, follow these steps:

1. In **Sequencer**, right-click the track you want to create a custom binding for.
2. Go to **Binding Properties** and click the **trash can** icon.

Removing the custom binding does not delete any Blueprints created by the custom binding. If you want to remove any unused custom binding Blueprints, you need to delete their functions from the level sequence director Blueprint.

## UMG and Custom Binding

Creating a custom binding endpoint for an [Unreal Motion Graphics UI Designer (UMG)](https://dev.epicgames.com/documentation/unreal-engine/umg-ui-designer-quick-start-guide-in-unreal-engine?application_version=5.8) asset does not open the Level Sequence Blueprint Director. Instead, this process creates a function inside the UMG asset, since there is a UI Blueprint graph already associated with the asset.
