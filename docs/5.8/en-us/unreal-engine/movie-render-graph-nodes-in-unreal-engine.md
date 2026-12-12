# Movie Render Graph Nodes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/movie-render-graph-nodes-in-unreal-engine

> Application Version: 5.8

## Globals

Most nodes can be applied to the Globals chain, but some nodes can only be connected to the Globals chain. These settings can only be set **once per render job** and not per layer.

Most of these are present in the Movie Render Queue Preset in previous versions of Unreal Engine. For more information, see the [Cinematic Rendering Image Quality Settings in Unreal Engine](animating-characters-and-objects/Sequencer/movie-render-pipeline/RenderSettings) documentation.

Here you can reference a list of some of the Global Nodes you can use in the Movie Render Graph, and a description of the functionality:

| Node | Description |
| --- | --- |
| **Warm Up Settings** | The warm-up settings have been improved and streamlined by now only having to set one number and whether or not you would like to emulate motion blur. |
| **Global Game Overrides** | This matches the Game Overrides section in the Legacy MRQ UI. This node can be used to increase the rendering quality in various ways at render time in an effort to keep the editor fast to work in. If you are noticing differences between the editor viewport and MRQ renders consider disconnecting/disabling this node to troubleshoot. |
| **Global Output Settings** | The Output setting controls your output file's directory, frame rate, and output resolution. File name control is under the File Type node in Movie Render Graph. This node has a dedicated **Frame Range Variable Type** that can be set to use the **Sequence Default** or a **Custom** value. Thisnode has an **Adapt Resolution** property with the following options: **Disabled**: The output resolution does not change. **Automatic**: Modifies the output resolution to omit the pixels that are not part of the filmback. **Scale to Width**: Modifies the output resolution so that the render is the specified width. The height will be set based on the filmback. **Scale to Height**: Modifies the output resolution so that the render is the specified height. The width will be modified based on the filmback. The **Global Output Settings** node also has a **Timecode** category with the following properties: **Custom Timecode Start**: By default, Movie Render Queue will include whatever timecode data it receives from the Level Sequence being rendered. However, you can override it by selecting **Custom Timecode Start**. **Use DF Timecode if 29.97 fps**: **Drop-frame (DF)** timecode is only applicable when the frame rate is `29.97`. The system defaults to using it when the configuration uses `29.97`. However, if you disable this property, you can choose not use the DF timecode. |
| **Sampling Method** | Set your Temporal Sample count here. Temporal Samples can only be applied per render job. Spatial Samples can be applied per layer and are located in the Render Type node. A high Temporal Sample count is not needed during warm up, so the count only increases for the last 5 frames of warm up. The full Temporal Sample count will still be used outside of warm up. |
| **Camera Settings** | The Camera setting contains settings for the shutter timing and you can specify an overscan percentage to render extra pixels around the edges of your images. |
| **Debug Settings** | This node will allow you to capture Unreal Insights Traces right from Movie Render Queue as well as send the frames to Render Doc. |
| **Apply CVar Preset** | This node will allow you to apply a CVar Preset at render time. You can view a list of the applied presets in the node's **Details** panel. Additionally you can override an individual preset by right-clicking the preset from the list, and selecting the **Override with Set Console Variable Node** option. After selecting the option, a new **Set Console Variable** node will be added to the graph and connected to the **Apply Console Variable Preset** node. It is set to adjust the selected Console Variable and the value from the Preset asset. You can also expose each individual preset by right-clicking the Apply Console Variable Prest node in the graph, and toggling the checkbox adjacent to the specific preset. Additionally you can manually adjust Console Variables from the **Queue** window. |
| **Set CVar Value** | This node will allow you to set a console variable at render time. |
| **Command Line Encoder** | The Command Line Encoder can be used to create your own output format from third-party software, such as FFmpeg. This setting requires an encoder executable and settings to be enabled in your Project Settings. |
| **Execute Script** | The Execute Script is a node that allows you to select a predefined Python UClass that can override pre/post shot and job callbacks. This setting requires creating a specialized class derived from MovieGraphScriptBase. |
| **Set Start/End Console Commands** | You can use this node to add and remove Start and End Console Commands for a given render. |
| **Object IDs** | This node assigns unique IDs to specific objects, so that your render can exclude or include certain objects using that unique ID. |

