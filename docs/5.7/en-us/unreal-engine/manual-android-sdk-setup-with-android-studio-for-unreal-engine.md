# Manual Android SDK Setup With Android Studio

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/manual-android-sdk-setup-with-android-studio-for-unreal-engine

> Application Version: 5.8

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you are installing the Android SDK for the first time, we recommend using the <a data-document-id=\"4787927\" href=\"https://dev.epicgames.com/documentation/unreal-engine/automated-android-sdk-ndk-and-jdk-setup-in-unreal-engine?application_version=5.8\">Automated Android SDK, NDK, and JDK Setup</a> workflow to install the Android toolchain from within Unreal Engine. ",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Use the manual workflow in this page if you have conflicting Android SDK installations or need troubleshooting help.",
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

Unreal Engine uses the **Android Software Development Kit (SDK)** distributed with **Android Studio** for all essential Android development components, including the **Android Native Development Kit (NDK)** and **Java Development Kit (JDK)**.

This page explains the workflow for:

- Setting up Android Studio manually.
- Ensuring that Unreal Engine recognizes the Android toolchain components correctly.
- Troubleshooting NDK installations.
- Setting up Android SDK paths to support new and old Unreal Engine installations simultaneously.

## Prerequisites

Before continuing, ensure you're familiar with Unreal Engine's [Android SDK Requirements](https://dev.epicgames.com/documentation/unreal-engine/android-development-requirements-for-unreal-engine?application_version=5.8). Use this page to find the NDK version needed for your Unreal Engine version.

Make sure that **Unreal Editor** and the **Epic Games Launcher** are both closed so there are no problems with either the installation of NDK components or setting your environment variables for the engine.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unreal Engine 5.3 and newer uses JBR (OpenJDK 17) for its JDK installation, but UE 5.2 and older use JRE (Java 1.8). This means that when you uninstall your previous Android Studio installation, you may lose JRE and cause errors in UE 5.2 and older.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you need to support UE 5.2 and older, before continuing, locate the JRE directory and copy it somewhere outside the Android Studio directory to avoid losing it. You can then target this folder manually in your older versions of Unreal Engine, and you'll learn how to do this in the <b>Manually Target SDK Paths</b> section of this page.",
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

## Install Android Studio

Before setting up the required SDK and NDK components on your computer, you need to install **Android Studio**.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Refer to <a data-document-id=\"3954565\" href=\"https://dev.epicgames.com/documentation/unreal-engine/android-development-requirements-for-unreal-engine?application_version=5.6\">Android Development Requirements</a> for information about which Android Studio and NDK versions are compatible with your current version of Unreal Engine.",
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

To install Android Studio, follow these steps:

1. Go to the Android Studio Archive in your web browser. If the Terms and Conditions text doesn't appear properly, refresh the page.
2. Scroll to **Android Studio Koala Feature Drop | 2024.1.2 Patch 1 September 17, 2024**. Expand that version and download the appropriate installer or zip file for your operating system. ![Select Android Studio Koala Feature Drop 2024.1.2 Patch 1 September 17, 2024 on the Android Studio archive page](https://dev.epicgames.com/community/api/documentation/image/b104ef8d-a936-4bc0-a7a2-28fdabc863bd)
3. Run the **Android Studio installer**. In the **Android Studio Setup** window, click **Next** to continue.
4. In the **Choose Components** page, leave the default components enabled. Click **Next** to continue.
5. For **Install Locations**, keep the installation location set to the default path. Click **Next** to continue.
6. In the **Choose Start Menu Folder** page, click **Install** to begin the installation process.
7. When the installation finishes, click **Next** to begin setting up components.
8. When setup completes, make sure the **Start Android Studio** checkbox is enabled and click **Finish** to exit the installer.
9. When a new install of Android Studio starts for the first time, the **Android Studio Setup Wizard** appears. Click **Next**.
10. Click **Next** through each page in the setup wizard, keeping the **Standard** install type and all default settings, and accepting the license agreements.
11. The wizard downloads and installs all required components. When it's done, click **Finish**. The **Welcome to Android Studio** screen appears.

## Set Up Android Studio for First-Time Use

To set up your new Android Studio install, follow these steps:

1. In the **Welcome to Android Studio** screen, click **More Actions** and click **SDK Manager**. ![The Welcome to Android Studio dialog. The SDK Manager option is highlighted in the More Actions dropdown.](https://dev.epicgames.com/community/api/documentation/image/72f53825-f8c3-4601-a699-cd4f186536fc)
2. In the **Android SDK** system settings, next to Android SDK Location, click **Edit** . ![Edit the Android SDK Location](https://dev.epicgames.com/community/api/documentation/image/0cbf49d6-f774-4471-ae17-accaa0eca71f)
3. In the **SDK Components Setup** wizard, keep all default selected components, and click **Next** to install them. ![Installing the SDK Components](https://dev.epicgames.com/community/api/documentation/image/a7a997f7-abe3-4c2c-bfb8-50594b56463e)
4. In the **Verify Settings** page, click **Next** again to continue the installation. When installation completes, click Finish.
5. In the **Settings** window, in **Android SDK** settings, click the **SDK Tools** tab. This displays a list of optional components.
6. Below the list of tools, select the **Show Package Details** checkbox to display all available SDK components.
7. Collapse the tools at the top of the list tool until you see **Android SDK Command-line Tools (latest)**. Select the checkbox next to this component to enable it, click **Apply** to download and install it, and follow the installer. ![Image](https://dev.epicgames.com/community/api/documentation/image/3d85cfb0-a45b-48e9-b115-898cadf47ae2)
8. When the SDK Component Installer is finished, click **Finish** to close the installer, click **OK** to close the **Settings** window, and close the welcome window.

## Finalize the Android Studio Installation on Your OS

After completing all of the above steps, you need to finalize your installation to make sure your environment is fully set up before proceeding. Each operating system requires a different step to finalize installation.

| Operating System | Required Action |
| --- | --- |
| Windows | Restart your computer. |
| Linux | Close your terminal window and reopen it. |
| macOS | Either close your terminal window and reopen it, or log out and log back in. |

## Reset or Verify Your Environment Variables

If you have moved from Unreal Engine 5.2 and earlier to your current version or need to remove data from old Android toolkit installations, follow these instructions to reset or delete your Android SDK-related environment variables. If you are working with a fresh installation of Unreal Engine and Android Studio, skip this section and continue to **Run the SetupAndroid Script**.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you have used AGDE for debugging in the past, Unreal Engine and AGDE now target the JBR directory and don’t need separate environment variables.",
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

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Resetting environment variables may affect older Unreal Engine installations on your machine. After completing the steps below, you’ll learn how to preserve SDK paths for previous versions of Unreal Engine in the <b>Manually Target SDK Paths</b> section of this page.",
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

### Windows Instructions

To reset environment variables from past Unreal Engine or Android SDK installations on Windows, follow these steps:

1. Open your computer's **System Properties**.
2. Click **Environment Variables**.
3. If you have an environment variable named `AGDE_JAVA_HOME`, delete it. This variable is no longer necessary, as both Unreal Engine and AGDE now use the same Java version.
4. Delete the following environment variables to reset them: `JAVA_HOME` `ANDROID_HOME` `NDK_ROOT` `NDKROOT`

### macOS and Linux Instructions

To reset environment variables from past Unreal Engine or Android SDK installations on macOS or Linux, follow these steps:

1. Open your shell's configuration file in a text editor. This is typically `~/.zshrc` on macOS (the default shell is zsh) or `~/.bashrc` on Linux (the default shell is usually bash). If you use a different shell, edit its corresponding configuration file.
2. If you have an environment variable named `AGDE_JAVA_HOME`, delete its export line. This variable is no longer necessary, as both Unreal Engine and AGDE now use the same Java version.
3. Delete the following environment variables to reset them: `JAVA_HOME` `ANDROID_HOME` `NDK_ROOT` `NDKROOT`
4. After saving the file, restart your Terminal application to reload the variables.

## Run the SetupAndroid Script

With the necessary Android SDK components installed, you can use the `SetupAndroid` script to download and install the appropriate version of Android NDK.

To install Android NDK, follow these steps:

1. Open your Unreal Engine `Engine/Extras/Android` directory and run the appropriate `SetupAndroid` script for your operating system: `SetupAndroid.bat` – Windows `SetupAndroid.command` – Mac `SetupAndroid.sh` – Linux. Once the command line window opens, the script may take a few seconds to start downloading the NDK. If the script prompts you to accept the Android SDK license agreement, enter **Y** and press **Enter** to accept.
2. When the installation completes, press any key to dismiss the command prompt.
3. Restart your computer for all changes to take effect.

The install directory for NDK should be `C:/Users/Username/AppData/Local/Android/SDK/ndk/`, where `Username` is your login name for your computer. You should see a folder containing the required NDK version in this location.

If you can find your new NDK folder and environment variables, installation was successful and Unreal Engine automatically associates the SDK paths for the Android SDK, the current Android NDK version, and the Java Development Kit (JDK).

## Manually Target SDK Paths in Older Unreal Engine Versions

If you are also still using an earlier version of Unreal Engine (usually 5.0-5.2) alongside Android Studio, you may need to manually target your SDK paths to be compatible.

To find the SDK paths, open **Edit** > **Project Settings**, then go to the **Platforms** > **Android** > **Android SDK** section.

![Configure Manual SDKs in Project Settings/Platforms/Android/Android SDK in Unreal Editor](https://dev.epicgames.com/community/api/documentation/image/6b8fb395-78a8-4e52-83b9-65627fa3a010)

If these fields are blank, UE falls back on a set of default paths used by the installation process in the previous sections. If you have multiple installations of these components, or have installed them in non-standard directories, you can manually provide their paths here. Alternatively, you can open `BaseEngine.ini` and provide them under the `[/Script/AndroidPlatformEditor.AndroidSDKSettings]` section.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[/Script/AndroidPlatformEditor.AndroidSDKSettings]\n    SDKPath = (Path=&quot;C:\\Filepath&quot;)\n    NDKPath = (Path=&quot;C:\\Filepath&quot;)\n    JDKPath = (Path=&quot;C:\\Filepath&quot;)",
  "lines_of_code": 4,
  "id": 185345,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODUzNDUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTozNDowNyswMDowMCJ9--1cee4b7e64d6a7c808b2a408aad50a04c966149826a6fa06be93bc77a3d4d5cb",
  "settings": {
    "is_hidden": false
  }
}
```

If the entries for SDKPath, NDKPath, and JDKPath do not exist in your `BaseEngine.ini`, they will use the default path to the Android home directory.
