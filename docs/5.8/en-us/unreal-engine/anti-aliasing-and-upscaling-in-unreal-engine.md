# Anti-Aliasing and Upscaling

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine

> Application Version: 5.8

**Anti-Aliasing** is the process of removing jagged, or stair-stepped, lines on edges and objects that should otherwise be smooth. There are different methods of anti-aliasing used to reduce these types of visual artifacts. Some are developed for use with specific renderers and platforms, while others are ideal for improving performance and fidelity.

```json
{
  "type": "comparison_slider",
  "image_left_id": 26943497,
  "caption_left": "No anti-aliasing applied to the scene.",
  "image_right_id": 26943498,
  "caption_right": "With anti-aliasing applied to the scene.",
  "image_left": {
    "id": 26943497,
    "file_name": "1-no-aa.png",
    "file_size": 2053543,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:17.347+00:00",
    "height": 902,
    "width": 1526,
    "storage_key": "ed34ddd2-e945-49a9-944e-fa3fc9ebf6f1",
    "context": "documentation"
  },
  "image_right": {
    "id": 26943498,
    "file_name": "2-with-aa.png",
    "file_size": 2048668,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:17.613+00:00",
    "height": 902,
    "width": 1526,
    "storage_key": "19118bd9-da10-4dcb-a4cb-0aa119687db4",
    "context": "documentation"
  },
  "image_left_storage_key": "ed34ddd2-e945-49a9-944e-fa3fc9ebf6f1",
  "image_right_storage_key": "19118bd9-da10-4dcb-a4cb-0aa119687db4",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Anti-Aliasing Methods

Many different methods of anti-aliasing have been developed. Unreal Engine provides several methods to choose from depending on the needs and requirements of your project. You can choose between anti-aliasing methods for desktop / console and mobile platforms.

Unreal Engine provides the following methods of anti-aliasing for your projects.

| Anti-Aliasing Method | Desktop / Console: Deferred Renderer | Desktop / Console: Forward Renderer | Mobile: Deferred Renderer | Mobile: Forward Renderer |
| --- | --- | --- | --- | --- |
|   | Y | Y | N | N |
| [Temporal Anti-Aliasing Upsampling (TAAU)](https://dev.epicgames.com/documentation/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine?application_version=5.8) | Y | Y | Y | N |
| [Fast Approximate Anti-Aliasing (FXAA)](https://dev.epicgames.com/documentation/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine?application_version=5.8) | Y | Y | Y | N |
| [Multi-Sample Anti-Aliasing (MSAA)](https://dev.epicgames.com/documentation/unreal-engine/anti-aliasing-and-upscaling-in-unreal-engine?application_version=5.8) | N | Y | N | Y |

Use the image slider below to switch between no anti-aliasing and the available anti-aliasing methods to compare their result. These are single frame captures that show a static scene. To see the clearest results of anti-aliasing, you should test in a scene where you have different types of assets and materials and where you can freely move around.

```json
{
  "type": "sequence_slider",
  "caption": "Drag the slider to see the scene when using no anti-aliasing, TSR, TAA, FAA, or MSAA (Forward Renderer).",
  "images": [
    {
      "image_id": 26943507,
      "storage_key": "b97c0c4e-aea9-4bb7-b4fe-6baad5647da6",
      "context": "documentation",
      "image": {
        "id": 26943507,
        "file_name": "3-no-aa.png",
        "file_size": 2537742,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:20.141+00:00",
        "height": 867,
        "width": 1600,
        "storage_key": "b97c0c4e-aea9-4bb7-b4fe-6baad5647da6",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943508,
      "storage_key": "f5297d67-89b9-4820-9f84-c4fbef24bf7c",
      "context": "documentation",
      "image": {
        "id": 26943508,
        "file_name": "3-tsr.png",
        "file_size": 2366550,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:20.537+00:00",
        "height": 867,
        "width": 1600,
        "storage_key": "f5297d67-89b9-4820-9f84-c4fbef24bf7c",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943509,
      "storage_key": "6c175ea2-bde7-4502-b9fd-fbf6292c6560",
      "context": "documentation",
      "image": {
        "id": 26943509,
        "file_name": "3-taau.png",
        "file_size": 2284314,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:20.860+00:00",
        "height": 867,
        "width": 1600,
        "storage_key": "6c175ea2-bde7-4502-b9fd-fbf6292c6560",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943510,
      "storage_key": "abc1eaf9-e99c-4faf-9372-30cf5f8a8824",
      "context": "documentation",
      "image": {
        "id": 26943510,
        "file_name": "3-fxaa.png",
        "file_size": 2463000,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:21.096+00:00",
        "height": 867,
        "width": 1600,
        "storage_key": "abc1eaf9-e99c-4faf-9372-30cf5f8a8824",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943511,
      "storage_key": "5f3a2b4e-31e9-4d9d-a5cf-95f634312aa6",
      "context": "documentation",
      "image": {
        "id": 26943511,
        "file_name": "3-msaa.png",
        "file_size": 2351885,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:21.518+00:00",
        "height": 867,
        "width": 1600,
        "storage_key": "5f3a2b4e-31e9-4d9d-a5cf-95f634312aa6",
        "context": "documentation"
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Anti-Aliasing Scalability Settings

Anti-aliasing settings have their own scalability group in the **Engine Scalability Settings** to scale GPU costs directly related to the anti-aliasing quality for each of the methods. The scalability group controls the console variables for each of the respective anti-aliasing methods.

You can access the **Anti-Aliasing** scalability settings from the **Settings** dropdown menu under **Engine Scalability Settings**.

![Opening the Engine Scalability Settings](https://dev.epicgames.com/community/api/documentation/image/51cc599f-18d2-4d49-a2e6-c55de9a686b0)

You can control the quality by choosing an option between **Low**to **Cinematic**, or use **Auto** if you want the editor to test your system and choose the best options. Alternatively, you can adjust the quality of specific features, such as anti-aliasing or shadows.

![Engine Scalability Settings Quality Options](https://dev.epicgames.com/community/api/documentation/image/b1f202e8-b0b4-4294-b5f6-22e83e170af6)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Each of the Engine Scalability Settings entries corresponds to a set of configurable console variables found in the <strong>DefaultScalability.ini</strong> file. You can edit these to better fit your project based on the quality settings you want.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Refer to Scalability Settings for more information on setting up and configuring console variables. This is an advanced workflow.",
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

## Choose an Anti-Aliasing Method

Open the **Project Settings** from the main menu under **Window**. In the Project Settings, anti-aliasing settings are found in the **Engine > Rendering** settings.

For **Desktop / Console** platforms, anti-aliasing settings are located under the **Default Settings** section.

![Rendering Project Settings Anti-Aliasing settings](https://dev.epicgames.com/community/api/documentation/image/13076509-8deb-4791-abe4-2deea5147245)

For **Mobile** platforms, anti-aliasing settings are located under the **Mobile** section.

![Rendering Project Settings Mobile Anti-Aliasing Settings](https://dev.epicgames.com/community/api/documentation/image/5595c6b3-f45c-4649-b217-023bd228ed1d)

## Temporal Super Resolution

**Temporal Super Resolution** (or TSR) is a platform-agnostic temporal upscaler using an algorithm that focuses primarily on investing more GPU cycles of a frame into temporal upscaling quality to save total GPU frame cost. It does this by rendering a significantly lower internal resolution than what Temporal Anti-Aliasing Upsampling in Unreal Engine 4 could do.

TSR provides a native high-quality upsampling technique that meets the demand of next-generation games through the amount of detail and fidelity possible with Nanite micropolygon geometry.

The comparison below demonstrates the quality and performance difference of captured frames rendered at native 4K resolution with 1080p resolution upscale to 4K. TSR makes it possible to achieve image quality near 4K resolution while also reducing GPU frame time by half.

```json
{
  "type": "comparison_slider",
  "image_left_id": 26943499,
  "caption_left": "4k frames rendered at native 4K resolution | Frame time: 57.50ms",
  "image_right_id": 26943500,
  "caption_right": "4k frames rendered at 1080p resolution (r.ScreenPercentage=50) | Frame Time 33.37ms",
  "image_left": {
    "id": 26943499,
    "file_name": "7-tsr-1.png",
    "file_size": 1922639,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:17.800+00:00",
    "height": 900,
    "width": 1600,
    "storage_key": "7efd0d9a-89c8-4de3-9274-c67f978a64db",
    "context": "documentation"
  },
  "image_right": {
    "id": 26943500,
    "file_name": "7-tsr-2.png",
    "file_size": 1903143,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:18.116+00:00",
    "height": 900,
    "width": 1600,
    "storage_key": "aadef49c-e5de-4e9f-8bc3-304d90128054",
    "context": "documentation"
  },
  "image_left_storage_key": "7efd0d9a-89c8-4de3-9274-c67f978a64db",
  "image_right_storage_key": "aadef49c-e5de-4e9f-8bc3-304d90128054",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Each of the images in the comparison above are 4K images that are limited to the width of this page. To see their fully uncompressed resolution, right-click on either and save them to your computer, or open them in a new browser window.",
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

Temporal Super Resolution has the following properties:

- Rendered frames approach the quality of native 4K with input resolutions as low as 1080p.
- Less "ghosting" artifacts against high-frequency backgrounds than were visible with Unreal Engine 4's default Temporal Anti-Aliasing method.
- Reduced flickering on geometry with high complexity.
- Supports [Dynamic Resolution](https://dev.epicgames.com/documentation/unreal-engine/dynamic-resolution-in-unreal-engine?application_version=5.5) scaling on console platforms.
- Runs on any hardware that supports D3D11, D3D12, Vulkan, Metal, PlayStation 5, and Xbox Series S | X.
- Shaders are optimized specifically for PlayStation 5 and Xbox Series S | X GPU architectures.

For more information, see [Temporal Super Resolution](https://dev.epicgames.com/documentation/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.8).

### Additional Topics

- [Related Document](en-us/unreal-engine/thin-geometry-detection-with-temporal-super-resolution.md)

- [Related Document](en-us/unreal-engine/temporal-super-resolution-frequently-asked-questions-for-unreal-engine.md)

## Temporal Anti-Aliasing Upsampling

**Temporal Anti-Aliasing Upsampling** (or TAAU) samples different locations within each frame and uses past frames to blend samples together to remove and smooth jagged edges.

```json
{
  "type": "comparison_slider",
  "image_left_id": 26943501,
  "caption_left": "Without any anti-aliasing.",
  "image_right_id": 26943502,
  "caption_right": "With Temporal Anti-Aliasing Upsampling",
  "image_left": {
    "id": 26943501,
    "file_name": "12-no-aa.png",
    "file_size": 2277883,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:18.360+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "9254a0dd-05e3-445a-8e89-674be5bff4e3",
    "context": "documentation"
  },
  "image_right": {
    "id": 26943502,
    "file_name": "12-with-taau.png",
    "file_size": 2038412,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:18.739+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "8f204a3c-48b1-4e06-84ce-e96f4d582460",
    "context": "documentation"
  },
  "image_left_storage_key": "9254a0dd-05e3-445a-8e89-674be5bff4e3",
  "image_right_storage_key": "8f204a3c-48b1-4e06-84ce-e96f4d582460",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

The quality of TAAU is controlled using the console variable `r.TemporalAA.Quality`. You can choose from the following values:

- **0:** Disables input filtering.
- **1:** Enables input filtering.
- **2:** Enables input filtering with mobility-based anti-ghosting (default)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can use the <strong>Engine Scalability Settings</strong> to change the quality of anti-aliasing.",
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

In the rendering chain, TAAU uses the Temporal Upscaler configuration with Screen Percentage by default.

![Temporal Anti-Aliasing Upsampling with Primary Screen Percentage less than 100%.](https://dev.epicgames.com/community/api/documentation/image/152aec00-4bb0-4c40-9479-cfaa29c684ad)

### Disabling Temporal Upsampling

To simplify the process of migrating projects from Unreal Engine 4 to Unreal Engine 5, Temporal Upsampling can be disabled to use the Spatial Upscaler for primary Screen Percentage.

To do so, in the UE5 Project Settings under **Engine > Rendering > Default Settings**, disable the **Temporal Upsampling** setting.

![Rendering Project Settings Temporal Upsampling checkbox](https://dev.epicgames.com/community/api/documentation/image/b41ca3c1-e527-4d3a-9341-b2f4af6e6482)

When disabling the setting, the rendering chain for Temporal Anti-Aliasing will look like this:

![Spatial and Temporal Upsample with primary screen percentage less than 100%](https://dev.epicgames.com/community/api/documentation/image/dfd07cfb-20de-47e5-ab3b-3fece129579e)

### TAAU-Specific Shader Permutations for Screen Percentage

TAAU includes its own shader permutation for primary Screen Percentage ranges:

- **50 - 70** renders faster because it uses a smaller LDS tile in memory.
- **71 - 100** is useful for "normal" DPI rendering on desktop and base consoles.

You can set the primary **Screen Percentage** in the Level Editor **Viewport Options** dropdown menu.

![Level viewport Options setting the Primary Screen Percentage](https://dev.epicgames.com/community/api/documentation/image/53f6fc52-ada1-4818-b8e8-60e86149d0cb)

## Fast Approximate Anti-Aliasing

**Fast Approximate Anti-Aliasing** (or FXAA) is a spatial-only anti-aliasing technique that is a post-processing effect that uses a high contrast filter to find edges and smooth them by blending (dithering) between the pixel edges. As the name suggests for this technique, it is fast to render and well-suited for low-end devices and desktops.

While this technique is fast to render, the final image can lose fidelity when compared to other anti-aliasing techniques.

```json
{
  "type": "comparison_slider",
  "image_left_id": 26943503,
  "caption_left": "Without Anti-Aliasing",
  "image_right_id": 26943504,
  "caption_right": "With Fast Approximate Anti-Aliasing",
  "image_left": {
    "id": 26943503,
    "file_name": "16-no-aa.png",
    "file_size": 2277883,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:18.963+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "21323480-34c0-4b0b-a22d-bf2018926a4a",
    "context": "documentation"
  },
  "image_right": {
    "id": 26943504,
    "file_name": "16-with-fxaa.png",
    "file_size": 2196064,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:19.159+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "8b6302ef-a0f5-492d-998c-c8bb1b72b05d",
    "context": "documentation"
  },
  "image_left_storage_key": "21323480-34c0-4b0b-a22d-bf2018926a4a",
  "image_right_storage_key": "8b6302ef-a0f5-492d-998c-c8bb1b72b05d",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

The dithering quality of FXAA is controlled using the console variable `r.FXAA.Quality`. You can set how many samples are used for dithering to remove jagged edges. More samples equals higher fidelity but at increased GPU cost.

Choose from the following:

- **0:** Console
- **1:** PC Medium dithering using 3 samples
- **2:** PC Medium dithering using 5 samples
- **3:** PC Medium dithering using 8 samples
- **4:** PC Low dithering using 12 samples (Default)
- **5:** PC Extreme dithering using 12 samples.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can also use the <strong>Engine Scalability Settings</strong> to change the quality of anti-aliasing.",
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

In the spatial and temporal upsampling chain, the Spatial Upscaler happens at the end of the post processing chain for the primary Screen Percentage.

![Spatial and Temporal Upsample with primary screen percentage less than 100% for FXAA](https://dev.epicgames.com/community/api/documentation/image/6e059e89-a55d-412d-8ca9-4cad109c7d4c)

## Multi-Sample Anti-Aliasing

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This anti-aliasing technique is only available on Mobile and Desktop / Console when using the <a data-document-id=\"3225873\" href=\"https://dev.epicgames.com/documentation/unreal-engine/forward-shading-renderer-in-unreal-engine?application_version=5.8\">Forward Renderer</a>.",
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

**Multi-Sample Anti-Aliasing** (or MSAA) is a technique that only smooths parts of the frame. MSAA primarily looks at areas that are issue-prone, like the edges of geometry. Where aliasing problems can occur on edges, MSAA manipulates their color to be between the color of the two pixels that make up the edge. The dithering effect gives the illusion of smoother edges.

```json
{
  "type": "comparison_slider",
  "image_left_id": 26943505,
  "caption_left": "Without Anti-Aliasing | Forward Renderer",
  "image_right_id": 26943506,
  "caption_right": "With Multi-Sampling Anti-Aliasing | Forward Renderer",
  "image_left": {
    "id": 26943505,
    "file_name": "17-no-aa.png",
    "file_size": 2297284,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:19.379+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "4767497d-0327-47d5-89e7-a6f46435fa4f",
    "context": "documentation"
  },
  "image_right": {
    "id": 26943506,
    "file_name": "17-with-msaa.png",
    "file_size": 2094531,
    "content_type": "image/png",
    "created_at": "2026-06-11T17:35:19.719+00:00",
    "height": 867,
    "width": 1600,
    "storage_key": "f360c629-0d70-4450-a7e1-71212959a482",
    "context": "documentation"
  },
  "image_left_storage_key": "4767497d-0327-47d5-89e7-a6f46435fa4f",
  "image_right_storage_key": "f360c629-0d70-4450-a7e1-71212959a482",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

The quality of MSAA is dependent on the number of samples it uses to blend colors along edges that it determines to have aliasing. More samples equal better visual quality, but at the cost of higher GPU processing.

You can set the number of samples MSAA uses in the Project Settings under the **Engine > Rendering > Default Settings** with the **MSAA Sample Count** setting. This setting controls the sample count for desktop / console and mobile. Alternatively, you can use the console variable `r.MSAA.Quality` to set the quality.

![Rendering Project Setting Multi-Sample Anti-Aliasing options.](https://dev.epicgames.com/community/api/documentation/image/c497131a-16aa-42c3-afc8-8b3c80f6ec23)

Choose between **2**, **4**, and **8** samples.

```json
{
  "type": "sequence_slider",
  "caption": "Drag the slider to increase the number of samples that Multi-Sample Anti-Aliasing uses.",
  "images": [
    {
      "image_id": 26943512,
      "storage_key": "efb863e8-9849-4590-832a-a4688218db59",
      "context": "documentation",
      "image": {
        "id": 26943512,
        "file_name": "18-msaa-disabled.png",
        "file_size": 2459170,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:21.764+00:00",
        "height": 902,
        "width": 1526,
        "storage_key": "efb863e8-9849-4590-832a-a4688218db59",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943513,
      "storage_key": "f94ffc72-daa2-448e-9814-2b3d37ce5bcd",
      "context": "documentation",
      "image": {
        "id": 26943513,
        "file_name": "18-msaa-2.png",
        "file_size": 2460979,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:22.017+00:00",
        "height": 902,
        "width": 1526,
        "storage_key": "f94ffc72-daa2-448e-9814-2b3d37ce5bcd",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943514,
      "storage_key": "ad1c5a74-e301-420e-97dd-21d9ca148aa8",
      "context": "documentation",
      "image": {
        "id": 26943514,
        "file_name": "18-msaa-4.png",
        "file_size": 2471069,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:22.266+00:00",
        "height": 902,
        "width": 1526,
        "storage_key": "ad1c5a74-e301-420e-97dd-21d9ca148aa8",
        "context": "documentation"
      }
    },
    {
      "image_id": 26943515,
      "storage_key": "adc06221-cfff-4a94-8702-eed8de1b72c1",
      "context": "documentation",
      "image": {
        "id": 26943515,
        "file_name": "18-msaa-8.png",
        "file_size": 2420285,
        "content_type": "image/png",
        "created_at": "2026-06-11T17:35:22.606+00:00",
        "height": 902,
        "width": 1526,
        "storage_key": "adc06221-cfff-4a94-8702-eed8de1b72c1",
        "context": "documentation"
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unlike other anti-aliasing techniques, MSAA is <strong>not</strong> controlled by the Engine Scalability Settings and must be set using the console variable or its project setting.",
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

In the rendering chain, MSAA primarily resolves geometry aliasing along edges before the Spatial Upscaler. Aliasing from materials, textures, and transparent surfaces are not affected by MSAA.

![MSAA plus Spatial Upscaler with primary screen percentage less than 100%.](https://dev.epicgames.com/community/api/documentation/image/655dd776-ebb5-4838-b2ad-c1749e64bcc9)

## Temporal Upscalers

**Temporal Upscalers** use data from the current and previous frames to produce a high-quality upscaled result. Temporal upscalers all work the same with Unreal Engine, whether they are Unreal Engine 4's Temporal Anti-Aliasing Upscaling (TAAU), Unreal Engine 5's [Temporal Super Resolution](https://dev.epicgames.com/documentation/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.8), or a third-party plugin such as NVIDIA's DLSS 2+ Super Resolution, AMD's FSR 2.0+, and Intel's XeSS.

For more information, see [Temporal Upscalers](https://dev.epicgames.com/documentation/unreal-engine/temporal-upscalers-in-unreal-engine?application_version=5.8).Temporal Super Resolution (TSR)
