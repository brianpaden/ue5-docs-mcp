# Gameplay Systems

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-systems-in-unreal-engine

> Application Version: 5.8

How to create gameplay mechanics, behaviors, and conditions that make the virtual world responsive to players carrying out actions over time.

Gameplay Systems contains information about high-level gameplay programming and scripting in **Unreal Engine**(**UE**), with a focus on facilitating interaction between the player and the world.

- The [Gameplay Framework](gameplay-framework-in-unreal-engine.md) in UE includes Core Systems and frameworks for handling common gameplay elements such as [Actors](actors-in-unreal-engine.md), [Cameras](cameras-in-unreal-engine.md), [Components](components-in-unreal-engine.md), [Controllers](controllers-in-unreal-engine.md), [Game Rules](game-features-and-modular-gameplay-in-unreal-engine.md), [Game Mode](game-mode-and-game-state-in-unreal-engine.md), [Player Input](input-in-unreal-engine.md), [Gameplay Timers](gameplay-timers-in-unreal-engine.md), and [User Interfaces](user-interfaces-and-huds-in-unreal-engine.md).
- [Artificial Intelligence](artificial-intelligence-in-unreal-engine.md) describes the various systems available that can be used to create within UE such as [Behavior Trees](behavior-trees-in-unreal-engine.md), [Mass Entity System](making-interactive-experiences\artificial-intelligence\mass-entity), [State Trees](state-tree-in-unreal-engine.md), [Navigation System](making-interactive-experiences\artificial-intelligence\navigation), [Smart Objects](smart-objects-in-unreal-engine.md), [Environment Query System](environment-query-system-in-unreal-engine.md), [AI Perception Component](making-interactive-experiences\artificial-intelligence\ai-perception) and [Debugging](ai-debugging-in-unreal-engine.md).
- [Physics](physics-in-unreal-engine.md) contains various subsystems that calculate [Collision](collision-in-unreal-engine.md), [Raycasts](traces-with-raycasts-in-unreal-engine.md), [Chaos Destruction](chaos-destruction-in-unreal-engine.md), and simulate [physical actors](physics-bodies-in-unreal-engine.md), [Cloth Physics](cloth-simulation-in-unreal-engine.md) and [materials](physical-materials-in-unreal-engine.md) including [Hair Physics](hair-physics-in-unreal-engine.md).
- [Large World Coordinates](large-world-coordinates-in-unreal-engine-5.md) introduces support for double-precision data variant types in UE where extensive changes are being implemented across all engine systems to improve floating-point precision.
- [Data-Driven Gameplay Elements](data-driven-gameplay-elements-in-unreal-engine.md) helps mitigate the amount of work and complexity involved for games that have an extended lifetime. For example, some games may offer updates to users through an online service model. This model may adjust certain data parameters within that game to balance or add content based on user feedback.
- [Gameplay Ability System](gameplay-ability-system-for-unreal-engine.md) is a highly flexible framework for building the types of abilities and attributes that you might find in an RPG or MOBA title. You can build actions or passive abilities for the characters in your games to use, and status effects that can build up or wear down various attributes as a result of these actions, additionally you can implement "cooldown" timers or resource costs to regulate the usage of these actions, change the level of the ability and its effects at each level, activate particle, sound effects, and more.
- [Vehicles](vehicles-in-unreal-engine.md) is Unreal Engine's lightweight system for performing vehicle physics simulations.
- [Networking and Multiplayer](networking-and-multiplayer-in-unreal-engine.md) Modern multiplayer experiences require synchronizing vast amounts of data between large numbers of clients spread around the world. What data you send and how you send it is extremely important to providing a compelling experience to users since it can drastically affect how your project performs and feels
- The [Gameplay Tutorial](gameplay-tutorials-for-unreal-engine.md) guides in this section will provide a reference for how to use these features, as well as walkthroughs for how to re-create common mechanics and systems in games both in Blueprint and C++.

## Section Topic Directory

- [Artificial Intelligence](artificial-intelligence-in-unreal-engine.md) — Describes the systems available within Unreal Engine that can be used to create believable AI entities in your projects.
- [Data Driven Gameplay Elements](data-driven-gameplay-elements-in-unreal-engine.md) — Driving gameplay elements using externally stored data.
- [Gameplay Ability System](gameplay-ability-system-for-unreal-engine.md) — High-level view of the Gameplay Ability System
- [Gameplay Architecture](programming-with-cpp-in-unreal-engine.md) — Reference for creating and implementing gameplay classes.
- [Gameplay Camera System](gameplay-camera-system.md) — Documentation about the Gameplay Camera System in Unreal Engine.
- [Gameplay Targeting System](gameplay-targeting-system-in-unreal-engine.md) — An overview of the Gameplay Targeting System plugin framework in Unreal Engine.
- [Input](input-in-unreal-engine.md) — Different methods to create and setup input in Unreal Engine
- [Class Creation Basics](class-creation-basics-in-unreal-engine.md) — Examples showing how to create classes with Blueprints alone, C++ alone, and a combination of C++ and Blueprints.
- [Gameplay Framework](gameplay-framework-in-unreal-engine.md) — Core game systems such as game mode, player state, controllers, pawns, cameras, and so on.
- [Physics](physics-in-unreal-engine.md) — Chaos Physics is a light-weight physics simulation solution available in Unreal Engine.
- [Large World Coordinates](large-world-coordinates-in-unreal-engine-5.md) — An Overview to Large World Coordinates and how it is used in Unreal Engine 5.
- [Online Subsystems and Services](online-subsystems-and-services-in-unreal-engine.md) — Learn how to use online subsystems and services in Unreal Engine, including Epic Online Services.
- [Networking and Multiplayer](networking-and-multiplayer-in-unreal-engine.md) — Setting up networked games for multiplayer.
- [Mover](mover-in-unreal-engine.md) — Create movement with rollback networking support.
