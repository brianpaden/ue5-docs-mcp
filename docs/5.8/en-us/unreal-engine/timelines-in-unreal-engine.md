# Timelines

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/timelines-in-unreal-engine

> Application Version: 5.8

An Overview of Timelines in Unreal Engine.

### Blueprint

**Timeline nodes** are special nodes within Blueprints that provide time-based animation to be quickly designed and played back based on **events**, **floats**,**vectors**, or **colors** that can be triggered at keyframes along the timeline.

Timelines can be edited directly inside the Blueprint editor by **Double-clicking** on the Timeline in the Graph tab or in the My Blueprint tab. They are specifically built for handling simple, non-cinematic tasks such as opening doors, altering lights, or performing other time-centric manipulations to Actors within a scene.They are similar to [level sequences](unreal-engine-sequencer-movie-tool-overview.md) as they both provide values such as floats, vectors, and colors to be interpolated between keyframes along the timeline.

#### Inputs and Outputs

![image alt text](https://dev.epicgames.com/community/api/documentation/image/4265bc4d-151d-4597-a271-12fb895bdd74)

Timelines come with the following input and output pins:

**Input Pins**

| Item | Description |   |
| --- | --- | --- |
| **Play** | Causes the Timeline to play forward from its current time. |   |
| **Play from Start** | Causes the Timeline to play forward from the beginning. |   |
| **Stop** | Freezes the playback of the Timeline at the current time. |   |
| **Reverse** | Plays the Timeline backwards from its current time. |   |
| **Reverse from End** | Plays the Timeline backwards starting from the end. |   |
| **Set New Time** | Sets the current time to the value set (or input) in the New Time input. |   |
| **New Time** | This data pin takes a float value representing time in seconds, to which the Timeline can jump when the Set New Time input is called. |   |

**Output Pins**

| Item | Description |   |
| --- | --- | --- |
| **Update** | Outputs an execution signal as soon as the Timeline is called. |   |
| **Finished** | Outputs an execution signal when playback ends. This is not triggered by the Stop function. |   |
| **Direction** | Outputs enum data indicating the direction the Timeline is playing. |   |

Timelines may have any number of additional output data pins reflecting the types of tracks created within them. These include Float, Vector, and Event tracks.

### C++

#### Overview (C++)

**UTimelineComponent** holds a series of **events**, **floats**, **vectors** or **colors** with their associated **keyframes**. They are inherited from [UActorComponents](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Components/UActorComponent?application_version=5.5)

> [!NOTE]
> For further documentation, please see the overview about [Actor Components](components-in-unreal-engine.md)

Timelines allow for time-based animation which are played from Events that can be triggered at keyframes along the timeline. They can be used to handle simple, non-cinematic tasks such as opening doors, altering lights, or performing other time-centric manipulations to Actors within a scene. They are similar to [level sequences](unreal-engine-sequencer-movie-tool-overview.md) as they both provide values such as floats, vectors, and colors to be interpolated between keyframes along the timeline.

#### Inputs and Outputs

UTimelineComponents have robust methods that can be extended in native code, refer to the [UTimelineComponent](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/Components/UTimelineComponent?application_version=5.5) API reference for further documentation. If you would like to see examples on how to utilize Timeline Components in the engine, see one of the Timeline Example links in the section below.

ExampleTimeline.h

```cpp
/** Start playback of timeline */
	UFUNCTION(BlueprintCallable, Category="Components|Timeline")
	ENGINE_API void Play();

	/** Start playback of timeline from the start */
	UFUNCTION(BlueprintCallable, Category="Components|Timeline")
	ENGINE_API void PlayFromStart();

	/** Start playback of timeline in reverse */
	UFUNCTION(BlueprintCallable, Category="Components|Timeline")
```

<!-- truncated: 10 of 37 lines --> — see [source](timelines-in-unreal-engine.md)

## Timeline Examples

- [Keys and Curves](keys-and-curves-in-unreal-engine.md) — This document contains an overview of how to work with keys and curves within the Timeline editor in Blueprints.
- [Fading Lights](fading-lights-in-unreal-engine.md) — An example use of a timeline in which we set up a fading light that also changes color.
- [Opening Doors](opening-doors-in-unreal-engine.md) — An example use of a timeline in which we set up a classic proximity-based opening door using Blueprints and C++.
