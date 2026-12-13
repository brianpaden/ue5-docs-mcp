# Clothing Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/clothing-tool-in-unreal-engine

> Application Version: 5.8

An overview of Cloth creation using the in-Editor tools with Unreal Engine.

Unreal Engine uses Chaos Cloth solver which is a low-level clothing solver responsible for the particle simulation that runs clothing. This clothing solver allows integrations to be lightweight and very extensible because we now have direct access to the simulation data.

![Unreal Engine uses Chaos Cloth solver which is a low-level clothing solver responsible for the particle simulation that runs clothing](https://dev.epicgames.com/community/api/documentation/image/572fb8c7-10eb-420c-8d52-4e56ba547dba)

With the Clothing Tools available within the Editor, the workflow enables developers to work directly with Unreal Engine to author their content without the need for external dependencies.

![Unreal Engine Cloth Workflow](https://dev.epicgames.com/community/api/documentation/image/4e8302cf-5512-4f8d-ba2f-8bd0b97cbf57)

*Unreal Engine Cloth Workflow. Click the image for full-size view.*

This workflow enables you to create your content once and then do all the creation editing of the clothing directly inside of Unreal Engine. It makes the creation and iteration of testing content that much quicker, and you also avoid any disconnects between where the content was created versus where it's being used by being able to see all of your edits for your clothing simulation happening in real-time and as they will appear in your game.

## Cloth Painting Workflow

Using the workflow of creating cloth in-Editor, the Cloth Paint Tool enables you to quickly create clothing for your characters using any existing material element of a Skeletal Mesh.

![The main cloth tools in the skeletal mesh user interface](https://dev.epicgames.com/community/api/documentation/image/311af61f-5f7d-4c15-9bd7-8ce3b45a8a49)

*Click for the full image.*

1. **Section Selection -** Use this to select the Material IDs that will be used for painting cloth onto.
2. **Cloth Paint Panel -** This section includes all the necessary tools and properties you can use when painting clothing.

Follow the steps below to learn the process to create your clothing assets, assign them to your character, and along with the basics of painting on your render mesh.

### Create and Assign a Cloth Asset

To start working with clothing, you will first need to create a clothing asset from your Level of Detail (LOD) section and assign it to your render mesh so that you can paint on it.

Follow the steps below to get started:

1. In the Skeletal Mesh Editor, click the **Section Selection** button from the main toolbar. It will enable you to select the different parts of your Skeletal Mesh that have their Material Element assigned. ![Highlighted section selection button in the user interface](https://dev.epicgames.com/community/api/documentation/image/77a92d91-6108-46e9-800a-763fe095d7fe) *Click for full image.*
2. Use the left-click to select a part of your mesh that you want to use as cloth. Then right-click to open the context menu to create your Cloth Asset. ![Right-clicking on a cloth asset in the viewfinder to open the context menu](https://dev.epicgames.com/community/api/documentation/image/332c9402-88b4-494e-a28b-cac858afb222) *Click image for full size.*
3. From the context menu, select **Create Cloth Asset from Selection** and then fill in the following areas of the menu: ![The parameters to be filled in when creating a cloth asset from a selection](https://dev.epicgames.com/community/api/documentation/image/b1ba8c0a-d5ab-4c2d-b9e4-649c138d5870) **Asset Name** - Give your asset a name so that you can easily find locate it later. **Remove from Mesh** - If you've got a separate mesh piece of geometry you want to be associated as cloth, you can enable this option. If not, you can leave this unchecked. **Physics Asset** - If this cloth asset is for a character, use its Physics Asset here to get proper collision for the cloth simulation. Once you're happy with the settings, click the **Create** button. ![Clicking create after setting the parameters](https://dev.epicgames.com/community/api/documentation/image/d7f34a5b-0834-46d2-b2ef-fcc47788ac4a)
4. Right-click on the section again to bring up the context menu and hover over the **Apply Clothing Asset** and select from the available clothing assets to apply. It will associate any clothing assets created with the section you've selected. ![Appying a clothing asset using the context menu](https://dev.epicgames.com/community/api/documentation/image/0511fdac-4411-4047-a56e-74fdc54bef37)

### Painting On Your Cloth

Once you're ready to paint on your cloth, you can use the following controls to Paint on your selected cloth asset.

- Paint - **Left Mouse Button**
- Erase - **Shift + Left Mouse Button**
- Cloth Preview - **H** > [!NOTE] > If you've used the NVIDIA's PhysX DCC Plugin to create Clothing for 3DS Max or Maya, or similar painting tools in other programs, the controls should feel familiar for this operation.

1. In the Skeletal Mesh Editor, go to the File menu and select **Window**, then select **Clothing** from the list. ![Selecting clothing in the main window's menu](https://dev.epicgames.com/community/api/documentation/image/141dfaaf-dcc5-4ca2-831d-bc8756600cef) This will open the **Clothing** panel. ![The clothing panel with main parameter categories expanded](https://dev.epicgames.com/community/api/documentation/image/9ffb4584-03d6-4925-9050-981ea2e62f28)
2. Click the **Activate Cloth Paint** button from the toolbar to enable properties you can use to paint for your selected Cloth Asset. ![Highlighting the activate cloth paint button in the toolbar](https://dev.epicgames.com/community/api/documentation/image/c3338c43-ed95-4d8e-aa3f-1c06f396ed10)
3. In the **Clothing** panel, select your assigned **Cloth Asset** from the **Clothing Data** list. ![Selecting a cloth asset from the clothing data list](https://dev.epicgames.com/community/api/documentation/image/b80ec596-4e98-4ff2-bc6a-ebf4787e30db)
4. In the **Cloth Painting** section, you can select a [Paint Tool](clothing-tool-in-unreal-engine.md) type to use and then set a **Paint Value** (by default, the Brush paint tool will be used). Then left-click and drag across the surface of your mesh to start painting. [Video: V_MlVF48](https://dev.epicgames.com/community/api/cms/videos/V_MlVF48/embed.html) > [!TIP] > Hold the **H** keyboard shortcut to preview your painted cloth.

## Paint Tools

![The paint tool selection dropdown menu highlighted](https://dev.epicgames.com/community/api/documentation/image/e0a1f6c6-e417-46e3-b7b2-08561b7d1f02)

The **Tool** selection enables you to choose from the brushes available to cloth paint.

- [Brush](clothing-tool-in-unreal-engine.md#brush)
- [Gradient](clothing-tool-in-unreal-engine.md#gradient)
- [Smooth](clothing-tool-in-unreal-engine.md#smooth)
- [Fill](clothing-tool-in-unreal-engine.md#fill)

### Brush

The **Brush** tool enables you to paint a radius and strength value on your cloth as you drag across cloth assets.

![The lower part of the clothing panel with a brush selected in the cloth painting section](https://dev.epicgames.com/community/api/documentation/image/ab95176f-8748-46e9-af15-9d25c1e9c80b)

Use the **Paint Value** to control the strength of the brush when you are painting the cloth. This value controls how much the painted area will react like cloth based on this value. A value of 0 would mean that the skinned vertex could not move and a value of 100 would allow the skinned vertex to move one meter from its original position.

![Painting cloth with the brush](https://dev.epicgames.com/community/api/documentation/image/9e18a362-6f75-417b-a623-51aae481ae42)

> [!NOTE]
> For additional information about this tool and its properties, see the [Brush Properties](clothing-tool-in-unreal-engine-properties-reference.md) reference here.

### Gradient

The **Gradient** tool enables you to paint a gradual blend between a set of cloth values that are selected.

![The lower part of the clothing panel with gradient selected in the cloth painting section](https://dev.epicgames.com/community/api/documentation/image/d9e52101-a681-46ac-a4be-6fc2d8d2bd88)

To paint a gradient, perform the following steps:

1. Use the **Left-Mouse Button** to paint your **Gradient Start Value**. This is indicated by a **Green** dot over the painted vertice.
2. Hold the **Ctrl + Left-Mouse Button** to paint your **Gradient End Value**. This is indicated by a **Red** dot over the painted vertice.
3. When you are finished painting, press the **Enter** key to paint your gradient.

[Video: 0_dgjq9wpv](https://dev.epicgames.com/community/api/cms/videos/0_dgjq9wpv/embed.html)

![An example of a cloth gradient](https://dev.epicgames.com/community/api/documentation/image/b32dcc28-cdfd-4443-9900-0a335ad83693)

> [!NOTE]
> For additional information about this tool and its properties, see the [Gradient Properties](clothing-tool-in-unreal-engine-properties-reference.md) reference here.

### Smooth

The **Smooth** tool enables you to blur or soften the contrast between painted cloth values.

![The lower part of the clothing panel with smooth selected in the cloth painting section](https://dev.epicgames.com/community/api/documentation/image/6e544a96-5b63-48a1-94a9-9dd37a4f8a62)

Use the **Strength** value to adjust how strong or soft the blurring effect is to create a soft gradient between painted areas.

![Using the smooth tool to create a soft gradient between painted areas](https://dev.epicgames.com/community/api/documentation/image/5e85d24c-5c81-4382-9d8f-a90c2fdab843)

> [!NOTE]
> For additional information about this tool and its properties, see the [Smooth Properties](clothing-tool-in-unreal-engine-properties-reference.md) reference here.

### Fill

The **Fill** tool enables you to replace areas with similar values with another value.

![The lower part of the clothing panel with fill selected in the cloth painting section](https://dev.epicgames.com/community/api/documentation/image/4eeb8514-fad3-4265-a1c5-b19bee524b3b)

Use the **Fill Value** to set a value to fill the vertices in the area with. Use **Threshold** to set a value that the fill operation should use when sampling the vertices to replace.

![Painted Area (White)](https://dev.epicgames.com/community/api/documentation/image/75db248d-60a7-4165-ac7c-d84820af62a3)

_Painted Area (White)_

![Painted area using | Fill value of 1.0](https://dev.epicgames.com/community/api/documentation/image/dab65a95-9997-45eb-8b4f-a0d1892b41fa)

_Painted area using | Fill value of 1.0_

> [!NOTE]
> For additional information about this tool and its properties, see the [Fill Properties](clothing-tool-in-unreal-engine-properties-reference.md) reference here.

## Cloth Properties

The **Cloth Config** properties enable you to adjust your cloth to simulate different materials, such as burlap, rubber, or many other types of cloth materials.

![Clothing config properties on the clothing panel](https://dev.epicgames.com/community/api/documentation/image/b7d84c00-a5a0-4875-bb22-4e005750fc0e)

> [!NOTE]
> For additional information about the configuration properties for clothing, see the [Cloth Config Properties](clothing-tool-in-unreal-engine-properties-reference.md) reference here.

## Masks

A **Mask** is a parameter set that can be swapped out for your clothing asset.

This parameter set represents the following **Targets** (or parameter sets):

- **Max Distance** is the maximum distance any point on the cloth can move from its animated position.
- **Backstop Distance** is the offset used from any point on the cloth to limit movement within the Max Distance.
- **Backstop Radius** uses a sphere radius that when intersected with the Max Distance will prevent any painted point on the cloth from moving into that region.
- **Anim Drive Multiplier** is used to drive springs that pull clothing towards its animated position, giving control to animators in cinematics or animation-driven scenes. This can also be driven at runtime using the interactor object that Blueprints can access on Skeletal Mesh Components. The value set at runtime is multiplicatively combined with the painted values to get the final spring and damper strengths.

You can have multiples of each of these **Targets** but only one of each can be assigned at a time. This makes it possible to test different configurations very quickly in a non-destructive way.

To create a Mask and assign it to a Target, perform the following steps:

1. Click the **Plus** (+) button to create a new empty Mask. ![Create a new mask by clicking the plus button](https://dev.epicgames.com/community/api/documentation/image/d04f74df-c490-46fc-bbdc-dc2a6a5bf41b)
2. Right-click on the New Mask and hover the mouse over **Set Target** to select from the available **Targets** list. ![Setting a target for a new mask](https://dev.epicgames.com/community/api/documentation/image/2e858204-79f8-458e-a55d-580e4ff72aa7)
3. In the Mask window, you will now see the Target you selected listed as an active target for your cloth asset. ![Active target selected for cloth asset](https://dev.epicgames.com/community/api/documentation/image/7ac9d308-78dc-47f0-9d85-8d4a67868fdb)
4. You can also rename the Mask by clicking on the default name in the window and entering a new name. ![Renaming a mask by clicking the default name](https://dev.epicgames.com/community/api/documentation/image/3a91b782-86d9-437a-87e3-3aec94da4e7e)

You can also copy Skeletal Mesh Vertex Colors to the selected Clothing Parameter Mask via the context menu:

![Selecting a vertex color to copy](https://dev.epicgames.com/community/api/documentation/image/16891207-71c7-429c-8ebc-68e7d89f19ea)

> [!NOTE]
> For additional information about masks, see the [Mask Properties](clothing-tool-in-unreal-engine-properties-reference.md) reference here.

## Copy Clothing from Skeletal Mesh

If you have multiple Skeletal Meshes of a similar type, for example, the cape on a character, you can use the **Copy Clothing from SkeletalMesh** option to copy and import the settings you've defined for cloth setup to another, saving you time by not requiring you to set up all parameters from the beginning.

![Selecting clothing data to copy using a dropdown menu](https://dev.epicgames.com/community/api/documentation/image/3dc2d6d2-a5f8-4c18-ab44-9b23aaa7a1c6)

Under **Clothing Data**, click **Copy Clothing from SkeletalMesh** and choose the Skeletal Mesh you want to copy clothing data from.
