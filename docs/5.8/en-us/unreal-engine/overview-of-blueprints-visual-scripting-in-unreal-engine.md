# Blueprints Visual Scripting Overview

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/overview-of-blueprints-visual-scripting-in-unreal-engine

> Application Version: 5.8

Learn about Unreal Engine's Blueprint Scripting System.

The **Blueprint Visual Scripting** system in Unreal Engine (often referred to as just “**Blueprints**”) is a visual scripting language that uses a node-based interface to create gameplay functionality without writing code. Similar to a written scripting language, the Blueprints system works with typed data like numbers, booleans, arrays, and structs. Logic flows through execution wires, meaning each node runs only when something explicitly tells it to run.

With Blueprint Classes, you can pair physical components with scripted behavior. For example, a Blueprint could contain a coin static mesh and behavior that makes the player pick up the coin when they touch it.

As with many common scripting languages, you can use the system to define object-oriented classes or objects in the engine. For programmers, Unreal Engine’s C++ implementation includes Blueprint-specific markup so you can create baseline systems that designers can extend.

In this overview, you’ll learn about the different types of blueprint assets and take a tour of a sample Blueprint Class, where you'll modify certain elements of that Blueprint and see how those changes affect those Blueprint actors in the level editor and during gameplay.

## Types of Blueprints

There are different types of Blueprint assets that each have their own role. When you create and save a Blueprint, it becomes an asset file in in your content package.

### Blueprint Class

A **Blueprint Class**, often shortened as **Blueprint**, is an asset that allows content creators to easily add functionality on top of existing gameplay classes. Blueprints are created inside of Unreal Editor visually, instead of by typing code, and saved as assets in a content package. These essentially define a new class or type of Actor which can then be placed into maps as instances that behave like any other type of Actor.

A Blueprint Class is like a recipe that uses components, variables, and Blueprint Visual Scripting to describe the properties and behaviors of objects in your game. You add instances of Blueprint classes to your level.

This is the most common type you’ll be working with is a Blueprint Class, often shortened and referred to as a Blueprint.

Blueprint Classes can be **data-only** when they contain no execution logic and only override variables or components inherited from a parent Blueprint. Data-Only Blueprint Classes open in a compact editor, but convert to a full Blueprint Editor if you add new logic, graphs, or other scripted elements.

Refer to [Class Blueprint](blueprint-class-assets-in-unreal-engine.md) for additional documentation.

### Level Blueprint

Every level has a **Level Blueprint**. When you create a new level, Unreal Engine automatically creates a Level Blueprint for that level. This type of Blueprint acts as a level-wide global event graph.

Level Blueprints also provide a control mechanism for level streaming and [Sequencer](how-to-make-movies-in-unreal-engine.md) cinematics as well as for binding events to Actors placed within the level.

To open a level's Level Blueprint, use the **Blueprint** menu in the level editor's Main Toolbar.

