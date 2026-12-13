# Level Streaming

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/level-streaming-in-unreal-engine

> Application Version: 5.8

Asynchronously loading and unloading levels during play to decrease memory usage and create seamless worlds.

The Level Streaming feature makes it possible to load and unload map files into memory as well as toggle their visibility during play. This makes it possible to have worlds broken up
into smaller chunks so that only the relevant parts of the world are taking up resources and being rendered at any point. If done properly, this allows for the creation of very
large, seamless games that can make the player feel as if they are playing within a world that dwarfs them in size.

- [Level Streaming Overview](level-streaming-overview-in-unreal-engine.md) — Streaming Levels can be loaded with Level Streaming Volumes or programmatically with Blueprints or C++.
- [Level Streaming Volumes Reference](level-streaming-volumes-reference-in-unreal-engine.md) — Guide to using volumes to control the streaming of Levels based on the player's viewpoint.
- [Loading and Unloading Levels using Blueprints](loading-and-unloading-levels-using-blueprints-in-unreal-engine.md) — How to stream levels with a custom streaming Actor created with Blueprints
- [Loading and Unloading Levels using C++](loading-and-unloading-levels-using-cplusplus-in-unreal-engine.md) — How to stream levels with a custom streaming Actor created in C++
- [World Composition](world-composition-in-unreal-engine.md) — System for managing large worlds including origin shifting technology.
- [Level Streaming using Volumes](level-streaming-using-volumes-in-unreal-engine.md) — How to use volumes to control the streaming of Levels based on the player's viewpoint.

## World Composition

World Composition is a specific form of level streaming used to create large worlds. Levels are arranged in a planar grid, and streamed in as the player approaches them.

- [World Composition](world-composition-in-unreal-engine.md) — System for managing large worlds including origin shifting technology.

> [!WARNING]
> World Composition is a legacy system used for level streaming. We recommended you use [World Partition](world-partition-in-unreal-engine.md) for level streaming in projects using Unreal Engine 5.0 or later.
