# Gameplay Targeting System

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/gameplay-targeting-system-in-unreal-engine

> Application Version: 5.8

### Gameplay Targeting System

The [Gameplay Targeting System](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-in-unreal-engine?application_version=5.8) is a way to create data-driven targeting requests. It expands on the [Gameplay Ability System Plugin](https://dev.epicgames.com/documentation/unreal-engine/gameplay-ability-system-for-unreal-engine?application_version=5.8), but could be used outside of the feature.

You can enable the Targeting System from the Editor by navigating to **Edit** > **Plugins** > **Gameplay** > **Gameplay Abilities** > **Targeting System**.

![Setting up the Targeting System Plugin.](https://dev.epicgames.com/community/api/documentation/image/7de710bf-47f7-4950-bfe5-37067092dbcb)

_Setting up the Targeting System Plugin._

### Data and Design

The Targeting System uses a **Targeting Preset**. This Targeting Preset is a data asset that defines a set of **Targeting Tasks** that are run from top to bottom for an executed targeting request.

![Targeting preset](https://dev.epicgames.com/community/api/documentation/image/fb452b0c-fb32-4503-ba3f-e44f64386e67)

_The TP_Knockback_Pistol is a targeting preset set up with a Trace targeting task and Filter by the Actor class targeting task._

A feature of targeting presets is that each task supports inline property editing. You can define reusable targeting tasks and presets that set up how the tasks behave without defining a `UAsset` for each one.

![Targeting preset 2](https://dev.epicgames.com/community/api/documentation/image/8782d8b3-4d79-490f-87cf-d5f4d3207e15)

_Between the two images above, the Trace Types and the Required Actor Classes are different. This is done in the same targeting preset without having to pick different targeting tasks._

##### TargetingTask

A [Targeting Task](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8) is a small unit operation meant to perform a desired action. Targeting Tasks can be generally thought about in 3 categories, [Selection](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8), [Filtering](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8),and [Sorting](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8).

Targeting tasks have Blueprint support. Depending on how you engineered your tasks, it can be as simple as setting up [Class default properties](https://dev.epicgames.com/documentation/unreal-engine/blueprint-editor-defaults-tab?application_version=5.8) to handling [Blueprint callable events](https://dev.epicgames.com/documentation/unreal-engine/exposing-gameplay-elements-to-blueprints-visual-scripting-in-unreal-engine?application_version=5.8).

![Image](https://dev.epicgames.com/community/api/documentation/image/01c68a17-b050-4a47-888d-6e35e386b988)

Example: The **Knockback Pistol Trace** task is set up with two overridable events to calculate the source location and the direction of the trace. In this example, if you look at the Blueprint code you'll see it gets the pawn and calls a function to get the camera location and camera direction.

##### Immediate Targeting Requests

[Immediate Targeting Requests](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8) are performed by calling the `UTargetingSubsystem::ExecuteTargetingRequest` function. The Targeting Request is based on a `UTargetingPreset` Object and is executed immediately, therefore blocking the Game Thread until it is completed.

##### Async Targeting Requests

[Async Targeting Requests](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8) are performed by calling the `UTargetingSubsystem::StartAsyncTargetingRequest` function. The Targeting request is based on a `UTargetingPreset` Object and starts immediately, however, it may not block the Game Thread until it is completed.

These requests are useful when a Targeting Task may need to wait for a slow operation (for example, waiting for the server to authenticate a target) or for a gameplay event to occur before targeting can be completed.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "All Targeting Tasks defined in the GameplayTargetingSystem Plugin will provide implementations for both Immediate and Asynchronous targeting requests, however, the game code is not enforced to implement both if the game does not use the async functionality.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

##### Async Action - Perform Targeting / Perform Filtering

**UAsyncAction\_PerformTargeting** provides generic Blueprint support for starting an Async Targeting Request or Filtering Action.

## Debugging

For a complete list of debug console commands and descriptions, see the [Gameplay Targeting Debugging](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-debugging-in-unreal-engine?application_version=5.8) documentation.

## Developer Reference

For an in-depth Engineering reference guide, see the [Gameplay Targeting Plugin Reference](https://dev.epicgames.com/documentation/unreal-engine/gameplay-targeting-system-reference-in-unreal-engine?application_version=5.8) documentation.
