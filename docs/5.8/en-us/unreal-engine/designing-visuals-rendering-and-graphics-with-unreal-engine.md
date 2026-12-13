# Designing Visuals, Rendering, and Graphics

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/designing-visuals-rendering-and-graphics-with-unreal-engine

> Application Version: 5.8

Rendering subsystem including lighting and shadowing, materials and textures, visual effects, and post processing.

Unreal Engine's rendering system is the core of its industry-leading visuals for designing interactive real-time experiences. Here, you'll learn about the features, concepts, and tools used to design and develop your projects that can scale from cinematic film and television quality to next-gen console and mobile platforms with remarkable fidelity.

The topics below can help you in setting up and managing your textures and materials applied to surfaces, learning about conceptual lighting techniques that can be applied when [building your virtual worlds](building-virtual-worlds/lighting-and-shadows), creating stunning visual effects, optimizing and debugging content for performance, and much more.

## Unreal Engine 5 Rendering Features and Tools

- [Lumen Global Illumination and Reflections](lumen-global-illumination-and-reflections-in-unreal-engine.md) — Take a look at a high-level overview of Lumen's dynamic global illumination and reflections features.

- [Lumen Technical Details](lumen-technical-details-in-unreal-engine.md) — Dive into the technical details of using Lumen's global illumination and reflections features with software or hardware ray tracing.

- [Nanite Virtualized Geometry](nanite-virtualized-geometry-in-unreal-engine.md) — Learn about Nanite's virtualized geometry system and how it achieves pixel scale detail and high object counts.

- [Virtual Shadow Maps](virtual-shadow-maps-in-unreal-engine.md) — Learn about the high-resolution shadow techniques designed with film-quality assets and large dynamically lit open worlds in mind.

- [Substrate Materials](substrate-materials-in-unreal-engine.md) — Topics and reference about using the Substrate Materials framework.

- [Path Tracer](path-tracer-in-unreal-engine.md) — Learn about the Path Tracer and how you can use it to render high quality images for final shots and ground truth comparisons against the real-time rendered scenes.

- [GPUDump Viewer Tool](gpudump-viewer-tool-in-unreal-engine.md) — A multi-platform command that dumps intermediary RDG textures and buffers to disk for investigating and debugging rendering issues.

- [Render Dependency Graph](render-dependency-graph-in-unreal-engine.md) — An immediate-mode API which records render commands into a graph data structure to be compiled and executed.

## Art Setup and Tools

- [Textures](textures-in-unreal-engine.md) — Topics that discuss how and where texture assets are used.

- [Materials](unreal-engine-materials.md) — Controlling the appearance of surfaces in the world using shaders.

- [Physically Based Materials](physically-based-materials-in-unreal-engine.md) — An overview of the primary physically based Material inputs and how best to use them.

- [UV Editor](uv-editor-in-unreal-engine.md) — Overview of the UV Editor interface and tools.

## Lighting Concepts and Features

- [Lighting the Environment](lighting-the-environment-in-unreal-engine.md) — Topics that demonstrate features and tools for lighting scenes.

- [Global Illumination](global-illumination-in-unreal-engine.md) — A collection of topics on the global illumination options available to choose from.

- [Lumen Global Illumination and Reflections](lumen-global-illumination-and-reflections-in-unreal-engine.md) — Take a look at a high-level overview of Lumen's dynamic global illumination and reflections features.

- [Lumen Technical Details](lumen-technical-details-in-unreal-engine.md) — Dive into the technical details of using Lumen's global illumination and reflections features with software or hardware ray tracing.

- [Virtual Shadow Maps](virtual-shadow-maps-in-unreal-engine.md) — Learn about the high-resolution shadow techniques designed with film-quality assets and large dynamically lit open worlds in mind.

- [Heterogeneous Volumes](heterogeneous-volumes-in-unreal-engine.md) — Use the Heterogeneous Volume component to render volume-domain materials that sample from Sparse Volume Textures.

- [Sparse Volume Textures](sparse-volume-textures-in-unreal-engine.md) — An asset that stores baked simulation data representing volumetric media, such as smoke, fire, and water.

