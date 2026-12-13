# Hair Rendering and Simulation

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/hair-rendering-and-simulation-in-unreal-engine

> Application Version: 5.8

Information on rendering, simulation, creation, and editing of hair grooms in Unreal Engine.

Unreal Engine's groom rendering and simulation system uses a strand-based workflow to render each individual strand of hair with physically accurate motion, enabling artists to simulate and render hundreds of thousands (or more) photo-real hairs in real-time. Traditionally, hair created for use in real-time projects has been created using card-based techniques, or other similar approximations. The groom system in Unreal Engine manages and utilizes these methods, as well.

![Example of Groom using Strands and Cards](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/20fa603f-9b5b-407a-874f-a9954e9fec88/groom-card-strands-example.png)

MetaHuman character example with grooms showing their strands (left) and cards (right).

## Getting Started

- [Groom Simulation and Rendering Quick Start Guide](hair-simulation-and-rendering-quick-start-guide-in-unreal-engine.md) — A guide to getting started using hair rendering and simulation with characters in your project.

- [Setting Up a Project to use Grooms](setting-up-a-project-for-grooms-in-unreal-engine.md) — Setup your projects to import and render groom assets.

%working-with-content/hair-rendering/groom-platform-support:Topic%

- [Importing Grooms](importing-grooms-into-unreal-engine.md) — Learn about importing grooms into your project and about the groom importer settings.

- [Groom Components and Assets](groom-components-and-assets-in-unreal-engine.md) — The assets and components to use and render grooms.

- [Groom Asset Editor](groom-asset-editor-user-guide-in-unreal-engine.md) — A reference and user guide for the managing attributes and editing Groom Assets.

%working-with-content/hair-rendering/hair-card-generator:Topic%

## Additional Topics

- [Groom Strands](groom-strands-in-unreal-engine.md) — Configure settings for strand geometry.

- [Setting Up Bindings for Grooms](setting-up-bindings-for-grooms-in-unreal-engine.md) — Learn how to bind groom components to skeletal meshes.

- [Groom Interpolation](groom-interpolation-in-unreal-engine.md) — Define how a groom's curves should move with respect to skinned meshes and phyics simulation.

- [Enabling Physics Simulation on Grooms](enabling-physics-simulation-on-grooms-in-unreal-engine.md) — Learn how to enable and configure physics on grooms.

- [Setting Up Level of Detail for Grooms](setting-up-level-of-detail-for-grooms-in-unreal-engine.md) — Learn how you can set up and manage level of detail groups for your grooms.

- [Setting Up Cards and Meshes for Grooms](setting-up-cards-and-meshes-for-grooms-in-unreal-engine.md) — Set up and assign cards and meshes to levels of detail for your groom.

- [Groom Materials](groom-materials-in-unreal-engine.md) — Manage materials for your grooms.

- [Generating Groom Textures](generating-groom-textures-in-unreal-engine.md) — Create follicle and strands textures for groom assets.

- [Setting Up A Groom Deformer Graph](setting-up-a-groom-deformer-graph-in-unreal-engine.md) — Use deformer graphs to define groom behaviors with mesh deformations.

- [Groom Caches](using-groom-caches-with-hair-in-unreal-engine.md) — An overview of using imported Groom Caches with grooms.

- [Groom Scalability and Performance](groom-scalability-and-performance-with-unreal-engine.md) — Learn about using scalability options for you grooms and optimizing them for your projects.

- [Debugging Grooms](debugging-grooms-in-unreal-engine.md) — An overview of the ways in which you can debug grooms.

- [Alembic for Grooms Specification](using-alembic-for-grooms-in-unreal-engine.md) — Describes guidelines for exporting Grooms as Alembic files for use with Unreal Engine.

- [XGen Guidelines for Groom Creation](xgen-guidelines-for-hair-creation-in-unreal-engine.md) — Describes guidelines for exporting grooms as Alembic files for use with Unreal Engine.

## Additional Resources

* [MetaHuman Creator](https://www.unrealengine.com/metahuman)
