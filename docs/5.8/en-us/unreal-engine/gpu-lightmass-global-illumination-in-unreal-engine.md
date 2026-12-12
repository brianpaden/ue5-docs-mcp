# GPU Lightmass Global Illumination

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/gpu-lightmass-global-illumination-in-unreal-engine

> Application Version: 5.8

GPU Lightmass (GPULM) is a light-baking solution that precomputes complex light interactions from lights which have their mobility set to Stationary or Static, and stores that data in generated lightmap textures that are applied to scene geometry. This system of baking lighting into textures is similar to the CPU-based [Lightmass Global Illumination](https://dev.epicgames.com/documentation/unreal-engine/cpu-lightmass-global-illumination-in-unreal-engine?application_version=5.8) system. However, using the GPU to generate and build lighting data means that you can leverage the latest ray tracing capabilities with DirectX 12 (DX12) and Microsoft's DXR framework.

GPU Lightmass significantly reduces the time it takes to calculate, build, and generate lighting data for complex scenes, achieving speeds comparable to those of distributed builds using Swarm with the CPU-based Lightmass. Additionally, GPULM offers new workflows with interactivity that enables you to edit the scene, then recalculate and rebuild lighting on-the-fly. This workflow is not possible with the CPU-based Lightmass system.

## Enabling GPU Lightmass

Use the following steps to enable GPU Lightmass in your projects.

1. Open the **Plugins** tab from the **Edit > Plugins** menu. Under the **Built-In > Editor** category, locate and enable **GPU Lightmass**. ![Enable the GPU Lightmass plugin](https://dev.epicgames.com/community/api/documentation/image/319804bc-1612-4c7a-b1b2-110ee2386ea6)
2. Open the **Project Settings** window from the **Edit > Project Settings** menu: Under the **Engine > Rendering** category, enable the following: **Hardware Ray Tracing > Support Hardware Ray Tracing** ![Support hardware raytracing toggle](https://dev.epicgames.com/community/api/documentation/image/03097f8d-6a90-4b14-b537-91563784dd43) **Virtual Textures > Enable virtual texture support** **Virtual Textures > Enable virtual texture lightmaps** Under the **Platforms > Windows** category, set the following: **Targeted RHIs > Default RHI: DirectX 12**
3. **Restart** the editor for these changes to take effect.

### Additional Requirements for Setting Up GPU Lightmass

The following are additional suggestions to best work with GPU Lightmass in your projects.

#### Reducing GPU Timeout Detection and Recovery Crashes

Situations where you have a complex scene that puts the GPU under heavy load can cause a timeout delay (or TDR). This subsequently causes a crash to occur within Windows 10. This type of crash impacts not only Unreal Engine but anything on your machine using the GPU. You will typically see a message similar to the one below.

![GPU driver crash error message](https://dev.epicgames.com/community/api/documentation/image/9f63793f-06fa-4559-984e-8ac1f1e3179b)

It is possible to prevent, or reduce, occurrence of these types of crashes by extending the time it takes for the GPU to timeout, giving your GPU time to potentially recover without causing the Editor to close.

See the [Movie Render Queue](https://dev.epicgames.com/documentation/unreal-engine/rendering-high-quality-frames-with-movie-render-queue-in-unreal-engine?application_version=5.8) documentation for details on how to adjust the timeout delay and recovery settings within Windows 10.

#### Disabling Real-Time Ray Tracing Features

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Ray Tracing features require a Windows 10 development environment with DirectX 12 and a GPU that supports hardware ray tracing.\nFor additional information, see our <a data-document-id=\"4987128\" href=\"https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8\">Ray Tracing</a> features documentation for a full list of requirements.",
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

GPU Lightmass leverages Microsoft's DXR API for ray tracing, which requires DirectX 12. While ray tracing is required for GPU Lightmass to work, it does not require any additional ray-tracing features, including ray-traced shadows, ambient occlusion, and reflections.

Unless you explicitly want to use those ray tracing features along with baked lighting, it is best to disable all these features. If you require baked lighting with ray traced features, you can have a scene containing both static and dynamic lights. Use the following console command to disable ray tracing effects.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "r.RayTracing.ForceAllRayTracingEffects 0",
  "lines_of_code": 1,
  "id": 233690,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM2OTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjowODoyNyswMDowMCJ9--3b6a2b54f3420f605d03acfb1e3c8f204c0244bd0284261629caa9fa80aeeb5b",
  "settings": {
    "is_hidden": false
  }
}
```

Alternatively, you can set this in your project configuration file so that all ray tracing features are disabled when the project loads. Add the following lines to the project's **DefaultEngine.ini** configuration file located in your project's Config folder. Add these lines under the `[/Script/Engine.RendererSettings]` section:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[/Script/Engine.RendererSettings]\n\tr.RayTracing.ForceAllRayTracingEffects=0",
  "lines_of_code": 2,
  "id": 233691,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM2OTEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjowODoyNyswMDowMCJ9--14f921a55111d592f9e8f941a8658856c2205f67c90e1460e02f5c1419f65d51",
  "settings": {
    "is_hidden": false
  }
}
```

#### Configuring GPU Memory

GPU Lightmass requires that there be enough GPU memory available to account for its overhead. With that in mind, the following considerations affect the success of using GPULM to bake complex scenes.

- There must be enough GPU memory to store the entire scene in memory at the lowest level of detail (LOD) mesh, that is, the highest quality LOD mesh.
- The Virtual Texture system can require significant memory use during light builds. This largely depends on the complexity of your scene and its size.
- There must be enough CPU memory to store all generated lightmaps in RAM. The GPU can swap out lightmaps to the CPU's RAM, but lightmaps are not saved to disk until the entire light bake is completed.
- DX12 generally uses more GPU memory than DX11. If you have a scene that was pushing the limits of your GPU memory in DX11, you may find it difficult to use in DX12 without some sacrifices, due to additional overhead from ray tracing and virtual texture requirements.
- GPULM has its own memory usage requirements for optional settings, like **Irradiance Cache**.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The CPU-based Lightmass system requires a significant amount of memory for large scenes, which could be problematic for light baking. Often using a distributed build with Swarm could mitigate these types of issues. With GPULM, currently the only solution when running out of memory is to optimize the scene by reducing geometric or texture detail, or to upgrade to a GPU with more memory.",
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

#### Using Virtual Texture Lightmaps for In-Editor Previewing

Enabling the [Virtual Texture](https://dev.epicgames.com/documentation/unreal-engine/virtual-texturing-in-unreal-engine?application_version=5.8) system with Virtual Texture Lightmaps allows for lightmaps to be generated and stored as virtual textures. This has the added benefit of allowing for light builds to update in the level viewport in real time. It also enables editing as the scene is being built instead of having to cancel or wait for the build to complete.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "GPULM does not require the Virtual Texturing system to be enabled to simply build lighting but does require it for the interactive and real-time editing functionality. If you do not intend to use virtual texturing in your project or do not require interactive preview, you can forego enabling these and save some overhead while working in the editor.",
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

#### Enabling Multiple GPUs for Building Lighting

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Windows 10 version 2004 or newer is required for multi-GPU support.",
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

Multiple GPUs to compute lighting for your project is supported when using an NVIDIA SLI-based GPU that also supports ray tracing. Multi-GPU support is enabled with the following steps.

- Your GPUs must be connected with NVLink bridges and you must enable SLI in the NVIDIA Control Panel.
- In the Unreal Engine **DefaultEngine.ini** file located in your `[Engine Install Path]/Engine/Config` folder, under the `[/Script/Engine.RendererSettings]` section, enable multiple GPUs by adding `r.AllowMultiGPUInEditor=1`.
- Pass the command line argument `-MaxGPUCount=[n]` — where **n** represents the number of GPUs available through SLI — when launching the editor. For example, `-MaxGPUCount=2` would use two GPUs while in multi-GPU mode to compute lighting.

Once the editor starts, you can confirm you are using Multi-GPU mode by opening the **Output Log** and searching the log for message:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "LogD3D12RHI: Enabling multi-GPU with 2 nodes",
  "lines_of_code": 1,
  "id": 233692,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM2OTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjowODoyNyswMDowMCJ9--d9fb00a791b8791916e1be64db32b7308fbed6b8c87551526de1f3001efb1690",
  "settings": {
    "is_hidden": false
  }
}
```

Performance when using multiple GPUs can decrease the build completion times on average. For example, in medium-sized test scenes using two RTX-2080TIs, build times were found to be about 1.7x faster on average when volumetric lightmaps are not heavily used. Improved speeds for build completion are dependent on a number of factors, such as scene size and complexity, engine feature multi-GPU support, and the number of GPUs being utilized.

GPU Lightmass multi-GPU support is ideally suited for architectural and virtual production-type environments that rely on a single area. Large game-sized levels might encounter memory and virtual texture limitations depending on their complexity and the amount of VRAM available on the GPU. It is possible for architectural and virtual production environments to reach the same limitations as game-size levels if they have a lot of complexity to their design and set up.
Multi-GPU limitations:

- [Volumetric Lightmap](https://dev.epicgames.com/documentation/unreal-engine/volumetric-lightmaps-in-unreal-engine?application_version=5.8) calculation is not yet supported. Scenes that have a significant Volumetric Lightmap computation will see less overall performance gains.
- Irradiance cache is generated locally on each GPU. Depending on the content, you may have slight shading differences between different baked tiles. This can be addressed by increasing the **Irradiance Cache Quality**, or by disabling **Use Irradiance Caching** entirely.
- Texture encoding and denoising are run on the CPU, and are not affected by multi-GPU.

## Using GPU Lightmass

GPU Lightmass has its own panel which you can open from the main menu bar by selecting **Build > GPU Lightmass**.

![Toolbar Build dropdown showing GPU Lightmass option](https://dev.epicgames.com/community/api/documentation/image/8004068f-c816-4323-8d00-09194160dd89)

You can dock the GPU Lightmass panel within the Editor, similarly to other panels. Unlike CPU Lightmass, which has most of its properties in World Settings, almost all the settings that affect GPU Lightmass are found within the plugin's own panel, pictured below.

![GPU Lightmass Settings docked](https://dev.epicgames.com/community/api/documentation/image/ef034e49-f295-41f3-a6df-610a7d382745)

Once you have configured your settings, click **Build Lighting** to start a bake. In **Bake What You See** mode, this button is labeled **Start Building Lighting**.

![GPU Lightmass panel build lighting button](https://dev.epicgames.com/community/api/documentation/image/289bcaea-cba9-486a-bbad-e9ce5766236c)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Use the <strong>Realtime Viewport</strong> checkbox to toggle the viewport's realtime mode. The speed at which GPU Lightmass builds lighting is significantly increased when the viewport has realtime mode disabled. See the <a data-document-id=\"4987154\" href=\"https://dev.epicgames.com/documentation/unreal-engine/gpu-lightmass-global-illumination-in-unreal-engine?application_version=5.8\">Using GPU Lightmass Speed Modes</a> section of this page for more details.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27103923,
      "caption": "",
      "alt_text": "GPU Lightmass panel realtime viewport toggle",
      "image": {
        "id": 27103923,
        "file_name": "viewport-realtime.png",
        "file_size": 13608,
        "content_type": "image/png",
        "created_at": "2026-11-09T22:50:16.136+00:00",
        "height": 134,
        "width": 472,
        "storage_key": "0b40fd98-2096-433c-b196-0508fb9ec35f",
        "context": "documentation"
      },
      "storage_key": "0b40fd98-2096-433c-b196-0508fb9ec35f",
      "context": "documentation",
      "width": null,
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

### GPU Lightmass Baking Modes

GPU Lightmass includes two modes with which to bake lighting: **Full Bake** and **Bake What You See (BWYS)**.

![GPU Lightmass bake mode dropdown](https://dev.epicgames.com/community/api/documentation/image/9cf46a2c-8303-4956-8795-77ff2752b7b9)

- **Full Bake** mode renders the full lightmap resolution for every object in the scene as lighting is being calculated and built. The results aren't visible until the build completes.
- **Bake What You See** mode offers greater flexibility in that you only build lighting for what is visible within the viewport instead of the entire scene. It also enables interactivity during the light building process to recalculate lighting as changes are being made, when the viewport's real-time mode is enabled.

Both of these baking modes are view-dependent, meaning that they first prioritize objects within the view before moving onto other objects in the scene.

In Full Bake mode, GPULM uses the following procedures.

- Every object within the scene is considered, and objects within the current view are prioritized.
- Lighting is baked in texture space at an object's full lightmap resolution, and completed lightmap tiles are sent to the Virtual Texture system to update the display.
- Once all objects have been calculated and a lightmap rendered, encoding takes place and saves the data automatically.

Bake What You See mode offers a non-destructive way of interactively working within a scene with lighting results being calculated (and recalculated) in real-time. It encourages on-the-fly adjustments in areas of your scene where lighting is actively being worked on. Because of this interactivity, the BWYS workflow for light builds differs from that of Full Bake as follows.

- The Runtime Virtual Texture system determines visible tiles at the mipmap level necessary to resolve on screen.
- Lighting is baked in texture space at the resolved mipmap resolution of each tile within the camera view.
- Once all on-screen tiles have completed, BWYS waits indefinitely for the scene or viewport camera to update.
- Pressing the **Save And Stop Building** button encodes the final lightmaps and ends the bake. A completed lighting build is not produced for the scene if you choose to save the results; only parts of the scene which were visible on screen have their lighting data ready to be stored and saved.
- To stop the bake without saving, press **Cancel Build**.

#### Interactive Baking

Interactive baking is readily available for both Full Bake and BWYS modes, prioritizing visible virtual texture tiles that have been mapped to the current camera view; moving the camera will re-prioritize tiles for the current view. While interactive baking is used for both light baking modes, it is most useful used in conjunction with BWYS mode.

Starting BWYS mode kicks off a lighting build that only completes when it is manually stopped. This mode only considers and builds lighting for objects within the camera view. Moving the camera around the scene, changing position or adding/removing objects from the scene, or changing properties of scene Actors cause lighting to be recalculated in real-time. Because this mode requires the lighting results to be manually saved, it is a non-destructive way to work if lighting was previously built for the scene.

[Video: 1_rkxqk3m0](https://dev.epicgames.com/community/api/cms/videos/1_rkxqk3m0/embed.html)

#### Using GPU Lightmass Speed Modes

One benefit of GPU Lightmass is that it leverages virtual texturing during light bakes. This enables lighting to be built and displayed in real-time in the editor viewport. It also works progressively if the scene is being edited at the same time and updates the scene lighting accordingly. The drawback to using in-editor previewing in real time is that there is additional overhead of re-rendering frames in the scenes to update the visible result. Disabling this overhead frees up the GPU to work more efficiently and quicker.

When the state of the Level Viewport's **Realtime** mode controls the two speeds at which GPULM operates. When Realtime mode is:

- **On:** GPU Lightmass uses *slow* mode because of the additional overhead of rendering frames in real-time.
- **Off:** The overhead of rendering the scene in real-time is removed, which significantly increases the speed of lighting builds.

There are three ways to toggle the Level Viewport Realtime mode.

- In the GPU Lightmass panel, use the realtime viewport checkbox to toggle the Realtime mode of the viewport. ![GPU Lightmass panel realtime viewport toggle](https://dev.epicgames.com/community/api/documentation/image/61c3e07e-0edc-448f-b02d-e6430d8a2627)
- Use the Level Viewport Options dropdown menu to toggle **Realtime** mode. ![Level viewport real time toggle](https://dev.epicgames.com/community/api/documentation/image/f5f9250c-5184-4ee2-a24e-7b96c24c5add)
- Keyboard shortcut **Ctrl + R**.

In addition to the Realtime mode toggle for the viewport, GPULM also includes settings to increase the speed of lighting builds using some built-in parameters.

![GPU Lightmass build speed settings](https://dev.epicgames.com/community/api/documentation/image/4c4c5a66-a3d6-4da8-94ae-cf71a29a7080)

- **Realtime Workload Factor** is a multiplier that can improve the speed of a lighting build when **Realtime** mode is toggled **On** in the viewport. Using too high a value can cause the editor to become unresponsive in scenes with lots of geometry.
- **Non-Realtime Workload Factor** is a multiplier that can improve speed of lighting builds when **Realtime** mode is toggled **Off**.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <strong>Workload Factor</strong> options are not a guarantee that your builds will instantly become faster and these options should be used with caution. The multipliers determine the size of the chunks of work sent to the GPU, and the effectiveness of this size is one of many factors that determines the final speed on the GPU. For example, increasing <strong>Non-Realtime Workload Factor</strong> can make a fast bake go slower in some projects. There is no hard and fast rule for settings that will work in every situation.",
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

### GPU Lightmass Settings

GPU Lightmass contains most of its settings within its own panel.

![GPU Lightmass panel](https://dev.epicgames.com/community/api/documentation/image/bfed94b8-61f9-4d83-a24f-a2a4153b2ad8)

| Properties | Description |
| --- | --- |
| General |   |
| **Show Progress Bars** | If true, a green progress bar is drawn within each tile as it renders. A red bar indicates the **First Bounce Ray Guiding** is in progress. Bars may appear black in very bright scenes that have their exposure turned down. |
| **Mode** | Choose the baking mode that best fits your development needs: **Full Bake:** This mode renders the full lightmap resolution for every object in the scene. **Bake What You See:** This mode renders only the virtual texture tiles for objects in view, at the mip level determined by the Virtual Texture system. The camera can be moved to render more tiles. This mode only saves its results if you press the **Save And Stop Building** button. |
| **Compress Lightmaps** | Whether to compress lightmap textures. Disabling compression reduces artifacts but increases memory and disk size by 4x. |
| Denoising |   |
| **Denoise when** | When enabled, denoising will take place on the CPU after rendering. When deciding when denoising of the lightmap bake should happen, choose between the following options: **None:** Lightmaps will not have any denoising applied to them. **On Completion:** The entire lightmap will have denoising applied when the bake is finished. **During Interactive Preview:** Each tile is denoised as it finishes, which is useful for previewing parts of a scene but is less efficient. |
| **Denoiser** | **Intel Open Image Denoise:** The default option uses the [Intel Open Image Denoise](https://www.openimagedenoise.org/) library to reduce the overall amount of residual noise in the rendered output. **Simple Firefly Remover:** An alternative denoiser that specifically targets firefly artifacts, or excessively bright specks sometimes caused by small intense light sources. |
| Global Illumination |   |
| **GI Samples** | The total number of ray paths executed per texel across all bounces against surfaces. This should be set to the lowest value that gives artifact-free results with the denoiser. |
| **Stationary Light Shadow Samples** | The number of samples used for lights that have their mobility set to **Stationary**. The shadows are calculated and stored separately from global illumination. |
| **Use Irradiance Caching** | Enable this for interior scenes, to achieve more physically correct global illumination intensities (with some biasing). If not enabled, results may appear darker than expected. Disable for exterior scenes. |
| **Use First Bounce Ray Guiding** | When **Use Irradiance Caching** is enabled, this option searches the hemisphere over each first bounce sample to find the brightest directions to weigh the rest of the samples towards. It improves results for interior scenes with specific sources of light, such as a window. The quality of this pass is controlled with the **Trial Samples** setting. |
| Volumetric Lightmap |   |
| **Quality Multiplier** | Enables you to allocate more Global Illumination samples into Volumetric Lightmaps to reduce noise. |
| **Detail Cell Size** | Sets the size of the Volumetric Lightmap voxel at the highest density used around geometry in the scene, in world space units. |
| Irradiance Caching |   |
| **Quality** | The number of samples per Irradiance Cache cell. |
| **Aggressive Leak Prevention** | When enabled, use Irradiance Cache Backface Detection to prevent light leaks at the cost of more fireflies and slower speed. Recommended when Irradiance Cache Quality is >=256. |
| **Size** | The size of each Irradiance Cache cell. Smaller sizes will be slower but more accurate. |
| **Corner Rejection** | Provides better control over rejection of Irradiance Cache entries around corners, helping reduce light leaking and artifacts that can happen. |
| **Debug: Visualize** | When enabled, the Irradiance Cache cells are visible. It's useful for setting the Irradiance Cache cell size and its quality. The visualization may appear black in very bright scenes that have their exposure turned down. |
| First Bounce Ray Guiding |   |
| **Trial Samples** | The number of samples used for **First Bounce Ray Guiding**, which are thrown away before sampling for lighting. |
| System |   |
| **Realtime Workload Factor** | Control the baking speed with this multiplier when the viewport has **Realtime** mode enabled. |
| **Non-Realtime Workload Factor** | Control the baking speed with this multiplier when the viewport has **Realtime** mode disabled. |
| **Lightmap Tile Pool Size** | The pool of visible tiles which GPU Lightmass manages for calculations. The pool size should be set based on the size of the viewport and how many tiles will be visible on screen at once. Increasing the pool size increases GPU memory usage. |

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <strong>Volumetric Lightmap Detail Cell Size</strong> sets the size of a Volumetric Lightmap voxel at the highest density around geometry in the scene. Decreasing the size of the voxel can significantly increase the time it takes to build lighting and the amount of memory that gets used. In some cases, halving this value can increase memory by up to a factor of eight.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27103929,
      "caption": "",
      "alt_text": "Volumetric Lightmap Detail Cell Size",
      "image": {
        "id": 27103929,
        "file_name": "detail-cell-size.png",
        "file_size": 4803,
        "content_type": "image/png",
        "created_at": "2026-11-09T22:50:16.485+00:00",
        "height": 84,
        "width": 443,
        "storage_key": "e6b3392f-b7d6-4264-a1ef-513d1c0617c3",
        "context": "documentation"
      },
      "storage_key": "e6b3392f-b7d6-4264-a1ef-513d1c0617c3",
      "context": "documentation",
      "width": null,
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

#### Setting Up Lightmap UVs and their Resolutions

Baking lighting requires that each Static Mesh have its own Lightmap UV and that the UV charts (also called UV islands) are all contained within the 0-1 texture space and have no overlapping or wrapping pieces. This ensures that when lighting is calculated that no artefacts occur due to a bad lightmap UV.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can learn more about setting up lightmap UVs and generating them within Unreal Engine by taking a look at these pages:",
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
            "content": "<a data-document-id=\"3223528\" href=\"https://dev.epicgames.com/documentation/unreal-engine/understanding-lightmapping-in-unreal-engine?application_version=5.8\">Unwrapping UVs for Lightmaps</a>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<a data-document-id=\"3223526\" href=\"https://dev.epicgames.com/documentation/unreal-engine/generating-lightmap-uvs-in-unreal-engine?application_version=5.8\">Auto-Generating Lightmap UVs</a>",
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

Setting up a good Lightmap UV is the first step to getting a quality light bake for your object's geometry. Next, it's important to make sure that the lightmap texture applied to your geometry has enough resolution to capture all the necessary light and shadow detail. This means changing the lightmap resolution per object, as needed. You can do this in one of two ways:

- Set the **Light Map Resolution** of the object using the **Static Mesh Editor**. ![Static Mesh Editor light map resolution setting](https://dev.epicgames.com/community/api/documentation/image/0ab8552b-f89d-4075-a4a4-f4c070d3b700)
- Select a **Static Mesh Actor** in the scene and, in the **Details** panel under the **Lighting** category, set a new lightmap resolution for this individual Actor using its **Overridden Light Map Res** property. ![Overriden light map res property in details panel](https://dev.epicgames.com/community/api/documentation/image/81865ef6-deb0-4636-b045-ea687f96cfc8)

#### Controlling the Number of Light Bounces

The number of light bounces within any given scene is not controllable. Instead, GPULM uses a [Russian Roulette](http://www.pbr-book.org/3ed-2018/Monte_Carlo_Integration/Russian_Roulette_and_Splitting.html) algorithm, which takes into account various probabilities and weighting calculations to determine how many bounces any given ray being cast will take. This also means that light bounces unlikely to contribute to indirect lighting and illumination of the scene are more likely to be terminated.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <strong>GI Samples</strong> property of GPULM controls the maximum number of path-traced segments for each texel (or pixel within a texture map), including spatial samples and bounce segments. Increasing the number of GI Samples increases the number of both the spatial samples and (potentially) the depth samples.",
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

#### Choosing a Denoising Option

GPU Lightmass relies on denoising methods provided by [Intel's Open Image Denoise library](https://www.openimagedenoise.org/) to remove noise and smooth the results of the final lightmap renders.

There are three options to choose from when considering how you want your light bakes to be denoised. Use the **Denoise when** dropdown to make your selection:

![GPU Lightmass denoise setting options dropdown](https://dev.epicgames.com/community/api/documentation/image/8ffd30e8-53e2-4b42-b677-ae65a7a6ceaf)

- **None**: No denoising is applied to the lighting render. This can be useful to determine a number of **GI Samples** to use for a given scene. For example, if you noticed artifacts being introduced by the denoiser, increasing the samples and possibly other settings, such as Irradiance Cache and First Bounce Ray Guiding, provide the denoiser with higher quality input.
- **On Completion**: Denoises the results of the light build on the CPU after rendering. The entirety of the scene's lightmaps are denoised when the light build is finished.
- **During Interactive Preview**: Denoises each virtual texture tile as it completes. This can be useful for seeing final results more quickly but is less efficient because it requires transferring each tile off the GPU to denoise on the CPU, and then back to the GPU to display.

The comparison below shows a completed light build with and without denoising applied.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103933,
  "caption_left": "Denoising Disabled",
  "image_right_id": 27103934,
  "caption_right": "Denoising Applied to Final Result",
  "image_left": {
    "id": 27103933,
    "file_name": "13_GPULM_WithoutDenoisingApplied.png",
    "file_size": 1748405,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:50:16.747+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "e0181d2c-818b-4338-a124-e9316312de5b",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103934,
    "file_name": "13_GPULM_WithDenoisingApplied.png",
    "file_size": 1643100,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:50:16.829+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "e455beb1-ea67-4849-9363-da622ea4d6b4",
    "context": "documentation"
  },
  "image_left_storage_key": "e0181d2c-818b-4338-a124-e9316312de5b",
  "image_right_storage_key": "e455beb1-ea67-4849-9363-da622ea4d6b4",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Limitations of GPU Lightmass

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Below are some of the known limitations of the current implementation of GPULM. This is not an exhaustive list and is intended to give you a rough idea of the support of core features. Keep in mind that some features in this list may never be supported while many will be resolved in future releases of the engine.",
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

| Feature | Supported (Yes/No/Partially) | Description |
| --- | --- | --- |
| **Distributed Baking** | N | There are currently no plans to support distributed builds by Swarm Agent for GPULM. The current strategy is to focus on support for multiple GPUs and rely on their power and memory capacity. |
| **Multiple GPU** | Yes | Requires NVIDIA cards that support NVLink or SLI. |
| **Translucent Shadows** | Y | Translucent and colored translucent shadows are now supported. |
| **World Position Offset** | N |   |
| **Pixel Depth Offset** | N | GPULM does not take into account PDO, which could lead to lighting discontinuities. |
| **Stationary Sky Light** | N | Support is planned in a future release of the engine. |
| **Lighting Channels** | N |   |
| **Lighting Scenarios** | Y |   |
| **Custom Settings and Properties of Lights** | N | The following lights settings are not yet supported with GPULM: Indirect Lighting Intensity Source Texture (with exception of Rect Lights) |
| **Precomputed Ambient Occlusion** | N |   |
| **Lightmass Portals** | N | This is partially handled by the First Bounce Ray Guiding property of GPULM. |
| **Lightmass Importance Volume** | Partially | These volumes are not used to make distinction between areas of the scene to control quality. Instead, they are used for determining placement of Volumetric Lightmaps. |
| **Volumetric Lightmaps** | Y | These are honored by GPULM. Their placement can be done by using Lightmass Importance Volumes around the level, but it is not required. Settings for Volumetric Lightmap Detail Cell Size are found in the GPULM panel. The Volumetric Lightmap is always rendered in full, even when using Bake What You See mode. |
| **Level of Detail Meshes** | Y |   |
| **Lightmass World Settings and Per-Object Settings** | N | There are many settings to tweak the results of lightmass for the CPU-based workflow. Most of these settings are not used with GPULM and do not have equivalent features or settings. |
