# Hardware Ray Tracing and Path Tracing Features

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ray-tracing-and-path-tracing-features-in-unreal-engine

> Application Version: 5.8

Explore topics for setting up and using real-time hardware ray tracing and path tracing to render scenes using ray-traced lighting features.

Ray Tracing techniques have long been used in film, television, and visualization for rendering photo-realistic images, but often it required powerful computers and time to render individual images (or frames). For architectural visualization, this can often mean hours of rendering. For film and television, it can take many hours or even days to render high-quality image sequences.

Unreal Engine uses its own ray tracing code base that is shared with both its real-time and offline rendering paths. Real-Time Ray Tracing is an optimized path to work in real-time to render scenes, such as interactive experiences or in games. The offline path uses the built-in Path Tracer to generate uncompromised renderings of scenes. It works seamlessly with the [Movie Render Queue](movie-render-pipeline-in-unreal-engine.md#movie-render-queue) to output the highest quality frame renders.

Explore the topics below to learn more about these paths and how you can use them in your own projects.

## Ray Tracing in Unreal Engine

Ray Tracing in Unreal Engine supports two modes:

- A hybrid **Ray Tracer** that couples ray tracing capabilities with traditional raster techniques for real-time rendering.
- A **Path Tracer** for generating high quality, compromise-free rendered results.

## System Requirements

The following system requirements must be met to use Ray Tracing and Path Tracing features of Unreal Engine:

| System Requirements |   |
| --- | --- |
| **Operating System** | [Windows 10 RS5 (Build 1809) or later](https://support.microsoft.com/en-us/help/4028685/windows-10-get-the-update) > [!NOTE] > Verify your Windows build by typing **winver** in the Windows search bar. Vulkan Desktop on Linux and Windows For details on what operating system builds are needed, see [Hardware and Software Specifications](hardware-and-software-specifications-for-unreal-engine.md). |
| **GPU** | A graphics card that supports DirectX Raytracing (DXR), using the latest device drivers. Your project must also target Shader Model 6 (SM6). > [!NOTE] > For more information, see NVIDIA's site [here](https://www.nvidia.com/en-us/geforce/news/geforce-gtx-dxr-ray-tracing-available-now). |
| **Unreal Engine Version** | 5.0 and Later |
| **Unreal Engine Rendering Path** | Deferred Path |

## Overviews

- [Hardware Ray Tracing](hardware-ray-tracing-in-unreal-engine.md) — An overview of the features that use hardware to render real-time ray traced results.

- [Path Tracer](path-tracer-in-unreal-engine.md) — Learn about the Path Tracer and how you can use it to render high quality images for final shots and ground truth comparisons against the real-time rendered scenes.

## Guides

- [Ray Tracing Performance Guide](ray-tracing-performance-guide-in-unreal-engine.md) — A selection of topics for improving performance of ray tracing features in your projects.

- [Hardware Ray Tracing Tips and Tricks](hardware-ray-tracing-tips-and-tricks-in-unreal-engine.md) — A collection of topics to aid with development of projects using hardware ray tracing features.

- [Rendering High Quality Frames with Movie Render Queue](rendering-high-quality-frames-with-movie-render-queue-in-unreal-engine.md) — A how-to guide for configuring the Unreal Engine Movie Render Queue feature to get high-quality cinematics—particularly when using ray tracing.

## Reference

- [Hardware Ray Tracing and Path Tracer Features Properties](ray-tracing-and-path-tracer-features-properties-in-unreal-engine.md) — A listing of all available properties setting for Ray Tracing and Path Tracer features.
