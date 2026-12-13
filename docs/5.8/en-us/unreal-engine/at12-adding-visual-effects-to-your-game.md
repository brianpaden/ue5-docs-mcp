# Add Visual Effects to Your Game

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/at12-adding-visual-effects-to-your-game

> Application Version: 5.8

Add visual effects to your game!

In this tutorial you’ll learn how to create a fire **Visual Effect (VFX)** and add it to the traps in your level.

## Before You Begin

Make sure you understand **how to create a material**, which is covered in the [Create Materials and Material Instances](artist-03-create-materials-and-material-instances.md) module of this track.

You’ll work with the following assets:

- **BP\_FireTrap** Blueprint

## Niagara Overview

The **Niagara VFX System** is the primary tool to create visual effects (VFX) inside Unreal Engine. The system comes with a variety of premade visual effects that can be customized and placed directly inside your level. You can also create your own visual effects for full customization.

To learn more about Niagara, read the [Niagara Overview](overview-of-niagara-effects-for-unreal-engine.md) documentation.

## Create a Niagara System

Now, you’ll create your first **Niagara System** that uses a regular emitter. To create a new Niagara System, follow these steps:

1. Go to the **Content Browser** and navigate to the **Content > AdventureGame > Artist** folder. Right-click the Artist folder and select **New Folder**. Name it **VFX**.
2. In the new **VFX** folder, right-click anywhere in the asset area, go to **FX**, and select **Niagara System**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d85d1825-16f9-49ea-b605-af6fd24ccbc8)
3. The **Create Niagara System** window opens. Here, you can select an emitter or system as a base for your visual effect. If you select a system, it will create a Niagara System that uses one or more emitters. If you select an emitter, it will create a Niagara System that uses a single emitter. Select the **Hanging Particulates** emitter and click **Create**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0498bd5b-3045-4aba-b6a3-dbb520167162)
4. Name this asset **NS\_HangingParticles** and open it.

In the **NS\_HangingParticles** window, you’ll see two nodes: **NS\_HangingParticles** and **HangingParticulates**.

