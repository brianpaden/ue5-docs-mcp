# Dataflow for Destruction Quickstart

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/dataflow-for-destruction-quickstart

> Application Version: 5.8

Learn how to use a Dataflow graph with Chaos destruction.

This quick start guide will teach you how to fracture a static mesh and destroy it by using the engine’s [Dataflow graph system](dataflow-overview.md), instead of the traditional workflow which uses the Fracture mode in the editor.

Before reading this guide, please read the [Destruction Quick Start](destruction-quick-start.md) guide to learn how to destroy a static mesh using the traditional workflow. This guide will follow the same steps, but use Dataflow instead of the Fracture mode.

## 1 - Required Setup

1. Create a new project and select the **Games** category and the **First Person** template. Enter your project's name and click **Create**. ![Create a new project and select the First Person template](https://dev.epicgames.com/community/api/documentation/image/0777ce63-f544-4800-8b4e-d05a33d5aa1c) *Click for full view.*
2. In the editor, click **File > New Level**. Select the **Basic** template and click **Create**. Save the level. ![Create a new level and use the Basic template](https://dev.epicgames.com/community/api/documentation/image/8fadc616-4da1-48b7-821c-957601be12ff)

### Section Results

In this section, you created a new project and set it up so you can add a static mesh which can be fractured in the next section of this guide.

## 2 - Creating the Geometry Collection

In this section you will create a Geometry Collection from a static mesh actor.

1. Add a static mesh to the level which you'll use to create a fractured mesh. In this example, I'm using the **Chaos Primitive Box** included in the [Content Examples](https://www.fab.com/listings/0281d63e-71f7-4e07-a344-5fa721ac4d35) project available on Fab. ![Add a static mesh to the level](https://dev.epicgames.com/community/api/documentation/image/7dcfb34c-01bd-4633-ad25-77d4bfdd9f7f) *Click for full view.*
2. Click the **Mode** dropdown and select **Fracture**. ![Click the Mode dropdown and select Fracture](https://dev.epicgames.com/community/api/documentation/image/c5d17a4e-5bb6-446f-aed2-6d1b5bd5141f)
3. Go to the **Generate** section and click **New** to create a new **Geometry Collection**. ![Go to the Generate section and click New](https://dev.epicgames.com/community/api/documentation/image/4963ae6f-0f51-4c20-9bd0-d6303012d95e) *Click for full view.*
4. The **Select Path** window will open. (1) Select the **directory location** where the Geometry Collection will be saved. (2) Enter the **name** of the asset. (3) Click the **Dataflow** dropdown. ![Enter the directory location, name of the asset and click the Dataflow dropdown](https://dev.epicgames.com/community/api/documentation/image/5dff54ce-1451-4463-bfd0-758241bc8573)
5. Click **DataFlowAsset** under the **Create New Asset** category. ![Click DataFlowAsset under the Create New Asset category](https://dev.epicgames.com/community/api/documentation/image/80b4ab1a-e8a3-432c-b538-869e25cfd91f) (1) Select the directory location where the asset will be saved. (2) Enter the asset name. (3) Click Save. ![Select the directory location, asset name and click Save](https://dev.epicgames.com/community/api/documentation/image/dac54c8e-3d44-4dd7-8263-2025a077c68d)
6. Click **Create Geometry Collection** to create the **Geometry Collection** and a **Dataflow** asset. ![Click Create Geometry Collection](https://dev.epicgames.com/community/api/documentation/image/b6ed921c-eb61-400f-9353-5a4363471f8b) ![A Geometry Collection and Dataflow asset are created](https://dev.epicgames.com/community/api/documentation/image/998fd13d-6e4f-4712-a420-4141acee2497)
7. Click **Selection Mode > Selection** to go back to the **Selection** mode in the editor. Double click the **Geometry Collection** asset in the **Content Browser** to open it. In the **Geometry Collection** window you will see a **Dataflow Graph** panel where you can enter the Dataflow nodes to fracture the Geometry Collection. ![Click Selection Mode - Selection](https://dev.epicgames.com/community/api/documentation/image/1d89d19f-ded3-4d3e-8362-f00a31ac26e3) ![Double click the Geometry Collection asset to open it and notice the Dataflow Graph panel](https://dev.epicgames.com/community/api/documentation/image/8dfad4db-d9cd-4c83-8484-ffd9f2225488) *Click for full view.*

### Section Results

In this section you learned how to create a Geometry Collection with a Dataflow asset associated with the collection.

In the next section you will learn how to fracture the Geometry Collection by creating a Dataflow node graph.

## 3 - Fracturing the Geometry Collection

1. Right click on the **Dataflow** graph and search for then select **Static Mesh To Collection**. With the node selected, go to the **Asset Details** panel and scroll down to the **Asset** section. Click the **Static Mesh** dropdown and select the static mesh to convert to a Geometry Collection. ![Right click on the Dataflow graph and search for then select Static Mesh To Collection. Select the Static Mesh asset](https://dev.epicgames.com/community/api/documentation/image/2af6aa4a-caae-4945-8e8c-9fc492e90059)
2. Drag from the **Collection** pin of the **Static Mesh to Collection** node and search for then select **Bounding Box**. ![Add a Bounding Box node](https://dev.epicgames.com/community/api/documentation/image/4ad7a02d-7d61-4ccb-98dc-0dabf03fef93)
3. Drag from the **Bounding Box** pin of the **Bounding Box** node and search for then select **Uniform Scatter Points**. Go to the **Scatter** section and enter **10** for the **Min** and **Max Number of Points**. ![Add a Uniform Scatter Points node](https://dev.epicgames.com/community/api/documentation/image/6cf5126a-d7e4-43fd-a9cd-92fe8ed3f3f9)
4. Drag from the **Collection** pin of the **Static Mesh to Collection** node and search for then select **Voronoi Fracture**. Connect the **Points** pin from the **Uniform Scatter Points** node to the **Points** pin of the **Voronoi Fracture** node. ![Search for then select Voronoi Fracture](https://dev.epicgames.com/community/api/documentation/image/915e9b60-8541-4ab1-a661-f6ce37a56257)
5. Drag from the **Bounding Box** pin of the **Bounding Box** node and search for then select **Uniform Scatter Points**. Go to the **Scatter** section and enter **25** for the **Min** and **Max Number of Points**. Enter a **Random Seed** number. ![Add a Uniform Scatter Points node](https://dev.epicgames.com/community/api/documentation/image/95a1141b-2d52-4e38-b1eb-573fb4485445)
6. Drag from the **Collection** pin of the **Voronoi Fracture** node and search for then select **Voronoi Fracture**. Connect the **Points** pin of the **Uniform Scatter Point** node to the **Points** pin of the **Voronoi Fracture** node. ![Search for then select Voronoi Fracture](https://dev.epicgames.com/community/api/documentation/image/961c0b08-66a2-40ca-9d29-ed2e4eeb1cce)
7. Drag from the **Collection** pin of the **Voronoi Fracture** node and search for then select **Auto Cluster**. Connect the **Transform Selection** pin of the **Voronoi Fracture** node to the **Transform Selection** pin of the **Auto Cluster** node. ![Add an Auto Cluster node](https://dev.epicgames.com/community/api/documentation/image/752a3cd1-c0b4-43cc-b50a-8a39bf996350)
8. Drag from the **Collection** pin of the **Auto Cluster** node and search for then select **Geometry Collection Terminal**. Connect the **Material Instances** and **Instanced Meshes** pins from the **Static Mesh to Collection** node to the **Material Instances** and **Instanced Meshes** pins of the **Geometry Collection Terminal** node. ![Add a Geometry Collection Terminal node](https://dev.epicgames.com/community/api/documentation/image/df01798d-8950-46a5-a67d-c6f1c1c9d28b) ![The final Dataflow graph](https://dev.epicgames.com/community/api/documentation/image/5d3e3c83-21ce-401c-84b2-d2ec07b24ffb) *Click for full view.*
9. Go to the **Damage** section and expand the **Damage Threshold** array. Enter **5000**, **500**, and **50** for the **damage amounts**. ![Enter 5000, 500, and 50 for the damage amounts](https://dev.epicgames.com/community/api/documentation/image/2be20b90-c850-4f9d-9c35-4aa82a2a1629)
10. Drag the **Geometry Collection** from the **Content Browser** into the level and move it above the ground. Click the **Play Mode** options button and select **Simulate** or **Selected Viewport** to see the results. ![Click Simulate](https://dev.epicgames.com/community/api/documentation/image/37463f9c-a2b0-453f-a68c-703fbb88ac5b)
11. Below you can see the Geometry Collection fracturing when it hits the ground. ![The Geometry Collection fractures when it hits the ground](https://dev.epicgames.com/community/api/documentation/image/b4728706-64be-4f74-a1b9-6d0e4e0aafcb)

### Section Results

In this section you learned how to fracture the Geometry Collection by creating a Dataflow node graph.

In the next section you will learn how to destroy the Geometry Collection by shooting it.

## 4 - Destroying the Geometry Collection by shooting it

In this section you will use the **First Person Rifle** Blueprint that comes with the template to shoot and destroy the Geometry Collection you created.

You will modify the projectile Blueprint to apply an external strain to the Geometry Collection and trigger the fracture.

1. In the **Content Browser** go to **FirstPerson > Blueprints** and drag **BP\_Pickup\_Rifle** to the level. During gameplay you can pick up the rifle and shoot by using the left mouse button. ![Drag BP_Pickup_Rifle to the level](https://dev.epicgames.com/community/api/documentation/image/19d194df-c801-459f-9e63-474a4d55278c)
2. In the same folder, double-click **BP\_FirstPersonProjectile** to open it. In the **Event Graph**, select all the nodes except Event Hit and **delete** them. ![Open the BP_FirstPersonProjectile Blueprint and delete all the nodes except Event Hit](https://dev.epicgames.com/community/api/documentation/image/5f968bf2-8e13-43e9-8f5f-d50a78477df7)
3. Drag from the **Other Comp** pin of the **Event Hit** node and search for then select **Cast to Geometry Collection Component**. ![Add a Cast to Geometry Collection Component node](https://dev.epicgames.com/community/api/documentation/image/344f1a40-1e3c-4dbb-a23e-eedd0185216f)
4. Drag from the **As Geometry Collection Component** pin of the **Geometry Collection Component** node and search for then select **Apply External Strain**. ![Add an Apply External Strain node](https://dev.epicgames.com/community/api/documentation/image/399b5c74-f05e-43e7-9131-150cb96f4be8)
5. Drag from the **Hit** pin of the **Event Hit** node and search for then select **Break Hit**. Connect the **Location** and **Hit Item** pins of the **Break Hit Result** node to the **Location** and **Item Index** pins of the **Apply External Strain** node. Set the **Radius** to **100**, the **Propagation Depth** and **Propagation Factor** to **1**, and **Strain** to **50000**. ![Break the Hit results and connect the Location and Hit Item to the Apply External Strain node](https://dev.epicgames.com/community/api/documentation/image/4cbeccd5-cf2c-446c-a67a-278742e43615)
6. Drag from the **Apply External Strain** node and search for then select **Apply Linear Velocity**. Connect the **Hit Item** pin of the **Break Hit Result** node to the **Item Index** pin of the **Apply Linear Velocity** node. ![Add an Apply Linear Velocity node](https://dev.epicgames.com/community/api/documentation/image/e20a281f-9a91-41ed-a34c-03000604ca53)
7. Right click in the **Event Graph** and search for then select **Get Actor Forward Vector**. Drag from the **Return Value** pin of the **Get Actor Forward Vector** node and search for then select **multiply**. Connect the **Multiply** node to the **Linear Velocity** pin of the **Apply Linear Velocity** node. ![Add a Get Actor Forward Vector node and a multiply node](https://dev.epicgames.com/community/api/documentation/image/948908cb-d54a-47b3-9110-0e8b543667ee)
8. Create a **Float** variable and name it **Linear Velocity**. Set its **default value** to **500**. ![Create a Float variable and name it Linear Velocity with a default value of 500](https://dev.epicgames.com/community/api/documentation/image/613f4e03-3586-44df-802a-b6fa784e4431)
9. Connect the **Linear Velocity** variable to the **Multiply** node. **Compile** and **Save**. ![Connect the Linear Velocity variable to the Multiply node and Compile the code](https://dev.epicgames.com/community/api/documentation/image/eaf78f71-89a0-405b-8129-fa6948a6d6a7) *Click for full view.*
10. Press **Play** and move to the rifle to pick it up. Use the left mouse button to shoot a projectile at the Geometry Collection and destroy it ![The projectile applies external strain to teh Geometry Collection on hit, fracturing it](https://dev.epicgames.com/community/api/documentation/image/ceb318e4-3b02-4dc5-9a8e-0907847c0835)

### Section Results

In this section you learned how to apply an external strain to the Geometry Collection when the projectile hits it.

## 5 - Modifying the Dataflow Graph

### Fracturing a Different Static Mesh

You can quickly change the static mesh used by the Dataflow graph to see how other meshes look when fractured the same way.

Select the **Static Mesh to Collection** node and change the **Static Mesh** in the **Asset** section.

[Video: V_FbS7Mz](https://dev.epicgames.com/community/api/cms/videos/V_FbS7Mz/embed.html)

### Changing the Point Pattern

You can change the scatter point pattern used by the fracture node by replacing the Uniform Scatter Points node with another pattern.

[Video: V_TyUMVj](https://dev.epicgames.com/community/api/cms/videos/V_TyUMVj/embed.html)

### Changing the Fracture Pattern

You can also experiment with different fracture patterns by replacing the fracture node used in the Dataflow graph.

[Video: V_bCfXNe](https://dev.epicgames.com/community/api/cms/videos/V_bCfXNe/embed.html)

### Section Results

In this section you learned how you can quickly modify the fractured Geometry Collection by changing the static mesh, point patterns, or fracture patterns in the Dataflow graph.

## 5 - On Your Own!

Now that you know how to generate and destroy Geometry Collections using Dataflow, try experimenting with different nodes and parameters to see how your results change.
