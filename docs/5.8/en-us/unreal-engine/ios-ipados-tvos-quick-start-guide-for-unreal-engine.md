# iOS, iPadOS, tvOS Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ios-ipados-tvos-quick-start-guide-for-unreal-engine

> Application Version: 5.8

Set up an Unreal Engine project for iOS, tvOS, or iPadOS.

This quick start guide explains the steps to build an **Unreal Engine** project for Apple's iOS, iPadOS, and tvOS platforms. Through this guide, you will:

- Set up Xcode on your Mac.
- Connect to your device in Xcode.
- Register your device with your Apple Developer account.
- Create a Provisioning Profile and Certificates for your project.
- Configure your project for iOS.
- Build and run your project on an iOS device.

> [!NOTE]
> This guide covers creating signed builds for C++ projects. For Blueprint-only projects on Windows, there is an alternate workflow for building iOS projects. Refer to [Packaging iOS Projects](packaging-ios-projects-in-unreal-engine.md) for more information.
>
> Additionally, while this guide refers to iPhone and iOS as an example, note that the same setup steps are used for tvOS. To connect to a tvOS device, refer to the [Connecting to a tvOS Device](connecting-to-tvos-devices-in-unreal-engine.md) page.

## Requirements

To build projects for Apple's platforms, you need the following:

- A computer running MacOS with Unreal Engine installed.
- An installation of Xcode that is compatible with your current version of Unreal Engine.
- An Apple Developer Account.
- An iOS device that is compatible with your current version of Unreal Engine.

The following software versions are compatible with the current version of Unreal Engine:

- Current UE Version: 5.8 Supported Target SDK versions: iOS/iPadOS/tvOS 17 or later. Recommended macOS, Xcode, iOS base SDK versions: macOS Sequoia 15.x Xcode 26.1.1 Base iOS/iPadOS/tvOS SDK 26

The following iOS hardware versions are compatible with the current version of Unreal Engine:

- iOS 17 iPhone 11 or later

- iPadOS 17 iPad (6th generation) or later iPad Air (3rd generation) or later iPad Mini (5th generation) or later iPad Pro (all models)

- tvOS 17 Apple TV 4K (first generation) or later

