# Player Respawn With Mover

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/06-parkour-player-respawn-with-mover

> Application Version: 5.8

Use Mover to teleport the player to a respawn location.

In this part of the Mover Plugin tutorial series, you’ll implement two ways to respawn the player:

- If the player touches a danger zone, use Mover to return them to a respawn point so they can try that segment of the course again.
- If the player wants to restart their run or try again after finishing a run, they can press a key to reload the level.

You’ll also learn some strategies and tips for building an effective obstacle course for players.

## Save the Player’s Start Location

If the player touches a danger zone before they have reached a checkpoint, they need to be able to respawn at the start of the level. To do this, you need to retrieve and save the position and rotation of the PlayerStart Actor in your level. To keep this logic organized, implement it in a separate function.

To save the player’s starting location and rotation for respawning purposes, follow these steps:

1. In BP\_ParkourPlayerController, in the **My Blueprint panel**, add a new function named `SetPlayerStart`.
2. In the **Variables** section, add two new variables: `RespawnLocation` (**Vector**) `RespawnRotation` (**Rotator**)
3. In **SetPlayerStart**’s graph, from the function entry node, drag off the exec pin and create a **Get Actor Of Class** node.
4. In the node, set the **Actor Class** to **Player Start**. ![Image](https://dev.epicgames.com/community/api/documentation/image/30dd36f3-c5df-492b-b507-7c508d44cf7e)
5. Drag off the **Return Value** pin twice to add two new nodes: **Get Actor Location** and **Get Actor Rotation**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0d5d1b78-86f1-44c8-abdd-6139a9b6020a)
6. From the **My Blueprint** panel, drag **Respawn Location** and **Respawn Rotation** onto the graph to create **Set** nodes for both variables.
7. Connect the execution flow from **Get Actor Of Class** to the two **Set** nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/7e18ec08-864d-407e-b622-6ae24a43cf05)
8. Connect the **Get Actor Location** and **Get Actor Rotation** nodes’ **Return Value** pins to the respective **Set** node pins. ![Image](https://dev.epicgames.com/community/api/documentation/image/e18aa48c-eb93-4027-83bc-6ba8e79f8414)
9. In BP\_ParkourPlayerController, go to the **Event Graph**, drag off **Event BeginPlay**, and call **SetPlayerStart** so it runs when the game starts. ![Image](https://dev.epicgames.com/community/api/documentation/image/16485b4f-9706-4e2c-a3ba-ebada9ae525b)
10. Save and compile the Blueprint.

## Update the Respawn Location

When the game starts, you use **SetPlayerStart** to save the respawn location at the start of the level. Your Player Controller’s **CollectCheckpoint** function should update the respawn location each time the player collects a checkpoint.

To update the respawn location as the player collects checkpoints, follow these steps:

1. In BP\_ParkourPlayerController, go to the **CollectCheckpoint** function graph.
2. Drag off the **Add** node’s exec pin and add a **Set Respawn Location** node.
3. Drag off the **Set** node’s exec pin and add a **Set Respawn Rotation** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/83c029e2-f1d0-43a7-af87-c9328ae2c35b)
4. From the function entry node, drag off the **In Checkpoint** pin and add a **Get Actor Location** node.
5. Drag off **In Checkpoint** again (or add a reroute node on the existing wire) and add a **Get Actor Rotation** node.
6. Connect the **Location** and **Rotation** outputs to the matching **Set** nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/1519818f-f6b5-4f18-9dd6-56b6fd5f3465)
7. Save and compile the Blueprint.

## Teleport the Player When Respawning

Now that the Player Controller has a respawn location and rotation, you’ll implement a new function that uses Mover to teleport the Pawn to that location.

The **Respawn** function queues two pieces of movement on the Pawn's Mover component:

- An **Instant Movement Effect** teleports the Pawn to the respawn location and rotation. These movement effects keep the Pawn’s existing velocity, so a player who fell into a danger zone would arrive at the respawn location still moving.
- A **Layered Move** then moves the Pawn to that same respawn location, but also overrides the Pawn’s velocity so the Pawn is standing still after respawning. A Layered Move on its own isn't enough, because it moves the Pawn over time and the player would visibly travel from where they were to the respawn location.

To implement a Respawn function that moves the player to their respawn point, follow these steps:

