# Geometry Collections User Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/geometry-collections-user-guide

> Application Version: 5.8

Overview of the authoring process for Geometry Collections.

> [!WARNING]
> Geometry Collections do not fully support Nanite meshes on lower-end platforms. For such platforms, make sure to generate a [Nanite Fallback Mesh](nanite-technical-details.md) so it can be used in the simulation.

> [!NOTE]
> You can find similar information in video format in the Epic Developer Community site by watching the [Chaos Destruction - Geometry Collections](https://dev.epicgames.com/community/learning/tutorials/yrXz/chaos-destruction-geometry-collections) tutorial.

Destruction within the Chaos system starts with a **Geometry Collection** Asset. These assets can be built from one or more Static Meshes, Blueprints with Static Mesh components, and even other Geometry Collections.

Once you have a Geometry Collection, you can break it apart using the [Fracture Mode](destruction-overview.md) and define the settings that determine how it breaks apart.

In this guide you will learn how to create Geometry Collections from different source objects that can be used with the Chaos Destruction system, as well as best practices for ensuring the best simulation results.

## Create Geometry Collections

### Create Geometry Collection Assets

Follow these steps to create a Geometry Collection asset.

1. Select a compatible Actor in the scene, click the **Mode** dropdown and select **Fracture**. ![Select the Fracture mode from the Select Mode dropdown](https://dev.epicgames.com/community/api/documentation/image/2bd0d7fd-48a4-480d-a36a-e83d9a8d7a86) This will open the **Fracture Mode** windows that contain all the tools for fracturing your mesh. Alternatively, you can press **Shift-6** to switch to the Fracture Mode. ![Fracture Mode suite of tools in the editor](https://dev.epicgames.com/community/api/documentation/image/ecb9695a-9aea-41d7-90c7-4e3fe77f8cfe) *Click for full view.*
2. In the **Generate** section, click **New** to create a new **Geometry Collection**. ![Click New to create a new Geometry Collection](https://dev.epicgames.com/community/api/documentation/image/87e0ed06-f973-473b-a904-ee7b48b2bb88) This asset type will be saved in the Content Browser and will be used to create your fractured mesh. (1) Select the directory location where the Geometry Collection will be saved. (2) Enter the name for the Geometry Collection asset. (3) Click Create Geometry Collection. ![Select the directory location, enter a name for your asset and click Create Geometry Collection](https://dev.epicgames.com/community/api/documentation/image/58921437-c8de-44b3-94e6-02610cd47c97) Click Save All in the Content Browser to save the new Geometry Collection asset. ![Click Save All in the Content Browser to save the new Geometry Collection asset](https://dev.epicgames.com/community/api/documentation/image/24dca258-f589-4132-a599-e0a8e411e819)
3. The Actor you selected in the scene is replaced with the Geometry Collection in the level. ![The Static Mesh is replaced with the Geometry Collection in the level](https://dev.epicgames.com/community/api/documentation/image/0822f590-254a-4c26-a068-d995a640e140)

These steps can be used to create Geometry Collections from any combination of assets.

### Create a Geometry Collection from Static Meshes

You can create Geometry Collections by combining any number of Static Meshes in your Level.

When creating Geometry Collections from a single Static Mesh, select a Static Mesh Actor and follow the steps mentioned above. The selected Static Mesh Actor will be replaced by the new Geometry Collection in the level.

![The Static Mesh is replaced with the Geometry Collection in the level](https://dev.epicgames.com/community/api/documentation/image/6217a6c8-a9df-41d8-be06-cb13cbf923d7)

Geometry Collections can be created from any combination of Static Meshes. Select multiple Static Mesh Actors in the Level and follow the steps detailed in Create Geometry Collection Assets.

When selecting multiple Static Meshes, the first selected Actor is used to create the Geometry Collection's pivot point.

[Video: 1_g8ql131d](https://dev.epicgames.com/community/api/cms/videos/1_g8ql131d/embed.html)

![The Static Meshes are replaced with the Geometry Collection in the level](https://dev.epicgames.com/community/api/documentation/image/f10e983d-8f18-4a49-8d7a-94e1e1031667)

### Create a Geometry Collection from a Blueprint Actor

You can create Geometry Collections by combining **Blueprint Actors** that have one or more **Static Mesh components**. Their Static Mesh components are treated as regular Static Meshes when converted to a Geometry Collection.

The example below is a Blueprint Asset that has two Static Mesh components.

![Blueprint Asset with two Static Mesh components](https://dev.epicgames.com/community/api/documentation/image/b34daf62-e23a-40dd-bbcf-0c4144a3766d)

*Click for full view.*

You can convert a Blueprint Asset to a Geometry Collection by dragging it into the Level and following the steps in Creating Geometry Collections.

![Drag the Blueprint to the level and add another Static Mesh Actor on top](https://dev.epicgames.com/community/api/documentation/image/ba79a14b-814b-4b13-a948-9e5912564c52)

*Click for full view.*

You can also combine Blueprint Actors with Static Meshes or other Blueprint Actors by selecting them and following the steps in Create Geometry Collection Assets.

![The Blueprint and Static Mesh are replaced with the Geometry Collection in the level](https://dev.epicgames.com/community/api/documentation/image/ad22ab1f-c351-430e-8b67-17cf9f26c2e2)

### Create a Geometry Collection from other Geometry Collections

You can create new Geometry Collections from other Geometry Collections following the same process. Drag one or more Geometry Collection Assets into the Level, select them and follow the steps in Creating Geometry Collection Assets.

![Drag multiple Geometry Collection assets to the level](https://dev.epicgames.com/community/api/documentation/image/990c4dc4-fde4-4a69-a28c-985483c135a4)

*Click for full view.*

[Video: 1_q7x12oq1](https://dev.epicgames.com/community/api/cms/videos/1_q7x12oq1/embed.html)

## Fracture Geometry Collections

Now that you have a Geometry Collection, you can break it apart using the [Fracture Mode](destruction-overview.md). This mode contains different types of fracture methods, as well as methods of clustering and editing fractured pieces.

In this guide you will use the standard **Uniform Voronoi** method. With this method you define a minimum and maximum number of sites to create cell volumes for fracturing. For more details about the various fracturing methods available read the [Fracturing Geometry Collections User Guide](fracturing-geometry-collections-user-guide.md).

Follow these steps to fracture a Geometry Collection:

1. Select a Geometry Collection in the Level, click the **Mode** dropdown and select **Fracture**. ![Select the Fracture mode from the Select Mode dropdown](https://dev.epicgames.com/community/api/documentation/image/adc19f61-4a97-45ea-aab5-17c301a4d147) ![Fracture Mode suite of tools in the editor](https://dev.epicgames.com/community/api/documentation/image/c1b96081-489d-41a9-b98e-07e8476900bf) *Click for full view.*
2. Go to the **Fracture** section and click the **Uniform** fracture button. ![Click the Uniform fracture button](https://dev.epicgames.com/community/api/documentation/image/0d6c49cd-a24b-406a-8ff5-c7b310f8dbcf)
3. Leave the default settings as they appear and click **Fracture**. ![Click Fracture](https://dev.epicgames.com/community/api/documentation/image/a2ac8f92-b02c-45c0-a729-bd3905da2a4d) > [!NOTE] > You can learn more about the fracturing process by referring to the [Fracturing Geometry Collections User Guide](fracturing-geometry-collections-user-guide.md) tutorial.
4. Select the **Geometry Collection** and move it above the ground. Click the **Play Mode options** button and select **Simulate** or **Selected Viewport** to see the results. ![Click Simulate from the Play Modes option menu](https://dev.epicgames.com/community/api/documentation/image/275a2499-631f-4373-82bd-0cb462b19249)

The Geometry Collection fractures on impact.

![The column falls to the ground and fractures on impact](https://dev.epicgames.com/community/api/documentation/image/754fc4f2-7095-4f09-85e5-c2adbee947f1)

## Change the Materials of Geometry Collections

Now that you know how to fracture Geometry Collections, you might want to change how the fractured pieces look for the external and internal surfaces.

1. Follow these steps to show the Geometry Collection with its original Materials: Select a Geometry Collection and use the Level **Details** panel. In the **Chaos Physics** section, expand the **General** options. **Deselect** the **Show Bone Colors** checkbox. ![Show bone colors](https://dev.epicgames.com/community/api/documentation/image/dbd7b35a-ae57-4ff5-b3c1-fe6cf4ff2529) _Show bone colors_ ![Do not show bone colors](https://dev.epicgames.com/community/api/documentation/image/2eada926-0985-45a9-bbe5-23aefc74d00b) _Do not show bone colors_
2. In the **Materials** section, each original Material ID has been duplicated from the source Asset. In the example below, **Element 1** and **Element 3** have been duplicated from **Element 0**, and **Element 2** to represent the internal surfaces when you created the Geometry Collection. ![In the example below, Element 1 and Element 3 have been created as duplicates of Element 0, and Element 2, respectively](https://dev.epicgames.com/community/api/documentation/image/757ceb9d-95d6-4bf8-98f8-53033eea47ed)
3. Replace the Materials in **Element 1** and **Element 3** to affect how the internal surfaces look. In the example below, red and green Materials have been added to those slots. ![Replace the Materials in Element 1 and Element 3 to affect how the internal surfaces look](https://dev.epicgames.com/community/api/documentation/image/54ff38e5-0765-4047-b49d-cae0e0ff89cd)
4. Click the **Play Mode** options button and select **Simulate** or **Selected Viewport** to see the results. ![Click Simulate from the Play Modes option menu](https://dev.epicgames.com/community/api/documentation/image/8db4739d-a58c-44e9-93d0-389e7db6f6b0) You can see that the internal surfaces now use the newly added Materials. ![The column falls to the ground and fractures on impact](https://dev.epicgames.com/community/api/documentation/image/e14d3f89-4464-47a8-b0cb-dfbafc821b1d) You can also change the Materials directly inside the Geometry Collection. Double click the **Geometry Collection** in the **Content Browser** to open it. ![Double click the Geometry Collection in the Content Browser to open it](https://dev.epicgames.com/community/api/documentation/image/2e7e3376-dbfd-440a-b621-36bf20b5eb90) Scroll down to the **Materials** section and replace the Materials in **Index [1]** and **Index [3]**. 🚩 Conversion Failed 🚩 Image block: destruction-geo-col-28.png does not exist Save the Geometry Collection and close the window.

## Best practices when creating Geometry Collections

Consider the following when creating your Geometry Collections.

### Geometry Collections should be "water tight"

Actors used to create the Geometry Collection should be "water tight," meaning they have no open faces or edges. Objects with open faces will perform worse when simulating and return unpredictable results.

![Static Mesh with a hole](https://dev.epicgames.com/community/api/documentation/image/5c6051e2-3eb6-4eb6-9497-953f70909e05)

_Static Mesh with a hole_

!["Water tight" Static Mesh](https://dev.epicgames.com/community/api/documentation/image/90f76ebc-f96a-480d-9b46-447c78b08e76)

_"Water tight" Static Mesh_

### Geometry Collections should not have intersecting geometry

Objects that make up a Geometry Collection should not intersect each other. Because each Geometry Collection is an individual object which can be simulated, the Chaos Solver will try to push each object away from the other once simulation starts. This can cause erratic and unpredictable results.

![Example of two Static Meshes that are overlapping](https://dev.epicgames.com/community/api/documentation/image/f298eb0c-40c5-4edb-8313-11103b30cc16)

Objects with overlapping geometry will be pushed away from each other.

![Objects with overlapping geometry will be pushed away from each other](https://dev.epicgames.com/community/api/documentation/image/41a6ad86-9bce-4b96-b17e-ea262ad2eebe)

Objects without overlapping geometry simulate correctly.

[Video: V_KmL17i](https://dev.epicgames.com/community/api/cms/videos/V_KmL17i/embed.html)
