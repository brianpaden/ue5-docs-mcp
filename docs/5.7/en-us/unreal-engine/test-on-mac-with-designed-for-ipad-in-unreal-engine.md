# Test on Mac With Designed for iPad

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/test-on-mac-with-designed-for-ipad-in-unreal-engine

> Application Version: 5.8

**Designed for iPad** and **Designed for iPhone** modes run your iOS or iPadOS application in a new window on your Mac workstation. These modes simulate running your app on an iPad or iPhone with no separate Mac-specific build required.

While this is an Apple feature available in Xcode, you can set up your environment to directly access these modes from within Unreal Editor.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This workflow replaces the Xcode iOS Simulator.",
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

## Prerequisites

To follow this guide, make sure you have the following:

- An Apple Silicon Mac (M1/M2/M3/M4) with Unreal Engine and the required version of Xcode installed. For more information about Xcode version requirements, see [iOS, iPadOS, and tvOS Development Requirements](https://dev.epicgames.com/documentation/unreal-engine/ios-ipados-and-tvos-development-requirements-for-unreal-engine?application_version=5.8).
- Your Mac must be registered as a development device on the Apple Developer team that signs your iOS builds. Without this, macOS refuses to launch the application.
- Xcode signed in to your Apple Developer account in Xcode.
- A UE project that is [set up for mobile development](https://dev.epicgames.com/documentation/unreal-engine/setting-up-an-unreal-engine-project-for-mobile-platforms?application_version=5.8).

Additionally, we recommend enabling automatic code signing in Xcode.

## Configure iPad Settings in Unreal Editor

Before you can launch your project on your Mac, set up your project's iPad support settings to support iPad, iPhone, or both.

To enable support for iPad and iPhone in your Unreal Engine project, follow these steps:

1. In Unreal Editor, go to **Edit > Project Settings > Platforms > iOS Settings**.
2. In the **Build** section, set the following: **Supports iPad**: Enable to launch as Designed for iPad. **Supports iPhone**: Enable to launch as Designed for iPhone.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you enable both, Designed for iPad takes priority. This matches Apple's behavior in Xcode.",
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

## Launch Simulation from Unreal Editor

To launch your game on your Mac as a Designed for iPad or Designed for iPhone application directly from Unreal Editor, follow these steps:

1. Go to **Platforms > Quick Launch Current Level > IOS**. ![Image](https://dev.epicgames.com/community/api/documentation/image/b51dd4ed-be5a-4f61-a83a-93ccc8e1c0b5) ![The My Mac (Designed for iPad) option in Unreal Editor's Platforms > Quick Launch Current Level > IOS menu](https://dev.epicgames.com/community/api/documentation/image/17ac9b9e-ddc5-4e30-82c2-195f87cbd2fb)
2. Select your Mac from the device list. Your device appears as one of the following: **My Mac (Designed for iPad)** if your project supports iPad. **My Mac (Designed for iPhone)** if your project is iPhone-only.

Unreal Engine creates a build of your app and installs it directly on your Mac. The app launches as a window on the desktop and runs as if it were an iOS app on an iPad or iPhone.

![Image](https://dev.epicgames.com/community/api/documentation/image/e581f95a-b455-48dc-b756-38160eae8d02)

## Adjust Game Behavior for Designed for iPad Mode

For C++ projects, you can detect at runtime whether your game is running as a Designed for iPad or Designed for iPhone application on Mac. This is useful for branching input handling, disabling motion-dependent features, or adjusting UI scaling.

Call `FIOSPlatformMisc::IsDesignedForIpadOnMacOS()` in your project’s C++ code to detect if your game is running in a simulation or on a device. This function returns true when your iOS build is running on Mac with Designed for iPad or Designed for iPhone mode, and false when running on a physical iPhone or iPad.

## Known Limitations

Designed for iPad and Designed for iPhone modes run your iOS app on Mac hardware, which differs from physical iOS devices in several important ways:

- **No touchscreen**: Mouse clicks emulate single-touch input. Multi-touch gestures, such as pinch, rotate, and two-finger swipe, may not translate reliably.
- **No motion sensors**: The accelerometer, gyroscope, and compass APIs return null data. Games that rely on motion controls require alternate input or runtime feature gating.
- **No camera or ARKit support**: Camera and ARKit features fail or return empty results.
- **Resizable window**: By default, your app runs in a freely resizable window on macOS. To enforce a fixed window size, set `UIRequiresFullScreen=true` in your project's `Info.plist`.
- **Performance differences**: Apple Silicon Macs are typically faster than the iPhones and iPads your game ships to. Always profile on physical hardware before drawing performance conclusions.

## Troubleshooting

### macOS Refuses to Launch the App

**Error**: After a successful build, the editor reports *Launch failed!* and macOS displays a dialog that says *“ProjectName” cannot be opened because the developer did not intend for it to run on this Mac*. *Contact the developer for support.*

**Cause**: macOS Gatekeeper rejects the application because the signing profile does not authorize this Mac. As of macOS 26, the `spctl --add` command and other historical Gatekeeper bypasses no longer work.

**Solution**: To resolve this issue, do one of the following:

- Register this Mac as a development device under the Apple Developer team that signs your iOS builds. After registration, the team's provisioning profile regenerates to include this Mac, and Launch On succeeds without further intervention. If you do not have admin access to register devices on your team, contact your team's Apple Developer admin.

Or

- Sign your iOS builds with a Personal Team that already includes this Mac. In **Edit > Project Settings > Platforms > iOS**, set your **Bundle Identifier** to one your Personal Team owns (for example, `com.<your-apple-id>.[ProjectName]`) and update the signing certificate and provisioning profile accordingly. Personal Team profiles expire every seven days, so you must re-sign your build weekly. For more information, see [Provisioning Profiles and Signing Certificates](https://dev.epicgames.com/documentation/unreal-engine/setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects?application_version=5.8).

Designed for iPad is also available as a run destination within Xcode.

![Designed for iPad option in Run Destinations list at the top of UnrealGame window in XCode](https://dev.epicgames.com/community/api/documentation/image/9fe11a16-9a08-4bfd-91f6-4864adf2a1bb)