![Image](https://dev.epicgames.com/community/api/documentation/image/66d497ab-dbbb-43d5-9233-5a7fb0a32146)

The **NS\_HangingParticles** node is the system node, listing options such as the **Properties** for the entire system, and two stages named **System Spawn** and **System Update** where you can add modules that execute when Unreal Engine creates the system (Spawn) and while the system is active (Update).

![Image](https://dev.epicgames.com/community/api/documentation/image/08e7ead8-0da0-450a-bab0-cbdbad1b523d)

The **HangingParticulates** node is the emitter. This is the node that defines how the particles are generated and rendered.

![Image](https://dev.epicgames.com/community/api/documentation/image/beff5ad9-92ee-4f7b-917e-84d66b45e99c)

If you right-click anywhere in the **System Overview** graph, where the nodes are located, you can add new emitters to this system. Alternatively, you can use the **E** key as a shortcut to add a new emitter.

![Image](https://dev.epicgames.com/community/api/documentation/image/fb299a44-2472-47bd-ad9c-6a637505d943)

Adding a new emitter opens the **Add Emitter to your System** window. This is similar to the previous window where you created your system, but only displays the base emitters available (since you already created the system). For this example, close the window without adding another emitter.

The **HangingParticulates**emitter comes with pre-defined modules that generate the particles visual effect – similar to small dust particles. In the top-left corner of the window, you can see your effect in the **Preview** panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/108db081-5760-4ab4-b0c7-8b80b256c97b)

Now, you’ll increase the **Spawn** **Rate** of this emitter to increase the number of particles that get spawned. Follow these steps:

1. Select the **HangingParticulates**node.
2. Using the **Details** panel, navigate to the **Spawn Rate** category.
3. Change the **SpawnRate** field to **250**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0c23514c-b059-4aa4-bafa-6686987bc109)

> [!NOTE]
> You can also select the **Spawn Rate**module on the emitter to only see options related to that module in the Details panel.

In the **Preview** panel, you’ll now see many more particles rendered.

![Image](https://dev.epicgames.com/community/api/documentation/image/a3919a6e-8fd1-4462-bb31-a4aab34f92db)

In the bottom part of the window, you can see a timeline used to animate the system. You can press the **Pause** or **Play** button to control the preview.

![Image](https://dev.epicgames.com/community/api/documentation/image/521acf7b-e2b7-46c2-a7be-9404446a65e8)

Now, you’ll add this system to your level to see it in context. Follow these steps:

1. Go to the **Content Browser** and navigate to the **Adventure Game > Artist > VFX** folder where you created the **NS\_HangingParticles** asset.
2. Drag the **NS\_HangingParticles** asset into the world. You’ll now see your visual effect simulated in the level. [Video: V_Zfi9pu](https://dev.epicgames.com/community/api/cms/videos/V_Zfi9pu/embed.html)

## Create a Fire Effect

In this section, you’ll create a fire effect for your traps.

### Create the Material

To create an animated fire effect, you will use a texture that contains a series of still images that when displayed in a sequence appear to animate a flame. This type of texture is called a **SubUV texture** and it can be animated via the material or Niagara emitter.

First, you’ll create a material using the provided fire texture. Follow these steps:

1. Go to the **Content Browser** and navigate to the **AdventureGame > Artist > Materials** folder.
2. Right-click anywhere and create a **Material**.
3. Name this asset **M\_Fire\_SubUV\_Simple** and open it.

To set up the material, follow these steps:

1. In the **Details** panel, under the **Material** category: Change the **Blend Mode** to **Translucent**. Change the **Shading Model** to **Unlit**. ![Image](https://dev.epicgames.com/community/api/documentation/image/c7175b42-6be9-4b61-bb94-9d516e3d558a)
2. Right-click in the Material Editor and create a **ParticleSubUV** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/830d01c7-555d-4f18-90b5-262182256b84)
3. Select the **Particle SubUV** node, and in the **Details** panel, change the **Texture** to the **T\_Fire\_SubUV** file. ![Image](https://dev.epicgames.com/community/api/documentation/image/6e9bdf55-50fa-4ce6-a6ba-1c5330ef9518)
4. From the **Particle SubUV** node, drag the **RGB** pin and add a **Multiply** node (under the **Math** category).
5. From the **Multiply** node, drag the output pin and connect it to **M\_Fire\_SubUV\_Simple** node’s **Emissive Color** input. ![Image](https://dev.epicgames.com/community/api/documentation/image/0001c7ee-72b9-481d-9979-292d09affa96)
6. Right-click an empty area below the **Particle SubUV** node and add a **Particle** **Color** node (under the **Particles** category).
7. Drag its **RGB** output pin and connect it to the **Multiply** node’s **B** input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/9ac3936c-cbdd-4b1f-9b0a-6170ddd93577)
8. From the **Particle SubUV** node, drag the **R** output pin and add a new **Multiply** node.
9. From the **Particle Color** node, drag the **A** output pin and connect it to the new **Multiply** node’s **B** input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/8a87397d-3ff1-4313-8cd2-168e1b564848)
10. From the new **Multiply** node, drag the output pin and add a **Clamp** node.
11. From the **Clamp** node, drag the output pin and add a **Depth Fade** node.
12. On the **Depth Fade** node, change the **Fade Distance** field to **60**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d144e67c-7ea4-490b-8ada-70c17aff720f)
13. From the **Depth** **Fade** node, connect the output pin to the **M\_Fire\_SubUV\_Test** node’s **Opacity** input pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/b9d3f71d-dd03-41e5-969f-ef58a928cc08)

The preview of the material should now look similar to this:

![Image](https://dev.epicgames.com/community/api/documentation/image/61549b4d-6efd-4223-a10d-24195316dd79)

This material sets its emissive color to be the shape of the ParticleSubUV texture tinted (colorized) by the Particle Color, which comes from the Niagara System. The opacity is set by using the Particle Color's Alpha (transparency) value and normalized between 0 - 1. Finally, we use a DepthFade node to hide any particles that are overlapping (clipping) with nearby geometry in the level.

## Create the Niagara System

Next, you’ll create the Niagara System that generates the fire visual effect. For the fire effect, you will use a **Lightweight (stateless) emitter**. These emitters are optimized for better performance compared to traditional (stateful) emitters, but are limited to a specific set of modules.

To learn more about Lightweight emitters, read the [Niagara Lightweight Emitters Overview](niagara-lightweight-emitters-overview.md) documentation.

Follow these steps to create a new Niagara system:

1. Go to the **Content Browser** and navigate to the **AdventureGame > Artist > VFX** folder.
2. Right-click anywhere and go to **FX** and select **Niagara System**.
3. In the list, select **Minimal Lightweight** and click **Create**. Note that you can also use the search field at the top of the window to find the system. ![Image](https://dev.epicgames.com/community/api/documentation/image/ffe3cbfc-95e9-4462-a22a-6af82324bfff)
4. Name this asset **NS\_LW\_Fire** and open it.

Next, you’ll set up the modules of the emitter. Follow these steps:

1. Select the **Minimal** emitter node. ![Image](https://dev.epicgames.com/community/api/documentation/image/e6b10d38-836a-4df6-bdb1-27df7743bcf4)
2. In the **Details** panel, under the **Emitter** **State** category, change the **Loop Duration** to **5.0** **s**. ![Image](https://dev.epicgames.com/community/api/documentation/image/3fffa9d5-13d7-422d-ab79-73d5d90c96d4)
3. Under the **Spawn Burst Instantaneous** category: Next to the **Spawn Burst Instantaneous** headline, click the **Type** dropdown and change it to **Rate**. This will change the Spawn Burst Instantaneous module to a **Spawn Rate** module. ![Image](https://dev.epicgames.com/community/api/documentation/image/5ba69c8a-2332-4ef9-a644-39d95e4d2f4d) Change the **Spawn** **Rate** field type to **Binding**. ![Image](https://dev.epicgames.com/community/api/documentation/image/3a462d89-94ba-4c89-9cbf-9ae29ba1bdab) ![Image](https://dev.epicgames.com/community/api/documentation/image/70ff9bbb-5b5d-4f9f-b975-08b5dfa31581) Go to the **User Parameters** panel in the bottom-left corner of the window. Click the **Plus** button next to the User Parameters category, to add a new parameter. Select **Make New > Common > float**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8c4f507d-19e6-4a11-af37-13dd43fa11dc) Name this parameter **FireSpawnRate**. Change the value of the **FireSpawnRate** parameter to **20**. ![Image](https://dev.epicgames.com/community/api/documentation/image/c4cd7fd9-700a-4e98-8a4e-bb78555506cf) Select the **Minimal** emitter, and in the **Details** panel, change the **Spawn** **Rate** field’s value to **FireSpawnRate** using the dropdown. ![Image](https://dev.epicgames.com/community/api/documentation/image/d0bbcc65-28b2-463c-a526-60ef24fa74ab)
4. With the emitter still selected, in the **Details** panel, go to the **Initialize** **Particle** category and change the **Lifetime** field to **5.0 s**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7ba74a75-ccb9-4a6a-bb79-26e28c5e6174)
5. On the emitter, press the **Plus** button next to the **Simulate** stage and add a **Shape Location** module. ![Image](https://dev.epicgames.com/community/api/documentation/image/bf1cbc69-66e1-4888-981a-3b6e1bec8c88) > [!NOTE] > When you add a new module, it is selected by default and the **Details** panel displays properties related to only that module. You can always either select the emitter to display every module’s properties, or select a single module to display only its properties.
6. Select the new module and in the **Details** panel, set the **Shape Primitive** to **Plane**. This distributes the fire particles across a flat plane. You can reduce the **Plane Size** if you want, but for this tutorial, you can keep it at **100** by **100**. ![Image](https://dev.epicgames.com/community/api/documentation/image/e1162585-5246-471e-9c2d-8c4d29c3e007)
7. On the emitter, under the **Simulate** stage, add a **Add Velocity** module.
8. Select the module, and in the **Details** panel: Set **Velocity** to **Non-uniform Range**. ![Image](https://dev.epicgames.com/community/api/documentation/image/16281268-aba9-4320-8643-4b7676712145) Set the **Velocity** field’s **Min Z** value to **5** and **Max Z** to **10**. This will move the particles upward slowly. ![Image](https://dev.epicgames.com/community/api/documentation/image/9cf1cfdd-df42-4c3f-a52e-5b60a9ee2411)
9. On the emitter, under **Simulate**, add a **Scale** **Color** module.
10. Select the module and in the **Details** panel, set the **Scale** type to **Color Range**. ![Image](https://dev.epicgames.com/community/api/documentation/image/76cb02fe-177a-4618-8623-0079fb91d3db) ![Image](https://dev.epicgames.com/community/api/documentation/image/ae0b2cb6-c90a-4233-b91f-6e4705f0a63e)
11. Click the **Min** color field and change the **Hex sRGB** to **FFA91300**.
12. Click the **Max** color field and change the **Hex sRGB** to **FF4747FF**. ![Image](https://dev.epicgames.com/community/api/documentation/image/cada074d-a239-4670-b73e-6689220869e3) This will set the color of each particle accordingly.
13. On the emitter, under **Simulate**, add a **Scale Sprite Size** module and set the range to **5** and **8**. This will resize the particles to make them significantly larger. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c993f69-8593-440a-be0a-ceb3e4973191)
14. On the emitter, under **Simulate**, add a **Sub UV Animation** module. ![Image](https://dev.epicgames.com/community/api/documentation/image/51680194-3dba-48d4-b404-6826ae4449ab)
15. On the emitter, under the **Render** category, select the **Sprite Renderer** module.
16. In the **Details** panel, update the following fields: Change the **Material** to the **M\_Fire\_SubUV\_Simple** material you created. Change the **Alignment** to **Velocity Aligned**. Change the **Facing** **Mode** to **Face Camera**. Under the **Sub UV** category, change the **Sub Image Size** to **6** and **6**. ![Image](https://dev.epicgames.com/community/api/documentation/image/068cb053-1033-4116-98d7-ba2c7783cc4c)

The reason you entered the Sub Image Size of 6 x 6 is because the T\_Fire\_SubUV texture has 6 rows and 6 columns.

![Image](https://dev.epicgames.com/community/api/documentation/image/5deb3ce6-0e4b-42ef-a223-a4a055c64a42)

You can now see the preview of your new fire effect!

[Video: V_xf011L](https://dev.epicgames.com/community/api/cms/videos/V_xf011L/embed.html)

### Add the Fire Effect to the Fire Traps

Lastly, you’ll need to add the fire effect to the trap blueprint so that the fire effect plays on each trap while the trap is active. Follow these steps:

1. Go to the **Content Browser** and navigate to the **AdventureGame > Designer > Traps** folder.
2. Open the **BP\_TrapFire** blueprint.
3. In the **Components** panel, select the **Base** component, click **Add**, and add a **Niagara Particle System Component**. > [!NOTE] > By selecting the Base component first, you will add the Niagara component as a child of the Base component. This is an important step to make the fire effect scale with the size of the base component. ![Image](https://dev.epicgames.com/community/api/documentation/image/d6ec71a7-5581-49e9-a084-8d1d6d66d899) ![Image](https://dev.epicgames.com/community/api/documentation/image/f9bae631-fb9f-4086-9a55-31435f429f34)
4. Select the **Niagara** component and in the **Details** panel, under the **Niagara** section, change the **Niagara System Asset** to the **NS\_LW\_Fire** you created. ![Image](https://dev.epicgames.com/community/api/documentation/image/3ce5a1c1-b6f8-4c1d-89af-5ddb38f27412)
5. In the Blueprint Editor, open the **EventGraph** tab. This is what it looks like now: ![Image](https://dev.epicgames.com/community/api/documentation/image/664ca619-e4bb-4ac9-b5b4-05f8826f3581)
6. Before the **Stop node** on the top row you’ll add two new nodes to deactivate the fire effect. Remove the connection between the **Stop** and **Set Material** nodes by holding **ALT** and left-clicking the connection between them. Make some space between the nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/4667f9c9-3287-4e2d-b8b2-dc3cbd4074a8) Right-click in the middle and add a **Deactivate Niagara** node. Note that this node is named after the Niagara component you added earlier; for example, **Deactivate [Component]**, so the name may differ from what’s shown here. ![Image](https://dev.epicgames.com/community/api/documentation/image/1c612d00-2a7c-45e2-9c8f-dd471b2e0003) Connect the **Set Material** node to the **Deactivate Niagara** node. Connect the **Deactivate Niagara** node to the **Stop Audio** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/1907fa8a-1b5b-4430-8d9e-5c663f1d9932)
7. Now, you’ll repeat these steps for the row below this one, where **Set Material** and **Play Audio** take place.
8. Follow the same steps as before, and add an **Activate Niagara** node instead. ![Image](https://dev.epicgames.com/community/api/documentation/image/afa54119-7c2f-4b2a-87f5-064ef28c9273)
9. **Compile** and **Save** your Blueprint.

Your **EventGraph** should now look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/972e64f0-be68-40cf-93b7-d1de1c78c6c6)

Next you'll add the ability to modify the **FireSpawnRate Niagara User Parameter** you created earlier from the trap blueprint. In this example, you are modifying the fire spawn rate, but this technique can be used to modify any number of user parameters in your Niagara System.

To modify the user parameter, follow these steps:

1. In the Blueprint Editor, go to the **Construction Script** tab.
2. Create a new float variable and name it **FireSpawnRate**.
3. Select the new variable and do the following: Change the **Category**to **Setup**. This will categorize FireSpawnRate with the other variables under the Setup category. Change the **Default Value** to **10**. This ensures that each new instance of the fire trap in the level will start with visible particles. Enable **Instance Editable** to turn this variable public.
4. In the graph, drag from the **Parent: Construction Script** node's exec pin and add a **Set Niagara Variable (Float)** node. On this node: Enter '**FireSpawnRate**' to the **In Variable Name** text field. This refers to the parameter you created in the Niagara system. Make sure you spell the name exactly as it appears inside your Niagara System. Drag the In Value pin and add a **Get FireSpawnRate** node. This refers to the variable you created in this blueprint. Drag the Target pin and add a **Get Niagara** node, which refers to the Niagara component you added to the blueprint.

**Save** and **Compile** the blueprint. Your **Construction Script** graph should now look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/faf6451e-c59c-463f-8f75-6ba19b3dec15)

It’s time to play your game and see the fire effect! Since you added the fire effect to the trap blueprint asset, you don’t have to add the visual effect to your level, or change any of the traps manually. The traps automatically gain the fire effects.

[Video: V_xyXuJv](https://dev.epicgames.com/community/api/cms/videos/V_xyXuJv/embed.html)

### Hide the Fire Trap Base Mesh

To hide the fire trap's square mesh so you only see the fire effect in game, follow these steps:

1. Return to the `BP_TrapFire` blueprint.
2. In the **Components** panel, select **TrapBase**.
3. In the **Details** panel, go to the **Rendering** category and enable **Hidden in Game**. ![Image](https://dev.epicgames.com/community/api/documentation/image/44468350-88e4-4c46-ac57-0b4e5ad45cc5)
4. **Compile** and **Save** the blueprint.

Now when you play the game, you'll only see the fire effect on the level floor.

![Image](https://dev.epicgames.com/community/api/documentation/image/726e0bd8-2243-4995-98ea-b9ca92ade78e)

### Modify the Fire Spawn Rate

You can use the **FireSpawnRate** variable you created earlier to change the number of fire particles each individual trap produces.

To modify the fire spawn rate, follow these steps:

1. In the **Outliner** panel, use the search field to search for **BP\_FireTrap**. Alternatively, you can unfold the **Room2** folder to see all of the fire traps in room 2. Select all **BP\_FireTrap** actors. In the **Details** panel, under the **Setup** category, change the **Fire Spawn Rate** field to **20**.

You'll notice how the number of fire particles spawned changes based on the number you input. You can keep trying different values until you find the right amount for your game!

[Video: V_9A3syu](https://dev.epicgames.com/community/api/cms/videos/V_9A3syu/embed.html)

Keep experimenting with your effect and see what you can create! To learn more, see [Creating Visual Effects](creating-visual-effects-in-niagara-for-unreal-engine.md).

## Example Project

Below is a link to download the final sample project that you can build using this tutorial series. You can use this example project to see what your final project might look like, or as a reference to see how we built and designed the project.

[Download: adventureartist.zip (74.5 MB)](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/9208f860-f581-4e9b-b7af-44ceedff2860/adventureartist.zip)

_Download the Artist Track Example Project here_

## Next Up

Congratulations on finishing the Artist Track Tutorial Series! You learned to work with materials, post-process effects, lighting, audio, and Niagara visual effects to perform an art pass on your level.

If you are interested in packaging your project as a standalone program to test and share, see the following documentation:

- [Packaging Unreal Engine Projects](packaging-your-project.md) — Packaging Unreal Engine game projects for distribution.
