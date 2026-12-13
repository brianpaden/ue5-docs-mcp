# Hierarchical Level of Detail

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/hierarchical-level-of-detail-in-unreal-engine

> Application Version: 5.8

Information on the Hierarchical Level of Detail system in Unreal Engine

A complex level in Unreal Engine contains hundreds of detailed Static Mesh assets that combine together to build a virtual world. With this level of detail, it can become difficult to load a multi-kilometer level all at once.

The Hierarchical Level of Detail (HLOD) system can be used to organize multiple Static Mesh Actors and combine them into a single proxy mesh and Material at long view distances. This helps reduce the number of Actors that need to be rendered for the scene, which reduces the number draw calls per frame and increases performance. This is especially useful when working with large open worlds.

- [Building Hierarchical Level of Detail Meshes](building-hierarchical-level-of-detail-meshes-in-unreal-engine.md) — This how to covers how to generate the HLOD meshes for your HLOD enabled Unreal Engine 5 project.

- [Hierarchical Level of Detail Overview](hierarchical-level-of-detail-overview-in-unreal-engine.md) — Overview of the Hierarchical Level of Detail system in Unreal Engine 4

- [Hierarchical Level of Detail Outliner](hierarchical-level-of-detail-outliner-in-unreal-engine.md) — A reference page for the interface elements and properties found in the Hierarchical LOD Outliner.