> [!NOTE]
> Apple requires apps uploaded to App Store Connect to be built with [Xcode 26](https://apps.apple.com/us/app/xcode/id497799835?mt=12) or later using base SDK [iOS 26](https://developer.apple.com/ios/), [iPadOS 26](https://developer.apple.com/ipados/), [tvOS 26](https://developer.apple.com/tvos/), [visionOS 26](https://developer.apple.com/visionos/), or [watchOS 26](https://developer.apple.com/watchos/) since April 28, 2026.

> [!NOTE]
> To select iOS SDKs 15 and 16 in Unreal Engine 5.8, disable Metal Shader Stripping (`r.Shaders.Symbols=1`) to avoid a corrupted library assertion under the Xcode 26 metal-strip toolchain. Disabling shader stripping significantly increases Metal shader library size, which can affect performance.

> [!NOTE]
> Apple A8/A8X-based devices (iPad Air 2, iPad Mini 4 and Apple TV HD) are not supported in Unreal Engine 5.8.

For software compatibility information about older versions of Unreal Engine, refer to the [iOS, iPadOS, and tvOS Development Requirements](ios-ipados-and-tvos-development-requirements-for-unreal-engine.md) page.

## Set Up Xcode

To set up Xcode for mobile development in Unreal Engine, follow these steps:

1. If you do not already have Xcode installed on your Mac, download and install it from the App Store. You need to sign in with your Apple ID. If you need a specific version of Xcode, refer to [Apple Developer’s download archive](https://developer.apple.com/download/all/). ![Download Xcode from the App Store](https://dev.epicgames.com/community/api/documentation/image/812680a1-6e4b-464a-bdc1-acb7d23460cf)
2. Open Xcode. In the toolbar, open **Xcode** > **Settings**. ![Open Xcode > Settings](https://dev.epicgames.com/community/api/documentation/image/70b37295-3cf2-4607-85b2-7ce9beda362d)
3. Go to the **Components** tab. Verify that the Platform Support components for the platforms you are deploying to are downloaded. The Metal Toolchain is required for all platforms you are deploying to. ![Components settings in Xcode](https://dev.epicgames.com/community/api/documentation/image/bb5f1188-81ff-4381-96b6-4653da251929)
4. Open the **Locations** tab and verify that the **Command Line Tools** path is set to the current version of Xcode. If this path isn't set, Unreal Editor won't open because the Metal shader compiler can't find Xcode. ![Make sure to set your Command Line Tools path](https://dev.epicgames.com/community/api/documentation/image/01ad4149-2108-4a44-bb95-6ca134ef88dd)

## Create a Project

To set up a new mobile project in Unreal Engine, follow these steps:

![The New Project window, with a Top Down game template selected.](https://dev.epicgames.com/community/api/documentation/image/034cf135-7e55-4f55-97ca-fc479caec9bc)

1. Open Unreal Editor. When the Home Panel appears, click **New Project**.
2. In the **New Project** window, click **Games**.
3. Configure your project as follows: **Project Template**: Choose the template best suited to your project **Target Platform**: Mobile **Quality Preset**: Scalable **Project Name**: Enter a project name You can create a project that uses either **Blueprints**or **C++**.
4. Click **Create**to create the project and open it in Unreal Editor.

> [!TIP]
> The above specifications and project name are from the [Creating a Mobile Project](setting-up-an-unreal-engine-project-for-mobile-platforms.md) guide. Refer to that page for more details on these specifications.

## Connect Your Device With Xcode and Register it With Your Apple Developer Account

> [!NOTE]
> The following is a short summary of how to provision your Apple device for development. For fully detailed steps, see the [Set Up iOS, iPadOS, and tvOS Devices for Development](set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine.md) page.

To use your iOS device for testing, you need to connect it to your computer, make sure it is recognized by Xcode, and register it in your Apple Developer Account as a testing device for your apps. The device registration will be used later for creating a Provisioning Profile.

To set up your device with Xcode, follow these steps:

1. Connect your Apple device to your computer with a USB cable.
2. Open Xcode, then click **Window** > **Devices and Simulators**.
3. Unlock your device to grant Xcode access to it. When you see the **Trust This Device** prompt on your iOS device, tap **Trust**, then provide your passcode. Xcode will fetch debug symbols for the device.
4. Log in to your Apple Developer account at [developer.apple.com](https://developer.apple.com). If you do not have an Apple ID and a developer account, create one. > [!NOTE] > While Epic's software is available free of charge, Apple Developer accounts costs a yearly fee. Keep this in mind when registering your account.
5. Once you have logged in, click **Certificates, Identifiers & Profiles**.
6. Click **Devices**, then click **Register a Device**.
7. Fill out the following information about your device: Set the **Platform** to iOS, tvOS, watchOS. Set the **Device Name** to a unique, recognizable name. Look at the information about your device in **Xcode** in **Window** > **Devices and Simulators**. Copy the **Identifier**, then return to the Register a Device page and paste it into the **UUID** field. Click **Continue** when you are finished.
8. Double-check that the information about your device is correct. If you input the wrong UUID, you may see the wrong type of device listed. Click **Register** to finish registering your device with your Apple developer account. When registration is complete, click **Done**.

## Provisioning and Signing

The following is a summary of how to use modern Xcode workflows in Unreal Engine using Automatic Code Signing. For detailed steps, refer to [Provisioning Profiles and Signing Certificates](setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects.md).

1. In Xcode, open **Settings > Accounts** and add your Apple ID. Select your team in the account details. This makes your developer credentials available system-wide so Unreal Engine can use them for signing.
2. Open your project in Unreal Editor.
3. In **Project Settings > Platforms > iOS**, set the **Bundle Identifier** to a reverse-domain string in the format `com.(OrganizationName).(ProjectName)`.
4. In **Project Settings > Platforms > Xcode Projects**, enable **Use Automatic Code Signing**. Unreal Engine now uses the developer credentials from your signed-in Xcode account to generate and refresh the signing certificate and provisioning profile for you — no manual certificate or provisioning profile creation is required.

## Launch and Package Your Project

Several options are available to package your project for iOS from the editor.

To package and deploy your project to a connected Apple device:

1. Connect your Apple device.
2. Go to the **Platforms > Quick Launch Current Level** menu.
3. Select the name of your connected Apple device.

To package your project as an archive on disk:

1. Go to **Platforms > Package Project**and, under **Package For**, select **iOS**.
2. Click **Platforms > Package Project > Package Project**. If all of your components are set up correctly, your project will package successfully.

## On Your Own

You are now ready to develop your mobile app and package and distribute it to iOS, iPadOS, and tvOS devices. Depending on your project's needs and your target devices, further configuration will be required in order to optimize your builds.

The following links provide more detail on the steps above and take you to the next steps in building your mobile projects:

- [iOS, iPadOS, and tvOS Development Requirements](ios-ipados-and-tvos-development-requirements-for-unreal-engine.md) — iOS development requirements including compatible hardware, software, and SDK information.

- [Set Up iOS, iPadOS, and tvOS Devices for Development](set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine.md) — Set up an Apple device so you can deploy Unreal Engine builds directly to that device for testing.

- [Provisioning Profiles and Signing Certificates](setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects.md) — Create a Provisioning Profile and Signing Certificate so you can package iOS, iPadOS, and tvOS applications.

- [Test on Mac With Designed for iPad](test-on-mac-with-designed-for-ipad-in-unreal-engine.md) — Use Apple's Designed for iPad mode to test your iPad or iPhone project on your Apple Silicon Mac without using a physical device.

- [Debugging iOS Projects With Xcode](debugging-ios-projects-with-xcode-in-unreal-engine.md) — Use Xcode to launch your project on device and debug with break points and LLDB commands.

- [Profiling iOS Projects with Platform-Native Tools](profiling-ios-projects-with-platformnative-tools.md) — Perform diagnostics on Unreal Engine iOS projects using Xcode and Instruments.