![Image](https://dev.epicgames.com/community/api/documentation/image/12633ccb-9b40-44fc-8d24-94a03c80db61)

Refer to [Level Blueprint](level-blueprint-in-unreal-engine.md) for additional documentation.

### Blueprint Interface

A **Blueprint Interface** asset is a collection of one or more functions - name only, no implementation - that can be added to other Blueprints. Any Blueprint that has the Interface added is guaranteed to have those functions. The functions of the Interface can be given functionality in each of the Blueprints that added it. This is essentially like the concept of an interface in general programming, which allows multiple different types of Objects to all share and be accessed through a common interface. Put simply, Blueprint Interfaces allow different Blueprints to share and send data to one another.

Blueprint Interfaces can not:

- Add new variables
- Edit graphs
- Add Components

Refer to [Blueprint Interface](blueprint-interface-in-unreal-engine.md) and [Interface Quick Start Guide](https://dev.epicgames.com/documentation/unreal-engine/interface-quick-start-guide-in-unreal-engine?application_version=5.8) for additional documentation.

### Blueprint Libraries

You can reuse logic by creating functions and macros in "library" assets so they are accessible to all Blueprints in your project.

#### Blueprint Function Library

A Blueprint Function Library is a blueprint asset that stores a collection of reusable functions. These functions are not tied to a specific Blueprint or Actor. Instead, they’re globally accessible across your entire project and can be called from any Blueprint Class. Libraries keep useful functions in one place so you don’t have to copy and paste the same nodes into multiple Blueprints.

Functions in a Blueprint Function Library are **static**, meaning they don't store or remember information between calls, and they don't know information about a specific blueprint instance unless you pass that data in as parameters. Because of this, function libraries are best for general-purpose logic that operates on inputs and returns a result. When functionality depends on an object’s internal variables (like a player’s inventory), it usually belongs in that object’s Blueprint instead of a library.

#### Blueprint Macro Library

A **Blueprint Macro Library** is a container that holds a collection of **Macros** or self-contained graphs that can be placed as nodes in other Blueprints. These can be time-savers as they can store commonly used sequences of nodes complete with inputs and outputs for both execution and data transfer.

Macros are shared among all graphs that reference them, but they are auto-expanded into graphs as if they were a collapsed node during compiling. This means that Blueprint Macro Libraries do not need to be compiled. However, changes to a Macro are only reflected in graphs that reference that Macro when the Blueprint containing those graphs is recompiled.

Refer to [Blueprint Macro Library](blueprint-macro-library-in-unreal-engine.md) and [Making Macros](making-macros-in-unreal-engine.md) for additional documentation.

> [!TIP]
> Functions are reusable blocks of logic that take inputs, run once, and can return a result. They are ideal for calculations or checks. Macros are reusable graph layouts that expand directly into the Blueprint where they’re used. They can have multiple execution outputs and are useful for visual flow control.

### Blueprint Utilities

A **Blueprint Utility** (or **Editor Utility**), is an editor-only Blueprint that can be used to perform editor actions or extend editor functionality. These can expose Events with no parameters as buttons in the UI and have the ability to execute any functions exposed to Blueprints and act on the current set of selected Actors in the viewport.

## Tour a Blueprint Class

Before you begin, you’ll need a Unreal Editor project based on the **First Person** or **Third Person** template (any variant).

For help creating a new project in Unreal Engine, see [Create your First Project in Unreal Engine](create-your-first-project-in-unreal-engine.md)

### Open an Existing Blueprint

You created your project from a template, so there are several blueprints that are already included in your project that you can explore and use. One example of an included Blueprint Class is the Jump Pad Blueprint, which has functionality that boosts the player upwards. You can add instances of this Blueprint anywhere in your level.

To open the Jump Pad Blueprint, follow these steps:

1. In Unreal Engine, click the **Content Drawer** button at the bottom-left corner of the screen. Alternatively, you can hold down **CTRL** and press **Space**.
2. Navigate to the **Content > LevelPrototyping > Interactable > JumpPad** folder.
3. You will see a `BP_JumpPad` asset, which is a Blueprint Class. Double-click the asset to open it in the **Blueprint Editor**. ![BP_JumpPad](https://dev.epicgames.com/community/api/documentation/image/ee2214b4-8bc8-411f-970c-5a16ada026d1)
4. By default, the blueprint opens in a new window. You can dock a window by dragging the tab with the asset’s name next to the level’s tab in the main editor. [Video: V_EBWUmK](https://dev.epicgames.com/community/api/cms/videos/V_EBWUmK/embed.html)

In the Blueprint Editor, you can define Components, perform setup operations, respond to events, organize and modularize operations, define properties, and more. Visuals and functionality you add to the Blueprint applies to all instances of that Blueprint that are in your game.

Let’s take a look at `BP_JumpPad`. At the top portion of the window, you can see three tabs: **Viewport**, **EventGraph**, and **Construction** **Script**.

![Blueprint Editor](https://dev.epicgames.com/community/api/documentation/image/e94a14fa-0d15-454d-ae0f-510c13f52080)

### Build a Level Object With Components

Click the **Viewport** tab. Similar to using the viewport in the main level editor, you use a Blueprint’s **Viewport** to see and edit a Blueprint.

In this tab, you'll see the jump pad’s visual representation which includes a platform, light, and particle effect.

On the left side of the window, you'll also see the Blueprint’s **Components**, or the pieces that define what the Blueprint is made from and what appears in your level. Use the **Components** panel to add, remove, and reorganize the Blueprint’s components.

![Components Panel and Viewport of BP_JumpPad](https://dev.epicgames.com/community/api/documentation/image/0b20df3b-278e-42a7-a459-99bb036d336b)

The building blocks you can add to your Blueprint with components includes:

- Collision geometry with Capsule Collision, Box Collision, or Sphere Collision components.
- Rendered geometry in the form of Static Mesh Components or Skeletal Mesh Components.
- Movement controls with Movement Components.

> [!TIP]
> You can create a Blueprint that only contains components and no scripted behavior, acting as a reusable level object that can be edited in one place.

You can also reference your Blueprint's components or their properties in the EventGraph, so you can perform actions on those components during runtime.

Let’s take a closer look at the components that are part of `BP_JumpPad`:

![Image](https://dev.epicgames.com/community/api/documentation/image/bce93e3c-0a06-4d26-be52-79e0268befb4)

`BP_JumpPad` has a **Point Light** component. Click the **Point Light** object in the **Components** list or **Viewport**. You can use the **Transform** tools to move and rotate this light source.

[Video: V_eH1hXN](https://dev.epicgames.com/community/api/cms/videos/V_eH1hXN/embed.html)

On the right side of the Blueprint Editor, you will see the **Details** panel, which lists the properties related to the selected component. You can edit the **Intensity** of this light source, the **Light Color**, and more.

![Details Panel of BP_JumpPad](https://dev.epicgames.com/community/api/documentation/image/f4b2b4c5-d01f-4f94-8904-37d1f988a73f)

### Create Blueprint Functionality

Next to the **Viewport** tab, you can see the **EventGraph** and **Construction Script** tabs. If you create any functions in your Blueprint, the tabs for those function graphs appear here as well.

Graphs contain the design-time and game-time behavior and functionality of your Blueprints. Here, you’ll create the logic that tells the Blueprint’s components how to behave.

> [!TIP]
> **Logic** refers to a Blueprint's nodes and connections.

#### Construction Script

When a Blueprint actor spawns in the level, either in the level editor viewport or during gameplay, Unreal Engine builds its components first and then executes its **Construction Script** to . It also executes in the editor when you transform or change a property of an actor, so you see the result immediately in the viewport. It's used to perform initialization actions that set up the Blueprint actor for gameplay. These initialization actions can be context-specific; for example, applying different materials to an object depending on what type of ground it's placed on.

If you click `BP_JumpPad`'s **Construction Script** tab, you will see a **Construction Script** node that executes a chain of actions that set up the jump pad’s color and other properties when it first appears (or spawns) in the level.

![BP_JumpPad Construction](https://dev.epicgames.com/community/api/documentation/image/95586f6e-ab9c-46cf-892c-679efc4a503a)

> [!NOTE]
> Navigating Blueprint graphs:
>
> - **Pan:** Right-click and drag.
> - **Zoom:** Use the mouse wheel.
> - **Frame selection:** Press **F** to center on selected nodes.
> - **Fit all:** Press **A** to view the entire graph.
> - J**ump to:** Double-click a function or event node to find it in a graph or its graph tab.

#### Event Graph

The **Event Graph** of a Blueprint contains a node graph that uses events and function calls to perform actions in response to gameplay events. This is where interactivity and dynamic responses are set up. For example, a light Blueprint could respond to a damage event by turning off its Light component and changing a material.

All logic in the Event Graph is a response to something happening during gameplay, such as responding to player input, triggering animations, or playing sounds. Any time you think, “when this happens, I want to do that,” you need to start with an **event**.

> [!TIP]
> A Blueprint can contain multiple Event Graphs that all run as part of the same Blueprint. Multiple Event Graphs are used only to organize logic into separate sections and don't affect how the Blueprint behaves.

In the `BP_JumpPad` **EventGraph** tab, you will see a sequence of nodes that get executed when an actor overlaps with this Blueprint, like when the player walks over the jump pad in-game. When this event happens, the Blueprint makes that actor perform a jump move, but with a higher velocity than normal.

![BP_JumpPad EventGraph](https://dev.epicgames.com/community/api/documentation/image/cb2b64b0-e519-4ae9-9bcb-52fca9946b1b)

> [!NOTE]
> To find a specific node in a graph, use the **CTRL + F** shortcut in the graph views to search for a node. For example, to take a look at the **Event ActorBeginOverlap** node, use the **CTRL + F** shortcut and type **Event ActorBeginOverlap** in the search field. Select the result to pan the view to that node.
>
> [Video: V_qkIK2H](https://dev.epicgames.com/community/api/cms/videos/V_qkIK2H/embed.html)

A node that can execute (or run) actions has an **Execution pin**, also known as an **exec** pin, represented by the white triangle on the node. If a node’s exec pin is not connected to another node, the triangle has white outline.

| Connected Nodes | Disconnected Nodes |
| --- | --- |
| ![Two Connected Nodes](https://dev.epicgames.com/community/api/documentation/image/d9c7fdf5-ec41-422a-96f0-7cf7b322bdf5) | ![Two Disconnected Nodes](https://dev.epicgames.com/community/api/documentation/image/a2872b02-44ff-40ff-980c-3a8cc79b7452) |

You’ll notice that the Event node does not have an input exec pin. This is because an Event node runs as soon as the defined event has been triggered in the game world. In this example, when an actor overlaps with `BP_JumpPad`’s actor in-game, this event will trigger.

A node can also have **data pins**. For example, the **Event ActorBeginOverlap** has a pin for **Other Actor**, which is a reference to the level object (actor) that overlaps with the `BP_JumpPad` level object. Data pins pass values between nodes and execution pins control the order in which nodes are executed.

The **Event ActorBeginOverlap** node’s exec pin is connected to the **Cast To Character** node. This means that when an actor in the world, like the player, overlaps with the jump pad actor, this Blueprint will execute the **Cast To Character** node.

> [!TIP]
> Connections between notes are often referred to as **wires**.

If you disconnect the **Event ActorBeginOverlap** node’s **exec** pin from the **Cast To Character** node, but keep the **Other Actor** pin connected, nothing will happen since the exec pins are not connected — meaning that the **Event** node does not trigger the **Cast To Character** node.

> [!TIP]
> To remove a connection, or wire, hold **Alt**and click that wire. Drag from one pin to another to connect a wire.
>
> ![Image](https://dev.epicgames.com/community/api/documentation/image/88214194-0534-43ff-babc-f57c5f093f8d)

> [!TIP]
> To reroute a wire, double-click the wire to create a reroute node. Hover over the reroute note so your cursor changes to four arrows, and then drag the reroute node to move it.
>
> [Video: V_qui8aP](https://dev.epicgames.com/community/api/cms/videos/V_qui8aP/embed.html)

To learn more about working with node actions in the Event Graph, see [Placing Nodes](placing-nodes-in-unreal-engine.md) and [Connecting Nodes](connecting-nodes-in-unreal-engine.md).

#### Variables

**Variables** are properties that either:

- Hold a value, like a distance measurement or the velocity a character can move.
- Reference something in the world, like the static mesh than an actor uses.

You can set up variables to only be accessible to Blueprints, or make them editable in the level editor so designers can easily customize Blueprint instances placed in a level.

In `BP_JumpPad`'s **EventGraph** tab, take a look at the **My Blueprint** panel on the left side of the Blueprint Editor.

![BP_JumpPad My Blueprint Panel](https://dev.epicgames.com/community/api/documentation/image/2e2ae7b7-cbba-4a13-9659-2538af92feee)

In the **Variables** section, you can see two variables: **Velocity** and **Color Target**.

Click the **Velocity** variable to select it. In the **Details** panel, there various properties related to this variable. At the very bottom of the list, you will see the **Default Value** category, where you can set the **Velocity** variable's value.

![BP_JumpPad Velocity Default Value](https://dev.epicgames.com/community/api/documentation/image/9aef0332-25cf-4e7d-8d34-0c953e9ef946)

In this case, **Velocity** is set to **0**, **0**, **800**. This means that the velocity that’s applied to the player is **800** units in the **Z axis**, or **upwards**.

So, the jump pad’s functionality says, “when the player walks over this jump pad, move them **upwards** at **800** cm/second.”

If you look at the jump pad’s variables, you’ll see they have open **Eye** icons next to them. This means that these variables are **public and editable** variables, which makes them editable on all instances of that Blueprint in your level.

![BP_JumpPad Editable and Public Variables](https://dev.epicgames.com/community/api/documentation/image/b56829e3-b558-465b-b8ea-87f3069756cb)

You can override an editable variable's default values per-instance from the Level Editor without needing to open and edit the Blueprint.

To see an example of how you can edit variables outside of a Blueprint, follow these steps:

1. Click your level’s tab near the top-left corner of Unreal Editor to go back to the Level Editor.
2. Open the **Content Browser** and, in the **JumpPad** folder, drag the `BP_JumpPad` asset into the level on the ground. Make sure it’s selected. [Video: V_xWDNWw](https://dev.epicgames.com/community/api/cms/videos/V_xWDNWw/embed.html)
3. In the **Details** panel, find the category named **Default**. Under this category, you can see the two variables you saw earlier — **Velocity** and **Color Target**. These are visible here since these two variables are set up as editable in the Blueprint (their **eye** icon is open). ![Editable variables appearing in the Level Editor](https://dev.epicgames.com/community/api/documentation/image/aca411f0-6a8e-4d20-b13a-3128f4e51fc3)
4. Go back to the `BP_JumpPad` tab. Under the **My Blueprint > Variables** section, click the **Velocity** variable's e**ye** icon to make it not public and not editable. The open eye changes to a closed eye. ![Image](https://dev.epicgames.com/community/api/documentation/image/7ce2dcb5-a1c6-4dc3-8c50-384fb766626d)
5. To apply your changes, click the **Compile** button in the top-left corner of the Blueprint Editor. ![Image](https://dev.epicgames.com/community/api/documentation/image/412f9ae1-ad47-4991-b99c-4388a483e7ac) > [!TIP] > Compiling checks your Blueprint for errors and updates it so the latest changes work in your level.
6. Return to the Level Editor, select the **BP\_JumpPad** actor, and look under the **Details > Default** section again. The **Velocity** variable is missing because it’s no longer instance editable.
7. To restore the Blueprints to their original set up, return to the Blueprint Editor and click the eye icon next to the **Velocity** variable again.
8. Click **Compile** and **Save**.

> [!NOTE]
> When variables are public and editable, they can also be used by other Blueprints. For example, your level's Level Blueprint could access and use the jump pad's **Color Target** variable to change the pad's color.

For more information about variable types, creating and editing variables, and referencing variables in your Blueprint graphs, see [Blueprint Variables](blueprint-variables-in-unreal-engine.md).

#### Functions

**Functions** are node graphs belonging to a particular Blueprint that can be executed, or called, from another graph within the Blueprint. Functions have a single entry point designated by a node with the name of the function containing a single exec output pin. Calling the function from another graph executes the logic in the function, starting with the **function entry node**.

![Image](https://dev.epicgames.com/community/api/documentation/image/cc225570-b97b-4799-b9c1-5f01799923cc)

When building Blueprint Classes, you may want to reuse some of the Event Graph’s logic in multiple locations or even in other Blueprints. Instead of rebuilding the same logic in many places, you can create a function where you add the nodes, and then call that function from any blueprint.

When you call a function that lives in another blueprint, the function still runs on the blueprint where it was created. The call simply gives you access to that function from outside.

For example, you could create a `HasKey` function in a player character blueprint that takes a required key, compares that key to the player's inventory, and then returns true or false. Then, other blueprints (a door, a chest, a NPC character) could all call that function to check if the player has a certain key before performing some other behavior. Each of these different level objects can reuse the logic in the player character's `HasKey` function without needing to recreate it in their blueprints.

> [!TIP]
> If you find yourself using the same set of nodes more than twice in a graph, consider making it a function or a macro so you can reuse it.

For more information, see [Functions](functions-in-unreal-engine.md).

### Add Comments to Blueprint Logic

You can add comments into your blueprints to create visual-only notes that group nodes together and explain what each part of the Blueprint does. Comments help you and your team members know at a glance what functionality your nodes are performing and keep your Blueprints organized.

When building Blueprint logic, first focus on creating the functionality, and then highlight the nodes you have added and add a comment to contain and describe them.

To add a comment in a blueprint, follow these steps:

1. Click the graph to ensure it's the active panel.
2. Press **C** on your keyboard. This adds a comment box.
3. Double-click the text field at the top of the box to enter a comment.
4. To resize the comment, ensure the comment is selected (highlighted with a yellow outline), and drag an edge or corner.
5. To group notes within a comment, drag those nodes inside the bounds of the comment.

You can also select one or multiple nodes and press **C** to add a comment that contains the selected nodes.

[Video: V_ch6pfu](https://dev.epicgames.com/community/api/cms/videos/V_ch6pfu/embed.html)

> [!TIP]
> You can also change the color of comments to help identify different areas of your graph at a glance.

## Continue Exploring Blueprints

Now that you know the basics, continue learning about Blueprints by exploring the topics or tutorials below.

- [Blueprints Workflows](blueprint-workflows-in-unreal-engine.md) — The Blueprint Tutorial page provides several short step-by-step guides for working with Blueprints.

- [Specialized Blueprint Node Groups](specialized-blueprint-visual-scripting-node-groups-in-unreal-engine.md) — The User Guide is the go-to source to learn the different parts of Blueprints and nodes that are available to use within Blueprint graphs.

- [Blueprint Editor Reference](user-interface-reference-for-the-blueprints-visual-scripting-editor-in-unreal-engine.md) — The Blueprint Editor Reference page outlines the Blueprint Editor's Interface elements and its basic usage instructions.

- [Design a Puzzle Adventure](design-a-puzzle-adventure-game-in-unreal-engine.md) — Learn how to design a full level and gameplay loop in this getting started tutorial!

- [Blueprints Quick Start Guide](quick-start-guide-for-blueprints-visual-scripting-in-unreal-engine.md) — Get up and running by creating your first Blueprint.

- [Blueprint Editor Reference](user-interface-reference-for-the-blueprints-visual-scripting-editor-in-unreal-engine.md) — The Blueprint Editor Reference page outlines the Blueprint Editor's Interface elements and its basic usage instructions.
