# Testing, Debugging, and Optimization

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/network-debugging-for-unreal-engine

> Application Version: 5.8

An Overview for Network Debugging in Unreal Engine.

When creating a multiplayer game or networked project in Unreal Engine (UE), there are several unique challenges in the process of debugging, profiling, and testing your project. These challenges include:

- Debugging multiple instances of your project
- Accounting for the general unreliability and instability that comes with networked communication
- Examining the different functionality that exists on **Clients** as opposed to **Servers**.

> [!NOTE]
> UE multiplayer is based around the Client-Server model. This means that there will be a single server that will be Authoritative over the [GameState](game-mode-and-game-state-in-unreal-engine.md), while connected clients will maintain a close approximation. See [Client-Server Model](setting-up-dedicated-servers-in-unreal-engine.md) for additional documentation.

Unreal Engine features specialized tools and workflows for debugging networked applications. The guides below will show you how to use these tools, as well as tips and best practices for troubleshooting common networking issues.

## Index

- [Logging](logging-for-networked-games-in-unreal-engine.md) — An overview of Logging for Network Games.
- [Console Commands](console-commands-for-network-debugging-in-unreal-engine.md) — Specify networking settings and obtain valuable debug information at runtime.
- [Testing Multiplayer](testing-multiplayer-in-unreal-engine.md) — Set up the Unreal Editor for testing multiplayer games.
- [Debugging Guide](testing-and-debugging-networked-games-in-unreal-engine.md) — Testing and Debugging Networked Games in Unreal Engine.
- [Network Emulation](using-network-emulation-in-unreal-engine.md) — Emulate network packet lag and loss in Unreal Engine.
- [Network Profiler](using-the-network-profiler-in-unreal-engine.md) — Analyze network traffic and performance information captured at runtime.
- [Performance and Bandwidth Tips](performance-and-bandwidth-tips-for-unreal-engine.md) — Some tips for optimizing the performance and bandwidth usage of Actor replication.
