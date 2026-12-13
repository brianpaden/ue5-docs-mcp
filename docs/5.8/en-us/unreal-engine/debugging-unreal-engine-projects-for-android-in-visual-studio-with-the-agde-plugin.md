# Debugging with AGDE in Visual Studio

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/debugging-unreal-engine-projects-for-android-in-visual-studio-with-the-agde-plugin

> Application Version: 5.8

Use AGDE to debug Android projects in Visual Studio

**Unreal Engine (UE)** supports debugging with the [**Android Game Development Extension (AGDE) Plugin**](https://developer.android.com/games/agde) for **Visual Studio**, which provides debugging and profiling tools for Android projects in Visual Studio without the need to switch environments to Android Studio. This is the recommended debugging environment for Android projects in UE for Windows users.

This guide will walk you through the process of downloading and enabling this plugin, and provide links to helpful resources for using it.

## Downloading and Installing the AGDE

To install the AGDE plugin and set up your project's solution to work with it, follow these steps:

1. Make sure you have installed **Visual Studio 2022** and are using it as your default Visual Studio version for Unreal Engine.
2. Download the AGDE plugin from the [Android Developer page](https://developer.android.com/games/agde). The current version of UE requires AGDE version of 23.1.82 or higher.
3. Install the AGDE Plugin to Visual Studio.
4. Locate the .uproject file for your project, right-click it to open the context menu, then click **Generate Project Files** to regenerate your Visual Studio solution.

The new solution files will have the plugin enabled by default.

## Verify your JDK Environment Variables

Starting with Unreal Engine 5.3, both AGDE and Unreal Engine require **OpenJDK 17.0.6 2023-01-17** as their target version of JDK. If you are working with a fresh installation of Android Studio and Unreal Engine 5.3 and later, no additional steps are required, as the [Android SDK setup process](sharing-and-releasing-projects\android\getting-started\AndroidStudio) for UE automatically sets up this version of JDK. If you are migrating from an earlier version of UE, follow these steps:

1. Open your **System Settings** and click **Environment Variables**.
2. If you see an environment variable called `AGDE_JAVA_HOME`, delete it.
3. Make sure that `JAVA_HOME` points to `C:\Program Files\Android\Android Studio\jbr`.

If you need to maintain an installation of an earlier version of Unreal Engine, refer to [Setting Up Android SDK and NDK](sharing-and-releasing-projects\android\getting-started\AndroidStudio) for information on how to manually target SDK paths in UE. If you are working with an earlier version of Unreal Engine, refer to the documentation for that version.

## Launch a Project With AGDE

AGDE can debug or attach to Unreal Engine applications on your Android device. This requires you to set some configuration options in Visual Studio, and you also need to package an APK before using AGDE, as it can compile your Android project's code but can not cook content. Follow these steps to launch your project on your device.

1. Use the **BuildCookRun** command to package your project for Android. You can also use **Turnkey** or the **Platforms** dropdown in **Unreal Editor**. ![Click the Platforms dropdown to package your project from the editor](https://dev.epicgames.com/community/api/documentation/image/dfb1a19e-d294-48b3-9891-47b23e758acb) > [!TIP] > Refer to Build Operations and Cooking Content for more information about the cooking and packaging process.
2. Open your project's Visual Studio solution.
3. Set your **Solution Configuration** to **DebugGame** and your **Solution Platform** to **Android**.
4. Plug the Android device you want to test with into your computer with a USB cable. When the device asks if you want to grant permission for USB debugging or permission for the computer to access the device's data, grant it. > [!TIP] > When using a USB connection, make sure the cable and port on your computer both support data.
5. The button to build and debug your project should now display the device's name. Either click it or press **F5** to begin debugging. You may need to wait for the debugger. > [!NOTE] > If you encounter a SIGILL error, press F5 to skip through the error and continue running AGDE.

The project will build and launch on your device, and you will be able to use Visual Studio's debugging tools just like you would for a Windows application.

## Attach AGDE to an Application

To attach to a running instance of your Unreal Engine application, follow these steps:

1. Click the **Debug** dropdown in the toolbar, then click **Attach to Process**. ![Click Debug > Attach to Process](https://dev.epicgames.com/community/api/documentation/image/8d8e9b42-f716-447c-a452-2247610c3256)
2. Set the **Connection Type** to **Android Game Development Extension**.
3. Click the **Connection Target** dropdown and click the entry for your device.
4. Select the process for your application, then click **Attach**. ![Choose the process to attach to from the menu](https://dev.epicgames.com/community/api/documentation/image/cc833dc1-8484-43ca-b473-213cdec6cc2e)

## Troubleshooting

This section provides fixes and troubleshooting tips for issues that can occur when debugging with AGDE.

### Fix Asserts on Android 14 Devices

AGDE may throw an assert when running on Android 14 devices. To fix this assert, follow these steps:

1. In Visual Studio, Open your project's **Configuration Properties** and click **Debugging**.
2. In LLDB Post Attach Commands, add the following: LLDB Post Attach Commands ```cpp process handle --pass true --stop false --notify true SIGBUS ``` ![LL DB Post Attach Commands](https://dev.epicgames.com/community/api/documentation/image/90a4098b-d979-4144-a9bb-30310a47b3db) *Under Configuration Properties > Debugging, fill LLDB Post Attach Commands with the text above.*

##
