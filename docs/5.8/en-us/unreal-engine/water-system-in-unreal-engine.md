# Water System

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/water-system-in-unreal-engine

> Application Version: 5.8

A collection of features, tools, and information about using the water rendering and meshing system.

The Water system enables you to create rivers, lakes, and oceans that all interact and work together with your Landscape terrains using a spline-based workflow. The Water system unifies the shading and mesh rendering pipeline, with surfaces that support physics interactions and fluid simulation with gameplay, such as ripples caused by footsteps or the wake behind a boat moving through the water.

## Enabling the Water System Plugin and Content

The Water system is a self-contained plugin that can be enabled/disabled depending on whether you need it for your project. The plugin enables the rendering and meshing system for water, and also provides example and default content for you to use.

To enable the Water system, use **Edit > Plugins** to open the **Plugins** browser. Search for the **Water** plugin and check its box to enable it.

![Water Plugin](https://dev.epicgames.com/community/api/documentation/image/c8e7d495-1f62-4993-b204-571a8ade28a7)

_Click image for full size._

> [!WARNING]
> Restart the editor for changes to take effect.

### Additional Water Plugin Content

The Water plugin also contains some default materials and content that can be used in your own projects or for exploration. You can find it in the Content Browser under the **Water Content** folder.

![Content Browser Settings](https://dev.epicgames.com/community/api/documentation/image/dbc0901a-a4c1-4b2a-8386-ee38f1b32581)

_Click image for full size._

![Water Content Folder](https://dev.epicgames.com/community/api/documentation/image/ec4cc7bc-1acb-43b3-a9b0-a4c1269d1bc9)

_Click image for full size._

> [!TIP]
> If you do not see this folder in your Content Browser, select **View Options** (located in the bottom-right) and check the boxes next to **Show Engine Content** and **Show Plugin Content**.

In this folder, there are example maps and content to try on your own, such as:

- Caustics generation
- Fluid simulation
- Physics simulation buoyancy Blueprints

## Getting Started

- [Water Meshing System and Surface Rendering](water-meshing-system-and-surface-rendering-in-unreal-engine.md) — An overview of how surface meshes and materials are used to render water.

- [Water Body Actors](water-body-actors-in-unreal-engine.md) — A look at the various water bodies available and how to use them to build worlds with the water system.

## Essentials

- [Simulating Waves Using The Water Waves Asset](simulating-waves-using-the-water-waves-asset-in-unreal-engine.md) — An overview of how to use the Water Waves Asset to drive wave simulation.

- [Water Buoyancy Component](water-buoyancy-component-in-unreal-engine.md) — A look at how to set up and use the Buoyancy Component to make objects float along water surfaces.

- [Single Layer Water Shading Model](single-layer-water-shading-model-in-unreal-engine.md) — An overview of the Single Layer Water Material shading model used to render physically based water surfaces.

- [Water Debugging and Scalability Options](water-debugging-and-scalability-options-in-unreal-engine.md) — A look at how you can debug and scale water to fit your project's needs.

## Additional Resources

[Video: V_Cbd9Qf](https://dev.epicgames.com/community/api/cms/videos/V_Cbd9Qf/embed.html)

[Video: V_cttCii](https://dev.epicgames.com/community/api/cms/videos/V_cttCii/embed.html)