1. In BP\_ParkourPlayerController, create a new function named `Respawn`.
2. In the **Respawn** function graph, drag off the function entry node and create a **Queue Instant Movement Effect** node (where the **Target** is **Mover Component**). > [!TIP] > To find this node, you may need to disable **Context Sensitive**. Remember to re-enable it the next time you open the node actions list. ![Image](https://dev.epicgames.com/community/api/documentation/image/c582056f-42fe-4689-953e-8b7a98469abd)
3. After **Queue Instant Movement Effect**, create a **Queue Layered Move** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/63c42935-ba7b-44ac-a441-d2c44c1a4052)
4. Add the controlled Pawn’s Mover Component as the Target of both nodes: Below the function entry node, add a **Get Controlled Pawn** node. Drag off the **Return Value** pin and add a **Get Component by Class** node. In the node, change **Component Class** to **Mover Component**. Connect the **Get Component by Class** node’s **Return Value** to both **Queue** nodes’ **Target** pins. ![Image](https://dev.epicgames.com/community/api/documentation/image/ba44f1fb-a6e7-4fb0-9c6c-ee31eb960f79)
5. Set up the Instant Movement Effect: Drag off the **Instant Movement Effec**t pin and add a **Make Teleport Instant Movement Effect** node. From the **My Blueprints** panel, drag the **Respawn Location** and **Respawn Rotation** variables onto their matching pins in the **Movement Effect** node. For **Use Actor Rotation**, remove the checkmark to set it to false. Now the effect applies **Target Rotation** instead of keeping the Pawn's current rotation. ![Image](https://dev.epicgames.com/community/api/documentation/image/58b67150-3e9e-4f00-8de0-c91af291f4c2)
6. Set up the Layered Move: Drag off the **Layered Move** pin and add a **Make Layered Move Move To** node. From the **My Blueprint** panel, drag the **Respawn Location** variable onto the **Start Location** pin, then connect the reference to the **Target Location** pin as well. ![Image](https://dev.epicgames.com/community/api/documentation/image/cf477d83-f3eb-46f1-92e4-34b527e9afbe)
7. After **Queue Layered Move**, create a **Set Control Rotation** node. This syncs the Player Controller with the respawn rotation.
8. From the **My** **Blueprints** panel, drag **RespawnRotation** onto the **New Rotation** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/346b029b-6799-43b9-8deb-5ecb589988ae)
9. Save and compile the Blueprint.

Your **Respawn** function graph should look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/3f77dc32-e696-44d5-8612-4ed50efa8fd8)

## Add a Restart Level Control

The player should be able to restart the level to try again when they are ready. In this tutorial, you’ll implement this with a specific key press.

To add an Input Action that restarts the level, follow these steps:

