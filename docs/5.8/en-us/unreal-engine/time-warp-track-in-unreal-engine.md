# Time Warp Track

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/time-warp-track-in-unreal-engine

> Application Version: 5.8

You can change the playback speed of a sequence using the **Time Warp** track in Sequencer. Add a play rate curve to the track to change the fixed playback speed of the whole sequencer, or add a time warp curve to change the playback speed of the sequence dynamically using keyframes.

The **Time Warp** track affects the timing of the objects inside the level sequence, but not the rest of the game. To affect the timing of the entire game, use the [Time Dilation](https://dev.epicgames.com/documentation/unreal-engine/cinematic-playback-rate-in-unreal-engine?application_version=5.8) track.

## Prerequisites

You have an understanding of [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-sequencer-movie-tool-overview?application_version=5.8) and [Tracks](https://dev.epicgames.com/documentation/unreal-engine/sequencer-track-list-in-unreal-engine?application_version=5.8).

## Create a Time Warp Track

To add the **Time Warp** track to a sequence, follow these steps:

1. In **Sequencer**, click **Add (+)**.
2. Click **Time Warp**, then click either **Play Rate Curve** or **Time Warp Curve**.

![Creating a Time Warp track](https://dev.epicgames.com/community/api/documentation/image/96e5d537-0bf0-4217-beb5-3fef28131a26)

When adding a time warp curve, keys are automatically added in the start and end bounds of the sequence or section. This does not happen with the play rate curve.

![Keys at the start and end of a sequence](https://dev.epicgames.com/community/api/documentation/image/de2ef962-c9a6-4f76-be79-c2e56d061ec8)

## Usage

You can edit a play rate curve or a time warp curve in Sequencer by moving the playhead and adjusting the value in the track. You can also use [Show Curves](https://dev.epicgames.com/documentation/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.8#show-curves) to edit the curves in Sequencer.

For a time warp curve, the value in the track is a frame number. For example, you could select frame 22 and set the time warp value to 30. Then, when playing back the sequence, frames 0 to 30 of the sequence will be sped up and shown between frames 0 and 22 of playback.

![frames 0 to 30 of the sequence will be sped up and shown between frames 0 and 22 of playback](https://dev.epicgames.com/community/api/documentation/image/96670cdd-f3ba-4621-8c8b-8e23b893ed0f)

You can also edit time warp and play rate curves in the **Sequencer Curve Editor**.

![The Sequencer Curve Editor](https://dev.epicgames.com/community/api/documentation/image/84d52e83-579f-47ba-b1ed-abb955de59af)

## Playback

When playing back a sequence with a **Time Warp** track, two playheads appear. The red playhead is constrained to the **Time Warp** track and moves at the set playback speed. The orange playhead shows what part of the sequence is being played back at the position of the red playhead, depending on the time warp curve.

![The two playheads](https://dev.epicgames.com/community/api/documentation/image/829a61d4-8ec9-4100-a390-246a9be58fc5)

To disable the effects of the time warp on the asset, click the **disable** icon on the **Time Warp** track.

![The disable icon](https://dev.epicgames.com/community/api/documentation/image/d541a746-92e3-4f86-8d2a-d47f28dd6a73)
