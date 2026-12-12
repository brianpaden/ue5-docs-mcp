# Planar Reflection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/planar-reflections-in-unreal-engine

> Application Version: 5.8

Unreal Engine supports real-time **Planar Reflection** that can give more accurate looking reflections than **Screen Space Reflections** (SSR) provide but come with a higher rendering cost. This higher rendering cost is due to how Planar Reflection works, as Planar Reflection actually renders the level again from the direction of the reflection.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Planar Reflections are composited in the same pass as Reflection Captures, which the renderer skips when Lumen Global Illumination and Reflections are enabled. To use Planar Reflections, use a project or scalability setting where Lumen Global Illumination and Lumen Reflections is off.",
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

![Banner image](https://dev.epicgames.com/community/api/documentation/image/76686ee1-2ab6-4666-861c-72b529bf73cc)

### Screen Space Reflections VS Planar Reflections

Screen Space Reflections (SSR) are much more efficient than Planar Reflections when it comes to rendering, but are also much less reliable.The image comparison below shows the limits of SSR versus Planar Reflections.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104581,
  "caption_left": "Screen Space Reflections",
  "image_right_id": 27104582,
  "caption_right": "Planar Reflections",
  "image_left": {
    "id": 27104581,
    "file_name": "01-plan-refl-scene-disabled.png",
    "file_size": 1064593,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:32:01.933+00:00",
    "height": 636,
    "width": 1200,
    "storage_key": "73f75890-43ad-4609-9126-eb1dcb205f09",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104582,
    "file_name": "02-plan-refl-scene-enabled.png",
    "file_size": 1063161,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:32:02.000+00:00",
    "height": 636,
    "width": 1200,
    "storage_key": "c7b8a9f0-ec76-4094-8c91-6bef9bc3dd96",
    "context": "documentation"
  },
  "image_left_storage_key": "73f75890-43ad-4609-9126-eb1dcb205f09",
  "image_right_storage_key": "c7b8a9f0-ec76-4094-8c91-6bef9bc3dd96",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

- **Screen Space Reflections:** The image on the left shows the limitation of Screen Space Reflections. Notice the significant amount of 'leaking' that happens at the edges of the image or the part of the pool towards the camera view where reflections start to fade out. This happens because SSR can not reflect objects that are off-screen.
- **Planar Reflections:** The image on the right shows the same level, however, this time, Planar Reflections have been enabled. Notice how there is no leaking in the image, even at the sides and edges of the pool, the reflection is consistent and accurate. This is because Planar Reflections can reflect objects that are off-screen regardless of camera view.

### Enabling Planar Reflections

To enable and use Planar Reflections in your project you will need to do the following:

1. Click the **Edit** in the **Main** menu panel, select **Project Settings**. ![Open Project Setting menu](https://dev.epicgames.com/community/api/documentation/image/3f110659-46e5-41ee-85a2-dfb588456643)
2. In the **Project Settings** menu, navigate to the **Rendering > Reflections** section. ![Navigate to the Rendering > Reflections section](https://dev.epicgames.com/community/api/documentation/image/c8b8c7a9-ca9d-468d-863e-bd7346775845) *Click image for full size.*
3. Click on the check box next to **Support global clip plane for Planar Reflections**. ![Enable support global clip plane for Planar Reflections](https://dev.epicgames.com/community/api/documentation/image/e1eca612-455d-4cef-9887-a2cb8779483b) *Click image for full size.*
4. Restart the UE Editor when prompted. ![Restart UE Editor](https://dev.epicgames.com/community/api/documentation/image/61e6a521-9644-47ef-9613-c30b4487e7eb)
5. Once the UE Editor has restarted, go to the **Place Actors** panel and in the **Visual Effects** tab, select and drag a **Planar Reflection Actor** to the Level. ![Select and drag a Planar Reflection Actor to the Level](https://dev.epicgames.com/community/api/documentation/image/df91eac2-55e2-442f-907e-2c664dbe4ec4) *Click image for full size.*
6. With the Planar Reflection Actor now placed in the level, you can now use the **G** key to hide and unhide the Actor. You can also use the **Move**, **Rotate**, and **Scale** tools to better position and size the Planar Reflection Actor to meet your level's needs. [Video: 0_w7py3vxb](https://dev.epicgames.com/community/api/cms/videos/0_w7py3vxb/embed.html)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Any nearby reflective Materials will automatically be affected by the Planar Reflection Actor as soon as it is added to the level. Static Meshes that are placed in the level will also have their normals used to distort the reflection, allowing for the simulation of waves.",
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

### Planar Reflection Actor Properties

The Planar Reflection Actor has a number of properties that when adjusted can significantly affect the look of the reflection. The following table outlines these properties and how they will change the look of the Planar Reflection.

![Planar Reflection properties](https://dev.epicgames.com/community/api/documentation/image/9afbcae6-31bd-4f5f-8f40-6256bb7aef2d)

| Properties | Description |
| --- | --- |
| **Normal Distortion Strength** | Controls the strength of normals when distorting the planar reflection. |
| **Prefilter Roughness** | The roughness value to prefilter the planar reflection texture with. This is useful for hiding low resolutions. Larger values have a larger GPU cost. |
| **Distance from Plane Fadeout Start** | Receiving pixels at this distance from the reflection plane will begin to fade out the planar reflection. |
| **Distance from Plane Fadeout End** | Receiving pixels at this distance from the reflection plane will have completely faded out the planar reflection. |
| **Angle from Plane Fade Start** | Receiving pixels whose normal is at this angle from the reflection plane will begin to fade out the planar reflection. |
| **Angle from Plane Fade End** | Receiving pixels whose normal is at this angle from the reflection plane will have completely faded out the planar reflection. |
| **Show Preview Plane** | Toggles the visibility of the reflection plane while working in the Editor. This does not affect the planar reflection. |
| [REGION: tablesection]Advanced Properties [/REGION] |   |
| **Prefilter Roughness Distance** | The distance at which the prefilter roughness value will be achieved. |
| **Screen Percentage** | Downsample percent can be used to reduce GPU time rendering the planar reflection. This directly affects the quality of the reflection produced by the planar reflection. |
| **Extra FOV** | Additional Field of View (FOV) used when rendering to the reflection texture. This is useful when normal distortion is causing reads outside the reflection texture. Larger values increase rendering thread and GPU cost, as more objects and triangles have to be rendered into the planar reflection. |
| **Render Scene Two-Sided** | Whether to render the scene as two-sided, which can be useful to hide artifacts where normal distortion would read "under" an object that has been clipped by the reflection plane. With this setting enabled, the backfaces of a mesh would be displayed in the clipped region instead of the background which is potentially a bright sky. Be sure to add the water plane to the **Hidden Actors** if enabling this, as water plane will not block the reflection. |
| **LOD Distance Factor** | Scales the distance used by Level of Detail (LOD). Set to values greater than 1 to cause the scene capture to use lower LODs than the main view to speed up the scene capture pass. |

### Planar Reflections Actor Scene Capture Properties

The Planar Reflection Actor also has a number of properties that enable you to control the performance cost of the realtime reflection that is captured.

![Scene Capture properties](https://dev.epicgames.com/community/api/documentation/image/c3b49c39-93b5-493b-9ee5-eea1cb42b39d)

| Property | Description |
| --- | --- |
| **Primitive Render Mode** | Controls what primitives get rendered into the scene capture. **Render Scene Primitives (Legacy)** - Renders all primitives in the scene; **Render Scene Primitives** - Renders all primitives in the scene except any added to the **Hidden Actors** list; **Use ShowOnly List** - Renders only Actors listed in the **Show Only Actors** list. |
| **Capture Source** | Controls capture source type. **Scene Color (HDR) in RGB, Inv Opacity in A**; **Scene Color (HDR) in RGB, 0 in A**; **Final Color (LDR) in RGB** **Scene Color (HDR) in RGB, Scene Depth in A**; **Scene Depth in R**; **Device Depth in RGB**; **Normal in RGB (Deferred Renderer only)**; **Base Color in RGB (Deferred Renderer only)**; **Final Color (HDR) in Linear Working Color Space**; **Final Color (with tone curve) in Linear sRGB gamut**. |
| **Capture Every Frame** | Whether to update the capture's contents every frame. If disabled, the component will render once on load and then only when moved. |
| **Capture on Movement** | Whether to update the capture's contents on movement. It is disabled if you are going to capture manually from Blueprint. |
| **Always Persist Rendering State** | Whether to persist the rendering state even if **Capture Every Frame** is disabled. This enables velocities for Motion Blur and Temporal Anti-Aliasing (TAA) to be computed. |
| **Hidden Actors** | A list of selected Actors available in the level to hide in the scene capture. |
| **Show Only Actors** | A list of Actors available in the level that will be rendered by this scene capture when using the **Primitive Render Mode** for **Use ShowOnly List**. |
| **Max View Distance Override** | Sets the maximum render distance (in centimeters) for primitives rendered in the scene capture when values are greater than 0. This can be used to cull distant objects from a reflection if the reflecting plane is in an enclosed area like a hallway or room. |
| **Capture Sort Priority** | Sets the capture priority within the frame to sort scene capture on GPU to resolve interdependencies between multiple capture components. The highest value will come first. |
| **Use Ray Tracing if Enabled** | Whether to use ray tracing for this capture. Ray Tracing must be enabled in the project. |
| **View Lighting Channels** | Controls which lights affect this view. |
| **Profiling Event Name** | Sets a name for the profiling event when profiling the GPU. This is useful to know which planar reflection is being used when using multiple ones in your levels. |
| [REGION: tablesection]Advanced Properties [/REGION] |   |
| **Override Virtual Texture Throttle** | Cancels throttling of the virtual texture system during the scene capture, so virtual textures don't look blurry in the reflection. |
| **Capture GPU Next Render** | Captures a GPU frame for this scene capture the next time it renders. A GPU capture program must be connected. |
| **Dump GPU Next Render** | Run DumpGPU for this scene capture the next time it renders. |
| **Exclude From Scene Texture Extents** | Excludes this capture from scene texture size tracking. Use it for captures that render rarely, especially at very high resolutions. |
| **Finite Far Plane** | Requires **Max View Distance Override** to be greater than 0. Uses a finite far clipping plane, which excludes very distant rendering such as a translucent sky. |
| **General Show Flags** | Common features show flags that toggles some features and Actors from being rendered to the scene capture. For example, Anti-aliasing, Fog, Static and Skeletal Meshes, and more. |
| **Advanced Show Flags** | Common advanced features show flags that toggles some features and Actors from being rendered to the scene capture. For example, Foliage, Instanced Static Meshes, Paper 2D Sprites, and more. |
| **Post Processing Show Flags** | Toggles show flags for Bloom, Eye Adaptation, and Motion Blur from being rendered to the scene capture. |
| **Light Types Show Flags** | Toggles show flag for Sky Lighting from being rendered to the scene capture. |
| **Lighting Components Show Flags** | Toggles show flags for Ambient Occlusion and Dynamic Shadows from being rendered to the scene capture. |
| **Lighting Features Show Flags** | Toggles common show flags for Lighting features from being rendered to the scene capture. For example, Distance Field Ambient Occlusion (DFAO), Light Functions, Screen Space Reflections, and more. |
| **Hidden Show Flags** | Toggles show flags for Lighting and Post Processing from being rendered to the scene capture. |

## Planar Reflection Limitations

While Planar Reflections offer some very realistic reflections, these features do have a number of limitations which are listed below.

- Planar Reflections cause your entire scene to be rendered twice, so you'll want to budget half your frame time for it on the Rendering thread and GPU!
- Limit the number of Planar Reflections placed in the world. Oftentimes, one will still be too much.
- Size it appropriately, which enables it to be culled when not visible.
- The cost to render the Planar Reflection Actor comes directly from what is currently being rendered in the level. Scenes that are triangle and draw call heavy will suffer the most performance issues when this feature is enabled because those costs don't scale with Screen Percentage.

## Planar Reflection Performance

While enabling and using Planar Reflections in your project will give you crisp and reasonably accurate reflections, this option will have a direct impact on the project's performance. In the following section, we will take a look at the performance impact enabling Planar Reflections will have in a high-end PC project as well as a project that is geared towards mobile devices.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Examples below use the <strong>Kite & Infinity Blade Grass Lands</strong> project for demonstrating the performance impact of the Planar Reflections. You can find this project in the <strong>Marketplace</strong> of the <strong>Epic Games Launcher</strong>.",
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

### Planar Reflection Performance & Kite Demo

Due to the size and varying height of the Kite demos Landscape terrain, adding and then scaling a single Planar Reflection Actor to encompass the entire level would not work and could lead to very poor performance. Instead, Planar Reflection Actors were strategically placed and scaled to fit areas of the level that needed them. In the following image, we can see what the visual impact Planar Reflections have on water used the Kite demo.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104583,
  "caption_left": "Planar Reflections Off",
  "image_right_id": 27104584,
  "caption_right": "Planar Reflections On",
  "image_left": {
    "id": 27104583,
    "file_name": "10-plan-refl-ssr-reflections.png",
    "file_size": 1846746,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:32:02.065+00:00",
    "height": 700,
    "width": 1280,
    "storage_key": "8ea92990-a683-43ac-91a8-827aaadc6572",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104584,
    "file_name": "11-plan-refl-pr-reflections.png",
    "file_size": 1824155,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:32:02.145+00:00",
    "height": 700,
    "width": 1280,
    "storage_key": "ec76e187-4ca6-48a5-aaa9-c66602655f83",
    "context": "documentation"
  },
  "image_left_storage_key": "8ea92990-a683-43ac-91a8-827aaadc6572",
  "image_right_storage_key": "ec76e187-4ca6-48a5-aaa9-c66602655f83",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

While the visual impact Planar Reflections have on the level is quite dramatic, so is the impact they have on performance. If you take a look at the left hand image below, **Planar Reflection Off**, you will see that the entire level is taking 31 ms to render. If you take a look at the right hand image, **Planar Reflections On**, you will see that the entire level is taking 29.19 ms to render. On top of that, Planar Reflection are adding an additional 23.07 ms of rendering time bring the total time to render the scene with Planar Reflections enabled to around 52 ms.

|   |   |
| --- | --- |
| ![GPU Visualizer for Level with Planar Reflection Off](https://dev.epicgames.com/community/api/documentation/image/30711f18-4d31-4e37-9a65-84eba84374ec) | ![GPU Visualizer for Level with Planar Reflection On](https://dev.epicgames.com/community/api/documentation/image/1b806660-1952-4453-bd69-578d0e168a1f) |
| Planar Reflection Off | Planar Reflection On |
| *Click for full image* | *Click for full image* |

The reason why Planar Reflections are taking around 31 ms to render is due to the fully dynamic lighting and shadowing used in Kite. Levels that make use of Stationary / Precomputed lighting and shadowing will be much more efficient when rendered again for the Planar Reflection.

### Planar Reflection Performance & Infinity Blade Dungeons

Due to the size and layout of the Infinity Blade Elven Ruins map, only one Planar Reflection was needed and it was scaled to match the already existing water Static Mesh that was placed in the level. In the following images, we can see the visual impact adding a Planar Reflection has on the look of the water in the Elven Ruins map.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104585,
  "caption_left": "Planar Reflections Off",
  "image_right_id": 27104586,
  "caption_right": "Planar Reflections On",
  "image_left": {
    "id": 27104585,
    "file_name": "14-plan-refl-ssr-reflections-1.png",
    "file_size": 2232043,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:32:02.222+00:00",
    "height": 700,
    "width": 1280,
    "storage_key": "f7c04fcb-9a62-4f1c-b678-7febf0212f4e",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104586,
    "file_name": "15-plan-refl-pr-reflections-1.png",
    "file_size": 2203111,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:32:02.299+00:00",
    "height": 700,
    "width": 1280,
    "storage_key": "3e1ca6d5-b2ce-4968-a0f1-b4e7fcf5968b",
    "context": "documentation"
  },
  "image_left_storage_key": "f7c04fcb-9a62-4f1c-b678-7febf0212f4e",
  "image_right_storage_key": "3e1ca6d5-b2ce-4968-a0f1-b4e7fcf5968b",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

While adding a Planar Reflection makes the water look more lifelike, the impact it has on performance is quite small when compared to the Kite Demo. If you take a look at the image on the left hand side below, Planar Reflections Off, you can see that without Planar Reflections the scene is costing around 11 ms to render. If you take a look at the image on the right hand side, Planar Reflections On, you can see that with Planar Reflections cost around 1.67 ms to rendering bring the total time to render the level to around 13 ms.

|   |   |
| --- | --- |
| ![GPU Visualizer for Level with Planar Reflection Off](https://dev.epicgames.com/community/api/documentation/image/36f4f754-cf9f-48f6-9a2d-0cab9f0a0436) | ![GPU Visualizer for Level with Planar Reflection On](https://dev.epicgames.com/community/api/documentation/image/84cbe10f-f2f6-41e3-80af-a8fcf3c0e149) |
| Planar Reflection Off | Planar Reflection On |
| *Click for full image* | *Click for full image* |

The reason that Planar Reflections only cost 1.67 ms to render in the Elven Ruins map versus the 23.07 ms that it takes to render the Planar Reflections in the Kite Demo is due to how the Static Meshes and Materials that are used in the Elven Ruins were built. Since the Elven Ruins map and its content was designed for mobile devices, close attention was paid to the amount of triangles and Material instructions each asset used. Because of this, when Planar Reflections are enabled in the Elven Ruins map, they will cost less as the assets that are used in the map are greatly reduced in complexity and size when compared to the Kite Demo assets.
