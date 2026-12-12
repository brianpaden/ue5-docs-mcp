# Getting Started with Texture Graph

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/getting-started-with-texture-graph-in-unreal-engine

> Application Version: 5.8

The **Texture Graph Editor** provides artists with a node-based interface to procedurally create and edit textures in Unreal Engine. With a node graph similar to the [Material Editor](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-material-editor-user-guide?application_version=5.8), you arrange nodes in the editor to build a texture graph that represents an image. From the graph, you output textures. The network of nodes saves as a **texture graph asset**.

## Using the Texture Graph

[Textures](https://dev.epicgames.com/documentation/unreal-engine/textures-in-unreal-engine?application_version=5.8) are image assets and part of the core process for creating experiences in Unreal Engine. Textures are primarily used in materials and user interfaces (UI). You can apply textures directly as an input (like base color), use them as a mask, or use the RGBA values in other calculations. Textures can be unique to an asset or tiled.

[Materials](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-materials?application_version=5.8) define the surface properties of meshes and may sample several textures for different purposes. For instance, a simple material may have a Base Color, Specular and Normal Map textures. In addition, there may be a map for Emissive and Roughness stored in the alpha channels of one or more of these same textures. The process of packing multiple values in a single texture makes them readily available while saving draw calls for performance and reducing disk space.

You can combine texture graphs with Blueprints, materials, and material functions for unique workflows only possible within Unreal Engine. The editor works with the [Texture Asset Editor](https://dev.epicgames.com/documentation/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.8), which provides additional controls for managing the texture asset.

## Loading the Plugin

The Texture Graph Editor is an experimental plugin that is not loaded by default when starting the engine.

To enable the plugin, follow these steps:

1. In the **menu bar**, select **Edit > Plugins**.
2. In the search bar, type "texture graph".
3. Enable the **TextureGraph** plugin, and select **Yes** in the dialog popup.
4. Restart the engine.

## Creating a New Graph

To create a new texture graph, open the **Content Drawer** and do one of the following:

- Click **Add > Texture > Texture Graph**.
- Right-click an empty space in the content browser and select **Texture > Texture Graph**. This option creates a texture graph asset in the current folder.

![Add Texture Graph Asset in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/156bbecf-6707-4e78-82ed-24b91dbdd3a6)

## Texture Graph UI

![The Texture Graph UI](https://dev.epicgames.com/community/api/documentation/image/c637b178-e20e-403d-8b5b-2424275ba2fb)

_The Texture Graph UI_

### Main Menu - 1

The main menu bar contains quick access to important graph management items like save, and open. The tool bar also has several graph specific tools.

![Texture Graph Main Menu Bar](https://dev.epicgames.com/community/api/documentation/image/76d9397e-c779-46b7-9c28-19fd601f1f7e)

_Texture Graph Main Menu Bar_

| Action | Description |
| --- | --- |
| **Save** | Saves the current graph. |
| **Open** | Opens a graph from your content folder. |
| **Export** | Opens the export window which controls the graphs final texture export. This window provides control to which of the outputs in the graph get exported. You can choose to export just a single output or multiple textures if they exist. |
| **Update** | When Auto Update is not toggled on, the tool updates the graph thumbnails and output previews. This can be useful for complex graphs where the auto updating can be slow. |
| **Auto Update** | Turns the graph auto update on or off. Depending on the complexity of the graph you may decide to toggle this option off. |
| **Palette** | Displays the palette of nodes. |
| **Node Histogram** | Displays the node histogram, the histogram provides valuable information about the texture distribution of values. |

### Node Palette - 2

The **Node Palette** contains all of the available nodes for use inside your texture graph. You can scroll through the library of nodes or use the search bar to find a specific node.

To add a node to the graph window, do one of the following:

- Drag a node from the library to the main graph window.
- Right-click in the graph window.
- Drag a connection from an existing node's pins. This workflow has the advantage of creating the node connection once the node is placed. The node's connections are made from the initial pin to the first open input pin on the new node.

![Node Palette in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/20bad69e-ea5d-47c8-958c-5452edefe00a)

_Node Palette_

### Main Graph - 3

The main graph window is the primary view for assembling your graph. You can position nodes anywhere on the graph. In general, input and creation nodes are placed on the left, and the flow of the graph proceeds to the right, ending with output nodes that control what textures get written.

You can have a single or multiple outputs from a graph.

![Primary Graph View](https://dev.epicgames.com/community/api/documentation/image/cfe37688-283f-4a78-9c1a-3615e4e7abb2)

_Primary Graph View_

### Node Preview - 4

The **Node Preview** displays the texture of the selected node. The preview has options for viewing specific channels and adjusting the zoom level of the texture.

You can lock the preview to view a specific node while other nodes are adjusted. For example, locking the view to the final output but adjusting a blend parameter earlier in the graph.

![2D Preview in Texture Graph](https://dev.epicgames.com/community/api/documentation/image/8972d892-b06c-4c2d-86bf-2f1081c986a1)

_2D Preview_

![Image Histogram](https://dev.epicgames.com/community/api/documentation/image/3edb49d9-6007-4f2b-a90b-0fa6f90ad2ac)

_Image Histogram_

### Details Panel - 5

The **Details** panel contains the properties for the currently selected node.

![Details Panel](https://dev.epicgames.com/community/api/documentation/image/35c0a918-2f3d-490d-a708-f69391886789)

_Details Panel_

### 3D Viewport - 6

The **3D Preview** viewport displays the selected output map on a standard or user defined 3d mesh. You can define the mesh by dragging the asset directly into the view or by selecting the mesh and applying it with the custom mesh icon (teapot).

The visible map can be selected from the viewport Details panel.

![3D Viewport in Texture Graph Editor](https://dev.epicgames.com/community/api/documentation/image/ce6a358a-c99d-4862-8178-b4ac4f60bea0)

_3D Viewport_

## Nodes

The node design for texture graph provides relevant information in a compact layout. With this layout artists can traverse the graph quickly and evaluate the flow of data easily. The node header shows the name or type of node. Nodes are colored based on type of operation. Below the name, is information about the image format of the node and the current resolution. The node header also contains a thumbnail preview.

![Basic Node](https://dev.epicgames.com/community/api/documentation/image/99d1b14e-463d-4a6a-94a1-289877eea486)

_Basic Node_

When expanded, all of the attributes of a node are exposed. This may include node specific attributes or only output settings for the node. In general these values are automatically set based on the evaluation of the graph. In some cases you may want to define custom settings instead of the values.

![Advanced Node](https://dev.epicgames.com/community/api/documentation/image/97d6556a-09c9-415e-a387-aa7ca86a9d96)

_Advanced Node_

## Materials

![Material Node](https://dev.epicgames.com/community/api/documentation/image/c6e1502a-193f-46bb-b533-2b8b85535440)

_Material Node_

Unreal Engine has a powerful material system. The texture graph can leverage the material system by evaluating materials to create textures that can be utilized in the graph. A material, such as the standard concrete material can be loaded into a material node. You can then define the rendered attribute.

![Material Node Details](https://dev.epicgames.com/community/api/documentation/image/44ac2615-d013-4c8a-a65d-22f54800e878)

_Material Node Details_

## Material Functions

The Texture Graph Editor can use some material functions directly. The **MaterialFunction** node exposes the input pins and attributes available from the material function. This can be extremely useful, allowing for the development of a graph without the need to recreate complex functions that may already exist. With this functionality, the texture graph leverages the robust material function library and toolset.

For example, the texture bombing material function can quickly be integrated to give more random repeating of a texture when compared to a simple repeat available in transform.

![Material Function Node](https://dev.epicgames.com/community/api/documentation/image/99df6894-05d9-433d-a223-5d3ceebf0986)

_Material Function Node_

![Material Function Details](https://dev.epicgames.com/community/api/documentation/image/17d55589-e4be-4eae-a7b0-1785f2b8b892)

_Material Function Details_

## Texture Graph Subgraphs

You can reuse texture graphs as a subgraph through the **TextureGraph** node. This is useful for custom repeated operations. For example, adding some noise to a mask.

The subgraph can contain a series of nodes to create a complex noise pattern with some specific variables controllable through scalar values.

![Texture Graph Subgraph](https://dev.epicgames.com/community/api/documentation/image/83468aff-3cc5-49a8-be22-3aa694511123)

_Texture Graph Subgraph_

When you use a **TextureGraph** node, the specified inputs are exposed along with any outputs defined in the subgraph. This provides the means for development and reuse of common operations.

![Texture Graph Node](https://dev.epicgames.com/community/api/documentation/image/133592ed-5513-46de-b352-27f01eaaf0b4)

_Texture Graph Node_

## Texture Graph and Blueprints

You can combine a texture graph with Blueprints for a wide range of pipeline related functions to streamline common tasks.

When you load the Texture Graph plugin, you get additional functions in the [palette] of the Blueprint Editor. To learn more about Blueprints, see [Blueprints Visual Scripting](https://dev.epicgames.com/documentation/unreal-engine/blueprints-visual-scripting-in-unreal-engine?application_version=5.8) and [Blueprint Editor Palette](https://dev.epicgames.com/documentation/unreal-engine/palette-in-the-bleprints-visual-scripting-editor-for-unreal-engine?application_version=5.8).

With these functions an existing graph can be controlled easily. For example, you can have a basic texture graph that creates a common UV checker pattern.

![Blueprint](https://dev.epicgames.com/community/api/documentation/image/209d05ad-352d-4c66-9b2c-325cadaf3015)

_Blueprint Functions for Texture Graph_

For a full list of functions and descriptions, see the [Blueprint API](https://dev.epicgames.com/documentation/unreal-engine/BlueprintAPI/TextureGraph?application_version=5.8).

## Next Steps

With the fundamentals of texture graph, use the following resources to learn more about the nodes and to get started creating textures.

- [Related Document](en-us/unreal-engine/making-your-first-texture-graph-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/texture-graph-node-reference-in-unreal-engine.md)
