# Networking and Multiplayer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-and-multiplayer-in-unreal-engine

> Application Version: 5.8

Setting up networked games for multiplayer.

Modern multiplayer experiences require synchronizing vast amounts of data between large numbers of clients spread around the world. What data you send and how you send it is extremely important to providing a compelling experience to users since it can drastically affect how your project performs and feels. In **Unreal Engine (UE)**, **Replication** is the name for the process of synchronizing data and procedure calls between clients and servers. The Replication system provides a higher-level abstraction along with low-level customization to make it easier to deal with all the various situations you might encounter when creating a project designed for multiple simultaneous users.

## Basics

- [Networking Overview](networking-overview-for-unreal-engine.md) — Learn about networking in Unreal Engine including fundamental concepts and the available replication systems.

- [Multiplayer Programming Quick Start](multiplayer-programming-quick-start-for-unreal-engine.md) — Create a simple multiplayer game in C++.

## Managing Sessions

- [Travelling in Multiplayer](travelling-in-multiplayer-in-unreal-engine.md) — An overview of how travelling works in multiplayer.

## Network Multiplayer Programming

- [Actor Network Dormancy](actor-network-dormancy-in-unreal-engine.md) — Optimize your multiplayer game by effectively using dormancy.

- [Replicate Actor Properties](replicate-actor-properties-in-unreal-engine.md) — Property replication, conditional replication, custom conditions, and object references.

- [Actor Component Replication](replicating-actor-components-in-unreal-engine.md) — Learn how to replicate actor-owned components.

- [Object Replication](replicating-uobjects-in-unreal-engine.md) — Learn how to replicate UObjects.

- [Online Beacons](using-online-beacons-in-unreal-engine.md) — Mechanism for lightweight interactions between servers and clients.

## Iris Replication System

- [Introduction to Iris](introduction-to-iris-in-unreal-engine.md) — Learn about the design and components of Iris as well as how to configure your project to use Iris.

- [Migrate to Iris](migrate-to-iris-in-unreal-engine.md) — Learn what has changed between the existing replication systems and Iris.

- [Components of Iris](components-of-iris-in-unreal-engine.md) — Learn more about the primary components of the Iris replication system and how to use them.

- [Glossary of Iris Terms](glossary-of-iris-terms-in-unreal-engine.md) — Glossary page for Iris terminology.

## Replication Graph

- [Replication Graph](replication-graph-in-unreal-engine.md) — Overview of the Replication Graph feature and Replication Graph Nodes.

## Replay System

- [Replay System](using-the-replay-system-in-unreal-engine.md) — Overview of the Replay system for recording and playback of gameplay

## Deploying Multiplayer Games

- [Using Steam Sockets](using-steam-sockets-in-unreal-engine.md) — How to enable the Steam network protocol layer for Unreal Engine projects.

## Debugging and Optimization

- [Logging](logging-for-networked-games-in-unreal-engine.md) — An overview of Logging for Network Games.

- [Console Commands](console-commands-for-network-debugging-in-unreal-engine.md) — Specify networking settings and obtain valuable debug information at runtime.

- [Testing Multiplayer](testing-multiplayer-in-unreal-engine.md) — Set up the Unreal Editor for testing multiplayer games.

- [Debugging Guide](testing-and-debugging-networked-games-in-unreal-engine.md) — Testing and Debugging Networked Games in Unreal Engine.

- [Network Emulation](using-network-emulation-in-unreal-engine.md) — Emulate network packet lag and loss in Unreal Engine.

- [Network Profiler](using-the-network-profiler-in-unreal-engine.md) — Analyze network traffic and performance information captured at runtime.

- [Performance and Bandwidth Tips](performance-and-bandwidth-tips-for-unreal-engine.md) — Some tips for optimizing the performance and bandwidth usage of Actor replication.

- [Oodle Network](oodle-network.md) — An overview of using Oodle Network to improve streaming performance for your project.

## Tutorials and Examples

- [Setting Up Dedicated Servers](setting-up-dedicated-servers-in-unreal-engine.md) — Set up and run a dedicated server for your project.
