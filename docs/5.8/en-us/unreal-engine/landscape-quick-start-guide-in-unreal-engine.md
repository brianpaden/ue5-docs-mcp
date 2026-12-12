# Landscape Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-quick-start-guide-in-unreal-engine

> Application Version: 5.8

The Landscape system inside of Unreal Engine 5 (UE5) is a collection of tools for creating expansive outdoor environments. This guide teaches you the basics you need to build your first Landscape.

## Before You Begin

Before starting this guide, ensure you have an Unreal Engine project. We recommend a project that uses the First Person or Third Person template, so you have a character that can walk the Landscape and check its scale and slopes.

For more information about creating Unreal Engine projects, see [Creating a New Project](https://dev.epicgames.com/documentation/unreal-engine/creating-a-new-project-in-unreal-engine?application_version=5.8).

You'll also need a basic level with no floor to work in. To set up a new empty level for your Landscape, follow these steps:

1. In your UE project, create a new level using **File > New Level** and select the **Basic**level template. ![Create a new level](https://dev.epicgames.com/community/api/documentation/image/3f5d2fc8-279e-48b7-a0f9-07b5cbf9fcfd)
2. Select the **Floor** in the level and press the **Delete** key to remove it from the level. ![New level in your project](https://dev.epicgames.com/community/api/documentation/image/bcfeced6-cef1-4d92-9b80-31d98aa5dbd3)

## 1 - Creating a new Landscape

Switching to Landscape Mode opens the Landscape panel with all the tools you need to manipulate your Landscape.

To create a new default Landscape actor in an empty level, follow these steps:

1. Click the **Landscape** option in the **Modes** dropdown menu. ![Select Landscape in the Modes menu](https://dev.epicgames.com/community/api/documentation/image/59c4a3cf-e19d-472b-bfbb-7349bfedb61c) After you select **Landscape** mode, the **Landscape** panel appears with the following set of Landscape tools. ![Landscape tools](https://dev.epicgames.com/community/api/documentation/image/ae89da9f-d4cd-4ba9-8fb3-8e84a4f7e4db)
2. For this tutorial, keep all default settings and then click **Create** to add a default Landscape to your level. When Unreal Engine generates the new Landscape, you should have something that looks like this: ![Creating a Landscape](https://dev.epicgames.com/community/api/documentation/image/17103f52-bb7e-46da-8d49-fcd713f48071)
3. To ensure your player doesn't spawn under your Landscape, select the **PlayerStart** actor and move it up slightly on the Z axis.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For large open worlds, Unreal Engine uses World Partition. <a data-document-id=\"3225331\" href=\"https://dev.epicgames.com/documentation/unreal-engine/world-partition-in-unreal-engine?application_version=5.8\">World Partition</a> stores your world in a single level divided into a grid and automatically loads and unloads grid cells based on distance from the player. Landscape works natively with World Partition; you edit the Landscape as one object, and Unreal Engine splits it into sections that load and unload separately in the editor and at runtime. This makes it practical to build and edit Landscapes too large to load all at once.  ",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## 2 - Working with the Landscape Tools

Let's get familiar with some of the tools and keyboard inputs that are most commonly used to interact with the Landscape system.

The Landscape tool has three modes, Manage, Sculpt, and Paint, accessible by clicking on their icons at the top of the Landscape panel. Each mode provides different methods for you to interact with the Landscape.

Here is an overview of what you can do with each mode:

| Icon | Mode | Description |
| --- | --- | --- |
| ![Manage mode](https://dev.epicgames.com/community/api/documentation/image/18b34716-a2fc-4a31-9d16-6a893a153188) | Manage mode | Create new Landscapes, import or export Landscape data, and modify Landscape components. For more information about Manage mode, refer to [Landscape Manage Mode](https://dev.epicgames.com/documentation/unreal-engine/landscape-manage-mode-in-unreal-engine?application_version=5.8). |
| ![Sculpt mode](https://dev.epicgames.com/community/api/documentation/image/dcc6db6f-364d-4f84-a36e-e61673956045) | Sculpt mode | Modify the shape of your Landscape by selecting and using specific tools. Sculpt mode also has the [Landscape Copy Tool](https://dev.epicgames.com/documentation/unreal-engine/landscape-copy-tool-in-unreal-engine?application_version=5.8) to copy and paste parts of your Landscape. For more information about Sculpt mode, refer to [Landscape Sculpt Mode](https://dev.epicgames.com/documentation/unreal-engine/landscape-sculpt-mode-in-unreal-engine?application_version=5.8). |
| ![Paint mode](https://dev.epicgames.com/community/api/documentation/image/1a650ad6-2e21-424e-b1e8-00f073ccda80) | Paint mode | Modify the appearance of parts of your Landscape by painting textures on it, based on the layers defined in the Landscape's Material. For more information about Paint mode, refer to [Landscape Paint Mode](https://dev.epicgames.com/documentation/unreal-engine/landscape-paint-mode-in-unreal-engine?application_version=5.8). |

### Interacting with the Landscape Tools

While each of the three modes within the Landscape tools allows you to interact with the Landscape differently, the keyboard and mouse keys that you use are similar.

Here is an overview of some of the most common keys, key combinations, and mouse buttons that you'll use when working with the Landscape tool.

| Common Controls | Operation |
| --- | --- |
| **Left Mouse Button (LMB)** | Raise or increase the heightmap or selected layer's weight. For example, in Sculpting mode, this raises the Landscape heightmap. In Paint mode, this increases the weight of the selected target layer under the brush, so that layer shows more strongly. |
| **Shift + LMB** | Lower or decrease the heightmap or selected target layer's weight. For example, in Sculpting mode, this lowers the Landscape heightmap. In Paint mode, this decreases the weight of the selected target layer under the brush, so that layer shows less strongly. |
| **Ctrl + Z** | Undo last action. |
| **Ctrl + Y** | Redo last undone action. |

## 3 - Sculpting the Landscape

You can find all of the tools used for sculpting in the **Sculpt**
tab in the Landscape panel.

For this part of the Landscape tutorial, you are going to start with a completely flat section of the Landscape and then build up the details as you go along. When finished, you'll be familiar with the various Landscape tools.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Working with the Landscape tools requires trial and error, and your results will differ from the example Landscape in the sculpting instructions below. Instead of matching the tutorial's example exactly, focus on understanding how each Landscape tool works and how all the tools work together to produce a final product.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

To sculpt your Landscape, follow these steps:

1. Find a section of the Landscape that you want to work with. For this tutorial, you are not going to be filling in the entire Landscape but just a section of it. For ease of use, set a camera bookmark by pressing **Ctrl + 1** on the keyboard. With a camera bookmark, you can quickly return to a pulled-back view and check how your entire Landscape is looking as you shape it. If you press the **1** key, your camera will return to the bookmarked view. ![Find a Landscape section to work with](https://dev.epicgames.com/community/api/documentation/image/5544893f-4338-41e9-9c1a-75e4177dd35f)
2. With the bookmark set, begin painting in the larger details for hills and valleys using the **Sculpt tool**. You can change the value of the Brush Size and Strength either in the Landscape panel or the Landscape toolbar located just above the viewport. These are the brush settings used to sculpt the sample Landscape in the screenshot: When completed, you should have something that looks like this: ![Sculpting hills and valleys](https://dev.epicgames.com/community/api/documentation/image/dd8423fe-7e29-4665-a211-05c7c20dfcfe)
3. After you block out the hills and valleys, use the **Smooth tool** to help refine the look and feel of them. Using this tool smooths your Landscape features and makes them seem more natural. Be careful not to smooth away all your features! These are the brush settings used to create the sample Landscape in the screenshot below: ![Smoothing your Landscape](https://dev.epicgames.com/community/api/documentation/image/88976a08-7438-4b18-b12c-a12f41855155)
4. Now that you smoothed out the Landscape, it is time to add some flat mesa-like sections using the **Flatten tool**. The Flatten tool captures the height information of the location of your first click and raises or lowers the heightmap to meet that point as you drag around the brush. These are the brush settings used to create the sample Landscape in the screenshot below: ![Flatten your Landscape](https://dev.epicgames.com/community/api/documentation/image/52a49262-a0bf-497c-a673-424c726be1c2)
5. Use the **Ramp tool**to add some flat ramps between the mesas. To create a flat path between two points, click your landscape to set a start point and an end point for your ramp and then click **Add Ramp**. Use the translation gizmo to move the start and end points in any direction to shape your ramp. These are the ramp settings used to create the sample Landscape in the screenshot below: ![Creating Ramps in your Landscape](https://dev.epicgames.com/community/api/documentation/image/2b352087-4157-48d5-b554-405497a72ed0)
6. Use the **Erosion** tool to wear down steep slopes and give your Landscape a weathered look. It simulates thermal erosion, where soil moves from higher to lower ground. This tool helps shave away parts of your hills to create mountain peaks and ridges. These are the brush settings used to create the sample Landscape in the screenshot below: ![Erode your Landscape](https://dev.epicgames.com/community/api/documentation/image/20c825bc-3f59-4e1a-b0fd-f6207715f839)
7. Add more erosion effects with Hydro Erosion. The **Hydro Erosion tool**simulates how water will erode Landscape details over time. Like the **Smooth Tool**, be careful not to erode away all your detail. These are the brush settings used to create the sample Landscape in the screenshot below: ![Using Hydro Erosion on your Landscape](https://dev.epicgames.com/community/api/documentation/image/da2a6aac-e15f-478a-a861-b87520a939fd)
8. To break up the surface of the Landscape even more, use the **Noise tool**. The Noise tool adds random noise to the surface of the Landscape by randomly moving the Landscape vertices up or down or both at the same time. These are the brush settings used to create the sample Landscape in the screenshot below: ![Using the Noise Tool on your Landscape](https://dev.epicgames.com/community/api/documentation/image/a6fd70d6-1dff-4ecb-acfe-d7a52420f5cc)
9. Use the **Smooth tool** again to smooth out some of the more jagged areas of the Landscape to give it a more natural look. This can help even out too-deep areas that the player might get stuck in if they fall. These are the brush settings used to adjust the sample Landscape:

To learn more about each sculpting tool, see the [Sculpt Mode](https://dev.epicgames.com/documentation/unreal-engine/landscape-sculpt-mode-in-unreal-engine?application_version=5.8) pages.

## 4 - Creating Landscape Materials

After you finish sculpting the Landscape, add some layered Materials to your project so you can paint your Landscape and give it a real-world look.

### Folder Setup

First, set up some folders to organize your texture and Material content.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more information about working with folders in the Content Browser, see <a data-document-id=\"3222284\" href=\"https://dev.epicgames.com/documentation/unreal-engine/sources-panel-reference-in-unreal-engine?application_version=5.8\">Folders</a>.\n\n",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

To create new folders for your Material assets, follow these steps:

1. Create a new folder named `Landscape` in your project's **Content** folder.
2. Then inside the Landscape folder, create 3 new folders: `Materials` `Resources` `Textures`

Your Landscape folder should look like this:

![Image](https://dev.epicgames.com/community/api/documentation/image/87757f76-7a96-4ec7-8006-aed81d155523)

### Migrating Textures

Now that you have the folders in place, you need to migrate some textures from a Fab sample content project so you have some assets to work with.

To migrate sample textures from the example content to your project, follow these steps:

1. In **Epic Games Launcher**, go to **Fab**, search for and select the **Content Examples** project, and click **Add to My Library**.
2. In the UE **Library** tab, create and launch a new project based on this Fab Library sample.
3. In the **Content Browser**, go to `/Content/ExampleContent/Landscapes/Textures/`.
4. Select the following assets: `T_GroundGrass_D` `T_GroundGrass_N` `T_Granite_Rock_visscjf_4K_D` `T_Granite_Rock_visscjf_4K_N` `T_Noise_N`
5. Right-click your selection and go to **Asset Actions > Migrate**.
6. In the **Asset Report** dialog, confirm the list of textures you want to migrate and click **OK**.
7. For the destination, go to your Landscape project and select its **Content** folder. Click **Select Folder**.
8. Return to your Landscape project, find the migrated textures in the `/Content/ExampleContent/Landscapes/Textures` folder, and move them to the `/Landscape/Textures` folder you created earlier.

### Creating the Landscape Material

To create a material for your Landscape and add your textures, follow these steps:

1. Navigate to the **Materials** folder in the **Content Browser**.
2. **Right-click** in the **Content Browser** and select **Material** from the asset list.
3. Name the newly-created material something that will help you find it, like `M_Landscape` for example. ![Image](https://dev.epicgames.com/community/api/documentation/image/5049decd-7679-4b9d-aa65-93cc559fcb47)
4. Open the material by double-clicking it. ![Image](https://dev.epicgames.com/community/api/documentation/image/c5eb7d34-fc4c-4d77-a92c-56a764f19b10)
5. Select the Material root node (the node that has the same name as your Material). In the Details panel, enable **Use Material Attributes**. The root node’s pins collapse into a single **Material Attributes** pin.
6. Add 3 **MakeMaterialAttributes** nodes to the graph, one for each layer you'll paint on your Landscape (grass, rock, and snow). ![Image](https://dev.epicgames.com/community/api/documentation/image/47342b49-bfca-47ba-b8c2-b3c144a89996) Using the Material Attributes method is useful when creating a Material with layers. You can bundle each layer's properties into a single node and then blend all layers with one Landscape Layer Blend node.
7. Right-click the Material Graph, search for `landscape`, and add a **LandscapeLayerCoords** UV node. This node helps generate UV coordinates used to map the Landscape Material to the Landscape Actor. ![Landscape Layer Coordinates UV node](https://dev.epicgames.com/community/api/documentation/image/3b6c628f-f135-40da-b9b2-fca17ded6f05)
8. Add 5 **Texture Sample** nodes for your textures' color maps and normal maps. Line them up vertically between the **LandscapeCoords** node and Material Attributes nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/2d720345-ba9d-453f-89bc-b2aea3d0c37d)
9. Click the top **Texture Sample** node. In the **Details** panel, click the **Texture** list and add the `T_GroundGrass_D` texture. Repeat this process to add the following textures to the remaining **Texture Sample** nodes: `T_Granite_Rock_visscjf_4K_D` `T_GroundGrass_N` `T_Granite_Rock_visscjf_4K_N` `T_Noise_N`
10. Add a **Vector Parameter** (**V + Left-click**), name it **Snow**, and change its **Default Value** to white. ![Image](https://dev.epicgames.com/community/api/documentation/image/241f31f3-7770-4e1e-801f-7833f807fe99)
11. Connect the **LandscapeCoords** node to the UVs of each of the **Texture Sample** nodes. ![Image](https://dev.epicgames.com/community/api/documentation/image/7b153655-b6f3-4745-87db-7acc6c054edc)
12. Connect each layer's texture to a **MakeMaterialAttributes** node: Connect the base color **Texture Sample** nodes' and **Snow** node's **RGB** pins to the corresponding **MakeMaterialAttributes** node's **BaseColor** pin. Connect the normal **Texture Sample** nodes' **RGB** pins to the corresponding **MakeMaterialAttributes**node's **Normal** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/93579fc8-7e02-4e8b-87f5-19d0e8f483e2)

### Layering Textures in the Material

After you add the Material nodes and connect the **LandscapeCoords** to the textures' UVs, it is time to add and set up the **Landscape Layer Blend** node. The **Landscape Layer Blend**
node blends layers using Weight blending, Height
blending, or Alpha blending. For this tutorial, we'll focus on Weight blending and Height blending:

- **Weight blending** uses each layer's painted weight to determine which to display. Use Weight blending where you want two surfaces to blend seamlessly into each other, such as rock into sand.
- **Height blending** uses each layer's painted weight with an additional height value often taken from the Texture Sample's Alpha channel. Use it when you want one surface to sit naturally on top of another, such as grass or snow on top of dirt or rock. In this tutorial, we'll show an example of height blending on the grass layer.

To layer the textures together in your Material and set up blending, follow these steps:

1. Add a**Landscape Layer Blend** node to the Material Graph. The node is empty by default. ![Image](https://dev.epicgames.com/community/api/documentation/image/cfde0279-724a-476c-aef5-1ad886efebf2)
2. Click the node to select it. In the **Details** panel, next to the **Layers** setting, click the **plus (+)** button until you have 3 layers. ![Image](https://dev.epicgames.com/community/api/documentation/image/ce0f4130-e4cb-44d2-ad4a-e5d7b57858a0)
3. Enter the following values into the three layers:
4. Connect the layers to the **Landscape Layer Blend** node: Connect the grass layer's **MakeMaterialAttributes** node to the **Layer Grass** pin. Connect the rock layer's **MakeMaterialAttributes** node to the **Layer Rock** pin. Connect the snow layer's **MakeMaterialAttributes** node to the **Layer Snow** pin. Connect the grass **Texture Sample** node's alpha (**A**) pin to the **Height Grass** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/5147c083-bcf7-43b6-9c71-88fe5ac9a254)
5. Connect the Landscape Layer Blend node's output to the Material root node's Material Attributes pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/65a4dbf8-9e77-4434-a1a3-04ab4dad38ed)
6. Add 3 **Constant** nodes to control the roughness of each layer and connect them to the **MakeMaterialAttributes** nodes' **Roughness** pins. For example, you could set a Roughness of 0.85 for grass, 0.7 for rock, and 0.5 for snow.
7. Right-click each **MakeMaterialAttributes** node and select **Collapse Nodes**to save space in your graph.
8. Save your Material. It should look like this: ![Image](https://dev.epicgames.com/community/api/documentation/image/1c79e6dc-8ec6-4cd9-9080-c4c25a361a5d)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "\nFor more in-depth information about using the <strong>Landscape Layer Blend</strong> node or to troubleshoot any issues, please read the <a data-document-id=\"3226610\" href=\"https://dev.epicgames.com/documentation/unreal-engine/landscape-material-expressions-in-unreal-engine?application_version=5.8\">Landscape Material</a> page.\n\n",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "See the <a data-document-id=\"3226209\" href=\"https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-materials?application_version=5.8\">Materials </a>pages to learn more about Materials in Unreal Engine.  ",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## 5 - Painting a Landscape

With your Landscape Material created, you can now apply the Material to the Landscape and begin using the Paint tools.

### Setting Up the Landscape for Painting

Before you can begin painting the Landscape, there is some setup you need to do first.

To apply your Landscape Material to the Landscape, follow these steps:

1. Find your Material in the **Content Browser**. This should be located under a folder labeled **Materials** you created in the previous section. Click on it to select it. ![Find your material](https://dev.epicgames.com/community/api/documentation/image/bb3983ca-2f44-4481-b1db-701612d08dfe)
2. With the Landscape Material selected in the **Content Browser**, select the Landscape in the world. Then in the **Details** panel, expand the **Landscape** section and look for the **Landscape Material** property. ![Landscape material input](https://dev.epicgames.com/community/api/documentation/image/ecf2cc47-cd9d-4f5d-b7bc-9a1568396108)
3. Apply the Material to the Landscape using the **Use Selected Asset from the Content Browser** arrow icon. You can also drag the Material asset from the **Content Browser** to the **Details** panel and drop it on the **Landscape Material** input. ![Apply the material to the Landscape](https://dev.epicgames.com/community/api/documentation/image/34fac05f-cd3b-437a-9ef2-bfe8d5047e18)

After adding the Material, your view should look like this:

![Landscape with material applied](https://dev.epicgames.com/community/api/documentation/image/758604db-aa92-48e5-a3bd-13a5eb8d27e5)

_Click image for full size._

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Your Landscape has no paint data yet, so it may look colorless, black, or blue as it reflects the ambient lighting and the color of the sky. ",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

Now that you applied the Landscape Material, you are almost ready to start
painting. Before you can paint, you must create and assign
three **Landscape Layer Info Objects**. If you try to paint before you assign the **Landscape Layer Info Objects**, you get the following warning message.

![Layer info warning message](https://dev.epicgames.com/community/api/documentation/image/15e9b07d-24ba-466f-8b26-7eb1289b4e3f)

_Click image for full size._

You need to create three **Landscape Layer Info Objects**, one for each layer that you want to paint.

To set up paint layers, follow these steps:

1. In the Landscape tools, click **Paint** mode. ![Landscape paint mode](https://dev.epicgames.com/community/api/documentation/image/97f38ac4-98bc-4e29-967f-5e6c08a9a198)
2. Above the Layers list, override the **Default Layer Asset Path** and set to your `/Landscape/Resources` folder. ![Image](https://dev.epicgames.com/community/api/documentation/image/c57a93f4-2ecd-476a-8455-7d323bf54575) In a later step, Ureal Engine creates layer info assets in this folder. Layer info assets can be saved anywhere in your project, but it helps to keep them in one shared folder. A layer like Snow usually has the same settings on every landscape, so one shared asset avoids duplicates scattered across your level folders.
3. In the Landscape panel, in the **Target Layers** section, next to **Layers**, click the **Create Layers From Assigned Materials** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/d3ab74a1-3847-4a11-9b05-9bed3a44078f)
4. Above your layers, click the **Auto-Fill Target Layer Assets** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/a4bfe7ce-5ef7-47c1-9d42-02ef63cca83b)
5. In the **Auto-Fill Target Layer Assets** dialog, add a checkmark to **Create new assets in the default folder if none are found**, and click **Unassigned Layers Only**. ![Image](https://dev.epicgames.com/community/api/documentation/image/07845a9b-9ec3-4e0c-8330-bddd1a2039b8)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You'll notice each layer says <b>No Weight Blending</b>. This setting is separate from the Blend Type you chose in the Layer Blend node. ",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "With weight blending, layers share each spot on the landscape: painting more grass means less rock. This works well for ground surfaces like grass, dirt, and rock. Without weight blending, each layer is independent, so you can paint effects like snow or moss on top of other layers without reducing them. To change this setting, open the <b>Landscape Layer</b> asset from the <b>Content Browser</b>. ",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "For more information, see <a data-document-id=\"3224514\" href=\"https://dev.epicgames.com/documentation/unreal-engine/landscape-paint-mode-in-unreal-engine?application_version=5.8\">Landscape Paint Mode</a>.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Painting the Landscape

Now that you created and applied the Landscape Layer Info Objects, you can begin to paint your Landscape.  You'll use the **Paint** tool to apply textures to your Landscape.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <b>Paint </b>tool is not painting color directly on the Landscape.  It is painting weight values which are interpreted by the Landscape Material. In this example, the Material blends the textures based on each target layer's weight, but a Material can use weight values however you like. ",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

To paint a layer on the Landscape, click the layer you want to apply, and press and hold the **Left Mouse Button** to paint that texture on the area under your brush.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you'd like to start by applying one layer to the entire Landscape so it's no longer black, in the Paint tools, right-click a paint layer and select <b>Fill Layer</b>.  ",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

![Landscape picking layers to paint](https://dev.epicgames.com/community/api/documentation/image/8cf4bdf2-3e45-4105-8e44-ce321fb0214e)

_Click image for full size._

Remember you can use **Ctrl+Z** and **Ctrl+Y** to undo and redo your paint strokes.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When using the Paint tools, you might find it easier to paint over a mistake instead of trying to erase it using <b>Shift + Left Mouse Button</b>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "However, painting over a mistake only works with weight-blended layers. With layers that don’t use weight blending, painting a new layer doesn’t reduce the layers already there. If a layer isn’t showing up or looks mixed with another layer, select the unwanted layer and paint over the area with <b>Shift + LMB</b> to decrease its weight.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

When you finish painting, you should have something that looks like this.

![Landscape final paint](https://dev.epicgames.com/community/api/documentation/image/a4fd2a37-32fc-46f9-8259-8a7024d38e1c)

_Click image for full size._

To learn more about Landscape painting tools, see the [Paint Mode](https://dev.epicgames.com/documentation/unreal-engine/landscape-paint-mode-in-unreal-engine?application_version=5.8) documentation.

### Adjusting the Mapping Scale

The scale of the
Textures on your Landscape can start too big or too small. To fix this,
open your Landscape Material and select the **Landscape Coords** node. With that node selected, adjust the **Mapping Scale** in the **Details**
panel and save the Material. When the Material is re-compiled, check
the scale in the viewport. If the scale is not to your liking, repeat the processes above until you get the results you want.

![Landscape texture size](https://dev.epicgames.com/community/api/documentation/image/ea694597-d5b9-4a6a-9508-4e8271aafdd3)

_Click image for full size._

Here is a comparison between a **Mapping Scale** of **0.5** on the Left and **5.0** on the Right.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27051350,
  "caption_left": "Mapping Scale: 0.5",
  "image_right_id": 27051351,
  "caption_right": "Mapping Scale: 5.0",
  "image_left": {
    "id": 27051350,
    "file_name": "47-mapping-scale-0.5.png",
    "file_size": 1430262,
    "content_type": "image/png",
    "created_at": "2026-10-19T17:38:06.069+00:00",
    "height": 691,
    "width": 1204,
    "storage_key": "c1df91b6-4c98-4024-9aaa-2222bc3b60b9",
    "context": "documentation"
  },
  "image_right": {
    "id": 27051351,
    "file_name": "48-mapping-scale-5.0.png",
    "file_size": 1583634,
    "content_type": "image/png",
    "created_at": "2026-10-19T17:38:06.308+00:00",
    "height": 691,
    "width": 1204,
    "storage_key": "48a67219-111a-4fda-a4e1-9a33db07c2f6",
    "context": "documentation"
  },
  "image_left_storage_key": "c1df91b6-4c98-4024-9aaa-2222bc3b60b9",
  "image_right_storage_key": "48a67219-111a-4fda-a4e1-9a33db07c2f6",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

### Checking Painted Layers

There are two visualization modes you can use to check where your paint layers are blended into your Landscape. In the Viewport toolbar, click Lit (the View mode settings menu), go to Visualizers, and select Layer Usage or Layer Debug. For example, the Layer Debug view shows where each layer appears on the Landscape and where layers are blended.

![Image](https://dev.epicgames.com/community/api/documentation/image/32069555-e106-484a-96a2-65ede9662223)

## 6 - External Creation Tools

While the default Landscape tools do have the ability to meet all of
your sculpting and painting needs, there could be some situations where
you might want some extra control over your Landscape's look and feel.
The following is a list of software packages that could help you obtain
the results you are looking for if you cannot get them from using the
Landscape tools.

| Tool | Description |
| --- | --- |
| [Houdini](https://www.sidefx.com/) | Procedural terrain generation in Houdini uses a collection of heightfield nodes to let you use layer shapes and add noise to define the look of your digital landscapes. Use advanced erosion tools for more control over details such as fluvial lines, river banks, debris, and new hierarchical scattering for more efficient placement of elements into landscapes. You can then export height and/or mask layers to create terrain in UE5, or you can wrap up your terrain networks into Houdini Digital Assets that will open up in UE5 using the Houdini Engine plug-in. When Digital Assets include heightfield nodes, they will integrate seamlessly with Unreal Engine's native Terrain tools. |
| [Mudbox](http://www.autodesk.com/products/mudbox/overview) | While primarily a tool for digital sculpting and painting 3D meshes, Mudbox can also be used to generate heightmap data for your Landscape. You can read more about how Mudbox might be able to help you out with your Landscape by checking out their website. |
| [Terragen](http://planetside.co.uk/) | Terragen is another powerful fully procedural terrain creation software. Much like World Machine, it can be used to build, texture, and export both heightmaps and textures for your Landscape. You can read more about how Terragen might be able to help you out with your Landscape by checking out their website. |
| [World Machine](http://www.world-machine.com/) | World Machine is a powerful procedural terrain creation software. It can be used to build, texture, and export both heightmaps and textures for your Landscape. You can read more about how World Machine might be able to help you out with your Landscape by checking out their website. |
| [ZBrush](http://pixologic.com/) | ZBrush is another digital sculpting and painting tool that can be used to generate heightmap data for your Landscape. You can read more about how ZBrush might be able to help you out with your Landscape by checking out their website. |
