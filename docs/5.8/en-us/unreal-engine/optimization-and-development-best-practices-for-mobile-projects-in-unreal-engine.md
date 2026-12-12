# Rendering Optimization for Mobile

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/optimization-and-development-best-practices-for-mobile-projects-in-unreal-engine

> Application Version: 5.8

This page provides guidelines and best practices for how to optimize mobile performance while getting the best possible fidelity from Mobile HDR features. This includes:

- Information about what factors contribute to your performance budget on mobile devices
- Best-practices for packaging projects with Mobile HDR features enabled
- A walkthrough of the tools available to gauge performance bottlenecks within your **Unreal Engine** applications

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The following links contain helpful information for regarding general performance topics on Android:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "<a href=\"https://developer.android.com/topic/performance/vitals/launch-time\">App startup time</a>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<a href=\"https://developer.android.com/topic/performance/vitals/render\"></a><a href=\"https://developer.android.com/topic/performance/vitals/render\">Slow rendering</a>",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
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

## Knowing Your Performance Budget

The target device for your application has a finite amount of resources available, both for keeping objects in memory and processing them. When building your application, you must decide what to spend those resources on. You should familiarize yourself with your device's capabilities in terms of the speed, threads, and bandwidth for your CPU and GPU, as well as your device's memory, graphics memory, and available disk space.

You should also *benchmark* your device to understand how it will run and where it will encounter performance bottlenecks. You can benchmark a device by running a demanding application or tech demo on it, then observing its performance stats.

### Console Commands for Displaying Performance Stats

You can check performance stats using a series of **console commands**. To open the developer console on a mobile device, tap the display using four fingers at once. This will open an onscreen keyboard and a prompt where you can enter console commands.

![The console window displayed in a mobile application with the onscreen keyboard.](https://dev.epicgames.com/community/api/documentation/image/ca72bbfe-4fd5-4b89-a3b5-1e7938182e7f)

_The console window displayed in a mobile application._

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The console and the four-finger tap command are only available in Development builds. It is not available in Shipping or Testing.",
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

Within the console, you can enter commands to display debug information to the screen. The following table includes a list of commands that provide performance information:

| Command | Description |
| --- | --- |
| Stat GPU | Displays the amount of time in milliseconds used by the GPU for different processes. |
| Stat Unit | Displays the amount of time in milliseconds used by the CPU for different processes. Also displays the game thread, rendering thread, and GPU times. |
| Stat UnitGraph | Displays a graph showing CPU and GPU utilization over time. This can help identify spikes. |
| Stat TextureGroup | Displays the amount of memory used by different pools of textures. |

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more console commands you can use to analyze your application's performance on-device, refer to Stat Commands.",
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

## Common Performance Factors

Now that you know where to look for performance data on your device, this section will familiarize you with the factors that most often affect performance in Unreal Engine's mobile renderers. By understanding which of these elements is impacting your application and how, you can quickly identify and address problems using Unreal Engine's diagnostic tools.

### Normal Maps vs. High-Vertex Meshes

Unreal Engine's mobile renderers are efficient at rendering large numbers of vertices, whereas high-quality normal maps on mobile renderers can have issues with bit depth and have a greater performance cost than a high-polygon model.

On lower-end hardware, normal maps can greatly enhance the quality of reflections and lighting on the surface of a model. However, subtle shapes like body panels on a car can exceed the 8-bit deltas normally used for these maps, resulting in visible banding in the final render.

You can use 16-bit normal maps to compensate for this, but the pixel cost for 16-bit normals exceeds the vertex cost of a higher density mesh. 16-bit normals are uncompressed in the engine, which means they are also eight times the size of a regular normal map.

In the example below, we use high-density body panels with no normal maps. When targeting the Galaxy Tab S6, our body panels combine to about 500,000 vertices.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/f207d402-3718-4328-884a-3cc8b4b4ae80)

### Best Practices for High-Resolution Normal Maps

Baking high-resolution vertices into a normal map for a low-poly model can be a complex process, and many factors can reduce the quality of a normal map texture by the time it is inside the engine. There are many tool sets for baking normal maps, but we recommend **xNormal**. The process we use for xNormal is roughly as follows:

