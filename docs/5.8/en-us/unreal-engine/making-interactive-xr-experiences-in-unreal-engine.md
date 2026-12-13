# Making Interactive XR Experiences

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/making-interactive-xr-experiences-in-unreal-engine

> Application Version: 5.8

Add user input to your AR and VR projects in Unreal Engine

There are many different kinds of input for XR, such as hand tracking, motion controllers, and eye tracking. This page contains links to documentation about how to add input to your XR projects.

## Input in OpenXR for Head-Mounted Experiences

The OpenXR runtime uses interaction profiles to support various hardware controllers and provide action bindings for whichever controller is connected. This page explains the concepts of input and controller mapping emulation with OpenXR in Unreal Engine.

## Motion Controllers

Motion Controllers represent the controller or hands used for input with XR devices. Motion Controllers can be accessed through a Motion Controller Component, which is typically attached to your project's Pawn. The Motion Controller Component inherits from the Scene Component, which supports location-based behavior, and moves the Pawn it is attached to based on the tracking data from the hardware. This component provides the functionality to render the Motion Controller and to expose the controller for user interactions defined by the Pawn.

These pages show how to set up motion controllers in your project.

- [Using Motion Controllers](using-motion-controllers-in-unreal-engine.md) — Showing you how to pick up and drop objects using Motion Controllers.
- [Motion Controller Component Setup](motion-controller-component-setup-in-unreal-engine.md) — Information on how to setup Motion Controllers for VR interaction.

## Hand Tracking

The following sections explain how to get started with using hand tracking for input on each platform that supports it.

### Oculus Quest

Hand tracking on Oculus Quest is available through the **Oculus VR** plugin. Currently, you cannot use hand tracking with an OpenXR project. The APIs for hand tracking on Oculus Quest are provided through an Oculus-custom component. Refer to Oculus's [hand tracking documentation](https://developer.oculus.com/documentation/unreal/unreal-hand-tracking/) for more details on visualizing the user's hands and using them as input.

[Video: V_kglLNs](https://dev.epicgames.com/community/api/cms/videos/V_kglLNs/embed.html)

## Training Streams

Watch these training streams to learn how to add input to your XR projects.

[Video: V_2ZiLTI](https://dev.epicgames.com/community/api/cms/videos/V_2ZiLTI/embed.html)

[Video: V_gbkNy4](https://dev.epicgames.com/community/api/cms/videos/V_gbkNy4/embed.html)

[Video: V_6GMIHZ](https://dev.epicgames.com/community/api/cms/videos/V_6GMIHZ/embed.html)

[Video: V_75fUfG](https://dev.epicgames.com/community/api/cms/videos/V_75fUfG/embed.html)

## Next Steps

After setting up input in your XR project, follow these guides to add more functionality to your project and to improve its performance.

- [Creating UI for XR Experiences](design-user-interfaces-for-xr-experiences-in-unreal-engine.md) — Design user interfaces for XR experiences in Unreal Engine

- [Sharing XR Experiences](sharing-xr-experiences-in-unreal-engine.md) — Create an immersive experience for multiple users in Unreal Engine

- [XR Performance and Profiling](xr-performance-and-profiling-in-unreal-engine.md) — Tools and strategies for profiling your XR projects in Unreal Engine
