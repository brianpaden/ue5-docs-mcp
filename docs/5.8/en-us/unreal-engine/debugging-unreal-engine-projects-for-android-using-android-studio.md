# Debugging Android Projects

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/debugging-unreal-engine-projects-for-android-using-android-studio

> Application Version: 5.8

How to debug your Android project in Android Studio

You can use Android Studio to debug the C++ and Java code used in your Unreal Engine (UE) projects. This tutorial will guide you on how to set up Android Studio for this process.

## Reduce Iteration Times

To reduce the build time for Android projects during iteration, you can set your project to avoid bundling `libUnreal.so` in your `.apk` and instead push it to an internal file directory on your device. This skips gradle and avoids reinstalling the `.apk` with every change. To implement this, open your project's `*Engine.ini` and add the following lines to it:

\*Engine.ini

```cpp
[[/Script/AndroidRuntimeSettings.AndroidRuntimeSettings]
	bDontBundleLibrariesInAPK=True
```

If you are using Unreal Build Tool directly, you can also pass `-ForceDontBundleLibrariesInAPK=true` to enable this setting.

After you opt in to this setting, it should be enabled for both AGDE and Quick Launch for non-shipping builds. Shipping builds still bundle `libUnreal.so` in your `.apk`.

## Set Up Android Studio

To set up Android Studio to debug a UE project, follow these steps:

1. If you have not already done so, download and install the version of Android Studio that is compatible with your current build of Unreal Engine. Refer to the [Development Requirements](sharing-and-releasing-projects/android/development-requirements) page for information on which version to use, and the [Android SDK and NDK Setup guide](sharing-and-releasing-projects/android/getting-started/AndroidStudio) for information about how to set up your environment.
2. Build the `APK` that you want to debug and then deploy it to your Android device you will be using for debugging. ![Package Project via Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/004e918f-ff6f-4bb2-8998-87f0d05f2f9a) *Click image for full size.*
3. Open the Android Studio Launcher and from the displayed options, then select the **Open an existing Android Studio Project**. ![Open an existing Android Studio Project](https://dev.epicgames.com/community/api/documentation/image/87341600-0270-4aff-a134-b98b8401e960) *Click image for full size.*
4. From the **Open File or Project** menu, navigate to **C:\YourProjectName\Intermediate\Android\APK\Gradle** and select the **Gradle** directory, then press the **OK** button. ![Navigate to Grandle directory](https://dev.epicgames.com/community/api/documentation/image/146106b3-e04c-403b-b098-0fb2e1cd0e41)
5. Once Android Studio is open, go to the **Run Menu** and select the **Edit Configurations** option. ![Select the Edit Configurations option](https://dev.epicgames.com/community/api/documentation/image/b10da59f-04c2-4aa3-a8f8-ada52a26664e) *Click image for full size.*
6. Click on the **Debugger** tab and set the debug type to **Dual**. ![Set Debug Type](https://dev.epicgames.com/community/api/documentation/image/448d3171-82da-4640-b5f6-414692aa4988) *Click image for full size.*
7. Next, go to the **LLDB Startup Command** tab, press **plus** icon (+) and then input the following line, pressing the **OK** button to complete the process. ```cpp command script import "C:\PathToYourUE4EngineInstall\Engine\Extras/LLDBDataFormatters\UE4DataFormatters_2ByteChars.py" ``` > [!NOTE] > Note that TEXT("string") should be used instead of L("string") in your C++ code. ![Add input to the LLDB Startup Command tab](https://dev.epicgames.com/community/api/documentation/image/f58ec9cd-1ba5-42de-a443-ecbc38977047) *Click image for full size.* > [!NOTE] > Make sure to press the **Enter** key or the command will not take.
8. Now, open up any of your project's `.cpp` files and add breakpoints to items you want to debug. ![Open CPP file and add breakpoints](https://dev.epicgames.com/community/api/documentation/image/a95ede83-65d0-4799-a7df-8e7f1cabcc4e) *Click image for full size.*
9. From the main menu, select **Run** > **Debug 'app-app'**.

![Select Debug 'app-app'](https://dev.epicgames.com/community/api/documentation/image/9cb0ff97-f66e-4e5f-885b-6c6d522b9868)

_Select Debug 'app-app'_

*Click image for full size.*

1. When the **Select Deployment Type** windows is displayed, select your device from the list and press the **OK** button.

![Select your device from the list](https://dev.epicgames.com/community/api/documentation/image/0b4223d9-3753-4513-9749-6da52855d28c)

_Select your device from the list_

*Click image for full size.*

## End Result

Once you have completed the above steps, wait for the debugger to attach to your Android Device.

![Wait for the debugger to attach to your Android Device](https://dev.epicgames.com/community/api/documentation/image/b92b5d64-7217-40f5-a852-ec4985ca3c03)

_Wait for the debugger to attach to your Android Device_

*Click image for full size.*

Depending on the size of your project, it could take some time for the debugger to attach. This also **does not** install the data on the device if you don't use the **Package data inside APK** option. Doing so will make the redeploying for debugging slower since the APK will be larger. Another option is to first do a **Launch** on in the editor before using Android Studio for debugging to install the current level on the device. Alternatively, you can package and install the OBB on the device if you need more than the current level data.