## Render Layer Nodes

The existence of the **Render Layer node** in your chain will signal for the Movie Render Graph to render this chain. Otherwise, logic will just be executed. The Render Layer Node is useful in Subgraphs or pipeline tools to better control the outcome of your render.

![Render Layer node](https://dev.epicgames.com/community/api/documentation/image/d0ad5086-7b2d-49e0-8857-6213d280cc33)

Along with disconnecting the chain from the Outputs tab, you can disable a render in the chain by right-mouse-clicking over the node and selecting the **Disable** property from the context menu.

![Disable Render Layer node](https://dev.epicgames.com/community/api/documentation/image/440d28db-9af7-48ce-a346-898a99ddff2c)

## Per-Layer Nodes

The following nodes are usable per-layer when using the Movie Render Graph.

### Render Type Nodes

You can use the **Path Traced****,** **Deferred**, or **Panoramic Deferred** renderer nodes in the Movie Render Graph. You can define which render path you choose by connecting the correlating node in your chain. This can be chosen for each render layer. This means you can have one layer take the Deferred render path and one take the Path Traced render path in the same Render Graph.

![Graph showing Deferred and Path Traced Renderer nodes](https://dev.epicgames.com/community/api/documentation/image/aa26cb21-51c1-45e7-b104-efcf346a444d)

#### Deferred Renderer

In the **Deferred Renderer** node you will find many parameters that can override Editor settings at render time, as well as set properties that must apply to all Render Layers. Below is a list of the properties you can use with the Deferred Renderer node.

| Property |
| --- |
| **Spatial Sample Count** |
| **AntiAliasing Method** |
| **Disable Tone Curve** |
| **Allow OCIO** |
| **View Index Mode** |
| **Additional Post Process Materials** |
| **Render Show Flags** |
| **High Resolution Tiling** **Enable High Resolution Tiling**: Enables the feature. **Tile Count**: The number of tiles to divide the render into based on the Output Resolution on the Global Output Settings node. **Overlap Percentage**: The percentage overlap across each tile to reduce the potential for seam artifacts. **Allocate History Per Tile**: When enabled, this setting supports rendering features such as Auto-Exposure and Lumen. **Page to System Memory**: When enabled, data in GPU memory is mirrored to system memory. This has a performance cost but allows for much higher resolutions to be reached, especially if the user does not have a GPU with a lot of memory. |

#### Path Traced Renderer

In the **Path Traced Renderer** node you will find many parameters that can override Editor settings at render time. Below is a list of the properties you can use with the Path Traced Renderer node.

| Property |
| --- |
| **Spatial Sample Count** |
| **Denoiser** |
| **Disable Tone Curve** |
| **Allow OCIO** |
| **Additional Post Process Materials** |
| **Render Show Flags** |
| **Reference Motion Blur** |
| **High Resolution Tiling** **Enable High Resolution Tiling**: Enables the feature. **Tile Count**: The number of tiles to divide the render into based on the Output Resolution on the Global Output Settings node. **Overlap Percentage**: The percentage overlap across each tile to reduce the potential for seam artifacts. **Allocate History Per Tile**: When enabled, this setting supports rendering features such as Auto-Exposure and Lumen. **Page to System Memory**: When enabled, data in GPU memory is mirrored to system memory. This has a performance cost but allows for much higher resolutions to be reached, especially if the user does not have a GPU with a lot of memory. |

The Path Traced Renderer node also supports the Temporal Denoiser (also known as NFOR). When using the Path Traced Renderer node, the default option is still **Spatial** but you can toggle the Temporal Denoiser using the property in the node's **Details** panel. After enabling the Temporal Denoiser property you can then use the **Frame Count** property to set the number of frames to consider when performing temporal denoising. Higher frame counts will generally result in increased render time.

The Path Traced Renderer node also supports High Resolution Tiling.

#### Panoramic Deferred Renderer

The **Panoramic Deferred Renderer** node has the following settings:

- **Num Horizontal Steps**: The number of renders to divide the 360 degree view into horizontally. More renders will reduce distortion but have a performance cost.
- **Num Vertical Steps**: The number of renders to divide the 360 degree view into vertically. More renders will reduce distortion but have a performance cost.
- **Follow Camera Orientation**: When enabled, respect the pitch, yaw, and roll of the camera in the scene. When disabled, use only the location of the camera.
- **Allocate History Per Tile**: When enabled, this setting supports rendering features such as Auto-Exposure and Lumen.
- Page to System Memory: When enabled, data in GPU memory is mirrored to system memory. This has a performance cost but allows for much higher resolutions to be reached, especially if the user does not have a GPU with a lot of memory.

### Output File Type Nodes

In the Movie Render Graph, you can output using many file types. You can pick the file output type for each render chain.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/1dc07193-0178-47dd-ac23-029dd215468c)

The Movie Render Graph can use the **Output File Type** node to output the following file types.

- WAV (This can only be applied Globally.)
- PNG
- JPG
- BMP
- EXR
- EXR Multilayer (This can only be applied Globally. Produces image output with layers that can be loaded individually. Output is based on the [EXR 2.0 spec](https://openexr.com/en/latest/OpenEXRFileLayout.html).)

You can define **OpenColorIO (OCIO)** configurations and compression type where applicable. You can also define file naming in the **Output File Type** node's Details panel.

![Details panel for Output File Type node](https://dev.epicgames.com/community/api/documentation/image/175b4e9c-a242-414e-9ab6-a395a2d3da88)

You can also state the **File Name** here. The Movie Render Graph defaults to using the **{sequence\_name}.{layer\_name}.{frame\_number}** tokens. Tokens can be used to dictate frame name as well as folder name in the **Global Output Settings** node.

![File Name Format property](https://dev.epicgames.com/community/api/documentation/image/2aa87382-1309-4825-a7a5-a40290ff57ca)

If you clear the File Name Format property you can then select a different File Name Format from the drop-down menu.

![Select a different File Name Format](https://dev.epicgames.com/community/api/documentation/image/b3d85e59-bc9d-4b46-8b8a-8a7cdc75f68a)

Additionally, you can output **Apple ProRes Movie**, **Avid DNxHR Movie**, and **H.264 Movie** files using their respective **Output Type** nodes. These nodes are unique to other Output Type nodes, including an additional **Quality** property that you can use to set the options for each codec. You can select from the following Quality options.

**Apple ProRes Movie**

- Apple ProRes 422 Proxy
- Apple ProRes 422 LT (Default)
- Apple ProRes 422
- Apple ProRes 422 HQ
- Apple ProRes 4444
- Apple ProRes 4444 XQ

**Avid DNxHR Movie**

- DNxHR RGB 444 12-bit
- DNxHR HQX 10-bit
- DNxHR HQ 8-bit (Default)
- DNxHR SQ 8-bit
- DNxHR LB 8-bit

The **H.264 Movie** node has the following settings:

- **Encoding Rate Control**: Choose between **Variable Bit Rate** and **Quality**.
- **Average Bitrate in Mbps**: This setting only applies to **Variable Bit Rate** and specifies the average bitrate that the encoder targets when generating the movie. The bitrate is independent of resolution, so higher resolutions will need higher bitrates to maintain quality. Good starting values are 8 for **FHD (1920x1080)** and 45 for **UHD (3840x2160)**.
- **Constant Rate Factor**: This setting only applies to **Quality** and specifies a target of perceived quality on a quantization parameter range of 16-51, where lower numbers result in better quality. Constant Rate Factor will adjust the bitrate allocation over time based on the content. Values of 17-18 are generally considered lossless.

**Apple ProRes Movie** and **Avid DNxHR Movie** nodes embed timecode as specified in the **Global Output Settings** node.

**H.264 Movie** and **Apple ProRes Movie** nodes support embedded audio. If the content being rendered has audio, it will be included. Each **Output Type** node has an **Include Audio** checkbox which can be turned on or off to include or exclude the audio.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Both <strong>H.264 Movie</strong> and <strong>Avid DNxHR Movie</strong> nodes are only usable in Windows builds of Unreal Engine. <b>Apple ProRes Movie</b> nodes are available for Windows and Mac builds.",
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

### Collection Nodes

The Collections node allows you to gather and group different actors based on visibility attributes you would like to override in your level. Examples of this would be Background, Characters, Lights, and Foliage.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/1b118b1e-aced-4ab3-9852-94cf2263e506)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You will need to give each Collection node its own unique name. Otherwise, Collections of the same name later in the graph will override the original.",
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

#### Condition Groups

Collections have a notion of **Condition Groups**. These are groups where you define the conditions that populate the collection. There are several conditions to choose from to enable you to traverse the level to get the desired actors. The following are the types of conditions you can add to a condition group:

- **Actor**
- **Actor Tag Name**
- **Actor Name**
- **Actor Type**
- **Actor Layer**
- **Component Tag Name**
- **Component Type**
- **Editor Folder**
- **Sublevel**
- **Data Layer**
- **Is Spawnable**

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To add a Spawnable Actor to a condition group, you must use an Actor Name Condition, or by using the <strong>Is Spawnable</strong> property to include any Spawnable Actor in the scene for a given Shot.",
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

The following are some examples of wildcards used for the **String** data type inputs, such as **Actor Name**, **Actor Tag Name**, and **Component Tag Name**.

- `Foo*` would match `Foo`, `FooBar`, and `FooBaz`, but **not** `BarFoo`.
- `*Foo*` would match the above in addition to `BarFoo`.
- `Foo?Bar` would match `Foo.Bar` and `Foo_Bar`, but **not** `FooBar`.
- `Foo?` would match `Food`, but **not** `FooBar` or `BarFoo`.
- `Foo???` would match `FooBar` and `FooBaz`, but **not** `Foo` or `Food`.
- `?oo?` would match `Food`, but **not** `Foo`.
- `?Foo*` would match `AFooBar`, but **not** `FooBar`.

#### Condition Group Leveraging

You can add multiple conditions per group to create the membership. You can also leverage the conditions with and/or against each other. You can use **Add**, **Subtract**, and **And**.

| Condition |   |
| --- | --- |
| **ADD** | The Add condition will add the results of the conditions together. For example: actor name matches `CHAR_*` **Add** actor is in sublevel `FG_SUBLEVEL` This would include actors in any sublevel that matched `CHAR_*` and also any actor in the sublevel `FG_SUBLEVEL` regardless of its name. |
| **SUBTRACT** | The Subtract condition will subtract the condition groups from one another. For example: actor name matches `CHAR_*` **Subtract** actor is in sublevel `FG_SUBLEVEL` This would include actors in any sublevel that matched `CHAR_*` but remove any actor in the sublevel `FG_SUBLEVEL`. |
| **AND** | The And condition will check that both condition groups are met. For example: actor name matches `CHAR_*` **And** actor is in sublevel `FG_SUBLEVEL` If you had actors matching `CHAR_*` in other sublevels like `OTHER_SUBLEVEL` then they would not be included, and if other actors in `FG_SUBLEVEL` don't match `CHAR_*` then they too would not be included. So the results would be only where the conditions intersect. |

You can even leverage multiple condition groups.

![Use multiple condition groups](https://dev.epicgames.com/community/api/documentation/image/11fe1cd6-4664-4d66-8b13-c151f3c3cf55)

Additionally, you can have multiple complicated Condition Groups, and leverage those Groups either with or against each other.

![Multiple condition groups](https://dev.epicgames.com/community/api/documentation/image/08ad49c1-8f67-4729-886d-73a6ec036d13)

#### Condition Group Re-Ordering

If you hover over the left-hand side of a Condition Group or Condition Group Layer you will see ten dots show up in the UI and the mouse cursor icon will turn into a hand. You can then drag and drop to re-order the Condition Groups.

![Reorder Condition Groups](https://dev.epicgames.com/community/api/documentation/image/15d44b5a-6552-42de-9cb0-2457bf9bd7b9)

#### Component-Based Conditions

You can create conditions based on components in the following ways:

- Add an **Actor** condition, then right-click in the **Components** column to add one or more components for the condition to match. ![Setting a component to be matched by the Actor condition](https://dev.epicgames.com/community/api/documentation/image/76d7bdbf-0c2a-4d3f-8f21-e2ed8230aac8)
- Use a compound condition where one condition is **Component Type** with an **And** operator. The Only Match Component checkbox limits the results to match just the selected component. ![Using a component-based condition with an And operator](https://dev.epicgames.com/community/api/documentation/image/539ea65e-7eb6-43f3-b26f-df9614bccd1f)

#### In-Editor Collection Membership Display

The arrow icon at the top of the details panel will resolve the node and select the actor members in the Engine.

![Resolve conditions and select actors](https://dev.epicgames.com/community/api/documentation/image/08db8360-592c-48fd-b0fb-1e011e386328)

A single actor can be a member of multiple Condition Groups and Collections. The Graph does not limit any membership under the hood and needs to be managed manually.

#### Collection Availability

Collections must be defined in the same chain as the Modifier you want to use them in. If they are outside the chain, you will get an error when you select an unconnected Collection. Collections in Subgraphs are available in Parent Graphs as well.

![Collection availability](https://dev.epicgames.com/community/api/documentation/image/f24785ce-d9bb-4c22-b3ae-c6f5f263e0bb)

#### Spawnables

Due to the transient nature of Spawnables in the Engine, they have somewhat limited support in Movie Render Graph that will likely be improved in the future. In the Collection node, you will need to get the spawnable actors by using an applied Actor Tag.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "There is a current limitation on tagged components. Those will not be retained in the level when the actor re-spawns due to Blueprint reconstruction. To tag components, apply these render tags to the asset rather than the actor.",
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

### Modifier Nodes

Modifier nodes are used to control the visibility conditions of Collections. **As with Collections, it is highly recommended to give each Modifier a unique name.**

You set which Collection or Collections the Modifier node can control under the **Collections** section.

![Choose collections controlled by the modifier node](https://dev.epicgames.com/community/api/documentation/image/6b0e2726-5d09-46e4-a484-1d5852e6a56c)

Under the Visibility section, there are five attributes and a Material slot that you can control on the actors in the Collection.
These parameters coincide with the same parameters on the Actor. The SkyAtmosphere and HeightFog **Render in Main** parameters are equivalent to **Affect Indirect Lighting While Hidden**. The Movie Render Graph makes this connection for you under the hood. Below is a list of these properties and a description of their functionality.

![Settings in the Visibility section](https://dev.epicgames.com/community/api/documentation/image/251139af-cfff-4ff4-9a55-010f3714cb0f)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you do not see these attributes on a given actor type, that means those types are not supported yet.",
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

| Property | Description |
| --- | --- |
| **Is Hidden (Visible to Camera)** | Controls Collection actor membership visibility. |
| **Cast Shadows** | Controls whether the Collection actor membership will cast a shadow in the level. |
| **Cast Shadows While Hidden (Visible to Shadows)** | Controls the Collection actor membership's ability to still cast a shadow while not being visible to primary pixels. |
| **Affect Indirect Lighting While Hidden (Visible to Indirect)** | Controls whether the Collection actor membership is visible to the Lumen scene, both GI and Reflections, while not visible to primary pixels. |
| **Holdout** | Control whether the Collection actor membership will poke a black hole in the render layer's RGBA. |

#### Using a Modifier Node

Let's take a look at a visual example here in the Meerkat sample project. In the first shot we have the background (BG), an egg, and the meerkat.

![Meerkat and egg in a desert](https://dev.epicgames.com/community/api/documentation/image/ec038ec9-3bf4-4f30-ae11-acdb8e71b871)

If we toggle the **Visible** flag on the egg we see it disappear along with its shadow and reflections, as well as any sort of GI contribution to the scene.

![Hide the egg](https://dev.epicgames.com/community/api/documentation/image/4f0660ce-5e96-4471-a383-23f9886f5c7d)

If we enable **Hidden Shadow** on the egg we see the shadow come back.

![Reveal egg's shadow](https://dev.epicgames.com/community/api/documentation/image/f8fdb968-92d5-425e-b02a-cea833db5cb0)

Now if we enable the **Lumen Overview** we see that the egg is no longer in the Lumen scene, so it will not cast any reflections or GI.

![Enable Lumen Overview](https://dev.epicgames.com/community/api/documentation/image/6470f8fc-4013-48d9-b47e-5580231139a8)

If we enable **Affect Indirect Lighting While Hidden** and disable **Screen Traces**, we see the egg reappear in the Lumen Scene, along with GI occlusion and reflections in the viewport.

![Enable Indirect Lighting while hidden](https://dev.epicgames.com/community/api/documentation/image/74b1e37f-974a-435e-90e4-2013cb22257e)

Now if we turn the **Visibility** back on, disable **Affect Indirect Lighting While Hidden** and **Hidden Shadow**, and enable the **Holdout** parameter you will see the egg has completely blacked out and is not poking a hole in the render. The alpha of this will render black as well.

![Turn visibility back on](https://dev.epicgames.com/community/api/documentation/image/3c071f24-b2d2-4d2b-9d88-40f7fa285d88)

It will still cast a shadow, and looking at the Lumen Scene, we see that the egg is still in there and will cast proper GI and reflections.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f9abd07b-82c2-4ae5-858e-80a214a38443)

### Burn-In and UI Renderer Nodes

The Burn-In node allows for adding custom watermarks to your render, which would typically be timecode-related. You can choose whether the burn-in is applied to the final image, or rendered to a separate layer. A default BurnIn class is provided that covers the basics of JobName, Date, Level Name, Author, Changelist, and camera information.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f30cb66b-9682-4162-aad3-268ac84ab0a3)

**The UI Renderer** node includes UMG widgets within the scene in the rendered output and provides flexibility by allowing the UMG-based elements to be in a separate Render Layer or composited into the final image.

## Output

The output node is what sends the logic to the renderer. To create outputs you need to click on the plus icon in the **Members** tab under the **OUTPUTS** section.

If there is a Render Layer node in the chain plugged into an Output then that chain’s logic will be sent to the renderer. If there is no Render Layer node then the logic will be passed out of the Movie Render Graph, which is useful for pipeline tools and for use with Subgraphs. Outputs without a connection will do nothing.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/7a2d6eae-5246-44c2-98e2-f2970397e9f6)

## Conditional Nodes

There are some logic nodes that can apply to the Movie Render Graph to control the computing of branches.

### Branch Node

This node takes a True/False boolean as an input to let the Movie Render Graph which branch to compute.

For example, if you want to set up a single render layer but want to be able to choose whether it is rendered with the Pathtracer or the Deferred Path.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/327e3c8e-cee4-4745-b55a-203795bcc644)

### Select Node

This node takes an input to let Movie Render Graph know which branch to compute. You can select the desired data type for the input in the Details Panel of the Select node. If no option is stated the data will flow through the **Default** path.

See the image below for an example.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/564fb627-0680-415b-bef9-bf27fdd160fc)

## Variables and Exposed Properties

Most nodes in the Movie Render Graph provide the ability to expose some of the properties as pins. This will allow you to **promote** these properties up to be set at the base Movie Render Queue UI rather than being hardcoded inside the Movie Render Graph. If you are familiar with Blueprints, this works similarly.

This is incredibly powerful when working in a source-controlled environment. Rather than having to have a graph per shot, you can expose desired parameters to be set at the job level rather than hard coded into the graph.

For example, if you want to be able to set Temporal Sampling differently for each shot in a sequence without having to make a Movie Render Graph per show, you can right-click on the Sampling Method node and **expose** the **TemporalSampleCount** parameter to a pin on the node.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/c2f21ada-017d-4a43-b14b-e20f4ed5ad52)

Then you can **right-click** on the new exposed pin and select **Promote to Variable**.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/a604f75d-66b4-492a-ba03-5df8540ff7e9)

This will automatically create a variable of the correct data type– in this case, an Integer:

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/63f9f15b-3d7d-42c1-8194-955bc9d881fe)

This will now be available to be set on the job in your Queue.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/748b3704-5272-4fe7-a203-a23323a83068)

Or you can use the **Branch** conditional to pick which Render Layers you want to render without having to dive into the graph asset.

## Script Tags

All Nodes in an MRG Graph have a **Script Tags** property that you can use to tag and organize nodes in order to facilitate pipeline tools and use scripts that parse graphs to find particular nodes that may need to access or modify as part of their desired functionality.

## Remove Render Setting

This node can be connected in a parent graph to remove any node of type in the subgraph.

A use case is if a subgraph has a JPG node that you don't want in your parent graph. You can connect the Remove Render Setting node in the parent graph to get rid of the JPG node.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/6fdb0296-aa9c-456e-b4ae-f77b49df90f6)

## Set Metadata Attributes Node

You can use the **Set Metadata Attributes** Render Layer node to configure custom attributes that will be written as EXR Metadata when rendering to that Output Type. Metadata Attributes are key and value pairs that have EXR as their default prefix. You can use slashes to provide organizational structure for metadata.

File Name Format tokens can be used to provide dynamic metadata. Additionally you can use the **{** key to bring up the dropdown list that appears on the Output Type nodes.

This node is also scriptable and pipelines can automate metadata creation by adding nodes via Python, alleviating the need for custom tools to interject metadata after the EXR is written.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "EXR is the only Output Type capable of receiving metadata.  Other formats such as JPG, PNG, and TIF do not support metadata.",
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

## Subgraphs

**Subgraphs** were created to give greater flexibility to base graphs in a source-controlled environment. Subgraphs are independently source-controlled Movie Render Graph assets that can be loaded into other Parent Graphs and still apply the logic. Parameters and/or logic can then be added, appended, or overridden.

In this screenshot, we are taking the output of the out\_ENV render layer chain and creating a new Collection. Then splitting the **Bugs** out to their own render layer. This is an example of how an artist can make shot-level changes without having to check out and edit, or duplicate and edit, a sequence-level Movie Render Graph.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/611933c5-1ecd-4a4e-9ac7-d6e68a6f7abd)

## Graph Evaluation

You can see the results of the graph evaluation by pressing the Evaluate Graph button under the Active Render Settings tab.

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/8ba9a63c-c915-4043-8425-681d7251ec0e)

The Movie Render Graph is evaluated from the **Output** backward, or from right to left. The graph composes left-to-right, where nodes closest to the Output node 'win' or have the highest precedence

You can see this in action here by breaking a chain and re-evaluating, or by setting the default condition status one way or another on a Branch node:

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/9c07f371-2741-4760-a2b2-0ddf2ddbe3b7)

![ImageAltText](https://dev.epicgames.com/community/api/documentation/image/f8f0d73a-ca27-4088-888f-e60c69319e48)

## Supported Actor Types

Movie render graph supports all actor types in Render Layers. However there are a few actor types which require some additional considerations when using **Holdouts** and **Affect Indirect While Hidden**. Here you can reference the Actor types that require additional setup or considerations when using the Movie Render Graph:

| Actor Type | Support Level |
| --- | --- |
| **Translucent Actors** | Holdouts on Translucent Objects will have limitations when used with fog. |
| **Niagara**, **Fluid**, and other **Translucent FX** | When there are multiple HVs in the scene, holdouts can be applied to individual actors only when using the **Deferred Renderer**. When using the **Path Traced Renderer**, setting one HV in the scene to holdout will result in all HVs in the scene rendered as a holdout. |
