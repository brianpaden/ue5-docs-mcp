# Mobile Development

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/getting-started-with-mobile-development-in-unreal-engine

> Application Version: 5.8

An introduction to developing applications and content for mobile platforms.

Unreal Engine provides you with the tools and frameworks to create optimized applications for iOS, Android, and tvOS. The following sections will help you get started creating your applications and guide you through the process of optimizing, debugging, and packaging your project.

Creating games and applications for mobile platforms comes with several unique considerations that need to be taken into account during the development process:

- What devices are you targeting?
- What restrictions do they have?
- Should you use ads or in-app purchases?
- And many more.

Unreal Engine provides you with the tools and frameworks to create optimized applications for iOS, Android, and tvOS. The following sections will help you get started creating your applications and guide you through the process of optimizing, debugging, and packaging your project.

## Getting Started

![Cropout Getting Started Banner](https://dev.epicgames.com/community/api/documentation/image/cf9280c1-9cde-42e5-908c-72c182e26b82)

This section helps you prepare for mobile development and get set up to develop for your chosen platforms.

- [Creating a Mobile Project](setting-up-an-unreal-engine-project-for-mobile-platforms.md) — Configure a new project for mobile devices.

## Android Support

![Image](https://dev.epicgames.com/community/api/documentation/image/2834105e-d91b-4e9b-aa15-a98fbc7a80dd)

This section contains guides for setting up your Android development environment, how to use Android features and services, and how to prepare your game to ship.

- [Android Quick Start](android-quick-start.md) — Configure a project for Android platforms using Unreal Engine.
- [Android Development Requirements](android-development-requirements-for-unreal-engine.md) — Android development requirements including compatible hardware, software, and SDK information.
- [Automated Android SDK, NDK, and JDK Setup](automated-android-sdk-ndk-and-jdk-setup-in-unreal-engine.md) — Set up SDK and NDK components automatically from Unreal Engine with Turnkey.
- [Manual Android SDK Setup With Android Studio](manual-android-sdk-setup-with-android-studio-for-unreal-engine.md) — An advanced setup and troubleshooting guide for using Android Studio to integrate Android SDK with Unreal Engine.
- [Setting Up Your Android Device For Development](setting-up-your-android-device-for-developing-applications-in-unreal-engine.md) — Setting up your Android device for Unreal Engine development.
- [Debugging Android Projects](debugging-unreal-engine-projects-for-android-using-android-studio.md) — How to debug your Android project in Android Studio
- [Android Vulkan Mobile Renderer](using-the-android-vulkan-mobile-renderer-in-unreal-engine.md) — Information about Vulkan compatibility and how to use the Vulkan mobile renderer in Android projects
- [Debugging with AGDE in Visual Studio](debugging-unreal-engine-projects-for-android-in-visual-studio-with-the-agde-plugin.md) — Use AGDE to debug Android projects in Visual Studio
- [Profiling Android Projects With Platform-Native Tools](profile-android-projects-with-platformnative-tools.md) — Use Android profiling tools to capture your app's runtime performance data and identify performance improvements in mobile projects.
- [Android Emulator](debugging-unreal-engine-projects-with-virtual-devices-using-the-android-emulator.md) — Use the Android Emulator to launch a virtual device, then test your Unreal Engine apps on it.
- [Google Play Asset Delivery Reference](using-google-play-asset-delivery-in-unreal-engine.md) — API reference and implementation guidelines for the GooglePAD API
- [Android File Server](android-file-server-for-unreal-engine.md) — Use Android File Server as a substitute for ADB for pushing and editing files for Unreal Engine projects.
- [Frame Pacing for Mobile Devices](frame-pacing-for-mobile-devices-in-unreal-engine.md) — Enabling and customizing frame pacing for mobile devices
- [Reducing Android Binary Size](reducing-android-binary-size-in-unreal-engine-projects.md) — Learn about options for decreasing the size of your project's binary files on Android.
- [Creating Bundled PSO Caches for Android](creating-bundled-pso-caches-for-android-in-unreal-engine.md) — Step-by-step walkthrough for creating a bundled PSO cache for an Android device.
- [Signing Projects for Release](signing-android-projects-for-release-on-the-google-play-store-with-unreal-engine.md) — Getting your project ready for Release to the Google Play store.
- [Android Manifest Control](how-to-use-android-manifest-control-in-unreal-engine-projects.md) — Setting up and using the Android Mainfest file.
- [Android Virtual Keyboard](setting-up-android-virtual-keyboard-in-unreal-engine-projects.md) — Going over setting up the Android Virtual Keyboard.
- [Android Development Reference](android-development-basics-for-unreal-engine.md) — How to install different Android SDKs, set environment variables, and work with texture formats.
- [Setting up Android Launch Screens](setting-up-android-launch-screens-in-unreal-engine.md) — Overview of setting up optional custom Android Launch screens for Android projects.
- [Using In-App Purchases on Android](how-to-use-inapp-purchases-in-unreal-engine-projects-on-android.md) — Using in-app purchases to offer additional paid content for your Android game.
- [Using Google Play Services Leaderboards](using-google-play-services-leaderboards-in-unreal-engine-projects.md) — Using leaderboards in your game.
- [Using Google Play Achievements](using-google-play-achievements-in-unreal-engine-projects.md) — Using Google Play Achievements to increase player engagement.
- [Using Ad Mob In-Game Ads on Android](using-ad-mob-for-in-game-ads-on-android-with-unreal-engine.md) — Using the AdMob in-game advertisement system on Android.

## iOS, iPadOS, and tvOS Support

![Image](https://dev.epicgames.com/community/api/documentation/image/347c4ad7-3e89-4f1c-9126-079493617888)

This section contains the full development workflow for Apple platforms — from setting up your devices and managing provisioning profiles and signing certificates, to debugging and profiling your project with Apple's tools.

- [iOS, iPadOS, tvOS Quick Start Guide](ios-ipados-tvos-quick-start-guide-for-unreal-engine.md) — Set up an Unreal Engine project for iOS, tvOS, or iPadOS.
- [iOS, iPadOS, and tvOS Development Requirements](ios-ipados-and-tvos-development-requirements-for-unreal-engine.md) — iOS development requirements including compatible hardware, software, and SDK information.
- [Provisioning Profiles and Signing Certificates](setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects.md) — Create a Provisioning Profile and Signing Certificate so you can package iOS, iPadOS, and tvOS applications.
- [Set Up iOS, iPadOS, and tvOS Devices for Development](set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine.md) — Set up an Apple device so you can deploy Unreal Engine builds directly to that device for testing.
- [Connecting to tvOS Devices](connecting-to-tvos-devices-in-unreal-engine.md) — Set up your testing and debugging pipeline for tvOS connecting over a local area network.
- [iOS for Windows Users](working-on-ios-projects-using-a-windows-machine-in-unreal-engine.md) — Guides on streamlining your iOS workflow when developing primarily in a Windows environment.
- [Test on Mac With Designed for iPad](test-on-mac-with-designed-for-ipad-in-unreal-engine.md) — Use Apple's Designed for iPad mode to test your iPad or iPhone project on your Apple Silicon Mac without using a physical device.
- [Profiling iOS Projects with Platform-Native Tools](profiling-ios-projects-with-platformnative-tools.md) — Perform diagnostics on Unreal Engine iOS projects using Xcode and Instruments.
- [Debugging iOS Projects With Xcode](debugging-ios-projects-with-xcode-in-unreal-engine.md) — Use Xcode to launch your project on device and debug with break points and LLDB commands.
- [Working with iOS Input](working-with-ios-input-in-unreal-engine.md) — Guidelines for working with external input devices in iOS, tvOS and iPadOS 14 and later
- [Localizing plist and NSLocalizedString](localizing-plist-and-nslocalizedstring-in-an-ios-project-in-unreal-engine.md) — Identify strings in your project code that need to be translated.
- [iOS Launch Storyboards](setting-up-ios-launch-storyboards-in-unreal-engine-projects.md) — Setting up launch screen storyboards in your Unreal Engine projects for iOS
- [iOS Packaged Game Size](optimizing-packaged-game-size-for-ios-projects-in-unreal-engine.md) — Factors that affect the size of a packaged iOS game.
- [Using In-App Purchases on iOS](how-to-use-inapp-purchases-in-unreal-engine-projects-on-ios.md) — Using in-app purchases to offer additional paid content for your iOS game.
- [Accessing Logs and Crash Reports on iOS and tvOS](accessing-logs-and-crash-reports-on-ios-and-tvos-in-unreal-engine.md) — Download and read iOS and tvOS logs and crash reports either directly from device or from TestFlight.

## Previewing for Mobile

![Packaging And Shipping Your Mobile Game Banner](https://dev.epicgames.com/community/api/documentation/image/0f230097-01e6-4a8b-b510-d5c7d63a6f19)

This section contains guides for simulating mobile platform rendering in-editor and how to test real device input on a physical device over your local network without having to produce builds.

- [Using Preview Platform](using-preview-platform-in-unreal-engine.md) — Previewing your games inside of Unreal Engine based on the selected Mobile Platforms.
- [Using Unreal Engine Remote with Remote Session](using-unreal-engine-remote-with-remote-session.md) — Replicate inputs from a mobile device on your workstation for testing.

## Performance and Optimization

![Cropout Graphics And Assets Banner](https://dev.epicgames.com/community/api/documentation/image/63f4bb14-3c4e-4db6-acf8-618f15e5938e)

This section contains best practices and guides for optimizing assets, materials, lighting, graphics and more.

- [Performance Guidelines for Mobile Devices](performance-guidelines-for-mobile-devices-in-unreal-engine.md) — Optimizing content and features for mobile games.
- [Unreal Insights on Android Devices](how-to-use-unreal-insights-to-profile-android-games-for-unreal-engine.md) — Step-by-step guide for attaching the Unreal Insights profiler to an Android application running on a test device.
- [Android Debugging](debugging-for-android-devices-in-unreal-engine.md) — Debug Android applications on-device using Visual Studio, Android Studio, and Unreal Engine's debugging tools.
- [Mesh Auto-Instancing on Mobile](using-mesh-auto-instancing-on-mobile-devices-in-unreal-engine.md) — How to enable mesh auto-instancing on mobile.
- [Rendering Optimization for Mobile](optimization-and-development-best-practices-for-mobile-projects-in-unreal-engine.md) — Guidelines and best practices for how to optimize Mobile performance while getting the highest possible fidelity from Mobile HDR features
- [Customizing Device Profiles and Scalability for Android](customizing-device-profiles-and-scalability-in-unreal-engine-projects-for-android.md) — A reference for device profile rules and scalability settings.
- [Android Configuration Rules System](using-the-android-configuration-rules-system-in-unreal-engine.md) — Taking a look at using the Android Configuration Rules System in your UE projects.

- [Gauntlet Automation Framework](gauntlet-automation-framework-in-unreal-engine.md) — A framework to run sessions of projects in Unreal Engine that perform tests and validate results.

- [Using Oodle](using-oodle-in-unreal-engine.md) — An introduction to using Oodle compression solutions in Unreal Engine.

- [PSO Caches](https://dev.epicgames.com/documentation/unreal-engine/optimizing-rendering-with-pso-caches-in-unreal-engine?application_version=5.5) — Record the GPU states for your application in advance to optimize rendering.

- [Animation Budget Allocator](animation-budget-allocator-in-unreal-engine.md) — System for constraining the time taken for animation data by dynamically throttling Skeletal Mesh Component ticking.

## Mobile Rendering Features

![Cropout Unreal Insights Banner](https://dev.epicgames.com/community/api/documentation/image/b688a783-cc26-4306-a2e2-b083cbeb9ebf)

This section contains information for using Unreal Engine's mobile rendering options and provides details about configuration and best practices.

- [Rendering and Shading Modes](mobile-rendering-and-shading-modes-for-unreal-engine.md) — Information about Mobile Forward, Deferred, and Desktop rendering paths.
- [Mobile Deferred Shading Mode](using-the-mobile-deferred-shading-mode-in-unreal-engine.md) — Use deferred shading in Mobile games for more efficient dynamic lighting and improved quality.
- [Mobile FSR](using-mobile-fsr-for-unreal-engine.md) — Learn to use FSR on mobile devices for improved rendering performance.
- [Desktop Renderer on Mobile](using-the-desktop-renderer-on-mobile-in-unreal-engine.md) — An overview of the Desktop Renderer for Mobile devices.
- [Lumen on Mobile](using-lumen-global-illumination-on-mobile-in-unreal-engine.md) — Compatibility information and instructions for using Lumen on Mobile devices.
- [Feature Levels and Rendering Modes](mobile-feature-levels-and-rendering-modes-in-unreal-engine.md) — Guide to the Mobile Renderer's modes and feature levels

## Mobile Platform Integrations

![Image](https://dev.epicgames.com/community/api/documentation/image/e126a19c-11e7-4370-a868-819732e9dfd3)

Mobile applications rely on platform services (sometimes called platform features) to extend what a game can do outside of the game itself.  This section contains information on how to integrate these platform services and use them as part of your mobile projects.

- [Unreal Plugin Language](using-the-unreal-plugin-language-for-mobile-projects-in-unreal-engine.md) — UPL is a simple XML-based language for manipulating XML and returning strings.
- [Using In-App Purchases](using-inapp-purchases-in-unreal-engine-projects-for-mobile-devices.md) — Using in-app purchases to offer additional paid content for your game.
- [Using In-Game Ads](using-in-game-ads-in-unreal-engine-projects-on-mobile-platforms.md) — Using in-game advertisements to monetize your game.
- [Using Mobile Service Achievements](using-achievements-in-mobile-applications-in-unreal-engine.md) — Using Mobile Achievements to increase player engagement.
- [Using Mobile Service Leaderboards](using-mobile-service-leaderboards-in-unreal-engine-projects-for-mobile-devices.md) — Using Mobile Service Leaderboards in your game.
- [Local Notification For Android and iOS](local-notifications-for-android-and-ios-in-unreal-engine.md) — Product documentation including reference and guides for Unreal Engine 4

## Packaging and Shipping

![Image](https://dev.epicgames.com/community/api/documentation/image/a53898c4-8610-47f8-9bc8-f56fff5515a5)

This section contains information and guides on how to package your game or application and prepare it for release on several digital storefronts.

- [Packaging iOS Projects](packaging-ios-projects-in-unreal-engine.md) — Learn how to package iOS Projects in Unreal Engine
- [Packaging and Publishing for Android](packaging-and-publishing-android-projects-in-unreal-engine.md) — Guides for distribution on Android platforms

## Automotive HMI Development

This section contains guides on mobile development tailored for automotive HMI projects.

- [Android Single Instance Service](android-single-instance-service-in-unreal-engine.md) — Use Android Single Instance Service (ASIS) to bundle an Unreal Engine project as a single-instance service for Android devices.
- [Android Multi-View](android-multiview-in-unreal-engine.md) — Setup guide for Android Multi-View
- [Resources for Scaling Your Team](resources-for-scaling-your-unreal-engine-team.md) — Learn about tools and resources in UE to streamline your workflow and build times as your project grows.

## Additional Resources

[Video: Unreal for Mobile: Building AAA Cross-Platform Open Worlds | Unreal Fest 2024](https://www.youtube.com/watch?v=nZlVkI3j7Xs)
