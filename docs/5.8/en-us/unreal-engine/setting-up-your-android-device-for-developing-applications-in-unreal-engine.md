# Setting Up Your Android Device For Development

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-your-android-device-for-developing-applications-in-unreal-engine

> Application Version: 5.8

In the following section you will go over all you need to know to set up your Android device so that it can be used to run your **Unreal Engine (UE)** project.

## 1. Installing Android USB Drivers to Your Computer

1. Connect your Android device to your development PC via USB.
2. Your device driver software should automatically install. If not, visit [Android's OEM USB Drivers](http://developer.android.com/tools/extras/oem-usb.html) page to find more driver installation links and additional information.
3. Disconnect your Android device from USB and then immediately plug it back in. After the device is recognized by the PC, the following message will appear on your Android device asking you if you want to allow this PC to talk to your device. A message box will ask what you want the USB connection to do. Tap the **checkmark box** that says **Always allow this computer** and then tap the **OK** button.

## 2. Enabling Developer Mode on Your Android Device

1. Open the **Settings** menu on your Android device.
2. Scroll down and select **About Phone**. Depending on your Android device, you may have an **About Device**, **About Tablet**, or **About Shield** option instead.
3. Tap the **Build Number** 7 times to activate developer mode. ![Image](https://dev.epicgames.com/community/api/documentation/image/91c52c37-9c23-446d-abc7-772714034548)
4. Once developer mode has been activated, a success message will display on the screen similar to the one below. ![Image](https://dev.epicgames.com/community/api/documentation/image/da6c69f4-c0a6-4ad8-b6df-a4e80c7ee973)

## 3. Enabling USB Debugging

1. Open the **Settings** menu on your Android device.
2. Navigate back to the **Settings** menu and select **Developer Options** which should now available. ![Image](https://dev.epicgames.com/community/api/documentation/image/2d84a72d-0082-47e2-9cb3-6f4ed2518527)
3. In the **Developer Options** menu, enable **USB debugging** by tapping it. ![Image](https://dev.epicgames.com/community/api/documentation/image/9c4fbe15-189b-4162-b5dd-d0861b851fae)
4. When prompted, tap the **OK** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/83eea5c7-86fa-40d8-b449-c91796f70c11)

## 4. Verifying That Your Device is Connected

To verify that everything has been setup correctly and that your Android device is ready for Unreal Engine development, you can do the following:

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 2897,
        "excerpt_assignment_id": 3246,
        "blocks": [
          {
            "type": "enhanced_list",
            "style": "ordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "Open a <strong>Windows Command Prompt</strong> by pressing the <strong>Windows + R</strong> keys to open up the <strong>Run</strong> command dialogue box.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Inside of the <strong>Open</strong> input, type <strong>cmd </strong>and the press the <strong>OK</strong> button to open the Windows Command Prompt.",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "image",
                  "image_id": 26945093,
                  "caption": "",
                  "alt_text": "",
                  "image": {
                    "id": 26945093,
                    "file_name": "Windows_Run_Command.png",
                    "file_size": 23173,
                    "content_type": "image/png",
                    "created_at": "2026-06-12T19:13:32.265+00:00",
                    "height": 235,
                    "width": 427,
                    "storage_key": "56901b1b-5a96-4de7-aab6-21a9762234cc",
                    "context": "documentation"
                  },
                  "storage_key": "56901b1b-5a96-4de7-aab6-21a9762234cc",
                  "context": "documentation",
                  "width": null,
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Inside of the Windows Command Prompt, input <strong>adb devices</strong> and then press the <strong>Enter</strong> key to display all connected Android devices.",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "image",
                  "image_id": 26945094,
                  "caption": "",
                  "alt_text": "",
                  "image": {
                    "id": 26945094,
                    "file_name": "ADB_Devices.png",
                    "file_size": 22461,
                    "content_type": "image/png",
                    "created_at": "2026-06-12T19:13:32.470+00:00",
                    "height": 173,
                    "width": 677,
                    "storage_key": "848ac7c8-cca6-4b93-a75d-2ac905b14fef",
                    "context": "documentation"
                  },
                  "storage_key": "848ac7c8-cca6-4b93-a75d-2ac905b14fef",
                  "context": "documentation",
                  "width": null,
                  "settings": {
                    "is_hidden": false
                  }
                }
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "G6lB",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 2898,
        "excerpt_assignment_id": 3247,
        "blocks": [
          {
            "type": "enhanced_list",
            "style": "ordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "Open the Terminal app from /Applications/Utilities.",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "image",
                  "image_id": 26945095,
                  "caption": "",
                  "alt_text": "",
                  "image": {
                    "id": 26945095,
                    "file_name": "MAC_Terminal_Activate.png",
                    "file_size": 36138,
                    "content_type": "image/png",
                    "created_at": "2026-06-12T19:13:32.756+00:00",
                    "height": 80,
                    "width": 343,
                    "storage_key": "05daa2c2-5984-47cc-be95-f25f0852da28",
                    "context": "documentation"
                  },
                  "storage_key": "05daa2c2-5984-47cc-be95-f25f0852da28",
                  "context": "documentation",
                  "width": null,
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Type <strong>adb devices</strong> in the command prompt and you should see all devices that are connected to your Mac.",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "image",
                  "image_id": 26945097,
                  "caption": "",
                  "alt_text": "",
                  "image": {
                    "id": 26945097,
                    "file_name": "MAC_Checking_ADB_Devices.png",
                    "file_size": 20328,
                    "content_type": "image/png",
                    "created_at": "2026-06-12T19:13:32.825+00:00",
                    "height": 366,
                    "width": 585,
                    "storage_key": "4f19e060-af22-41c1-aa0a-e7d87c7b759a",
                    "context": "documentation"
                  },
                  "storage_key": "4f19e060-af22-41c1-aa0a-e7d87c7b759a",
                  "context": "documentation",
                  "width": null,
                  "settings": {
                    "is_hidden": false
                  }
                }
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "Z6W7",
        "settings": {
          "is_hidden": false
        }
      }
    ]
  },
  "settings": {
    "is_hidden": false
  }
}
```

If you still do not see your device after you input the adb devices command you can try the following items:

- If the device is listed but shows **Unauthorized** next to the name, that indicates that you did not accept your development PC's computer's RSA key fingerprint.
- If your device does not show up despite it being plugged in and setup, input the following commands in the following order into the Windows Command Prompt to restart the **Android Debug Bridge** or (ADB) service:
- In some cases, a correctly configured Android device might not show up if it is connected as a **Media Device (MTP)**. If this happens, try connecting as **Camera (PTP)** by selecting the Camera (PTP) option in your Use USB to options.

## End Result

Once you have completed the above sections, your Android device will be ready for deployment and debugging. For further reading, we recommend that you refer to the [Android Quick Start Guide](sharing-and-releasing-projects/android/getting-started/QuickStart) to learn about configuring your project for Android in the UE.
