# Bonus: Spawn New Cubes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/designer-11-spawn-new-cubes-mechanic-in-unreal-engine

> Application Version: 5.8

Add a new mechanic to your puzzle adventure game where BP\_Cube actors spawn to a specified limit.

In this tutorial, you’ll learn to create a blueprint that spawns new cubes in the level when the player stands on top of a switch. Use this gameplay object to allow players to get new cubes in any puzzle room where cubes can be lost or destroyed.

![Image](https://dev.epicgames.com/community/api/documentation/image/248e1b0d-0b91-494b-bd0e-e6b51b059604)

For the cube spawner, you’ll create a blueprint that only contains the spawning functionality, so you have the flexibility to use any piece of geometry or art asset to create the effect of cubes falling out of that geometry.

Creating this blueprint isn’t mandatory if you’ve followed along with the sample level, but you may want to include this cube-regeneration mechanic in your project if you continue expanding the puzzle adventure game.

## Before You Begin

Make sure you understand these topics covered in the previous sections of the [Design a Puzzle Adventure](design-a-puzzle-adventure-game-in-unreal-engine.md) tutorial series:

- Blueprint basics, including Blueprint Interfaces, custom events, and variables.

You’ll need the following assets created in [Puzzles: Switches and Cubes](designer-05-puzzles-switches-and-cubes-in-unreal-engine.md):

- `BP_Cube` Blueprint
- `BP_Switch` Blueprint
- `BPI_Interaction` Blueprint Interface

## Create a New Blueprint

First, create a new blueprint asset for the cube spawner. This blueprint will implement the `BPI_Interaction` Blueprint Interface so it can respond to `BP_Switch`, which uses the events in that interface.

To set up a new blueprint, follow these steps:

1. In the **Content Browser**, go to the **Content > Adventure Game > Designer > Blueprints > Activation** folder.
2. Right-click and select **Blueprint Class**. In the class-selection window, select the **Actor** class.
3. Name this blueprint `BP_CubeSpawn` and open the blueprint. ![Image](https://dev.epicgames.com/community/api/documentation/image/15e5f161-851f-4a2f-84ae-5134c9da17ac)
4. In the Blueprint Editor, go to the **EventGraph** tab.
5. At the top portion of the blueprint editor, click the **Class Settings** button.
6. In the **Details** panel, under the **Interfaces** section, click the **Add** dropdown next to **Implemented Interfaces** and select **BPI Interaction**. ![Image](https://dev.epicgames.com/community/api/documentation/image/52cc6bfe-4ad4-46f5-bac0-aaba8a139713)
7. Click **Compile** and **Save**.

After adding the `BPI_Interaction` interface, under the **My Blueprint** panel, you’ll see a new section named Interfaces. This section contains the **fnBPISwitchOff** and **fnBPISwitchOn** events that are part of the BPI Interaction interface.

![Image](https://dev.epicgames.com/community/api/documentation/image/d8d58f4a-aee2-48f0-82ed-46b28731bbcc)

In `BP_CubeSpawn`, you’ll use the **fnBPISwitchOn** event to define what happens when the player steps on a switch and triggers this event.

## Build the Cube-Spawning Logic

Before implementing the logic to spawn the cubes, consider how the cube spawning system should work:

- To spawn a cube, the player must activate the switch, which uses the interface you added in the previous section.
- There should be a maximum number of cubes the player can spawn so they don’t overfill the area with cubes.
- If the player tries to spawn more cubes than the maximum amount, destroy the first spawned cube. You’ll keep track of the spawned cubes with an array variable.
- The cube spawner should use a short cooldown timer so the player can not spawn new cubes too quickly.

### Check Cube-Spawning Conditions

To start the cube spawner’s event graph, first check if a new cube can spawn and if the player has created the maximum number of cubes.

To check if a new cube can spawn, follow these steps:

1. In the **My Blueprint** panel, under the **Interfaces** category, double-click the **fnBPISwitchOn** interface to add it to the graph.
2. From the **fnBPISwitchOn** node, drag the **exec** pin and add a **Branch** node.
3. On the **Branch** node, drag the **Condition** pin, select **Promote to variable**, and name this variable `CanSpawn`. You’ll use this variable to check if the cooldown has passed or not. ![Image](https://dev.epicgames.com/community/api/documentation/image/f55f94cc-0ad0-4842-90ce-e9c41b737642)
4. In the **My Blueprint** panel, create a new variable named `CubesSpawned` of type **Integer**. This keeps track of the spawned cubes in the level.
5. Create another variable named `MaxNumCubes`. This variable sets the maximum number of cubes that the player can spawn.
6. Set up **MaxNumCubes**: Set its type to **Integer**. Click its **eye** icon to make it public and editable. In the **Details** panel, click the **Category field and enter** `Setup`. Click **Compile** and set the variable’s **Default Value** to `3`. So far, your variables list should look like this: ![Image](https://dev.epicgames.com/community/api/documentation/image/ee9dd4d9-7407-4429-9627-531b557c9d53)
7. From the **Branch** node, drag off the **True** pin and add a second **Branch** node.
8. From the second **Branch** node, drag the **Condition** pin and add a **Less Than (<)** node.
9. Set up the **Less Than**node to check if the number of cubes spawned is less than the max number of cubes allowed: From the **Variables** list, drag **CubesSpawned** onto the **Less Than**node’s top input pin. Drag the **MaxNumCubes** variable onto the bottom input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/be6ce095-79dd-4460-813d-449b3a08ad8d)

### Count Spawned Cubes and Destroy Extra Cubes

If the current number of cubes the player has spawned is less than the maximum, execution passes through the second Branch node's True pin. In this case, you can skip directly to the logic that adds 1 to the cube count before spawning a cube.

To increment the number of spawned cubes, follow these steps:

1. From the second **Branch** node, drag the **True** pin and add an **Increment Int** node. Move the new node to add extra space between it and the **Branch** node.
2. From the **Variables** list, drag **CubesSpawned** onto the **Increment Int** node’s input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/b990753d-0388-4ba4-b2bb-4135d90b2f9c)

Next, add the logic for the opposite scenario — where the **Cubes Spawned** value is greater than the **Max Num Cubes** value, or when execution passes through the Branch's False pin. If the player has reached the maximum number of cubes, destroy the oldest cube before spawning a new one.

To destroy a cube to make room for a new cube, follow these steps:

1. From the second **Branch** node, drag the **False** pin and add a **Destroy Actor** node.
2. From the **Destroy Actor** node, drag the **Target** pin and add a **Get (a copy)** node.
3. Keep the **Get** node’s second input pin set to **0**, since an array’s list begins at 0 and you want to retrieve the first element.
4. From the **Get** node, drag off the **Array** input node and select **Promote to variable**.
5. Name the new variable `SpawnedCubes`. You’ll use this array to store every cube the player spawns into the level. ![Image](https://dev.epicgames.com/community/api/documentation/image/1ae82d31-a18e-4d39-aef8-d1d13f36674d)
6. From the **Destroy Actor** node, drag the **exec** pin and add a **Remove Index** node.
7. Drag its **Array** input and add a **Get Spawned Cubes** reference node. ![Image](https://dev.epicgames.com/community/api/documentation/image/2d74f2d3-ec42-45bb-b3e6-9550f3df758d)
8. Double-click the wire between the second **Branch** node and the **Increment Int** node to create a movable **reroute** node. Drag the **reroute** node closer to the **Increment Int** node.
9. Connect the **Remove Index** node’s output **exec** pin to the **reroute** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c30b270-fd0f-40da-8537-221c7a714db3) (You can also connect the **Remove Index** node directly to the **Increment Int** node.)

Now, before a cube spawns, the blueprint either increments the **CubesSpawned** counter or deletes a cube and then increments the **CubesSpawned** counter. Next, you’ll add the logic that spawns a new cube.

### Spawn a Cube

Now that you’ve checked if the player can create a cube and ensured there aren’t too many cubes in the level, you can spawn a new `BP_Cube` actor.

To spawn a new cube, follow these steps:

1. From the **Add** node, drag the **exec** pin and add a **Spawn Actor from Class** node.
2. Set up the **SpawnActor** node: Click the dropdown menu next to the **Class** pin, search for, and then select `BP_Cube`. The node’s name changes from **SpawnActor NONE** to **SpawnActor BP Cube**. Right-click on the orange **Spawn Transform** pin and select **Split Struct Pin**. Three new pins replace the Spawn Transform pin: **Spawn Transform Location**, **Spawn Transform Rotation**, and **Spawn Transform Scale**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f9adf110-3796-4020-aaf4-4525f1dff491) > [!NOTE] > You have to right-click the circular **Spawn Transform** pin specifically, not the entire node. Right click in the Event Graph and search for then select a **Get Actor Transform** node. Right click on the **Return Value** pin and select **Split Struct**. Connect the **Location** and **Rotation pins** to the corresponding pins in the **Spawn Actor** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/57323d9a-e353-4bcb-9cf9-6a66bc682bdc)
3. From the **SpawnActor** node, drag the **exec** pin and add an **Add** node under the **Array** category (you can also search for `Add Array` and select the **Add** node).
4. On the **Add Array**node, do the following: Drag the **Array** input pin and add a **Get Spawned Cubes** node. Connect the node's bottom input pin to the **SpawnActor** node’s **Return Value** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/86dc8a8f-708d-4f24-bd1d-28cf20d23f4d)
5. When the player spawns a cube, they shouldn’t be able to spawn one again until a cooldown timer expires. Drag the **Add Array** node’s exec pin and add a **Set Can Spawn** node. Keep **Can Spawn** set to false (does not have a checkmark). ![Image](https://dev.epicgames.com/community/api/documentation/image/2ea95c40-91da-493d-8c17-21eda3a24000)

### Implement a Cooldown Timer

Use the **CanSpawn** variable and a **Delay** node to prevent the player from spawning another cube until a set amount of time has passed.

To create and trigger an event that resets the cube-spawn cooldown timer, follow these steps:

1. Right-click somewhere empty in the EventGraph, and search for and select **Add Custom Event**.
2. Name the new event `EvResetSpawn` and move it under the **Event fnBPISwirchOn** node.
3. Drag the **EvResetSpawn** event node’s **exec** pin and add a **Delay** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/aeea6c31-73d7-42b2-8d1e-d47a5b9bb5ea)
4. On the **Delay** node, drag the **Duration** pin and select **Promote to variable**. Name the variable `SpawnCooldown`.
5. Set up the new **SpawnCooldown** variable: Ensure its type is **Float**. Click its eye icon to make it public and editable. Change its **Category** to **Setup**. Click **Compile** and then set its default value to `1`. Your complete list of variables should look like this: ![Image](https://dev.epicgames.com/community/api/documentation/image/114ef961-e66e-44e6-b15e-63853bc38ad3)
6. From the **Delay** node, drag the **Completed** pin and add a **Set Can Spawn** node. Make sure to toggle this node’s **Can Spawn** value to true. ![Image](https://dev.epicgames.com/community/api/documentation/image/d20b3d7d-b957-4a44-b02a-28bad13002c2)
7. Return to the **Set Can Spawn** node at the end of your cube-spawning logic. Drag the **Set Can Spawn** node’s exec pin and add an **EvResetSpawn** node to trigger the event and spawn cooldown delay. ![Image](https://dev.epicgames.com/community/api/documentation/image/b9f7b48c-a2c4-4b9a-8c40-04f12ffbe0c8)
8. Click **Save** and **Compile**.

Now, your EventGraph should look like this:

> [!NOTE]
> If you use the snippet below, ensure your blueprint has the custom variables, event, and BP interface mentioned in the instructions above.
>
> To copy these nodes into your blueprint, click **Copy Snippet**, go to your event graph, and press **Ctrl+V**. After copying the logic into your blueprint editor, you may need to delete the blue **Ev Reset Spawn** node and re-add it manually after the **Set Can Spawn** node.

_Blueprint graph snippet:_

```text
Begin Object Class=/Script/BlueprintGraph.K2Node_CustomEvent Name="K2Node_CustomEvent_1" ExportPath="/Script/BlueprintGraph.K2Node_CustomEvent'/Game/AdventureGame/Designer/Blueprints/Activation/BP_CubeSpawn.BP_CubeSpawn:EventGraph.K2Node_CustomEvent_1'"
   CustomFunctionName="EvResetSpawn"
   NodePosX=-1728
   NodePosY=400
   NodeGuid=BC7DF61D40D79CBF550AECA80ABACC95
   CustomProperties Pin (PinId=A2AF852D4ABF45DBF9EA8798A5A568C8,PinName="OutputDelegate",Direction="EGPD_Output",PinType.PinCategory="delegate",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent="/Script/Engine.BlueprintGeneratedClass'/Game/AdventureGame/Designer/Blueprints/Activation/BP_CubeSpawn.BP_CubeSpawn_C'",MemberName="EvResetSpawn",MemberGuid=BC7DF61D40D79CBF550AECA80ABACC95),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
   CustomProperties Pin (PinId=F679A3914AACC1A5A1E642BBEA784923,PinName="then",Direction="EGPD_Output",PinType.PinCategory="exec",PinType.PinSubCategory="",PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_6 DAC6A0244B615147C7F644B00349C3D7,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)
End Object
Begin Object Class=/Script/BlueprintGraph.K2Node_SpawnActorFromClass Name="K2Node_SpawnActorFromClass_0" ExportPath="/Script/BlueprintGraph.K2Node_SpawnActorFromClass'/Game/AdventureGame/Designer/Blueprints/Activation/BP_CubeSpawn.BP_CubeSpawn:EventGraph.K2Node_SpawnActorFromClass_0'"
   NodePosX=1680
```

<!-- truncated: 10 of 369 lines --> — see [source](designer-11-spawn-new-cubes-mechanic-in-unreal-engine.md)

You can now exit the blueprint editor and return to the level editor.

## Add the Cube Spawn Blueprint to the Level

Next, you’ll set up a `BP_CubeSpawn` and a `BP_Switch` to the level.

The cube-spawner blueprint has no visual components, so you can place it within any geometry or art assets to create the effect of a cube falling out of that geometry.

Pick a location in your level and use the meshes in the **Content > LevelPrototyping > Meshes** folder to block out some geometry to represent the cube spawner.

If you’re using the sample level, you can place it in the space at the back of Room 1. For this example, we’ll use a cylinder to represent a pipe that the cubes can spawn inside and fall out of.

Then, to set up a `BP_CubeSpawn` in a level, follow these steps:

1. In the **Content Browser**, navigate to the **Content > Adventure Game > Designer > Blueprints > Activation** folder.
2. Drag the `BP_CubeSpawn` blueprint into a desired location in the level. [Video: V_PiUfFm](https://dev.epicgames.com/community/api/cms/videos/V_PiUfFm/embed.html)
3. From the **Content Browser**, drag the `BP_Switch` blueprint into the level within line of sight of the cube spawner. ![Image](https://dev.epicgames.com/community/api/documentation/image/8f48f071-049a-432c-a8c1-06e8c802bbf8)
4. Select the `BP_Switch` actor in the level.
5. In the **Details** panel, under the **Setup** section, add a new array element to the **Interact Object List**.
6. Use the dropdown next to **Index [0]** to select the `BP_CubeSpawn` actor. This passes the **fnBPISwitchOn** event from this switch to the `BP_CubeSpawn` actor. ![Image](https://dev.epicgames.com/community/api/documentation/image/cc1ef364-0a9d-4bde-97ca-08c8bca6e21c) ![Image](https://dev.epicgames.com/community/api/documentation/image/46f07cd6-7287-4622-a260-12521c6363ed)
7. Select the `BP_CubeSpawn` actor. Optionally change the **Max Cubes Allowed** variable to the number of cubes you want to allow in the level.

Now, if you play the game, you can step on the switch to spawn new cubes.

[Video: V_unwx3P](https://dev.epicgames.com/community/api/cms/videos/V_unwx3P/embed.html)

## Next Up

To continue working on your level by adding materials, lighting, post-process effects, sound, and visual effects, try the Artist Track Tutorial Series:

- [Art Pass for a Puzzle Adventure Game](art-pass-for-a-puzzle-adventure-game.md) — Learn how you can apply art workflows with materials, sounds, and visual effects to the Puzzle Adventure game.

If you are interested in packaging your project, as a standalone program to test and share, see the following documentation:

- [Packaging Unreal Engine Projects](packaging-your-project.md) — Packaging Unreal Engine game projects for distribution.
