# Precomputed Lighting Scenarios

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-precomputed-lighting-scenarios-in-unreal-engine

> Application Version: 5.8

An overview of using multiple lighting setups for a single scene.

**Unreal Engine** has support for using different **Precomputed Lighting Scenarios** in levels. This allows a single level to store and display multiple lighting setups, giving you the flexibility of dynamic lighting, but at the fixed cost of pre-computed lighting.
Having the ability to change between different Precomputed Lighting Scenarios is of particular importance for Virtual Reality (VR) or Architectural Visualization projects that require high quality renderings with the benefits of fast performance measures.
As you read through this reference, you'll learn how to use Precomputed lighting in your projects.

![Day Scenario](https://dev.epicgames.com/community/api/documentation/image/634a4841-6a6a-48bd-91ba-e7ab56670d8a)

_Day Scenario_

![Night Scenario](https://dev.epicgames.com/community/api/documentation/image/2d25c43e-bc16-440f-bf6b-bf8edf78c501)

_Night Scenario_

In the above image; the Directional Light, Sky Light, and Skybox have been placed in a Lighting Scenario level called **Day Scenario**. The Spotlights for the streetlights have been placed in a different Lighting Scenario level called **Night Scenario**.

## Feature Limitations

While Precomputed Lighting scenarios have a lot of advantages, there are some disadvantages and limitations that you'll need to be aware of while using them. In the following section, you'll go over some of these limitations and how you can avoid (or work around) them.

- Only one Lighting Scenario level should be visible at any time in a game.
- When a Lighting Scenario level is present, Lightmap data from all Sublevels will be placed inside of it so that only the Day Scenario Lightmaps are loaded when it's daytime. As a result, Lightmaps will no longer be streamed by Sublevels.
- Sublevel Lightmap data is stored in the Lighting Scenarios BuiltData package. Registering Reflection Captures from other Sublevels modifies the active lighting scenario's BuiltData. Loading a sublevel twice and only loading a lighting scenario's BuiltData once will produce the following error: ```cpp Error: Reflection capture /Game/Environments/Levels/Your_Level_Name.level_name:PersistentLevel.SphereReflectionCapture_1.NewReflectionComponent uploaded twice without reloading its lighting scenario level. ``` The Lighting scenario level must be loaded once for each time the reflection capture is uploaded.

## Using Lighting Scenarios

> [!NOTE]
> Lighting Scenarios use baked lighting, so your project needs **Allow Static Lighting** enabled in **Project Settings > Engine > Rendering**. Projects created without a template have it disabled.

To use Lighting Scenarios in your project, you will need to do the following:

1. First go to **Window** > **Levels** to open the **Levels** panel. ![Open Levels Manager window](https://dev.epicgames.com/community/api/documentation/image/f7621d79-c3fc-43f4-b518-4adcdb109259)
2. With the **Levels** panel open, right-click on a Sub level in the **Levels** menu, go to **Lighting Scenario**, and select the **Change to Lighting Scenario** option to make the level a **Lighting Scenario** level. ![Changing Level Lightning Scenario option](https://dev.epicgames.com/community/api/documentation/image/d7bad9fe-ba7e-4212-85ba-913d4b1a9b33) > [!NOTE] > When a **Lighting Scenario** level is visible, its Lightmaps will be applied to the world.
3. Make sure the Level Streaming method is set to Blueprint by right-clicking on the Sublevel, going to **Change Streaming Method**, and selecting **Blueprint** (if it's not already selected). ![Selecting Level Streaming Method option](https://dev.epicgames.com/community/api/documentation/image/73b99c65-061d-4ad2-8cc0-09b910de81a5)
4. Now place any light or [Static Meshes](static-meshes.md) your project needs into either of the lighting levels and then build each level's lighting as you would with any other level, from **Build > Build Lighting Only**. ![Building Lightning of the Level](https://dev.epicgames.com/community/api/documentation/image/6d19f3f3-1d50-4845-860f-b14eff2cbb52)
5. Once the lighting has finished building, open up the Blueprint of the **Persistent Level** and then add a **Load Stream Level (by Name)** node, connecting it to the **Event Begin Play** node. ![Add Load Stream Level node](https://dev.epicgames.com/community/api/documentation/image/af323f15-ee80-4f90-a265-8f6c304b754e)
6. Connect the **Event Begin Play** node to the **Load Stream Level** node and then input the name of the Level you want to load. Also, make sure to check both **Make Visible After Load** and **Should Block on Load** to make sure you can see the newly loaded level. ![Adjust Blueprint script for streaming](https://dev.epicgames.com/community/api/documentation/image/9e440cbe-3425-4941-9799-ce5f19216b4b)
7. Press the **Play** button to launch the project and when the first level loads, it should now be using the Day level lighting. To use Night level lighting, you can use the same setup, but you'll need to change the level name to your night time level (instead of the day time level). ![Day Lighting](https://dev.epicgames.com/community/api/documentation/image/4fb7a97f-5b71-47e5-8b84-20de370928f0) _Day Lighting_ ![Night Lighting](https://dev.epicgames.com/community/api/documentation/image/9c26cc12-9aa8-4e19-bf2d-573296e233c9) _Night Lighting_

Although there are some notable limitations, using Precomputed Lighting Scenarios can provide your project with many benefits; such as improved performance and the ability to change to baked lighting (to meet your project's needs).
