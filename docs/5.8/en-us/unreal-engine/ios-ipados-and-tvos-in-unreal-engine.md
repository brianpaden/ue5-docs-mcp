# iOS, iPadOS, and tvOS

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ios-ipados-and-tvos-in-unreal-engine

> Application Version: 5.8

Learn how to build and debug projects for iOS, iPadOS, and Apple TV.

Unreal Engine supports publishing to **iOS**, **iPadOS**, and **tvOS** devices. Developing for these platforms requires some specialized setup: a **Mac** computer is required to make signed builds for C++ projects, though Windows users can ship Blueprint-only projects without one. You must also use **Xcode** to debug builds on Apple devices.

This section covers the full development workflow for Apple platforms — from setting up your devices and managing provisioning profiles and signing certificates, to debugging and profiling your project with Apple's tools. It also includes guidance for Windows-based teams, platform-specific features, and advanced topics such as iOS app extensions, asset packs, and optimizing packaged game size. Although iOS and tvOS workflows are mostly the same, these guides cover the differences between them.

## Getting Started

- [iOS, iPadOS, tvOS Quick Start Guide](ios-ipados-tvos-quick-start-guide-for-unreal-engine.md) — Set up an Unreal Engine project for iOS, tvOS, or iPadOS.

- [iOS, iPadOS, and tvOS Development Requirements](ios-ipados-and-tvos-development-requirements-for-unreal-engine.md) — iOS development requirements including compatible hardware, software, and SDK information.

- [Set Up iOS, iPadOS, and tvOS Devices for Development](set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine.md) — Set up an Apple device so you can deploy Unreal Engine builds directly to that device for testing.

- [Connecting to tvOS Devices](connecting-to-tvos-devices-in-unreal-engine.md) — Set up your testing and debugging pipeline for tvOS connecting over a local area network.

## iOS and tvOS for Windows Users

- [Remote Mac Builds](creating-remote-builds-of-unreal-engine-projects-for-ios.md) — Do part of your compilation on a remote Mac from a Windows machine.
- [Windows Metal Shader Compiler](using-the-windows-metal-shader-compiler-for-ios-in-unreal-engine.md) — Use the Windows Metal Shader Compiler for iOS

## Development Guides

- [Test on Mac With Designed for iPad](test-on-mac-with-designed-for-ipad-in-unreal-engine.md) — Use Apple's Designed for iPad mode to test your iPad or iPhone project on your Apple Silicon Mac without using a physical device.

- [Working with iOS Input](working-with-ios-input-in-unreal-engine.md) — Guidelines for working with external input devices in iOS, tvOS and iPadOS 14 and later

- [Localizing plist and NSLocalizedString](localizing-plist-and-nslocalizedstring-in-an-ios-project-in-unreal-engine.md) — Identify strings in your project code that need to be translated.

- [iOS Launch Storyboards](setting-up-ios-launch-storyboards-in-unreal-engine-projects.md) — Setting up launch screen storyboards in your Unreal Engine projects for iOS

- [Using In-App Purchases on iOS](how-to-use-inapp-purchases-in-unreal-engine-projects-on-ios.md) — Using in-app purchases to offer additional paid content for your iOS game.

## Packaging and Publishing

- [Packaging iOS Projects](packaging-ios-projects-in-unreal-engine.md) — Learn how to package iOS Projects in Unreal Engine

- [Provisioning Profiles and Signing Certificates](setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects.md) — Create a Provisioning Profile and Signing Certificate so you can package iOS, iPadOS, and tvOS applications.

## Debugging

- [Accessing Logs and Crash Reports on iOS and tvOS](accessing-logs-and-crash-reports-on-ios-and-tvos-in-unreal-engine.md) — Download and read iOS and tvOS logs and crash reports either directly from device or from TestFlight.

- [Debugging iOS Projects With Xcode](debugging-ios-projects-with-xcode-in-unreal-engine.md) — Use Xcode to launch your project on device and debug with break points and LLDB commands.

- [Using Unreal Engine Remote with Remote Session](using-unreal-engine-remote-with-remote-session.md) — Replicate inputs from a mobile device on your workstation for testing.

## Optimization

- [iOS Packaged Game Size](optimizing-packaged-game-size-for-ios-projects-in-unreal-engine.md) — Factors that affect the size of a packaged iOS game.

- [Profiling iOS Projects with Platform-Native Tools](profiling-ios-projects-with-platformnative-tools.md) — Perform diagnostics on Unreal Engine iOS projects using Xcode and Instruments.
