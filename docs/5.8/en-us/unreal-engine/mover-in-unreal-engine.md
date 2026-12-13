# Mover

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mover-in-unreal-engine

> Application Version: 5.8

Create movement with rollback networking support.

**Mover** is an Unreal Engine plugin that supports modular actor movement with rollback networking using the **Network Prediction Plugin** or **Chaos’ Networked Physics** system. The plugin empowers gameplay developers to craft motion without requiring networking expertise.

In addition to the documentation in this section, you can watch [An Introduction to the Mover Plugin | Unreal Fest 2024](https://www.youtube.com/watch?v=P4IKS5k47Wg) to learn more about the Mover plugin.

[Video: An Introduction to the Mover Plugin | Unreal Fest 2024](https://www.youtube.com/watch?v=P4IKS5k47Wg)

You can also find additional information in the `README.md` file in your Unreal Engine directory under `\Engine\Plugins\Experimental\Mover\`.

> [!NOTE]
> We intend for the Mover plugin to become the next-generation approach to character movement and eventually replace the **Character Movement Component (CMC)** system. However, the Mover plugin is currently experimental, so many features still need to be completed, and the APIs, properties, and data formats are subject to change.
>
> Even after Mover is production-ready, we intend to support the CMC system for the foreseeable future and will give plenty of notice to any potential deprecation plans.

## Topics

- [Mover Features and Concepts](mover-features-and-concepts-in-unreal-engine.md) — Learn about the MoverComponents, movement modes, and more.
- [Comparing Mover and Character Movement Component](comparing-mover-and-character-movement-component-in-unreal-engine.md) — Understand the differences between the movement systems.
- [Mover Examples](mover-examples-in-unreal-engine.md) — A guide to the example content included in the Mover Examples plugin.
- [Build a Parkour Platforming Game with Mover](mover-00-build-a-platformer-course-with-mover.md) — Learn to use C++, Mover, and Blueprints to build a Pawn with a fluid, fast-paced moveset that can traverse a parkour-style obstacle course.
- [Mover Debugging Reference](mover-debugging-reference-for-unreal-engine.md) — Learn how to debug your Mover project.
