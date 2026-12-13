# Chaos Visual Debugger

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/chaos-visual-debugger-in-unreal-engine

> Application Version: 5.8

Documentation for Chaos Visual Debugger in Unreal Engine.

**Chaos Visual Debugger** (**CVD**) is an in-editor tool and standalone program that you can use to record [Chaos physics](physics-in-unreal-engine.md) simulations and collect state data during runtime.

Using this tool and the data it provides, you can efficiently and collaboratively debug physics simulations for applications running on your machine, as well as from a remote machine, or a platform that’s connected to your machine.

![Image](https://dev.epicgames.com/community/api/documentation/image/c262a847-1f33-4509-ae36-1e960a9aab54)

## What’s New in Chaos Visual Debugger 1.2

![Chaos Visual Debugger](https://dev.epicgames.com/community/api/documentation/image/8c53e208-1192-4b8f-a28b-d4dd4654c404)

Chaos Visual Debugger 1.2 includes the following:

- **The** [Standalone Debugger](getting-started-with-chaos-visual-debugger.md#as-a-standalone-program)**:** Build and package CVD as a standalone Unreal Engine program.
- **Improved support for networked physics debugging**: **[Multi-source support](playback-in-chaos-visual-debugger.md#multi-source-recordings):** Load two or more separate recordings at once. **The [Session Discovery System](live-debugging-with-chaos-visual-debugger.md):** Find any locally running server or client build, and start recordings in a single click.
- **Improved performance**: To reduce resource consumption, we overhauled how geometry is generated and how objects are represented under the hood.

For a full overview of the new features, see the [CVD section](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-6-release-notes?application_version=5.6#chaos-visual-debugger) of the Unreal Engine 5.6 Release Notes.

## Next Up

- [Getting Started with Chaos Visual Debugger](getting-started-with-chaos-visual-debugger.md) — Navigate Chaos Visual Debugger’s user interface.

- [Data Visualization Flags](data-visualization-flags-in-chaos-visual-debugger.md) — Understand data visualization flags in Chaos Visual Debugger.

- [Data Inspectors](data-inspectors-in-chaos-visual-debugger.md) — Understand data inspectors in Chaos Visual Debugger.

- [Capturing Data with Chaos Visual Debugger](capturing-data-with-chaos-visual-debugger.md) — Capture and play back recordings with Chaos Visual Debugger.

- [Recording to File](recording-to-file.md) — Record to file with Chaos Visual Debugger

- [Recording a Live Session](live-debugging-with-chaos-visual-debugger.md) — Record a live session with Chaos Visual Debugger

- [Playback in Chaos Visual Debugger](playback-in-chaos-visual-debugger.md) — Play back recordings in Chaos Visual Debugger.
