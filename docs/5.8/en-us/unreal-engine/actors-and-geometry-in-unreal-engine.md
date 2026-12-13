# Actors and Geometry

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/actors-and-geometry-in-unreal-engine

> Application Version: 5.8

Defines Actors and describes how to use them in level design. Also includes a rundown of the most common types of Actors.

An **Actor** is any object that can be placed into a Level, such as a camera, Static Mesh, or player start location. Actors support 3D transformations such as translation, rotation, and scaling. They can be created (spawned) and destroyed through gameplay code (C++ or Blueprints).

In C++, `AActor` is the base class of all Actors.

To create a Level, you place Actors into a Level (map), then move and scale them to create an environment, and add script to make them behave the way you want. This section covers the basic techniques of working with Actors, such as placing, selecting, and transforming Actors. It also covers some of the most commonly used Actor types.

## Working with Actors

- [Placing Actors](placing-actors-in-unreal-engine.md) — Shows how you can place Actors such as props, lights, and cameras into your Level.

- [Selecting Actors](selecting-actors-in-unreal-engine.md) — Overview of methods available for selecting Actors in the Level Editor viewport.

%understanding-the-basics/actors/transforming-actors:Topic%

- [Actor Snapping](actor-snapping-in-unreal-engine.md) — Overview of Actor snapping in Unreal Engine.

- [Actor Mobility](actor-mobility-in-unreal-engine.md) — Setting that controls whether an Actor can move or change in some way during gameplay.

- [Grouping Actors](grouping-actors-in-unreal-engine.md) — How to create and work with groups of Actors in Unreal Engine.

- [Merging Actors](merging-actors-in-unreal-engine.md) — How to merge two or more Static Mesh Actors into a single Actor in Unreal Engine.

## Common Actor Types

> [!NOTE]
>
> This is not a comprehensive list of every Actor type available in Unreal Engine. Some plugins and project templates add their own Actors, and certain Actors may not be available for all projects.

- [Physics Volume Actor](physics-volume-actor-in-unreal-engine.md) — Describes the properties of Physics Volumes in Unreal Engine.

- [Static Mesh Actors](static-mesh-actors-in-unreal-engine.md) — Place Static Mesh Actors in your Level to create your game world.

- [Skeletal Mesh Actors](skeletal-mesh-actors-in-unreal-engine.md) — Use Skeletal Mesh Actors to create player avatars and populate your game world.

- [Geometry Brush Actors](geometry-brush-actors-in-unreal-engine.md) — Guide to using BSP brushes to create level geometry in Unreal Engine.

- [Camera Actors](camera-actors-in-unreal-engine.md) — Understanding the fundamentals of Cameras in Unreal Engine.

- [Audio Volume Actor](audio-volume-actor-in-unreal-engine.md) — Audio Volume reference details

- [Player Start Actor](player-start-actor-in-unreal-engine.md) — Use Player Start Actors to set up starting locations for players.

- [Trigger Volume Actors](trigger-volume-actors-in-unreal-engine.md) — Actor that can be activated and cause events to occur in the Level.

- [Volume Actors](volume-actors-in-unreal-engine.md) — Reference for the different kinds of Volume Actors in Unreal Engine.

- [Pain-Causing Volume Actor](pain-causing-volume-actor-in-unreal-engine.md) — Pain-Causing Volume reference details

- [Decal Actors](decal-actors-in-unreal-engine.md) — A guide to using the Deferred Decal actor.

- [3D Text Actor](3d-text-actor-in-unreal-engine.md) — Guide to placing 3D Text and using it to create motion graphics.

- [Target Point Actors](target-point-actors-in-unreal-engine.md) — Guide to creating and using Target Actors.
