# Render Settings and Formats

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-render-settings-and-formats-in-unreal-engine

> Application Version: 5.8

Customize your render output and visuals with render settings and formats for MRQ and MRG.

The Render Settings in Movie Render Queue are used to customize how your sequences are rendered. These include additional rendering processes such as anti-aliasing, custom console commands, output format, rendering mode, and more.

This guide covers the settings interface, the list of settings that can be added, and the ability to save your settings as presets.

#### Prerequisites

- You have completed the prerequisite steps from the **[Movie Render Queue](movie-render-pipeline-in-unreal-engine.md)** section of the Movie Render Pipeline page.

## Opening Render Settings

You can open the Render Settings window by clicking the **Settings** entry for your job.

![render settings window](https://dev.epicgames.com/community/api/documentation/image/7ff546b2-4aa4-42c6-89cd-e93a63ca87c6)

## Interface Overview

There are three main areas of the Render Settings window:

![render settings interface](https://dev.epicgames.com/community/api/documentation/image/ea3b708a-cd37-4476-a2c0-2171cd6a2e4e)

1. **Toolbar**: The toolbar contains a menu for adding additional settings and loading or saving the current setting list to a preset.
2. **Settings List**: The Settings List shows the current settings to apply to the job, and includes toggles to enable or disable them. Each setting is categorized into either **Exports**, **Rendering**, or **Settings**.
3. **Settings Details**: Shows the properties for the selected setting from the **Settings List**.

## Settings List

Clicking the **+ Setting** button will reveal the list of different settings you can add to your job. They are categorized into three groups; **Settings**, **Exports**, and **Rendering**.

![render settings list](https://dev.epicgames.com/community/api/documentation/image/b48d2011-726c-42f5-a2cc-47d065a5db68)

### Settings

The Settings category contains options for render quality options, console variables, and miscellaneous render options.

| Name | Description |
| --- | --- |
| [Output](cinematic-rendering-image-quality-settings-in-unreal-engine.md#output) | The Output setting controls your output file's directory, file name, frame rate, and output resolution. Your file name and directory path can be customized using `{token}` format strings. Output is a required setting and cannot be deleted from the settings window. |
| [Anti-Aliasing](cinematic-rendering-image-quality-settings-in-unreal-engine.md#anti-aliasing) | Anti-aliasing controls the number of samples used to produce the final render. There are two types of sampling that produce the render: **Spatial** and **Temporal**. |
| [Burn In](cinematic-rendering-image-quality-settings-in-unreal-engine.md) | Burn In enables adding custom watermarks to your render, which contain information about the render and shot. You can choose whether the Burn In is added to the final image, or is rendered to a separate layer. |
| [Camera](cinematic-rendering-image-quality-settings-in-unreal-engine.md#camera) | The Camera setting contains settings for the shutter timing and you can specify an overscan percentage to render extra pixels around the edges of your images. |
| [Color Output](cinematic-rendering-image-quality-settings-in-unreal-engine.md) | The Color Output setting overrides the engine's default color space settings with a custom **[OpenColorIO (OCIO)](color-management-with-opencolorio-in-unreal-engine.md)** configuration. You can also use it to disable the **Tone Curve** portion of post-processing even if not using an OCIO-based workflow. |
| [Console Variables](cinematic-rendering-image-quality-settings-in-unreal-engine.md) | Console Variables enables console commands to be designated when the render begins. This is useful when trying to apply quality settings that are too computationally expensive for real-time preview in the Editor. The variables will be reverted upon the render completing. |
| [Debug Options](cinematic-rendering-image-quality-settings-in-unreal-engine.md) | Debug Options contain options for debugging certain render behaviors. Typically you do not need to use these options unless you're troubleshooting issues within your renders. |
| [Game Overrides](cinematic-rendering-image-quality-settings-in-unreal-engine.md) | Game Overrides change several common game-related settings, such as Game Mode and Cinematic Quality settings. This is useful if the game's normal mode displays UI elements or loading screens that you do not want to capture. |
| [High Resolution](cinematic-rendering-image-quality-settings-in-unreal-engine.md) | The High Resolution settings enable the use of tiled renders to produce larger images without being constrained by maximum texture sizes or memory limits on GPUs. |

Visit **[Image Settings](cinematic-rendering-image-quality-settings-in-unreal-engine.md)** for a more comprehensive look at these options.

- [Export Formats](cinematic-rendering-export-formats-in-unreal-engine.md) — Output your render using a variety of formats in Movie Render Queue.
- [Image Settings](cinematic-rendering-image-quality-settings-in-unreal-engine.md) — Adjust the picture quality of your render with Movie Render Queue's Image Settings.
- [MRG Configuration Settings](mrg-configuration-settings-in-unreal-engine.md) — Advanced Settings for Movie Render Graph.
- [Movie Render Graph Nodes](movie-render-graph-nodes-in-unreal-engine.md) — Explore the settings and nodes available in Movie Render Graph.
- [MRG Overrides and Variables](mrg-overrides-and-variables-in-unreal-engine.md) — Learn how parameters are set and how you can override them at different levels.

### Exports

The Exports category controls what image, audio, and video format you want to output your sequence to.

| Name | Description |
| --- | --- |
| [Command Line Encoder](cinematic-rendering-export-formats-in-unreal-engine.md) | The Command Line Encoder can be used to create your own output format from third party software, such as FFmpeg. This setting requires an encoder executable and settings to be enabled in your Project Settings. |
| [Final Cut Pro XML](cinematic-rendering-export-formats-in-unreal-engine.md) | The Final Cut Pro XML format will output an XML file that can be read by Final Cut Pro and other video editing software that support this format. This is not supported in shipping builds. |
| **.bmp Sequence [8bit]** | Outputs the movie as a sequence of .bmp images. Pixel values are clamped in the [0-1] range, meaning that no HDR values are preserved. This applies sRGB encoding curve. |
| [EXR Sequence](cinematic-rendering-export-formats-in-unreal-engine.md) | Outputs the movie as a sequence of .exr images. HDR values are preserved but if the Tone Curve is enabled, linear values are scaled to approximately the [0-1] range with only the brightest highlights going above one. Disabling the Tone Curve writes linear values in the [0-100] range or more depending on the intensity of lights and other bright objects. No sRGB encoding curve is applied to .exr targets. |
| **.jpg Sequence [8bit]** | Outputs the movie as a sequence of .jpg images. Applies sRGB encoding curve. |
| **.png Sequence [8bit]** | Outputs the movie as a sequence of .png images. Applies sRGB encoding curve. Transparency is supported by enabling Enable Alpha Channel Support in Post Processing project setting. |
| [WAV Audio](cinematic-rendering-export-formats-in-unreal-engine.md) | Outputs a .wav audio file alongside any other output formats you have selected. |
| [Apple ProRes Video Codecs](cinematic-rendering-export-formats-in-unreal-engine.md) | Outputs a .mov file using Apple ProRes, which is Apple's high-quality, lossy video compression codec. This requires the Apple ProRes Media plugin to be enabled. |
| [Avid DNx Video Codecs](cinematic-rendering-export-formats-in-unreal-engine.md) | Outputs a movie file using Avid DNx, which is a high-definition lossy video codec. This requires the Avid DNxHR/DNxMXF Media plugin to be enabled. |
| **Prestreaming Recorder** | The Prestreaming Recorder is used to create render caches for cinematics using **Virtual Textures** or **Nanite**. |

> [!NOTE]
> More than one export item can be specified for any given sequence. For example, you may choose to export your sequence as both a **.jpg image sequence** and **.wav audio file** to combine in your video editing software.

Visit the **[Export Formats](cinematic-rendering-export-formats-in-unreal-engine.md)** page for a more comprehensive look at these options.

- [Export Formats](cinematic-rendering-export-formats-in-unreal-engine.md) — Output your render using a variety of formats in Movie Render Queue.
- [Image Settings](cinematic-rendering-image-quality-settings-in-unreal-engine.md) — Adjust the picture quality of your render with Movie Render Queue's Image Settings.
- [MRG Configuration Settings](mrg-configuration-settings-in-unreal-engine.md) — Advanced Settings for Movie Render Graph.
- [Movie Render Graph Nodes](movie-render-graph-nodes-in-unreal-engine.md) — Explore the settings and nodes available in Movie Render Graph.
- [MRG Overrides and Variables](mrg-overrides-and-variables-in-unreal-engine.md) — Learn how parameters are set and how you can override them at different levels.

### Rendering

The Rendering category contains options for outputting different view-mode images and render passes.

| Name | Description |
| --- | --- |
| **Deferred Rendering** | Outputs the final image for the sequence, matching what you see in the viewport. |
| **Deferred Rendering (Detail Lighting)** | Outputs using a special shader variation which only displays lighting combined with normal maps. Can be useful to show off the geometry of a Level. |
| **Deferred Rendering (Lighting Only)** | Similar to Detail Lighting but without normal maps affecting the lighting. |
| **Path Tracer** | Displays path-tracing data as it is calculated for each frame. Not all rendering features are supported by the Path Tracer at this time. |
| **Deferred Rendering (Reflections Only)** | Outputs using a special shader variation which makes everything in the world reflective. |
| **Deferred Rendering (Unlit)** | Outputs using a special shader variation which displays only base color, with no lighting information. |
| **UI Renderer** | Includes any UMG widgets that have been added to the viewport in the output render. This is an experimental feature. |
| **Object Ids (Limited)** | The Object Ids render pass outputs an image where components in the scene are assigned an ID. IDs can be grouped individually, or based on other factors such as material, folder, or Actor name. This requires the Movie Render Queue Additional Passes plugin to be enabled. Object Ids are not supported in shipping builds. |

Visit the **[Render Passes](cinematic-render-passes-in-unreal-engine.md)** Page for a more comprehensive look at these options.

- [Render Passes](cinematic-render-passes-in-unreal-engine.md) — Learn about the different render pass layers in Movie Render Queue.

## Presets

By default, render settings are temporarily set for your editor session and will be lost once the session is closed. You can save your settings as **Presets** to allow for project-wide sharing or for different settings to be used for different sequences.

There are two types of presets that can be saved and reused: **Master** and **Shot**.

### Master

Master presets are meant to be applied to the top-level job in order to propagate their settings to the camera cuts beneath them.

To save your current settings as a master config, click **Load/Save Preset** and select **Save As Preset**. You will then be prompted to save a **Movie Pipeline Master Config Asset**.

![save render job preset](https://dev.epicgames.com/community/api/documentation/image/61533777-f0ab-4a25-bd7f-1898b302e18d)

You can then apply this preset to a job in your queue by clicking the dropdown menu in the settings field and selecting the saved **Movie Pipeline Master Config Asset**.

![apply render job preset](https://dev.epicgames.com/community/api/documentation/image/f4a984a6-0fb5-40e3-9a67-bdd5684e9452)

### Shot

Shot presets allow for overriding render settings per camera in your render. These may be useful if certain shots in your cinematic sequence require different settings from those that are being applied from the Master.

To save and use Shot presets, expand a job in your render queue to view its child cameras. Each camera has its own settings field that can be overwritten. Click one of the **Edit** fields to open the settings window for that camera.

![shot render settings](https://dev.epicgames.com/community/api/documentation/image/7e885501-4b8a-4cf9-808d-05059cb9b7ce)

You can add settings by clicking the **+ Setting** button and selecting a setting from the list.

> [!NOTE]
> You cannot add **Export** category settings or change the output directory for shot settings, as settings at this level cannot conflict with required settings from the Master.

To save your current settings as a shot preset, click **Load/Save Preset** and select **Save As Preset**. You will then be prompted to save a **Movie Pipeline Shot Config Asset**.

![save render shot preset](https://dev.epicgames.com/community/api/documentation/image/b83c0b60-28e8-42f8-af14-ceeb281d8b11)

Similar to applying a Master preset, you can apply this preset to a specific shot in your queue by clicking the dropdown menu in the settings field and selecting the saved **Movie Pipeline Shot Config Asset**.

> [!NOTE]
> Master and Shot Config Assets are different asset types and cannot be used interchangeably.

### Editing Presets

When you have assigned a preset in the Settings column, it will change to match that preset's name. If you click a preset you will be taken to the configuration editor where you can edit the configuration. **These edits do not change the preset asset**, they are only modifying a temporary copy of that preset.

If you would like to modify the presets directly, you have two options:

- You can open the editor through the Movie Render Queue UI and choose **Save as Preset** and overwrite the preset that already exists.
- You can open and edit them directly by double-clicking them in the Content Browser. This will bring up an editor from which you can add settings, edit their values and save the changes using the asset's **Save** buttons.
