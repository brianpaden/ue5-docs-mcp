# Track Progress With Checkpoints

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/parkour-05-course-progress-with-checkpoints

> Application Version: 5.8

Build a Checkpoint gameplay object in C++ and Blueprints to track a player’s progress through a platforming obstacle course and set where they respawn.

Now that you have a character that can traverse a platforming obstacle course, you’ll create two gameplay objects to:

- Checkpoints that mark the player’s progress.
- Danger zones that end the game and return the player to the most recent checkpoint if the player falls from an obstacle into one of these zones.

In this part of the tutorial series, you’ll build the checkpoint game objects and set up the game logic that tracks checkpoints as the player progresses through the level. The level ends at the final checkpoint.

You’ll set up the game rules so that the player must collect checkpoints in order. To define that order, you’ll assign ID numbers to each checkpoint actor. The game’s checkpoint-tracking logic marks the next checkpoint in the sequence with an “IsNext” flag and the player can only collect a checkpoint if it has that flag. The game moves the flag forward when the player clears that checkpoint.

![Image](https://dev.epicgames.com/community/api/documentation/image/36555f2e-8d52-4be1-bb9d-31efa0c4ab1b)

## Create Materials

First, create new Material assets for your checkpoints: one for default checkpoints and a brighter version to indicate the next checkpoint.

## Create a Base Checkpoint Material

To create the Material for the base checkpoint, follow these steps:

1. In the Content Browser, in the **Content > Parkour > Materials** folder, click the **Add (+)** button and select **Material**.
2. Name the material `M_BaseCheckpoint`.
3. Double-click the material to open the Material Editor.
4. In the **Details** panel: Set **Blend Mode** to **TranslucentGreyTransmittance**. Enable **Two Sided**. ![Image](https://dev.epicgames.com/community/api/documentation/image/4ff777d5-50de-41cb-9c09-98d15e8ef2cf)
5. In the Material Graph, change the following input parameters on the Material root node: Right-click **Base Color** and select **Promote to Parameter**. Click **Base Color**’s **Default Value** swatch and change the **Hex sRGB** to `2F4097FF`. Right-click **Emissive Color** and select **Promote to Parameter**. Set **Opacity Override** to `0.3`. ![Image](https://dev.epicgames.com/community/api/documentation/image/060f2961-af97-4f62-9c44-625a3493861d)
6. Save the Material.

## Create a Next-Checkpoint Material

Using a Material Instance, you’ll create a brighter version of the base Material to indicate the next collectable checkpoint.

To create the Material Instance, follow these steps:

1. In the **Content Browser**, right-click **M\_BaseCheckpoint** and select **Create Material Instance**. ![Image](https://dev.epicgames.com/community/api/documentation/image/1ca7ed77-e20a-4b50-b771-370a8af17321)
2. Name the asset `MI_NextCheckpoint` and open it.
3. In the **Details** panel, in the **Global Vector Parameter Values** section: Set **Base Color** to **Hex sRGB** = `4E67E9FF`. Set **Emissive Color** to **Hex sRGB** = `4E67E9FF`. ![Image](https://dev.epicgames.com/community/api/documentation/image/da1ed8de-51ef-4b97-ad0b-e18540d2e3d9)
4. Save the Material Instance.

> [!NOTE]
> For the purposes of this tutorial, we’ve created basic Materials that act as placeholders for final art assets. You can customize your checkpoints as desired.

## Create a Checkpoint

To create a checkpoint asset, you’ll use both C++ and Blueprints. It's best to implement algorithm-heavy logic with C++. Blueprints have no built-in way to sort an array by a custom property, so the checkpoint's `ID` property and `SortCheckpointsByID()` function live in C++ instead. The comparator needs direct access to ID, so it stays in the same class.

You’ll build how the checkpoint looks, how it responds to being touched, and how it communicates with the Player Controller and Game Mode in Blueprints, since this functionality is created by wiring objects and events together.

## Create a CheckpointBase C++ Class

The CheckpointBase class gets an `ID` property and a function that sorts an array of checkpoints by ID. When the game starts, the Game Mode gathers all checkpoint actors in the level into an array and passes the array to `SortCheckpointsByID()`. This function compares the ID of each pair of checkpoints and sorts the array in ascending order. The game uses the sorted array to determine which checkpoint the player should reach next.

To create the Checkpoint class’s base logic, follow these steps:

1. Select **Tools > New C++ Class**.
2. In the **Add C++ Class** window, select **Actor** as the parent class and click **Next**.
3. Name the class `CheckpointBase` then select **Create Class**.
4. In `CheckpointBase.h`, delete all default code in the `public` and `protected` sections; you won’t need it.
5. In the `public` section, add the following: An `ID` variable of type `int32`. In your level, you’ll assign an ID number to each checkpoint actor to indicate the order the player must collect the checkpoints in. A `SortCheckpointsByID` function that sorts all checkpoints by their IDs. Both should be available to Blueprints. ```cpp // Copyright Epic Games, Inc. All Rights Reserved. #pragma once #include "CoreMinimal.h" #include "GameFramework/Actor.h" #include "CheckpointBase.generated.h" UCLASS() class PARKOURGAME_API ACheckpointBase : public AActor ``` <!-- truncated: 10 of 36 lines --> — see [source](parkour-05-course-progress-with-checkpoints.md)
6. Save and compile your code.

## Create the Checkpoint Blueprint

To derive a Blueprint from your Checkpoint class, follow these steps:

1. In the **Content Browser**, in the **Content > Parkour > Blueprints** folder, click the **Add (+)** button and select **Blueprint Class**.
2. In the **Pick Parent Class** window, expand **All Classes** and select **CheckpointBase**.
3. Name the class `BP_Checkpoint`.
4. Double-click the class to open the Blueprint Editor.

To set up the Checkpoint Blueprint’s appearance, follow these steps:

1. In the **Components** panel, select the **BP\_Checkpoint** root object.
2. In the **Details** panel, in the **Tags** section, add the `NoWallRun` tag.
3. In the **Components** panel, add a **Cylinder** component, and set up its properties: In its **Details** panel, set **Scale** to `4`, `4`, `4`. Set **Material** to **M\_BaseCheckpoint**. In the **Collision** section, set **Collision Presets** to **OverlapOnlyPawn**. ![Image](https://dev.epicgames.com/community/api/documentation/image/de00623f-61c6-4c26-94ed-744c859e5973)
4. Select the **Cylinder** component, add a new **Arrow** component, and set up its properties: In the **Details** panel, set **Arrow Length** to `50.0`. ![Image](https://dev.epicgames.com/community/api/documentation/image/9a70ea82-331d-4dae-8ba6-89b207153c70)
5. With the **Cylinder** component still selected, move the mesh `200` units up the **Z** (blue) axis so the checkpoint’s origin lines up with the cylinder’s base. ![Image](https://dev.epicgames.com/community/api/documentation/image/8d1bdd55-9195-4296-a934-9738493f4b98)
6. Save and compile the Blueprint.

## Define Checkpoint Variables and Event Dispatcher

Your checkpoints will use an **Event Dispatcher** to tell your Game Mode when the player collects them.

In Blueprints, an [Event Dispatcher](event-dispatchers-in-unreal-engine.md) is like a notification system — it’s a way for one object to broadcast an event without needing to know who is listening. A listening object can bind to the broadcasted event and react when the event fires. Event Dispatchers are commonly used for UI updates and gameplay events.

To add the variables and Event Dispatcher the checkpoint needs for its Blueprint logic, follow these steps:

1. In the **My Blueprint** panel, create a new variable named `BaseMaterial`: Set its type to **Material Interface**. Compile the Blueprint. In the **Details** panel, set the **Default Value** to **M\_BaseCheckpoint**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6aaa1187-795d-45ad-8b7c-01cec15d4696)
2. Create another new variable named `NextMaterial`, also of type **Material Interface**.
3. Create a third new variable named `IsNext` of type **Boolean**. > [!NOTE] > You’ll use **IsNext** to mark the next checkpoint in sequence and control how checkpoints are collected. When a BP\_Checkpoint instance has **IsNext** set to true, it gets a different material and is collectable by the player.
4. Create a new **Event Dispatcher** named `OnCheckpointCollectedED`. ![Image](https://dev.epicgames.com/community/api/documentation/image/092c6887-5624-4ba4-84d4-ff7879eeed16) In the **Details** panel, add an input named `CheckpointCollected` of type **BP\_Checkpoint**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d1298311-7af3-4e0d-9448-b73393bd46a7)

When the player successfully collects a checkpoint, that checkpoint broadcasts this Event Dispatcher. Later in this tutorial, you’ll add an **OnCheckpointCollected** event to your Game Mode and bind it to each checkpoint’s Event Dispatcher so the Game Mode is notified each time a checkpoint is collected.

## Add CollectCheckpoint to BP\_ParkourPlayerController

Checkpoint data describes the player's progress through the course rather than the state of the Pawn in the world. That makes the Player Controller the right place to track collected checkpoints and where to respawn the player

To bring all checkpoint logic together, you'll create a function named **CollectCheckpoint** in BP\_ParkourPlayerController. You’ll finish this function’s implementation later in the tutorial series, but define it now so you can call it from BP\_Checkpoint.

This function starts by adding a checkpoint to a new CollectedCheckpoints array if the player has not already collected it. You’ll add to this function in future parts of the tutorial series.

To define a CollectCheckpoint function in the Player Controller, follow these steps:

1. In the **Content Browser**, in **Content > Parkour > Blueprints**, open **BP\_ParkourPlayerController**.
2. In the **My Blueprint** panel, add a new function named `CollectCheckpoint`.
3. In the function’s **Details** panel, add an **Input** named `InCheckpoint` of type **BP\_Checkpoint**. ![Image](https://dev.epicgames.com/community/api/documentation/image/42cb1ad7-6c81-44a8-8eed-c246c8e62266)
4. In the **My Blueprint** panel, add a new variable named `CollectedCheckpoints`. Change its type to **BP Checkpoint** and its container type to **array**.
5. In the **CollectCheckpoint** function graph, drag off the function entry node’s exec pin and add a **Branch** node.
6. Drag off the **Condition** pin, add a **Contains Item (Array)** node, and set up the node: From the **My Blueprint** panel, drag the **CollectedCheckpoints** array variable onto the **Contains** node’s array pin. Connect the function entry node’s **In Checkpoint** pin to the **Contains** node’s lower input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/2ed68962-4558-473c-bacc-6fac586f54c5)
7. Drag off the **Branch** node’s **False** pin, search for `add array`, add an **Add** node, and set it up: From the **My Blueprint** panel, drag the **CollectedCheckpoints** variable onto the **Add** node’s array pin. Connect the function entry node’s **In Checkpoint** pin to the **Add** node’s lower input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/b07ce0d9-2aee-4ec0-b421-04015625df76)
8. Save and compile the Blueprint.

## Add Checkpoint Blueprint Logic

The checkpoint Blueprint needs two functions:

- **SetNext**: Updates this checkpoint’s IsNext variable and applies the appropriate Material to a checkpoint depending on whether it is the next checkpoint or not.
- **TryCollect**: If IsNext is true, the function collects the checkpoint, hides it in-game, and broadcasts OnCheckpointCollectedED so the game can move the IsNext flag to the next checkpoint.

To implement BP\_Checkpoint’s **SetNext** function, follow these steps:

1. In the **My Blueprint** panel, create a new function named `SetNext`.
2. In the function’s **Details** panel, add an input named `InIsNext` to indicate it’s the function-input version of **IsNext**. Set its type to **Boolean**.
3. In the function’s node graph, drag off the function entry node and add a Set Is Next node. Connect In Is Next to Is Next. ![Image](https://dev.epicgames.com/community/api/documentation/image/90ec9004-295a-4e1e-b704-be1176e81099)
4. After the **Set** node, add a **Branch** node that checks the value of **Is Next**.
5. Add two **Set Material (Cylinder)** nodes, connecting one to the **Branch**’s **True** pin and one to the **False** pin. > [!TIP] > Both **Set Material** nodes should have the **Cylinder** component as their **Target**.
6. For the **True** execution path, drag the **NextMaterial** variable onto the **Material** pin in that path’s **Set Material** node.
7. For the **False** execution path, drag **BaseMaterial** onto that **Set Material** node’s **Material** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/483a39fa-c43e-488f-bfe6-ce1e93304afd)
8. Save and compile the Blueprint.

To implement BP\_Checkpoint's **TryCollect** function, follow these steps:

1. In the **My Blueprint** panel, create a new function named `TryCollect`.
2. In the function’s **Details** panel, add an input named `ForActor` of type **Actor**.
3. In the function’s node graph, drag off the function entry node and add a **Branch** node to check if this checkpoint is the next checkpoint. ![Image](https://dev.epicgames.com/community/api/documentation/image/c798149a-9289-4908-a840-312677169a1b)
4. Drag the **IsNext** variable onto the **Branch** node’s **Condition**.
5. Drag off the **Branch** node’s **True** pin, add a **Cast To Pawn** node, and connect its **Object** to the function entry node's **For Actor** pin to cast the Actor as a Pawn.
6. Use the **As Pawn** output pin with a **Get Controller** node to get the Player Controller.
7. Continue execution flow from the **Cast To Pawn** node to a new **Cast To BP\_ParkourPlayerController** node, casting **Get Controller**’s **Return Value**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b72a499b-bfe1-4d4d-9556-1ec87d5c39d1)
8. After the second **Cast To** node, call **CollectCheckpoint**. (**CollectCheckpoint** is the empty function you declared in BP\_ParkourPlayerController.) > [!TIP] > If you don’t see this function in the node actions list, disable **Context Sensitive**. For the **Target**, connect the **Cast To** node’s **BP\_ParkourPlayerController** output. For the **In Checkpoint**, drag off the pin and get a reference to **Self**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b9cbeb03-4f06-49b1-81a5-b627a8f93d3a)
9. After **Collect Checkpoint**, call **SetNext**. The player has collected this checkpoint now and it’s no longer the next checkpoint, so set **In Is Next** to false.
10. After **Set Next**, call **Toggle Visibility**. In the node, add a checkmark next to **Propagate to Children**.
11. After **Toggle Visibility**, add a **Call On Checkpoint Collected** node to trigger the Event Dispatcher. Drag off the **Checkpoint Collected** pin and add a reference to **Self**. ![Image](https://dev.epicgames.com/community/api/documentation/image/9a11f73a-a0d6-499b-9ca0-0975f1c1aba1) > [!NOTE] > When a checkpoint is collected, it broadcasts the Event Dispatcher. Later, you’ll set up your Game Mode to listen for this message.
12. Save and compile the blueprint.

The finished **TryCollect** function graph should look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/05baef12-6842-40a7-a613-79ee5914c5db)

To run the checkpoint logic when the player touches a checkpoint object, follow these steps:

1. Go to BP\_Checkpoint’s **EventGraph** tab.
2. Right-click the **Cylinder** component, go to **Add Event**, and select **Add OnComponentBeginOverlap**.
3. In the graph, drag off the new event node and call **TryCollect**. Connect the **Other Actor** and **For Actor** pins to pass the player Pawn into the function. ![Image](https://dev.epicgames.com/community/api/documentation/image/c7184127-5dbd-4ba8-9105-3eee0f07b385)
4. Save and compile the Blueprint.

## Set Up Checkpoints with the Game Mode Blueprint

For persistent player data, you used the Player Controller class. Checkpoint data is level-wide, and should be available to any future obstacle course levels you create. For this reason, add checkpoint setup and tracking logic to the Game Mode.

You’ll use the Game Mode to collect checkpoint data when the game starts and find the next checkpoint each time the player collects a checkpoint (causing the **OnCheckpointCollected** event to trigger).

### Initialize Checkpoints

This function gathers all checkpoints in the level, binds a collect-checkpoint event to each checkpoint, sorts all checkpoints by ID, and flags the checkpoint with the smallest ID (the first checkpoint in the level) as the next checkpoint.

To track all checkpoints in the level with InitCheckpoints(), follow these steps:

1. In the **Content Browser**, in **Content > Parkour > Blueprints**, open your **BP\_ParkourGameMode** Blueprint.
2. In the **My Blueprint** panel, create a variable named `Checkpoints` of type **BP\_Checkpoint**. In the **Details** panel, make it an array.
3. In the Event Graph, right-click and search for **Add Custom Event** to add a new event node. Name the event `OnCheckpointCollected`. In the event’s **Details** panel, add an input named **Checkpoint Collected** of type **BP Checkpoint**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f1cc9d64-3595-4558-aaa5-42797097c1ab) > [!NOTE] > The **OnCheckpointCollected** event triggers when the game broadcasts the **OnCheckpointCollectedED** Event Dispatcher.
4. Add a new function named `InitCheckpoints`.
5. In the function’s node graph, drag off the function entry node and add a **Get All Actors of Class** node. In the node, change the **Actor Class** to **BP\_Checkpoint**. From the **My Blueprints** panel, drag the **Checkpoints** array variable onto the **Out Actors** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/fe2534be-fe52-4741-91db-82a04293660b)
6. Check that the array isn’t empty: After the **Set** node, add a **Branch** node. For the **Condition**, add an **Is Not Empty (Array)** node. Connect the **Set** node’s array output pin to the **Is Not Empty** node’s input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/c3ef44b1-3837-4522-92e8-c01b7a88fd2b)
7. Drag off the **Branch** node’s **True** pin and add a **Sequence** node to organize the graph.
8. Drag off the **Then 0** pin and add a For Each Loop. Set up the loop to bind the Game Mode’s **OnCheckpointCollected** event to each BP\_Checkpoint’s **OnCheckpointCollectedED** Event Dispatcher: From the **My Blueprints** panel, drag the **Checkpoints** array variable onto the **Loop** node’s **Array** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/25b64ad7-29ff-4feb-bb32-21cac4540790) Drag off the **Loop Body** pin and add a **Bind Event to On Checkpoint Collected ED** node. Connect the **Array Element** pin to the **Bind Event** node’s **Target** pin. Drag off the **Bind Event** node’s **Event** pin and add a **Create Event** node. In the **Create Event** node, select the **OnCheckpointCollected** event in the dropdown list. ![Image](https://dev.epicgames.com/community/api/documentation/image/7258faec-1296-443e-aedd-e238781db70c)
9. Drag off the **Sequence** node’s **Then 1** pin and call **Sort Checkpoints by ID**. This is the function you defined in the `CheckpointBase` C++ class. Drag the **Checkpoints** array variable onto the **Checkpoints** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/3cd339e7-d09a-4c03-a991-9c621c08ef34)
10. Set the first element in the sorted array as the next checkpoint: After the **Sort** node, call **SetNext**. > [!TIP] > To find this node, disable **Context Sensitive** in the node actions list. For the **Target** input, connect a **Get (a copy)** node. To set up the **Get** node, connect the array pin to the existing **Checkpoints** reference and keep the index **0**. In the **SetNext** function node, add a checkmark next to **In Is Next** to set it to true. ![Image](https://dev.epicgames.com/community/api/documentation/image/15b75cca-0f8f-4c03-9b7b-cf8be1e6c2e4)
11. Save and compile the Blueprint.

The finished **InitCheckpoints** graph should look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/e7012529-f531-4106-9313-70435af2c96a)

## Find the Next Checkpoint

Create another function to update the next checkpoint as the player progresses through the level.

To set the next checkpoint, follow these steps:

1. In BP\_ParkourGameMode, create a new function named `GetNextCheckpoint`.
2. In the function’s **Details** panel, add the following: An input named **ClearedCheckpoint** of type **BP\_Checkpoint**. An output named **NextCheckpoint** of type **BP\_Checkpoint**. ![Image](https://dev.epicgames.com/community/api/documentation/image/51edee17-d5cc-424a-9154-77964c0fdc4d)
3. In the function’s node graph, add extra space between the entry and return nodes.
4. Drag off the function entry node and add a **Branch** node. Move the **Branch** node next to the **Return Node** so you have room for the condition logic.
5. For the **Branch** node’s **Condition**, get the element in the **Checkpoints** array that comes after **ClearedCheckpoint** and check that it’s valid: Drag off the entry node’s **Cleared Checkpoint** pin and add a **Find Item** node. Drag the **Checkpoints** array variable onto the **Find** node’s array pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/a5f5fd88-68b8-479c-a158-94996ce9232a) Use an **Add** operator node to add **1** to the **Find** node’s output. Drag off the **Add** node’s output and add an **Is Valid Index** (array type) node. Connect the **Checkpoints** reference to the **Is Valid Index** node’s array pin, and then connect the output pin to the **Branch**’s **Condition** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/80c42043-2cfa-4924-9cd0-e628d8423ddd)
6. Drag off the **Add** node’s output again and add a **Get (a ref)** node. Connect the **Checkpoints** reference to the **Get** node’s array pin. Connect the **Get** node’s output to the **Return Node**’s **Next Checkpoint** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/9165de7c-03ef-471b-a7da-b71143c8b34a)
7. Save and compile the Blueprint.

To trigger **InitCheckpoints()** and **GetNextCheckpoint()** from the Game Mode, follow these steps:

1. In BP\_ParkourGameMode’s **Event Graph**, drag off **Event BeginPlay** and call **InitCheckpoints**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ef1803bc-04c7-42f2-ae62-c5e526881475)
2. Drag off the **OnCheckpointCollected** event node’s exec pin and call **GetNextCheckpoint**. Connect the **Checkpoint Collected** and **Cleared Checkpoint** pins. ![Image](https://dev.epicgames.com/community/api/documentation/image/fc2b8cd6-af22-4ca7-8d1a-5aebbdee05fb)
3. Check that the next checkpoint is valid: Drag off the **Get Next Checkpoint** node’s exec pin, search for **Is Valid** in the node actions list, and select the **Is Valid** node with the question mark (?) next to it. Connect the **Next Checkpoint** pin to the **Is Valid** node’s **Input Object** pin.
4. Drag off the **Is Valid** pin and call **SetNext**. Connect its **Target** pin to the **Get Next Checkpoint** node’s **Next Checkpoint** pin. Add a checkmark next to **In Is Next** to set it to true. ![Image](https://dev.epicgames.com/community/api/documentation/image/0bc3ef8f-cca2-48a9-aedc-60dc81f02340)
5. Save and compile the Blueprint.

## Test Your Checkpoints

Add a few checkpoints to your test level to see how they look and function. It’s best to get all your checkpoints in place first and then assign IDs.

Once you’ve added your test checkpoints, select each and assign them an ID, leaving some space in your numbering in case you want to add additional checkpoints later. For example, you could number your checkpoints in 10s (0, 10, 20, 30, and so on). Rotate the checkpoints so their arrows point in the direction the player should advance through the course. You’ll configure the player to respawn at a checkpoint facing in the arrow’s direction.

Make sure you are forced to collect checkpoints in order — you should not be able to collect the third checkpoint before the first and second checkpoints.

[Video: V_uz1mmU](https://dev.epicgames.com/community/api/cms/videos/V_uz1mmU/embed.html)

In your obstacle course, it’s best to position checkpoints after the player reaches a natural milestone. For example, after performing a series of platforming jumps or after completing a challenging wall run segment. Fewer checkpoints mean the player repeats more of the course after falling into a danger zone; more checkpoints mean they pick up closer to where they left off.

## Next Up

For the last module in this tutorial series, you’ll give the player the ability to respawn at checkpoints or at the start of the level. When you’ve finished implementing all gameplay mechanics, you’ll learn some tips for building an effective platforming obstacle course for the player.

- [Player Respawn With Mover](06-parkour-player-respawn-with-mover.md) — Use Mover to teleport the player to a respawn location.
