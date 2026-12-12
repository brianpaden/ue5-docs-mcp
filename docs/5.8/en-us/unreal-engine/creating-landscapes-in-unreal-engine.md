# Creating Landscapes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-landscapes-in-unreal-engine

> Application Version: 5.8

Unreal Engine can create massive terrain-based worlds using its suite of powerful terrain editing tools. Use the **Landscape** tool to create immersive outdoor terrain pieces that are optimized to maintain playable frame rates across a multitude of different devices.

You can create your Landscape using any of the following methods:

- Create a new Landscape heightmap from scratch using the in-engine Landscape tools.
- Import a Landscape heightmap created previously in Unreal Editor or created through external tools. Check out [Importing and Exporting Landscape Heightmaps](https://dev.epicgames.com/documentation/unreal-engine/importing-and-exporting-landscape-heightmaps-in-unreal-engine?application_version=5.8).
- Create your own format for importing Landscapes. Check out [Creating Custom Landscape Importers](https://dev.epicgames.com/documentation/unreal-engine/creating-custom-landscape-importers-in-unreal-engine?application_version=5.8).

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For examples of the Landscape tool in action, see <a data-document-id=\"3236690\" href=\"https://dev.epicgames.com/documentation/unreal-engine/content-examples-sample-project-for-unreal-engine?application_version=5.8\">Landscapes Content Examples</a>.",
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

## Opening the Landscape Tool

Before you can create a Landscape, you must first open the Landscape tools. From the Main Toolbar, click **Select Mode**, then select **Landscape**.

![Opening the Landscape tool](https://dev.epicgames.com/community/api/documentation/image/4fd20460-1d9e-481e-8a6e-7ab602e326cf)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can also press <strong>Shift + 2</strong> on your keyboard to change to the Landscape tool at any time.",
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

The first time you open the Landscape tool, you will automatically be taken to the [Manage Mode](https://dev.epicgames.com/documentation/unreal-engine/landscape-manage-mode-in-unreal-engine?application_version=5.8) tab. If you do not have any other Landscape Actors currently in your level, you will be prompted to create one. In Landscape Manage Mode, you can create new Landscapes and modify existing Landscapes and their components.

![Image](https://dev.epicgames.com/community/api/documentation/image/1c683929-401a-4fa3-95e4-b3c932630522)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If your Level already contains one or more Landscapes, the <strong>Landscape</strong> tab will look different. The <strong>Landscape Editor</strong> section will display a dropdown menu with the <strong>Selection</strong> tool visible. From this dropdown menu, you can select a Landscape to work with.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27112311,
      "caption": "Click image for full size.",
      "alt_text": "Selecting an existing Landscape",
      "image": {
        "id": 27112311,
        "file_name": "03-select-landscape.png",
        "file_size": 21966,
        "content_type": "image/png",
        "created_at": "2026-11-19T01:18:39.873+00:00",
        "height": 396,
        "width": 484,
        "storage_key": "92bb683a-0cfd-4a78-b731-49400c5bd4f2",
        "context": "documentation"
      },
      "storage_key": "92bb683a-0cfd-4a78-b731-49400c5bd4f2",
      "context": "documentation",
      "width": 350,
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

## Creating a new Landscape

You create a new Landscape from scratch from the **New Landscape** section of the **Landscape** tool panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/1e49c1c2-b846-4900-8427-38874be44cbd)

| Option | Description |
| --- | --- |
| **Create New** | Creates a new Landscape Actor in your Level. |
| **Import from File** | Imports a Landscape heightmap made in an external program. |
| **Material** | Assigns a Material to your Landscape. |
| **Default Layer Asset Path** | Sets the folder where new layer info assets are created. When enabled, **Auto-Fill Target Layer Assets** reuses matching assets from this folder. |
| **Layers** | Displays any layers that are part of your Landscape Material. If you assigned a Material, you can click **Auto-Fill Target Layer Assets** to create a layer info asset for each Material layer for painting. |
| **Location** | Sets the location in the world where the Landscape is created. |
| **Rotation** | Sets the rotation of the Landscape in the world. |
| **Scale** | Sets the scale of the Landscape in the world. |
| **Section Size** | Landscapes use Section Size for LOD and Culling. Landscapes with smaller sections can have more optimized LODs but at a higher CPU cost. Larger sections have fewer components and are less costly on the CPU. If you want to have a large Landscape, you will need to use a larger section size, since using a smaller section size and then scaling the Landscape will increase the cost on the CPU. |
| **Sections Per Component** | Sets the number of sections in a single landscape component. The number of sections and the section size determine the size of each landscape component. A component is the base unit of rendering and culling. With a larger section size, you get the added benefit of reduced CPU calculation time. However, you might run into issues with the Landscape rendering too many vertices at once. This could be especially prevalent when using very large areas of Landscape. These issues could be even worse on mobile devices because of the limited amount of draw calls you can have due to hardware limitations. |
| **Number of Components** | Sets the size of your landscape along with Section Size. This value is capped at 32 x 32 since each component has a CPU cost associated with it. Going over this cap could result in performance issues with the Landscape. |
| **Overall Resolution** | The number of vertices your Landscape is using. |
| **Total Components** | The total number of components that will be created for your Landscape. |
| **Fill World** | Makes your Landscape as big as possible. |
| **Create** | Creates your Landscape in the world using the settings you specified. |

If your level uses World Partition, such as a level created with the Open World template, the New Landscape section also includes two additional properties:

![Image](https://dev.epicgames.com/community/api/documentation/image/3d39d401-8e46-4e4d-9ab9-1d37f8914069)

| World Partition Grid Size | The number of Landscape Streaming Proxies per Landscape component along the X and Y axis. |
| --- | --- |
| World Partition Region Size | The number of Landscape components per World Partition Region on each axis. |

For the example below, we are going to leave all of the Landscape settings at their default values that are listed below.

| Property Name | Value |
| --- | --- |
| **Section Size** | 63 x 63 Quads |
| **Sections Per Component** | 1 x 1 Section |
| **Number of Components** | 8 x 8 |
| **Overall Resolution** | 505 x 505 |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Be careful when choosing <strong>Section Size</strong>&nbsp;and <b>Number of Components</b>. As the number of components increases, build times and performance can be dramatically affected. 63x63 quads per section is generally recommended as it gives good performance and size.&nbsp;For a list of recommended Landscape sizes, see <a data-document-id=\"3224713\" href=\"https://dev.epicgames.com/documentation/unreal-engine/landscape-technical-guide-in-unreal-engine?application_version=5.8\">Landscape Technical Guide</a>.",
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

When completed, you should have something that looks like this in your **New Landscape** properties box.

![New Landscape settings](https://dev.epicgames.com/community/api/documentation/image/f515e12c-56a5-4abd-925a-07d25f115569)

In the main viewport, there should be a preview of the new Landscape you are setting up which should look like the following:

![Image](https://dev.epicgames.com/community/api/documentation/image/b30bd164-c9ee-48ec-b54b-e20c900df442)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can move, rotate, and scale Landscape Actors like any other Actor.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "video",
      "video_id": "1_kiad0c41",
      "provider": "kaltura",
      "caption": "",
      "autoplay": false,
      "loop": false,
      "width": null,
      "video": {
        "height": 1080,
        "width": 1920,
        "identifier": "1_kiad0c41"
      },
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

You can assign a Material to your Landscape when you create it. To do so, select an appropriate Material in the **Content Browser**, and then assign it in the **New Landscape** section, next to **Material**, by clicking the Assign arrow icon. For more information about Landscape Materials, see [Landscape Material Layer Blending](https://dev.epicgames.com/documentation/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.8).

![Image](https://dev.epicgames.com/community/api/documentation/image/3da5ead5-7145-4704-8823-ce64e1d44a68)

When you are ready to create your new Landscape, click the **Create** button in the lower-right corner of the Landscape tool panel. The Landscape will appear in the viewport as a flat plane.

If you assigned a Material to it, it will appear with the Material applied. If not, it uses the **Default Landscape Material** set in Project Settings, or the Level Editor’s default Material if none is set. A layered Landscape Material may look black, or dark and reflective, until you create layer info objects and paint a base layer in **Paint** mode.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If the Landscape is large or complex, it may take a few seconds for it to appear.",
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

Once you have pressed the **Create** button, you should have something that looks similar to the following.

![The final Landscape Actor](https://dev.epicgames.com/community/api/documentation/image/baeafbcc-44ac-4b8f-9e7c-3c68148173d6)

With your new Landscape created, you can now start to [Sculpt](https://dev.epicgames.com/documentation/unreal-engine/landscape-sculpt-mode-in-unreal-engine?application_version=5.8) or [Paint](https://dev.epicgames.com/documentation/unreal-engine/landscape-paint-mode-in-unreal-engine?application_version=5.8) the Landscape to your liking.
