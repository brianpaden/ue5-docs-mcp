# Sharing and Releasing Projects

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sharing-and-releasing-projects-for-unreal-engine

> Application Version: 5.8

Information on publishing projects on platforms supported by Unreal Engine.

This section contains guides for packaging and releasing projects for all of the platforms that Unreal Engine supports. While the general packaging process is consistent across all platforms, each of them has specific needs for setup and publishing, unique features you can support, and specialized debugging and optimization guidelines.

## Deployment

- [Build Operations: Cook, Package, Deploy, and Run](build-operations-cooking-packaging-deploying-and-running-projects-in-unreal-engine.md) — An overview of the available Build Operations (cook, package, run, and deploy) for Unreal Engine projects.
- [Content Cooking](cooking-content-in-unreal-engine.md) — Generating platform-specific content for assets used in the game.
- [Cooking and Chunking](cooking-content-and-creating-chunks-in-unreal-engine.md) — Cooking Content and Building .pak Files for Distribution
- [Launching to Devices](launching-unreal-engine-projects-on-devices.md) — One-click deploying your project to devices like iOS and Android for testing
- [Multi-Process Cooking](using-multi-process-cooking-for-unreal-engine.md) — Cook with multiple sub-processes to reduce build times for large projects.
- [Releasing Your Project](preparing-unreal-engine-projects-for-release.md) — Creating a release versioned project with cooked content for distribution.
- [Working with Cooked Content in the Editor](working-with-cooked-content-in-the-unreal-engine.md) — An overview of using cooked content in the Editor.
- [Project Launcher](using-the-project-launcher-in-unreal-engine.md) — A reference for the Project Launcher used to deploy projects.
- [Unreal Frontend](using-the-unreal-frontend-tool.md) — Tool for managing applications and deploying to consoles.
- [C++ Cooking Development Reference](cplusplus-cooking-development-reference.md) — C++ reference for declaring references, controlling cooked output, chunking, and incremental cook dependencies.

## Tools for General Platform Support

- [AutoSDK Reference](using-the-autosdk-system-in-unreal-engine.md) — The AutoSDK system enables users to distribute target platform SDKs while configuring them for Unreal Engine on demand.
- [Device Manager](connecting-to-and-managing-devices-in-unreal-engine.md) — Use the Device Manager to connect and control remote devices from Unreal Editor.
- [Setting Device Profiles](setting-up-device-profiles-in-unreal-engine.md) — Set device profiles for platform-specific configurations
- [Low Latency Frame Syncing](low-latency-frame-syncing-in-unreal-engine.md) — Modify the way thread syncing is performed to greatly reduce input latency.
- [Setting Up TV Safe Zone Debugging](setting-up-tv-safe-zone-debugging-in-unreal-engine.md) — How to use TV Safe Zone Debugging tool for working on UI
- [Windows ARM64 Support](windows-arm64-support-in-unreal-engine-5-8.md) — Building and deploying game targets to Windows on ARM64 hardware.

## General Mobile Development

- [Mobile Development Tools](https://dev.epicgames.com/documentation/unreal-engine/development-tools-for-mobile-applications?application_version=5.5) — Learn about the tools Unreal Engine provides for building and debugging projects on mobile devices.
- [Mobile Rendering Features](mobile-rendering-features-in-unreal-engine.md) — Learn about Unreal Engine's mobile rendering path.
- [Mobile Platform Integrations](mobile-platform-integrations-in-unreal-engine.md) — Implement common mobile services, such as achievements, notifications, and in-app purchases.
- [Performance and Optimization](performance-and-optimization-for-mobile-in-unreal-engine.md) — Tools and best practices for optimizing the performance of mobile content.

## Windows

- [Windows ARM64 Support](windows-arm64-support-in-unreal-engine-5-8.md) — Building and deploying game targets to Windows on ARM64 hardware.

## iOS, iPadOS, and tvOS

- [iOS for Windows Users](working-on-ios-projects-using-a-windows-machine-in-unreal-engine.md) — Guides on streamlining your iOS workflow when developing primarily in a Windows environment.

## Android

- [Getting Started and Setup for Android in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/getting-started-and-setup-for-android-projects-in-unreal-engine?application_version=5.5) — Set up Unreal Editor, your development environment, and your Android device for developing projects in Unreal Engine.
- [Android Development Guides](https://dev.epicgames.com/documentation/unreal-engine/developing-guides-for-android-in-unreal-engine?application_version=5.5) — Reference for developing projects on Android and using Android-specific features with Unreal Engine
- [Packaging and Publishing for Android](packaging-and-publishing-android-projects-in-unreal-engine.md) — Guides for distribution on Android platforms
- [Android Debugging](debugging-for-android-devices-in-unreal-engine.md) — Debug Android applications on-device using Visual Studio, Android Studio, and Unreal Engine's debugging tools.
- [Optimization Guides for Android in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/optimization-guides-for-android-in-unreal-engine?application_version=5.5) — Best practices for improving performance for Android projects.

## XR Development (AR and VR)

- [Developing for Head-Mounted Experiences with OpenXR](developing-for-headmounted-experiences-with-openxr-in-unreal-engine.md) — Develop on head-mounted AR and VR devices with OpenXR in Unreal Engine.
- [Developing for Handheld Augmented Reality Experiences](developing-for-handheld-augmented-reality-experiences-in-unreal-engine.md) — Develop on handheld AR devices in Unreal Engine
- [Getting Started with XR Development](getting-started-with-xr-development-in-unreal-engine.md) — Set up your project and apply best practices for AR and VR devices with Unreal Engine.
- [Making Interactive XR Experiences](making-interactive-xr-experiences-in-unreal-engine.md) — Add user input to your AR and VR projects in Unreal Engine
- [Creating UI for XR Experiences](design-user-interfaces-for-xr-experiences-in-unreal-engine.md) — Design user interfaces for XR experiences in Unreal Engine
- [Sharing XR Experiences](sharing-xr-experiences-in-unreal-engine.md) — Create an immersive experience for multiple users in Unreal Engine
- [Supported XR Devices](supported-xr-devices-in-unreal-engine.md) — Set up your augmented reality and virtual reality devices for development with Unreal Engine

## Cloud Deployment

- [Pixel Streaming](pixel-streaming-in-unreal-engine.md) — Run your Unreal Engine application on a server in the cloud and stream its rendered frames and audio to browsers and mobile devices over WebRTC.
