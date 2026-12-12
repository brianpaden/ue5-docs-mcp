# Automated Android SDK, NDK, and JDK Setup

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/automated-android-sdk-ndk-and-jdk-setup-in-unreal-engine

> Application Version: 5.8

Unreal Engine includes **Turnkey**, an automation tool that installs everything required to build Unreal Engine projects for Android without manual configuration. This Android toolchain includes the Android command-line tools, Android Studio, and the SDK, NDK, and JDK versions verified against your engine release.

## Prerequisites

- Ensure you're familiar with Unreal Engine's [Android Development Requirements](https://dev.epicgames.com/documentation/unreal-engine/android-development-requirements-for-unreal-engine?application_version=5.8).
- This automated workflow is updated in Unreal Engine 5.8. If you are using Unreal Engine 5.7 or earlier, see the [previous version of this workflow](https://dev.epicgames.com/documentation/unreal-engine/set-up-android-sdk-ndk-and-android-studio-using-turnkey-for-unreal-engine?application_version=5.6).
- For Turnkey to install the Android toolchain properly, you must have a fresh system with no previous Android Studio installations or environment variables. If you'd like to use the automated install workflow explained on this page but have installed Android Studio or Android SDK before, first follow the steps below to remove data from past installations. For manual SDK Installation instructions that support past Android Studio installations, see [Set Up iOS, iPadOS, and tvOS Devices for Development](https://dev.epicgames.com/documentation/unreal-engine/set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine?application_version=5.8).

### Remove Previous Android Studio and SDK Installations

To reset your Android setup to a clean state and prevent old Android Studio or SDK installations from interfering with Unreal Engine's automated Android SDK installation, follow these steps:

1. Uninstall any existing Android Studio instances.
2. Delete the SDK directory from your user profile (`%LOCALAPPDATA%\Android\Sdk` on Windows, `~/Library/Android/sdk` on macOS).
3. Remove the `ANDROID_HOME`, `ANDROID_SDK_ROOT`, `NDKROOT`, and `JAVA_HOME` environment variables, as well as any related Android variables you have set.
4. Restart Unreal Editor.

For additional help removing old Android SDK environment variables, see the **Reset or Verify Your Environment Variables** section of [Set Up iOS, iPadOS, and tvOS Devices for Development](https://dev.epicgames.com/documentation/unreal-engine/set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine?application_version=5.8).

## Install the Android Toolchain With Turnkey

Unreal Engine uses an Unreal Automation Tool script named Turnkey to distribute SDKs throughout teams. You can run Turnkey and install Android tools from within Unreal Editor or from a command line. Turnkey automatically downloads and installs the Android toolchain for you.

During the SDK install and setup process, Turnkey:

- Installs Android Studio (if not already present).
- Downloads the Android command-line tools.
- Installs the SDK, NDK, and JDK versions required by your engine release.
- Sets the `ANDROID_HOME`, `JAVA_HOME`, and other environment variables.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more information about Turnkey, see the <a data-document-id=\"3234076\" href=\"https://dev.epicgames.com/documentation/unreal-engine/automating-platform-and-sdk-management-with-unreal-turnkey?application_version=5.8\">Unreal Turnkey</a> documentation.",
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

### Run Turnkey From Unreal Editor

To run the Android Turnkey installation process from Unreal Editor, follow these steps:

1. Open Unreal Editor.
2. Click **Platforms > SDK Management > Android > Install Sdk**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d9a30263-586b-4bbb-9702-8b91e16ed06b) A message appears saying the SDK is installing.
3. Follow the on-screen prompts, including the following: A separate command-prompt window opens and install pauses while waiting for Android SDK license acceptance. Bring the command prompt to the foreground and enter **Y** to accept the licenses and continue with SDK installation. ![Image](https://dev.epicgames.com/community/api/documentation/image/dc2fea38-8ac8-4ccf-9b34-58e125239cc5) If your workspace is not configured for AutoSDK, the editor may prompt you about AutoSDK during the install. Click **No** to continue the installation without AutoSDK. Only click **Yes** if you have a Perforce depot prepared with the appropriate Android tooling layout. This is optional. ![Image](https://dev.epicgames.com/community/api/documentation/image/fc832565-2aba-4d39-be17-edac941ac56e)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "After the Android Studio install completes, Turnkey attempts to set up an Android emulator. This step may fail with an \"Android SDK not found\" error in some configurations. The SDK itself is installed correctly and is unaffected.",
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

### Run Turnkey From a Command Line

To run the Android Turnkey installation process from a command line, follow these steps:

1. Open a terminal or command prompt.
2. Change directory to your Unreal Engine installation's `Engine/Build/BatchFiles/` folder.
3. Run the Turnkey command for your platform: **Windows** **macOS or Linux**:
4. Follow the on-screen prompts, including the following: When installation stalls and a new command-line window appears asking to accept the Android SDK license agreement, enter **Y** in the new window to accept. If Turnkey asks if you'd like to create a workspace for AutoSDK, click **No** unless you have have a Perforce depot prepared with the appropriate Android tooling layout. This is optional.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "After the Android Studio install completes, Turnkey attempts to set up an Android emulator. This step may fail with an \"Android SDK not found\" error in some configurations. The SDK itself is installed correctly and is unaffected.",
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

## Finalize and Verify Your SDK Setup

To finalize the Android SDK installation and make sure it works correctly, follow these steps:

1. Close Unreal Editor or your command line.
2. To finalize your Android environment variables, log out of your machine and then log back in.
3. Open Unreal Editor and go to the **Platforms > SDK Management > Android** menu. The allowed version and installed version of the SDK should match, and you should not see an option to install or repair Android SDK.

![Image](https://dev.epicgames.com/community/api/documentation/image/73b20a1f-58ff-4c9c-a474-bd9ac0c5117e)

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Turnkey installation process immediately downloads the command-line tools, NDK, and JDK, but it doesn't download your target API level's matching SDK until you package a project for that API level. Until you've packaged a project, the SDK may not appear in Android Studio's SDK Manager or Unreal Engine's <b>Platforms </b>menu.",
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

## Troubleshooting

The information below covers behaviors you may encounter during Turnkey's Android toolkit installation and how to handle them. See the [Advanced Android SDK Setup](https://dev.epicgames.com/documentation/unreal-engine/advanced-setup-and-troubleshooting-guide-for-using-android-sdk?application_version=5.5) guide for additional diagnostic steps.

### Android SDK Installation Stalls

The notification dialog for the SDK installation does not always close itself when the install succeeds. If the editor log indicates the installation completed and the **Platforms > SDK Management > Android** menu shows a valid installation, you can safely click **Cancel** in the installation progress dialog window. This is a UI-only issue and does not affect the installed SDK.

### Installation Error in Unreal Editor Log

Android Studio's command-line installer does not always return a success exit code on a successful install, so the editor log may show error lines even when the installation completed normally. If the **Platforms > SDK Management > Android** menu shows a valid installation after the flow finishes, the install was successful regardless of the log warnings.