1. Bake the normal map in xNormal as an 8k TIFF with 4xAA.
2. Import the TIFF into photoshop, then downres it to a 1k texture.
3. Apply a Gaussian Blur with a value of .35px.
4. Convert the image from 16-bit to 8-bit.
5. Export the image to a 24-bit TGA.
6. Import the final normal map into Unreal.

To ensure the surface normals used in the baking process are the same as what is present in the engine, you should export the optimized normals from inside Unreal. Import the baking model into Unreal, choose to create its own normals, then export the baking model from Unreal to be baked in xNormal. This is an important step when creating high quality normal maps, as xNormal needs to be aware of the surface normals of the mesh to apply the offsets from the high resolution model.

Finally, there are two options that will reduce artifacts when rendering **static meshes**:

- Use Full Precision UVs
- Use High Precision Tangent Basis

Both of these settings are available in the **Static Mesh editor**, in the **Details** panel under the **LODs**.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/f6ffbc45-a2c5-4050-adaa-296f5e6c35aa)

### Draw Calls

Draw calls are lookups for assets, which happen every frame. The number of draw calls your application uses depends on the number of unique meshes in your scene, as well as the number of unique material IDs each mesh is using. Currently, a high number of draw calls are the biggest contributor to low graphical performance, and you should reduce them as much as possible.

As an example, a highly optimized car model might only have five or six separate meshes, and each one of those components might only have a single material.

A good target for draw calls in an optimized scene is roughly 700 on a Galaxy Tab S6, and less than 500 on lower-end hardware. In projects for HMI, which tend to use highly unique or complex materials, 100 draw calls would be a good target on a Galaxy Tab S6, while less than 50 would be preferable.

You can output your draw call count with the console command **Stat RHI**.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Keep in mind that draw call count will change based on whether you are in PIE or on device. |",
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

#### Reducing Mesh Count

The easiest way to reduce draw calls is to reduce the number of unique meshes in your world. You can do this by combining as many objects as possible into one mesh using a digital content creation (DCC) toolset, such as Maya, 3DSMax, or Blender, before importing them to Unreal.

#### Reducing Material ID Count

There are several possible options for reducing the number of unique materials on a mesh.

The simplest method is to use a program like **Substance Painter**, which integrates multiple materials into the same texture. This enables you to take advantage of a vast number of material types in a very simple Unreal material, which you can then use as the basis for **material instances** with simple texture inputs. This can also reduce material instruction counts, which further improves performance.