- [Hardware Ray Tracing and Path Tracing Features](ray-tracing-and-path-tracing-features-in-unreal-engine.md) — Explore topics for setting up and using real-time hardware ray tracing and path tracing to render scenes using ray-traced lighting features.

- [Direct Lighting](features-and-properties-of-lights-in-unreal-engine.md) — An overview of the various properties and features that lights support.

- [Light Types and Their Mobility](light-types-and-their-mobility-in-unreal-engine.md) — The available types of lights to choose from and how their mobility settings affect lighting in the scene.

- [Environmental Light with Fog, Clouds, Sky and Atmosphere](environmental-light-with-fog-clouds-sky-and-atmosphere-in-unreal-engine.md) — Components and tools that enable users to build immersive worlds with environment lighting from fog, clouds, sky and atmosphere.

- [Mesh Distance Fields](mesh-distance-fields-in-unreal-engine.md) — An overview of Mesh Distance Fields and its available features that you can use when developing your games.

- [Reflections Environment](reflections-environment-in-unreal-engine.md) — Systems for how reflections are captured and displayed on reflective surfaces.

- [Shadowing](shadowing-in-unreal-engine.md) — An overview of available shadowing methods and the properties they support.

## General Rendering Features

- [Rendering Components](rendering-components-in-unreal-engine.md) — Outlines different types of Rendering Components, including Particle Systems, Decals, and Billboards.

- [Skeletal Mesh Rendering Paths](skeletal-mesh-rendering-paths-in-unreal-engine.md) — A high-level overview of the rendering paths available for Skeletal Meshes.

- [Rendering High Quality Frames with Movie Render Queue](rendering-high-quality-frames-with-movie-render-queue-in-unreal-engine.md) — A how-to guide for configuring the Unreal Engine Movie Render Queue feature to get high-quality cinematics—particularly when using ray tracing.

- [Landscape Materials](landscape-materials-in-unreal-engine.md) — A reference guide to Landscape Materials and how to use them with your terrain.

- [Creating and Using LODs](creating-and-using-lods-in-unreal-engine.md) — How To Create and Use LODs.

- [Understanding Lightmapping in Unreal Engine](understanding-lightmapping-in-unreal-engine.md) — Techniques and guidelines for setting up lightmap UVs for Static Meshes.

- [Generating Lightmap UVs](generating-lightmap-uvs-in-unreal-engine.md) — An overview of generating your own lightmap UVs in Unreal Engine.

## Visuals and System Tools

- [Post Process Effects](post-process-effects-in-unreal-engine.md) — Learn about the effects that can be applied through placed-volumes and cameras. These art-directed effects can define the look and feel of your scenes with coloring, tonemapping, lighting, and more.

- [Creating Visual Effects](creating-visual-effects-in-niagara-for-unreal-engine.md) — Use Unreal Engine's Niagara visual effects system to create and preview particle effects in real time.

- [Forward Shading Renderer](forward-shading-renderer-in-unreal-engine.md) — Describes the advantages of using the Forward Shading Renderer.

- [Orthographic Camera](orthographic-camera-in-unreal-engine.md) — An overview of setting up a camera with Orthographic projection.

## Performance and Debugging

- [Optimizing and Debugging Projects for Real-Time Rendering](optimizing-and-debugging-projects-for-realtime-rendering-in-unreal-engine.md) — Concepts and approaches to optimizing and debugging your projects for real-time rendering with features and tools available in Unreal Engine.

- [Nanite Virtualized Geometry](nanite-virtualized-geometry-in-unreal-engine.md) — Learn about Nanite's virtualized geometry system and how it achieves pixel scale detail and high object counts.

- [Anti-Aliasing and Upscaling](anti-aliasing-and-upscaling-in-unreal-engine.md) — A high level overview of the Anti Aliasing options available in Unreal Engine.

- [Temporal Super Resolution](temporal-super-resolution-in-unreal-engine.md) — A high-level overview of the Anti Aliasing options available in Unreal Engine.

