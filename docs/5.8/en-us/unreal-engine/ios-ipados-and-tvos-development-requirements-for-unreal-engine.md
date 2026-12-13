# iOS, iPadOS, and tvOS Development Requirements

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ios-ipados-and-tvos-development-requirements-for-unreal-engine

> Application Version: 5.8

iOS development requirements including compatible hardware, software, and SDK information.

This page contains the software development kit (SDK) requirements needed to develop Unreal Engine (UE) projects for iOS, iPadOS, and tvOS devices, as well as compatible hardware for the current version of UE.

## SDK Information

- Current UE Version: 5.8 Supported Target SDK versions: iOS/iPadOS/tvOS 17 or later. Recommended macOS, Xcode, iOS base SDK versions: macOS Sequoia 15.x Xcode 26.1.1 Base iOS/iPadOS/tvOS SDK 26

## Compatible Devices

UE 5.5 supports iOS, iPadOS, and tvOS devices that support the operating system version 15 and higher for their respective SDKs and use an Apple A8 processor or later. The following are the minimum compatible device models:

- iOS 17 iPhone 11 or later

- iPadOS 17 iPad (6th generation) or later iPad Air (3rd generation) or later iPad Mini (5th generation) or later iPad Pro (all models)

- tvOS 17 Apple TV 4K (first generation) or later

> [!NOTE]
> Apple requires apps uploaded to App Store Connect to be built with [Xcode 26](https://apps.apple.com/us/app/xcode/id497799835?mt=12) or later using base SDK [iOS 26](https://developer.apple.com/ios/), [iPadOS 26](https://developer.apple.com/ipados/), [tvOS 26](https://developer.apple.com/tvos/), [visionOS 26](https://developer.apple.com/visionos/), or [watchOS 26](https://developer.apple.com/watchos/) since April 28, 2026.

> [!NOTE]
> To select iOS SDKs 15 and 16 in Unreal Engine 5.8, disable Metal Shader Stripping (`r.Shaders.Symbols=1`) to avoid a corrupted library assertion under the Xcode 26 metal-strip toolchain. Disabling shader stripping significantly increases Metal shader library size, which can affect performance.

> [!NOTE]
> Apple A8/A8X-based devices (iPad Air 2, iPad Mini 4 and Apple TV HD) are not supported in Unreal Engine 5.8.

## Version History

| UE Version | Supported macOS Versions | Xcode Version |
| --- | --- | --- |
| 5.8 | macOS Sonoma 15 | Xcode 26 |
| 5.7 | macOS Sonoma 14.5 Latest macOS 14 | Xcode 16 |
| 5.6 | macOS Sonoma 14.5 Latest macOS 14 | Xcode 16 |
| 5.5 | macOS Ventura 13 Latest macOS 14 | Xcode 15.2 |
| 5.4 | macOS Ventura 13 Latest macOS 14 | Xcode 14.1 |
| 5.2-5.3 | macOS Monterey 12.5 Latest macOS Ventura 13 | Xcode 14.1 |
| 5.1 | macOS Monterey 12 Latest macOS 13 Ventura | Xcode 14, Xcode 13.4.1 |
| 5.0 | macOS Catalina 10.15.7 macOS Big Sur 11.6.4 Latest macOS Monterey 12 | Xcode 13, Xcode 12.4 |