![Example of the using Matereial](https://dev.epicgames.com/community/api/documentation/image/eeac2247-e793-4fce-af21-173c725a1587)

_Click for full view_

The second method uses **masking** for a more procedural approach. Materials can denote certain characteristics of a surface, like color, roughness, or metallic qualities. Instead of using a separate material for different parts of a mesh, you can use masks to separate parts of a mesh's UVs and apply different settings to each section. You can create a basic mask using a black and white texture, but it is more efficient to use **vertex color**.

```json
{
  "type": "comparison_slider",
  "image_left_id": 25711329,
  "caption_left": "Final Render",
  "image_right_id": 25711330,
  "caption_right": "Vertex Color",
  "image_left": {
    "id": 25711329,
    "file_name": "image_4.png",
    "file_size": 1252277,
    "content_type": "image/png",
    "created_at": "2025-06-03T18:20:10.815+00:00",
    "height": 977,
    "width": 1220,
    "storage_key": "db0bd777-4915-4e2b-bc95-f86f62a51f36",
    "context": "documentation"
  },
  "image_right": {
    "id": 25711330,
    "file_name": "image_5.png",
    "file_size": 201857,
    "content_type": "image/png",
    "created_at": "2025-06-03T18:20:10.951+00:00",
    "height": 1060,
    "width": 1323,
    "storage_key": "18e7ae2b-8c3a-4615-b8a7-c0178fa96ad4",
    "context": "documentation"
  },
  "image_left_storage_key": "db0bd777-4915-4e2b-bc95-f86f62a51f36",
  "image_right_storage_key": "18e7ae2b-8c3a-4615-b8a7-c0178fa96ad4",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In the example below, vertex colors are used to define different material types, and the material defines parameters which can influence the look of those pieces individually. Vertex color masking is more efficient and creates a sharper separation, as it does not rely on texture resolution.

![Vertex color material](https://dev.epicgames.com/community/api/documentation/image/730228dd-1fb5-4acd-b2e6-c44769cf59ce)

_A material using vertex colors to separate different material types._

### Materials

**Material complexity** can increase the pixel cost of a render. The more instructions there are for each pixel, the more time the render needs to spend calculating its final value. Opaque materials are the least expensive, but can differ greatly based on the shading model or the base shader code.

You can find a readout on the instruction count of a material in the **Stats** window inside the **Material Editor**.

![The stats window in the Material Editor](https://dev.epicgames.com/community/api/documentation/image/cedf02b4-2d86-4e95-a795-836e42710008)

_The Stats window displaying instruction count. Click for full view._

The instruction count will also increase depending on the number of math functions there are in a material. The more nodes there are, the more expensive the material will be to render. Some specific operations also have a higher cost. Try to limit the instruction count when building more complex materials.

**Translucent** and **transparent** materials are some of the most expensive material types. Individual layers of translucency have an expensive per-pixel cost, and when multiple layers of transparency are stacked and rendered, there is a much greater cost. This is known as **overdraw**.

Headlights and taillights for vehicles are examples of problem areas with transparency. In many cases, we use hand-painted texture maps instead to reduce material complexity. Complex shapes and depth can be illustrated well, even with a flat texture.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/cd30fba1-c2ec-4b3d-8599-3de2453535f5)

### Optimizing Texture Resolution

High-resolution textures require a lot of space, both to store on a device and in a device's texture memory, and larger textures require more pixels to render and process. While they can increase fidelity, there are diminishing returns to texture size given your device's screen resolution and the viewing angle of the texture. It is important to use the smallest texture possible to obtain the desired level of fidelity.

To determine your texture needs, first you need to finalize the **camera location** and the **field of view (FOV)** from which you will view your model. This will help determine the screen space of all the meshes and materials.

Once a camera location is determined, you can use a special debug texture to determine the texture resolution to use for the various materials. This texture uses the behavior of **mipmaps** to determine what resolution is necessary for different components, applying different colors in each mipmap. This makes it easy to identify which mip the material is using, and what texture resolution should be used.

Plug the included texture into the Emissive channel of an unlit material, then apply that material to your mesh. When viewing the mesh from the proper camera distance, the color coding will indicate which mip level the engine is using to render. The highest level observed should be the native texture size of your Normal and Ambient Occlusion maps.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/f815d1f4-3024-47bd-a383-816550cbe2f5)

## Package Size and Boot Time

When packaging an application and its assets, there is a tradeoff between package size on disk and runtime bootup performance.

When **ZLib compression** is enabled, the package size of your application will be smaller. However, this requires more CPU time loading the application, which can slow down bootup speed. For optimal boot time, you can disable compression.

![Zlib compression settings in Project Settings / Packaging](https://dev.epicgames.com/community/api/documentation/image/a0921a0e-dbf4-4522-ae0f-25ea53d3c744)

_You can find Zlib compression settings in Project Settings > Packaging. Click for full view._

### Recommended Streaming Settings

The following streaming settings are recommended in `DefaultEngine.ini`. These provide extra time at the start of an application for asynchronous loading of assets, which can improve startup time.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[/Script/Engine.StreamingSettings]\n\ts.PriorityAsyncLoadingExtraTime=275.0\n\ts.LevelStreamingActorsUpdateTimeLimit=250.0\n\ts.PriorityLevelStreamingActorsUpdateExtraTime=250.0",
  "lines_of_code": 4,
  "id": 51826,
  "url_signature": "eyJzbmlwcGV0X2lkIjo1MTgyNiwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM3OjUwKzAwOjAwIn0=--4cc77df987b8dd67b3bacb54b2704c63112d07684ce58caa43c61dfb173213bf",
  "settings": {
    "is_hidden": false
  }
}
```

### Recommended Packaging Settings

The following packaging settings are recommended in `DefaultEngine.ini`. These settings reduce the amount of compression being utilized when packaging assets, as uncompressed .pak files load significantly faster than ZLib compressed files on startup.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[/Script/UnrealEd.ProjectPackagingSettings]\n\tbCompressed=False\n\tBuildConfiguration=PPBC_Development\n\tbShareMaterialShaderCode=True\n\tbSharedMaterialNativeLibraries=True\n\tbSkipEditorContent=True",
  "lines_of_code": 6,
  "id": 51827,
  "url_signature": "eyJzbmlwcGV0X2lkIjo1MTgyNywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjM3OjUwKzAwOjAwIn0=--27674ecc4ee608af4cd135d9999dd979af9700f289457f163df7bdaa2f59936e",
  "settings": {
    "is_hidden": false
  }
}
```

## Analyzing Package Size on Disk

Unreal Engine features several useful tools that can provide insight into the data footprint of assets.

### Size Map

The **Size Map** reads and compares the relative memory consumption of assets in the editor. To use it, you must enable the **AssetManagerEditor** plugin. After that, you can access it by right-clicking on a folder in the Content Browser and selecting **Size Map** from the context menu.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/98875742-a344-4d25-bafa-ec1625b6da8c)

The Size Map displays a window with icons representing the amount of memory that folders and files consume. The larger the icon, the more space a file consumes.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/fcb7b3c0-2749-441f-b095-46bb3eb7e020)

For more information about using the Size Map, refer to [Cooking and Chunking](https://dev.epicgames.com/documentation/unreal-engine/cooking-content-and-creating-chunks-in-unreal-engine?application_version=5.5).

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Size Map reads the footprint of assets as they are used within the editor. After you package your project, memory consumption will be different. This is due to the different types of compression which happen during the cook process. As a rule of thumb, the size map will represent the largest possible size that an asset could take up.",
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

### Statistics

The **Statistics** tool offers more detailed information about asset usage within a **level**. You can locate it in the **Window** drop-down menu.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/7aaa19ef-d307-4a75-8839-0de8a120d5d6)

The Statistics window breaks down the number of assets in your level files, and can display either all levels or only specific levels. **Primitive Stats** lists information about the number of triangles, memory consumption, and count.

![The statistics window](https://dev.epicgames.com/community/api/documentation/image/82ad474d-dac6-40d4-9757-8f93b83c3d92)

_The Statistics Window displaying Primitive Stats._

Other data displayed in this list includes texture usage and static mesh lighting information. The Statistics window's list mode can quickly illustrate which assets are consuming the most memory. The **Cooker Stats** data is also extremely useful as it lists all the assets which were cooked in the last package process.

### Memory Reports

While the Statistics and Size Map tools show you the data footprint of your files inside the Unreal Editor, the console command `Memreport -full` can be used from an installation of your application launched on a target device. This provides a detailed and accurate look at your files' size as they will exist with your device's compression settings.

Once the app is built in Development configuration and loaded to the device, you can pull up the console window and enter the command. This memory snapshot is saved within the project's directory, on the device. The directory will usually be `Game/[YourApp]/[YourApp]/Saved/Profiling/Memreports/`, but this can vary.

The `.memreport` file is a text file which can be read in most text editors. The beginning of the text includes some information about the allocated memory and pool sizes, while the bulk of the text shows a record of what levels were loaded, RHI stats, render targets, scene information, and more. All of this information is valuable as it represents the actual data which made it through the cooking and packaging process.

If you search for the term **Listing all textures**, you will find a list of every texture in your application, along with detailed information about the texture type, group, size, and memory footprint. The list is sorted by memory size, with larger textures presented first. This is a quick and easy way to spot what textures are consuming the most memory.

## Analyzing Boot Time

The factors that affect boot time include the following:

- The amount of time required to load and decompress initial assets
- The overall size of your application
- Any plugins that need to be activated in your user's installation
- The amount of string data that needs to be parsed
- Any memory allocation or fragmentation on the user's device

There are several different tools available to analyze your application's boot time, but **Unreal Insights** is the most recommended, as it can profile performance data remotely from a target device. For full information about this toolset, refer to the [Unreal Insights section](https://dev.epicgames.com/documentation/unreal-engine/unreal-insights-in-unreal-engine?application_version=5.8).

For an example of how to use Unreal Insights in an Android application, refer to Unreal Insights on Android Devices.