- [Virtual Texturing](virtual-texturing-in-unreal-engine.md) — An overview of the available virtual texturing methods in Unreal Engine.

- [Visibility and Occlusion Culling](visibility-and-occlusion-culling-in-unreal-engine.md) — An overview of available visibility and occlusion culling methods.

- [Using RenderDoc with Unreal Engine](using-renderdoc-with-unreal-engine.md) — RenderDoc is a standalone open-source graphics debugger that you can use to perform single-frame captures and inspect them.

- [GPUDump Viewer Tool](gpudump-viewer-tool-in-unreal-engine.md) — A multi-platform command that dumps intermediary RDG textures and buffers to disk for investigating and debugging rendering issues.

- [Texture Streaming](texture-streaming-in-unreal-engine.md) — System for loading and unloading textures into and out of memory during gameplay.

- [Render Resource Viewer](render-resource-viewer-in-unreal-engine.md) — A tool to assist in identifying resources and their assets allocated to GPU memory.

## Mobile Rendering and Visualization

- [Mobile Rendering Features](mobile-rendering-features-in-unreal-engine.md) — Learn about Unreal Engine's mobile rendering path.

- [Mobile Previewer](https://dev.epicgames.com/documentation/unreal-engine/using-the-mobile-previewer-in-unreal-engine?application_version=5.5) — Previewing your games inside the Unreal Engine is based on the selected Mobile Platforms.

## Visualization Tools

- [Path Tracer](path-tracer-in-unreal-engine.md) — Learn about the Path Tracer and how you can use it to render high quality images for final shots and ground truth comparisons against the real-time rendered scenes.

- [HDRI Backdrop Visualization Tool](hdri-backdrop-visualization-tool-in-unreal-engine.md) — A Blueprint tool to quickly set up product visualization using an HDR image projection with real-time lighting and shadowing.

- [Sun and Sky Actor](sun-and-sky-actor-in-unreal-engine.md) — A tool that provides a time of day system that is geographically accurate for location, date, and time.

- [Geographically Accurate Sun Positioning Tool](geographically-accurate-sun-positioning-tool-in-unreal-engine.md) — A tool giving you fine control over the Sun's geographic location based on latitude, longitude, date, and time.

## Third-Party Tools

- [Third-Party Rendering Tools and Plugins](thirdparty-rendering-tools-and-plugins-in-unreal-engine.md) — A listing of third-party tools and plugins that are available.

## Graphics Programming

- [FShaderCache](fshadercache-in-unreal-engine.md) — The FShaderCache provides mechanisms for reducing shader hitching in-game.
- [Mesh Drawing Pipeline](mesh-drawing-pipeline-in-unreal-engine.md) — Guide to adding custom mesh passes and understanding Unreal Engine's mesh drawing performance characteristics.
- [Graphics Programming Overview](graphics-programming-overview-for-unreal-engine.md) — Information for graphics programmers working with the rendering systems and writing shaders.
- [Parallel Rendering Overview](parallel-rendering-overview-for-unreal-engine.md) — An overview of parallel rendering.
- [Render Dependency Graph](render-dependency-graph-in-unreal-engine.md) — An immediate-mode API which records render commands into a graph data structure to be compiled and executed.
- [Shader Development](shader-development-in-unreal-engine.md) — Information for graphics programmers writing shaders.
- [AsyncCompute](asynccompute-in-unreal-engine.md) — AsyncCompute is a hardware feature that interleaves different GPU tasks to improve efficiency.
- [Shaders in Plugins](shaders-in-plugins-for-unreal-engine.md) — Information on creating and using shaders in plugins.
- [Threaded Rendering](threaded-rendering-in-unreal-engine.md) — Information for graphics programmers working with the threaded renderer.

- [Large World Coordinates Rendering Overview.](large-world-coordinates-rendering-in-unreal-engine-5.md) — An overview of Rendering Large World Coordinates.

## Artificial Intelligence / Machine Learning

- [Neural Network Engine](neural-network-engine-in-unreal-engine.md) — A collection of topics related to using artificial intelligence through Unreal Engine's neural network engine.