1. In your **Content > Parkour > Input > Actions** folder, create a new Input Action named `IA_Restart`.
2. Add a binding for **IA\_Restart** in your Input Mapping Context (IMC\_Mover). In the binding, add a **Trigger** and set it to **Pressed**. ![Image](https://dev.epicgames.com/community/api/documentation/image/63c57822-a1d4-462e-8524-04fdeac8f616) > [!NOTE] > Add a binding for a game controller if you are supporting both types of input.
3. Restarting the level isn’t Pawn behavior, so it’s best to add this control to the Player Controller. In BP\_ParkourPlayerController’s **Event Graph**, add an **IA\_Restart** Enhanced Input Action event node. ![Image](https://dev.epicgames.com/community/api/documentation/image/a3cd0ab1-d3da-4385-936b-954ecbfd808b)
4. Expand the node to see more pin options. Drag off the **Started** pin and add a **Get Current Level Name** node.
5. Drag off the **Get Current Level Name** node and add an **Open Level (by Name)** node. Connect the **Return Value** and **Level Name** pins. ![Image](https://dev.epicgames.com/community/api/documentation/image/b698778f-06e3-49cd-98c9-b69155fdf663)
6. Save and compile the Blueprint.

## Optional: Check if the Player Is Finished

If you'd like to implement a win condition, you’ll need to know when the player has touched the last checkpoint in the level. To do this, a new function will compare the length of your Game Mode’s Checkpoints array with the length of the Player Controller’s CollectedCheckpoints array.

To implement a function that checks if the player has collected all checkpoints, follow these steps:

1. In BP\_ParkourPlayerController, in the **My Blueprint** panel, create a new function named `CheckIfFinished`.
2. Add a new variable named `Finished` of type **Boolean**. ![Image](https://dev.epicgames.com/community/api/documentation/image/62254934-a15c-4300-a162-f5c64f77a178)
3. In the function’s graph, retrieve your Game Mode: Drag off the function entry node and add a **Cast To BP\_ParkourGameMode**. Drag off the **Object** pin and add a **Get Game Mode** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/07cd2a9d-b964-4876-9347-ccb1e6990cd4)
4. Drag off the **Cast To** node’s **As BP Parkour Game Mode** pin and add a **Get Checkpoints** variable reference node.
5. From the **My Blueprint** panel, drag the **CollectedCheckpoints** array variable below the **Checkpoints** node and click **Get**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6fc93b1e-22fd-454e-ac27-34dd65a8724e)
6. Connect both array nodes to two new **Length** nodes to calculate the length of each array, and connect both **Length** outputs to an **Equal** operator node. ![Image](https://dev.epicgames.com/community/api/documentation/image/7637619b-3bf0-4cc1-b993-7a6381ab1aea)
7. Drag off the **Cast To** node’s exec pin, add a **Branch** node, and connect the **Equal** node’s output to the **Condition** pin.
8. Drag off the **Branch** node’s **True** pin and add a **Set Finished** node. Add a checkmark to set **Finished** to true. ![Image](https://dev.epicgames.com/community/api/documentation/image/b7d62fd7-f964-46dc-946e-f2e37b445df9)
9. **Optional:** For testing, drag off the **Set** node’s exec pin and add a **Print String** node. Change the **In String** text to `Course Complete!` Later, you can replace this with other win condition logic.
10. Save and compile the Blueprint.

To call **CheckIfFinished** when the player collects a checkpoint, follow these steps:

1. In BP\_PawnPlayerController, go to the **CollectCheckpoint** function graph.
2. Drag off the second **Set** node and call **CheckIfFinished**. This function call updates the **Finished** variable if the player has collected all checkpoints. ![Image](https://dev.epicgames.com/community/api/documentation/image/5fc1ad78-c191-4d34-bd5e-e63517230a02)
3. Save and compile and Blueprint.

> [!NOTE]
> These steps track whether the player has collected every checkpoint. Nothing in this tutorial acts on that result, but the **Finished** variable gives you a hook for your own end-of-run logic. For example, saving a best run time, or displaying a Widget Blueprint that congratulates the player and prompts them to play again or go to the next level.

## Create a Danger Zone

In earlier parts of your obstacle course, a fail state for the player could be falling from a platform into a pit that the player can go back and climb out of. As the player makes their way further into your obstacle course and the difficulty increases, you can add danger zones that defeat the player when touched, forcing them to respawn at a checkpoint and start over from that location.

For this tutorial, you’ll create a translucent red volume to represent the danger zone.

### Create a Danger Zone Material

To create a Material for the danger zones, follow these steps:

1. In the **Content Browser**, in **Content > Parkour > Materials**, right-click **M\_BaseCheckpoint** and select **Create Material Instance** to reuse this translucent base.
2. Name the material `MI_DangerZone` and open it.
3. In the **Details** panel, in the **Global Vector Parameter Values** section: Override **Base Color** and use the color picker to set **Hex sRGB** to `FF6767FF`. Override Emissive Color and set **Hex sRGB** to `FF6767FF`. ![Image](https://dev.epicgames.com/community/api/documentation/image/7a3e409a-e813-4f59-8dc2-a886e403c9d6)
4. Save the Material Instance.

## Create the Danger Zone Blueprint

To create the resizable danger zone level object, follow these steps:

1. In the **Content Browser**, in **Content > Parkour > Blueprints**, create a new **Blueprint Class**.
2. In the **Pick Parent Class** window, select **Actor**.
3. Name the class `BP_DangerZone` and open it.
4. In the **Components** panel, add a **Cube** component.
5. With the **Cube** selected, in the **Details** panel, configure the following properties: Set **Material** to **MI\_DangerZone**. In the **Collision** section, set **Collision Presets** to **OverlapOnlyPawn**. ![Image](https://dev.epicgames.com/community/api/documentation/image/763f6af4-1aaf-49de-84d7-7371b54f5ded)
6. Go to the **Event Graph**. Drag off **Event Actor BeginOverlap**’s exec pin and add a **Cast To Pawn** node to cast **Other Actor**. ![Image](https://dev.epicgames.com/community/api/documentation/image/3e877f53-6398-4c8e-a6ea-fb3f6ce31c2a)
7. Get the Pawn’s controller and cast it to BP\_ParkourPlayerController. ![Image](https://dev.epicgames.com/community/api/documentation/image/d071de30-d87e-49ed-9a7d-9cf02371fb47)
8. Call **Respawn**, where the **Target** is the BP\_ParkourPlayerController you retrieved from the overlapping Actor. ![Image](https://dev.epicgames.com/community/api/documentation/image/4e5e58aa-b753-46f6-9dc2-ba1fdf0ae5a0)
9. Save and compile the Blueprint.

## Test Your Respawn Mechanics

Add a **BP\_DangerZone** to your level and resize it as desired. Now play your game and confirm the following:

- Running into a danger zone before collecting any checkpoints returns the player to the original spawn point.
- Collecting checkpoints and then touching a danger zone returns the player to the most recent checkpoint they collected.
- Pressing the key or button you bound to IA\_Restart restarts the level.

[Video: V_t9DzMu](https://dev.epicgames.com/community/api/cms/videos/V_t9DzMu/embed.html)

In your obstacle course, place danger zones beneath the parts of the course where a missed jump would otherwise leave the player stranded, such as the gaps between platforms.

After the final checkpoint, add a message with a [Text Render Actor](designer-01-project-setup-and-level-blockout-in-unreal-engine.md), imported asset, or [Widget Blueprint](widget-blueprints-in-umg-for-unreal-engine.md) (UI message) that tells the player they need to press the Restart key (R or other button) to try again.

## Building Your Obstacle Course

You now have the moves and the game objects you need, so it's time to finish building your course. The example images shown below are from a sample course.

Introduce one movement mechanic at a time, and design each section so the player has to use that mechanic to get through it. A ledge the player can't reach with a single jump teaches the double jump far better than a sign does. Once the player clears a section, place a checkpoint to mark the progress they've earned, then combine that mechanic with the ones they already know in the section that follows.

![Image](https://dev.epicgames.com/community/api/documentation/image/1ba880dc-8d5a-45b7-94ec-a167e84a8b89)

Give the player somewhere safe to practice before adding consequences. The first time they try a wall run, let a missed attempt drop them somewhere they can climb out of and try again. While the player is still learning, a lower platform they can reach with a single jump gives them a way back without returning to the last checkpoint.

Once they're comfortable, repeat the mechanic over a danger zone. Place danger zones beneath the parts of the course where a missed jump would otherwise leave the player stranded, such as the gaps between platforms.

![Image](https://dev.epicgames.com/community/api/documentation/image/f78b97e0-3169-49e1-acb5-9bed62d98f20)

Guide the player's eye through the course. Confined walls, contrasting colors, and grapple points suspended in open air all signal where to go next.

![Image](https://dev.epicgames.com/community/api/documentation/image/c5a9a107-ac96-49e5-aeb3-4639cbb24bb7)

_Distinct wall sections show where the player is able to wall run._

Sections that turn a corner or hide the next platform need a clear visual cue, such as a lighting change, a sign, or large arrow, or players lose their momentum searching for the path.

![Arrows show wall run direction and which way to turn at this blind corner.](https://dev.epicgames.com/community/api/documentation/image/61275730-5284-424f-b139-a46547e927b1)

Incrementally increase the challenge. First with one mechanic, and then by combining many mechanics. For example, wall running skill can progress like this:

1. Single wall run on a straight wall.
2. Multiple wall run, jumping between straight walls.
3. Grappling hook to a curved wall run.
4. Jumping between multiple curved walls and precisely landing on a small platform.

![Image](https://dev.epicgames.com/community/api/documentation/image/cb7ff986-5939-4b3d-b6d6-1e6d5140749e)

![Image](https://dev.epicgames.com/community/api/documentation/image/ff80365d-9750-48a9-86e3-0a7942e355de)

_The first wall run section is a single run over a safe space, while the final wall run section requires jumping from wall to wall over a danger zone._

Remember to add the `NoWallRun` tag to the walls that bound your play area so players can't wall run past whole sections of the course.

Add signs where a section introduces a new move, and include the controls the player needs. After the final checkpoint, add a sign or Widget Blueprint (UI message) telling the player to press the restart key to try again. You can use **Text Render** Actors to block out signage in your level.

![Image](https://dev.epicgames.com/community/api/documentation/image/c14a56b8-8758-4cd4-a75c-5a2a0c54c2e4)

![Image](https://dev.epicgames.com/community/api/documentation/image/3a25a4f9-a7b2-4a02-851d-18706c9afd9f)

## Next Up

You did it! You have a parkour character, a full obstacle course, and a respawn loop. To add more to your game, these modules from [Your First Game in Unreal Engine](your-first-game-in-unreal-engine.md) cover features that build on what you've made:

- [Module 2: Setting Up the Start Countdown](module-2-setting-up-the-start-countdown-in-unreal-engine.md) — In this module, we will show you how to create a countdown timer that plays at the start of the level. You will create an animated 3, 2, 1 countdown using Unreal Motion Graphics (UMG) and then use Blueprint logic to make it play at the start of the level.

- [Module 3: Creating the Game Timer](module-3-creating-the-game-timer-in-unreal-engine.md) — In this module, we will show you how to create a game timer that counts down and tracks the time in Blueprint, and convert the time to a minutes and seconds format.

- [Module 4: Creating the Game Over and Level Complete Screens](module-4-creating-the-game-over-and-level-complete-screens.md) — Create win and loss states using Game Over and Level Complete screens built in Unreal Motion Graphics (UMG).
