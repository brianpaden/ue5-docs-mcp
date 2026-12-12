# Heterogeneous Volumes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/heterogeneous-volumes-in-unreal-engine

> Application Version: 5.8

The Heterogeneous Volume actor is used to render volume-domain materials that sample [Sparse Volume Textures](https://dev.epicgames.com/documentation/unreal-engine/sparse-volume-textures-in-unreal-engine?application_version=5.8). This actor supports rendering volumes in real-time and with the [Path Tracer](https://dev.epicgames.com/documentation/unreal-engine/path-tracer-in-unreal-engine?application_version=5.8). Heterogeneous Volume actors can render static or animated sparse volume texture materials.

[Video: V_nLswiz](https://dev.epicgames.com/community/api/cms/videos/V_nLswiz/embed.html)

*Left, static single-volume SVT; Right, an animated SVT.*

## Working with Heterogeneous Volume Actors

Use the following workflow to get using Heterogeneous Volumes in your project:

- [Import a VDB to create a Sparse Volume Texture asset in Unreal Engine.](https://dev.epicgames.com/documentation/unreal-engine/heterogeneous-volumes-in-unreal-engine?application_version=5.8)
- [Set up a Volume-domain material that samples an SVT asset.](https://dev.epicgames.com/documentation/unreal-engine/heterogeneous-volumes-in-unreal-engine?application_version=5.8)
- [Add a Heterogeneous Volume Actor to the scene and assign an SVT material to it.](https://dev.epicgames.com/documentation/unreal-engine/heterogeneous-volumes-in-unreal-engine?application_version=5.8)

### Importing VDB Files

To get started, you must have a [VDB (or Voxel Data Base)](https://en.wikipedia.org/wiki/OpenVDB#What_does_VDB_stand_for) file to import into the **Content Browser**.

To import a VDB file, follow these steps:

- Drag and drop the VDB directly into the Content Browser.
- Use the **Import** button in the Content Browser.

VDBs have their own import window for importing **static** and **animated** VDB files.

![VDB Import Options](https://dev.epicgames.com/community/api/documentation/image/5d39ea56-08f5-4c5e-b112-3d082bde63b7)

You have the option of importing a static or animated VDB file. Static VDBs only include the single file and its stored volume data whereas Animated VDBs are a set of individual files sequentially numbered. Animated VDBs only need to import any one of the sequentially numbered VDB files to import the animated VDB in its entirety.

VDBs can include different attributes stored with their data. These can be split between Attributes A and Attribute B. The general recommendation is to split the incoming data across two sampling attributes where the first attribute data is imported as 8-bit unorm and the second attribute data is 16-bit float.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For projects at Epic Games, we prefer to push density as an 8-bit unorm and pass all other data through the 16-bit float attribute list during import.",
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

Imported transforms are applied automatically with a heterogeneous volume. If the transforms were authored with the pivot being at the origin, which is usually one of the corners of the volume, you can check the box for Pivot at Centroid to move the pivot to the center of the volume. However, be aware that forcing the pivot to the volume’s center may end up breaking transforms.

For more information specific to importing and using sparse volume textures, see [Sparse Volume Textures](https://dev.epicgames.com/documentation/unreal-engine/sparse-volume-textures-in-unreal-engine?application_version=5.8).

### Setting up a SVT Material

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For detailed information about setting up a material with an SVT and using it within a material, see <a data-document-id=\"4987061\" href=\"https://dev.epicgames.com/documentation/unreal-engine/sparse-volume-textures-in-unreal-engine?application_version=5.8\">Sparse Volume Textures</a>.",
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

Heterogeneous Volumes require a volume-based material that samples an sparse volume texture. These materials use the **Sparse Volume Texture Sample** node to sample an SVT, which you can use in conjunction with Heterogeneous Volumes, Volumetric Fog, and Volumetric Clouds, or any volume-based material.

Unreal Engine includes an empty sample SVT material already set up that you can apply your SVT asset to. You can find it in the Content Browser under **Engine > Engine Materials** named **SparseVolumeMaterial**. Make a copy of this material and create an instance of it.

Once you open the material instance, override the **SparseVolumeTexture** parameter and apply your own imported SVT asset to the assignment slot.

![Material Instance Editor SVT assignment slot.](https://dev.epicgames.com/community/api/documentation/image/93f423ec-35b6-4fb9-8112-d2bf36c64a5e)

### Setting Up a Heterogeneous Volume

To set up a heterogeneous volume, follow these steps:

1. Using the **Place Actors** panel, search for and add a **Heterogeneous Volume** actor to the scene.
2. With the actor selected, use the **Details** panel to assign an SVT material to the actor.
3. [Optional] If you imported an animated VDB, you'll want to check the boxes for **Playing** and **Looping** under the **Animation** section.

## Heterogeneous Volume Actor Properties

Heterogeneous Volume actors have the following properties:

![Heterogeneous Volume Actor Properties](https://dev.epicgames.com/community/api/documentation/image/5835b972-617b-42bc-ba7f-750cf185efca)

| Properties | Description |
| --- | --- |
| Materials |   |
| **Element [N]** | Material assignment slot for a Volume-based material that samples from a sparse volume texture. |
| Volume |   |
| **Volume Resolution** | The resolution of the volume is automatically determined and cannot be modified when rendering with an SVT. |
| **Pivot at Centroid** | Moves the pivot to the center of the volume. Note that transforms were authored with the pivot being at the origin, which is usually one of the corners of the volume, depending on how it was authored. Forcing the pivot to the volume center may break transforms. |
| Animation |   |
| **Frame** | Displays the current frame of the SVT being rendered. When the **Playing** checkbox is not set, you can specify a particular frame of an animated SVT. |
| **Frame Rate** | The speed at which the frames should be played. |
| **Start Frame** | Which frame the animated SVT should start with. This is bound by the available range of the imported SVT. |
| **End Frame** | Which frame the animated SVT should end with. This is bound by the available range of the imported SVT. |
| **Playing** | When enabled, this plays through the animated SVT once. |
| **Looping** | When enabled, this repeats the animated SVT from the beginning again from the start frame to the end frame. |
| **Frame Transform** | The transform stored with the current frame of the sparse volume texture. It updates automatically as the animation plays. |
| Sparse Volume Texture Streaming |   |
| **Issue Blocking Requests** | The streaming system is notified to block when updating per-frame sparse volume texture data. This is not recommended for real-time playback but can be useful for cinematic rendering when the streaming system would otherwise page in higher MIP levels to maintain real-time frame rate. |
| **Streaming Mip Bias** | Set the texture level of the SVT being rendered. Lower values equate to higher density and quality of the volume. Higher values have less density and quality. |
| Lighting |   |
| **Step Factor** | This factor adjusts the step-size of the ray marching integrator to occur at a multiple of the volume resolution. By increasing this factor, the marcher takes longer steps and sacrifices quality for performance. |
| **Shadow Step Factor** | This factor adjusts the step-size of shadow calculations of the ray marcher. By increasing this factor, the marcher takes longer steps and sacrifices quality for performance. |
| **Shadow Bias Factor** | This factor adjusts the initial voxel bias applied when calculating shadows. Increasing this factor reduces self-shadowing but may introduce light leaking. |
| **Lighting Downsample Factor** | This factor adjusts the volume resolution of an internal lighting cache. Increasing the factor effectively lowers the operating resolution, decreasing system memory and increasing performance. This has the effect of lowering quality. While the SVT is natively sparse, the internal lighting cache is currently dense. The internal lighting cache will currently not allocate a volume resolution of greater than 1024 x 1024 x512 voxels. |

### Animation

The **Animation** properties provide custom rules for playback. By default, the **Start Frame** and **End Frame** properties are bound to the available range of the imported SVT but can be trimmed to play only part of the SVT's animation. Playback is expected to occur at a "cinematic" rate of 24 frames-per-second but can be adjusted as needed.

The SVT interactively plays in the scene when the **Playing** checkbox is set, and continuously repeats when the **Looping** checkbox is set. When the Playing checkbox is left unchecked, you can left-mouse click the **Frame** text field and drag left or right to scrub through playback of the SVT's available frames.

### Lighting

The deferred rendering model uses ray marching when rendering high-quality volumetric assets with the Heterogeneous Volume actor. Each adjustable Factor property is relative to the **Volume Resolution** property. The resolution of the imported SVT has a direct correlation to runtime performance.

### Blueprints

In Blueprints, you can use the **Play** and **Set Playing** nodes to trigger animation data start and stop.

## Using Heterogeneous Volumes with Path Tracer

You can create heterogeneous volumes with the Niagara Fluids plugin or instancing a Heterogeneous Volume actor in your scenes. These volumes begin rendering when the path tracer is enabled.

![Niagara Fluid rendered with the path tracer.](https://dev.epicgames.com/community/api/documentation/image/1d7bdfe4-3989-45e2-93b0-157bb299b26d)

*Example of a Niagara Fluid heterogeneous volume rendered with the path tracer.*

To render heterogeneous volumes with the path tracer, enable the following:

- **Project Settings** Set the Default RHI to **DirectX 12**. Enable **Heterogeneous Volumes** (on by default). Enable **Support Hardware Ray Tracing**. Enable **Path Tracing**
- **Plugins** [Optional] Niagara Fluids

For a complete list of specifications, see [Path Tracer](https://dev.epicgames.com/documentation/unreal-engine/path-tracer-in-unreal-engine?application_version=5.8).

### Heterogeneous Volumes with Niagara Fluids

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Niagara Fluids plugin must be enabled to use this feature. For more information, see <a data-document-id=\"3226914\" href=\"https://dev.epicgames.com/documentation/unreal-engine/niagara-fluids-in-unreal-engine?application_version=5.8\">Niagara Fluids</a>.",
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

To render with [Niagara Fluids](https://dev.epicgames.com/documentation/unreal-engine/niagara-fluids-in-unreal-engine?application_version=5.8), follow these steps:

1. Create a new Niagara Fluid in the Content Browser.
2. In the Niagara picker window, select **New system from a template or behavior example** and click **Next**.
3. Choose one of the examples from the **3D Gas** list in the window.
4. Double-click the Niagara Fluid asset to open the Niagara Editor.
5. Select the Niagara Fluid system node in the graph.
6. In the **Details** panel, set the following: **Loop Behavior** to **Infinite**. **Loop Duration** should be shorter than 5 seconds.
7. Compile and save the Niagara Fluid asset.
8. Place the Niagara Fluid in your scene.

### Heterogeneous Volumes with Sparse Volume Textures

To render with [Sparse Volume Textures](https://dev.epicgames.com/documentation/unreal-engine/sparse-volume-textures-in-unreal-engine?application_version=5.8), follow these steps:

1. Import a VDB file and set up a sparse volume texture material to display it.
2. In the Level editor, use the **Place Actors** panel to add a **Heterogeneous Volume** actor to the scene.
3. Assign the sparse volume texture material to its material slot.

### Useful Console Variables

| Console Variable | Description | Default Value |
| --- | --- | --- |
| `r.HeterogeneousVolumes.IndirectLighting` | Enables indirect lighting for heterogeneous volumes. This is disabled by default. | 0 |
| `r.HeterogeneousVolumes.OrthoGrid` | Enables the world-space voxel grid. | 1 |
| `r.HeterogeneousVolumes.OrthoGrid.MaxBottomLevelMemoryInMegabytes` | Determines the memory limit (in megabytes) for each bottom-level voxel grid used for voxelization (emission, extinction, and albedo). The recommended cinematic default is 512. | 128 |
| `r.HeterogeneousVolumes.OrthoGrid.ShadingRate` | Determines the active shading rate of the world-space voxel grid, where the value roughly corresponds to pixel width. Lower shading rates creates a higher quality tessellation, but requires more memory. The recommended cinematic default is 1. | 4 |
| `r.HeterogeneousVolumes.FrustumGrid` | Enables the frustum-aligned voxel grid. | 1 |
| `r.HeterogeneousVolumes.FrustumGrid.MaxBottomLevelMemoryInMegabytes` | Determines the memory limit (in megabytes) for each bottom-level voxel grid used for voxelization (emission, extinction, and albedo). The recommended cinematic default is 512. | 128 |
| `r.HeterogeneousVolumes.FrustumGrid.ShadingRate` | Determines the active shading rate of the frustum-aligned voxel grid, where the value roughly corresponds to pixel width. Lower shading rates create a higher quality tessellation, but requires more memory. The recommended cinematic default is 1. | 4 |
| `r.HeterogeneousVolumes.FrustumGrid.DepthSliceCount` | Determines the number of depth slices of the frustum-aligned voxel grid when rendered with a shading rate of 1. Rendering with a shading rate of 2 corresponds to emitting a Depth Slice Count of 256. The recommended cinematic default is 512 or 1024. | 512 |
| `r.HeterogeneousVolumes.Tessellation.FarPlaneAutoTransition` | Truncates the far-plane of the frustum-aligned grid when the voxel size of the frustum-aligned voxel grid corresponds to the voxel size of the world-space voxel grid. | 1 |
| Scalability Variables |   |   |
| `r.HeterogeneousVolumes.DownsampleFactor` | This downsamples the rendered viewport. | 1.0 |
| `r.HeterogeneousVolumes.MaxStepCount` | The maximum ray-marching step count used to render heterogeneous volumes. | 512 |
| `r.HeterogeneousVolumes.Shadows.Resolution` | Sets the resolution when building the volumetric shadow map. | 512 |
| `r.Translucency.HeterogeneousVolumes.Type` | Sets the shadow map used to composite heterogeneous volumes with translucency when **Composite with Translucency** is enabled in the project settings. 0 uses an adaptive volumetric shadow map (AVSM). 1 uses a Beer shadow map, which is the default. The Cinematic effects quality level switches to 0. | 1 |

## Heterogeneous Volumes Project Settings

These settings turn the heterogeneous volume renderer on or off for the whole project and control how volumes interact with the rest of the scene.

Heterogeneous Volume actors have the following project settings. These are found under the **Engine > Rendering** section in the **Heterogeneous Volumes** category.

| Property | Description |
| --- | --- |
| **Heterogeneous Volumes** | Enable rendering with heterogeneous volumes subsystem. |
| **Shadow Casting** | Enable heterogeneous volumes to cast shadows onto the environment. |
| **Composite with Translucency** | Enable compositing with heterogeneous volumes when rendering translucency. Changing this setting requires an editor restart. |

## Additional Notes

**Real-time:**

- **Rendering in Real-Time vs Path Tracer** More complete support for rendering volumes is now available in the Path Tracer, which can accurately simulate global illumination.
- **Cast Shadows on the environment** This feature is experimental. You can enable heterogeneous volume shadow casting in the project settings.

**Path Tracer:**

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This feature is experimental.",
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

- **Blocky or blurry heterogeneous volumes** The default shading rate for heterogeneous volume rendering is 4, to support interactive path tracing. Lowering the shading rate to 1 removes perceptible artifacts, but requires increased memory to correctly render. The recommended cinematic default shading rate is 1, and the recommended default memory limit is 512. We recommend setting these in the [Movie Render Queue](https://dev.epicgames.com/documentation/unreal-engine/movie-render-pipeline-in-unreal-engine?application_version=5.8) settings when rendering.
- **Missing voxels in renders** Lowering the shading rate of the world-space and frustum-aligned voxel grids may attempt to allocate more bottom-level voxels than allowed by the imposed memory limit. In these instances, voxels will not be allocated and portions of the volume will be missing. At this time, you must use more bottom-level memory or raise the shading rate.
- **Overlapping heterogeneous volumes appear blocky** Bottom-level voxel data in the world-space voxel grid is aggregated if the region is determined to be homogeneous. Homogeneous detection is performed within the confines of a single volume and may be improperly aggregated in the presence of overlapping volumes within the same region. You can prevent aggregation by setting `r.HeterogeneousVolumes.Tessellation.BottomLevelGrid.HomogeneousAggregation` to `0` to disable it.
- **Screen door effect with Niagara Fluid** Niagara systems only trigger path tracing invalidation events when the Niagara Editor is open. Having the editor open allows the animation to be viewed correctly in the path tracer. When the editor is closed, the path tracer continues to accumulate samples throughout the animation.
- **Screen door effect with Heterogeneous Volume actor** The Heterogeneous Volume actor does not currently trigger path tracing invalidation events. Uncheck the **Playing** property on the actor to suspend the animation.

### Indirect Lighting with Heterogeneous Volumes

You can enable support for indirect lighting with heterogeneous volumes with the console variable `r.HeterogeneousVolumes.IndirectLighting 1`. This feature is best used with high-end PCs and **Cinematic** scalability settings.

|   |   |
| --- | --- |
| ![No Indirect Lighting](https://dev.epicgames.com/community/api/documentation/image/cfe78ee5-debb-4565-a3c2-b70e5295f06f) | ![With Indirect Lighting](https://dev.epicgames.com/community/api/documentation/image/b12047b4-f9ec-4181-b0dd-e56ce7beb63a) |
| No Indirect Lighting | With Indirect Lighting |

## Additional Resources

- Niagara Fluids Plugin The Niagara Fluids plugin includes examples that can be used with heterogeneous volume rendering. Enable the plugin in your project and create a new Niagara system from the provided templates. For more information, see [Niagara Fluids](https://dev.epicgames.com/documentation/unreal-engine/niagara-fluids-in-unreal-engine?application_version=5.8)
- The VDB files used in the examples in this page are from JangaFX's free VDB set created with EmberGen. Download their free examples [here](https://jangafx.com/software/embergen/download/free-vdb-animations/).
