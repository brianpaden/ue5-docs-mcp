# Developing for ARCore

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/developing-for-arcore-in-unreal-engine

> Application Version: 5.8

How you can develop for ARCore-supported devices in Unreal Engine

[ARCore](https://developers.google.com/ar) is a [handheld augmented reality](developing-for-handheld-augmented-reality-experiences-in-unreal-engine.md) platform from [Google](https://www.google.com/) that is supported in Unreal Engine. This page describes how ARCore is supported in Unreal Engine, and how to set up your environment to develop with ARCore. Refer to [Supported XR Devices](supported-xr-devices-in-unreal-engine.md) for the full list of which devices and which SDK versions Unreal Engine supports.

## Developing with the ARCore APIs

To develop for ARCore in Unreal Engine you must set up the following:

- Updated hardware and software. Refer to [Android Development Requirements](android-development-requirements-for-unreal-engine.md).
- Codeworks for Android installed.
- Android version 26 or greater installed.
- A supported, configured, and connected handheld Android device.
- **Google ARCore** plugin enabled in your project.

Once you're set up for developing with ARCore, you can use the unique ARCore functionality to develop for your Android devices. Refer to [Handheld AR Features](developing-for-handheld-augmented-reality-experiences-in-unreal-engine.md) for what features are supported in Unreal Engine.

## Getting Started with Development

After setting up your project with the Google ARCore plugin, follow these guides to get started developing for ARCore devices.

- [Handheld AR Template Quickstart](handheld-ar-template-quickstart-in-unreal-engine.md) — A guide to setting up a project with the Handheld AR Template and preparing your mobile device to test it
- [Handheld AR Template Technical Reference](handheld-ar-template-technical-reference.md) — A reference page for where key features of the Handheld AR Template are implemented and how they function

- [ARPins](arpins-in-unreal-engine.md) — ARPins are a fixed real-world location in augmented reality (AR) to which you can attach virtual content within Unreal Engine.

## Profiling

The following guides show how to profile your XR application and what to consider when you need to improve performance.

- [XR Performance and Profiling in Unreal Engine](xr-performance-and-profiling-in-unreal-engine.md)
- [Testing and Optimizing Your Content in Unreal Engine](testing-and-optimizing-your-content.md)
- [Debugging Android Projects in Visual Studio with AGDE](sharing-and-releasing-projects/android/debugging/VisualStudioDebuggingforAndroid)
