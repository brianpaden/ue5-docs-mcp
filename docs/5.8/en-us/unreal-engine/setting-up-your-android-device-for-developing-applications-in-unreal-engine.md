# Setting Up Your Android Device For Development

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-your-android-device-for-developing-applications-in-unreal-engine

> Application Version: 5.8

Setting up your Android device for Unreal Engine development.

In the following section you will go over all you need to know to set up your Android device so that it can be used to run your **Unreal Engine (UE)** project.

## 1. Installing Android USB Drivers to Your Computer

1. Connect your Android device to your development PC via USB.
2. Your device driver software should automatically install. If not, visit [Android's OEM USB Drivers](http://developer.android.com/tools/extras/oem-usb.html) page to find more driver installation links and additional information.
3. Disconnect your Android device from USB and then immediately plug it back in. After the device is recognized by the PC, the following message will appear on your Android device asking you if you want to allow this PC to talk to your device. A message box will ask what you want the USB connection to do. Tap the **checkmark box** that says **Always allow this computer** and then tap the **OK** button.

## 2. Enabling Developer Mode on Your Android Device

1. Open the **Settings** menu on your Android device.
2. Scroll down and select **About Phone**. Depending on your Android device, you may have an **About Device**, **About Tablet**, or **About Shield** option instead. > [!NOTE] > This may be in a **More** section on newer Android versions.
3. Tap the **Build Number** 7 times to activate developer mode. ![Image](https://dev.epicgames.com/community/api/documentation/image/91c52c37-9c23-446d-abc7-772714034548)
4. Once developer mode has been activated, a success message will display on the screen similar to the one below. ![Image](https://dev.epicgames.com/community/api/documentation/image/da6c69f4-c0a6-4ad8-b6df-a4e80c7ee973)

## 3. Enabling USB Debugging

1. Open the **Settings** menu on your Android device.
2. Navigate back to the **Settings** menu and select **Developer Options** which should now available. ![Image](https://dev.epicgames.com/community/api/documentation/image/2d84a72d-0082-47e2-9cb3-6f4ed2518527)
3. In the **Developer Options** menu, enable **USB debugging** by tapping it. ![Image](https://dev.epicgames.com/community/api/documentation/image/9c4fbe15-189b-4162-b5dd-d0861b851fae)
4. When prompted, tap the **OK** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/83eea5c7-86fa-40d8-b449-c91796f70c11)

## 4. Verifying That Your Device is Connected

To verify that everything has been setup correctly and that your Android device is ready for Unreal Engine development, you can do the following:

### Windows

1. Open a **Windows Command Prompt** by pressing the **Windows + R** keys to open up the **Run** command dialogue box.
2. Inside of the **Open** input, type **cmd** and the press the **OK** button to open the Windows Command Prompt. ![Image](https://dev.epicgames.com/community/api/documentation/image/56901b1b-5a96-4de7-aab6-21a9762234cc)
3. Inside of the Windows Command Prompt, input **adb devices** and then press the **Enter** key to display all connected Android devices. ![Image](https://dev.epicgames.com/community/api/documentation/image/848ac7c8-cca6-4b93-a75d-2ac905b14fef)

### Macos

1. Open the Terminal app from /Applications/Utilities. ![Image](https://dev.epicgames.com/community/api/documentation/image/05daa2c2-5984-47cc-be95-f25f0852da28)
2. Type **adb devices** in the command prompt and you should see all devices that are connected to your Mac. ![Image](https://dev.epicgames.com/community/api/documentation/image/4f19e060-af22-41c1-aa0a-e7d87c7b759a)

If you still do not see your device after you input the adb devices command you can try the following items:

- If the device is listed but shows **Unauthorized** next to the name, that indicates that you did not accept your development PC's computer's RSA key fingerprint.
- If your device does not show up despite it being plugged in and setup, input the following commands in the following order into the Windows Command Prompt to restart the **Android Debug Bridge** or (ADB) service: | Property Name | Description | | --- | --- | | **ADB kill - server** | This will stop the ADB service. | | **ADB start - server** | This will start the ADB service. |
- In some cases, a correctly configured Android device might not show up if it is connected as a **Media Device (MTP)**. If this happens, try connecting as **Camera (PTP)** by selecting the Camera (PTP) option in your Use USB to options.

## End Result

Once you have completed the above sections, your Android device will be ready for deployment and debugging. For further reading, we recommend that you refer to the [Android Quick Start Guide](sharing-and-releasing-projects/android/getting-started/QuickStart) to learn about configuring your project for Android in the UE.
