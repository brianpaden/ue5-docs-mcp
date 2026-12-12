# Color Management with OpenColorIO

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/color-management-with-opencolorio-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unreal Engine 5 supports OCIO v2. For more information about the features included in OCIO v2, refer to the <a href=\"https://opencolorio.readthedocs.io/en/latest/upgrading_v2/how_to.html\">OCIO documentation</a>.",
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

[OpenColorIO](http://opencolorio.org/) (**OCIO**) is a color management system used primarily in film and virtual production. OCIO guarantees the colors of captured video remain consistent through the entire film pipeline. This pipeline includes initial camera capture, all the compositing applications that need to work with the captured media, and the final render.

**Unreal Engine** (UE) offers support for using OCIO to convert the colors of linear media in several ways:

- When you use media sources like captured clips or live feeds in your project, you can apply color conversion to make those media sources match your computer-generated elements in UE.
- You can use OCIO to apply color conversions to your Viewport and Play in Editor (PIE) windows. This means your reference frames in the editor will be consistent with your chosen color space.
- You can re-apply another color conversion to the composited feed you output from [Composure](https://dev.epicgames.com/documentation/unreal-engine/realtime-compositing-with-composure-in-unreal-engine?application_version=5.8). This helps make your CG elements and live frames blend more convincingly, while preserving the colors of the original shots faithfully.
- You can use Displays and Views to apply color conversions to multiple physical or virtual display devices from the same OCIO configuration.
- You can apply color space transformations to [nDisplay](https://dev.epicgames.com/documentation/unreal-engine/rendering-to-multiple-displays-with-ndisplay-in-unreal-engine?application_version=5.8) renders on monitors and LED walls.
- When you export a video through [Movie Render Queue](https://dev.epicgames.com/documentation/unreal-engine/movie-render-pipeline-in-unreal-engine?application_version=5.8#movie-render-queue), you can apply a color space transformation to your output video or image sequence.

All OCIO features in the engine rely on an **OpenColorIO Configuration Asset**, which you use to manage the color profiles that you want to work with.

The OpenColorIO Configuration Asset references an OCIO configuration (`.ocio`) file, which contains detailed specifications about multiple color profiles and how to transform between them. UE currently supports OCIO v2. For more details on OCIO configuration files, refer to the [OpenColorIO v2 documentation](https://opencolorio.readthedocs.io/en/latest/index.html).

This page contains links to documentation about creating an OpenColorIO Configuration Asset and applying color transformations in the engine.

## Quick Start

This page guides you through creating an OpenColorIO Configuration Asset.

- [Related Document](en-us/unreal-engine/opencolorio-quick-start-for-unreal-engine.md)

## Converting Colors in the Viewport

The Editor supports applying OCIO color conversions to the Level Viewport through **Viewport View Modes** and to Play in Editor mode through Blueprints. This page shows how to apply color transformations to the Level Viewport and Play in Editor mode.

- [Related Document](en-us/unreal-engine/apply-color-conversion-to-the-level-viewport-and-play-in-editor-with-opencolorio-in-unreal-engine.md)

## Converting Colors in Blueprints

This page describes how to use **Blueprints** to apply color transformations.

- [Related Document](en-us/unreal-engine/converting-colors-in-unreal-engine-blueprints.md)

## Converting Colors in nDisplay

[nDisplay](https://dev.epicgames.com/documentation/unreal-engine/rendering-to-multiple-displays-with-ndisplay-in-unreal-engine?application_version=5.8) supports applying OCIO color conversions to nDisplay renders for the entire cluster, the inner frustum, or individual cluster nodes. This can be useful for managing the color spaces of specific displays. This page explains how to use OCIO with nDisplay.

- [Related Document](en-us/unreal-engine/color-management-in-ndisplay-in-unreal-engine.md)

## Converting Colors in Movie Render Queue

[Movie Render Queue](https://dev.epicgames.com/documentation/unreal-engine/movie-render-pipeline-in-unreal-engine?application_version=5.8#movie-render-queue) supports applying OCIO color conversions to media exports. This page shows how to set the color conversion in Movie Render Queue.

- [Related Document](en-us/unreal-engine/cinematic-rendering-image-quality-settings-in-unreal-engine.md)

## Converting Colors in Composure

[Composure](https://dev.epicgames.com/documentation/unreal-engine/realtime-compositing-with-composure-in-unreal-engine?application_version=5.8) supports applying OCIO color conversions to input and output media. This page explains how to apply color transformations in Composure.

- [Related Document](en-us/unreal-engine/converting-colors-in-composure-with-opencolorio-in-unreal-engine.md)
