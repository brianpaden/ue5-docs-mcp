# Android Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/android-quick-start

> Application Version: 5.8

This quick start guide walks you through the essentials for setting up Unreal Engine for Android game development, including the following topics:

- Setting up your test device and computer for Android game development.
- Configuring new projects for mobile development.
- Setting up Unreal Editor for packaging Android builds.
- Setting the Editor to preview with mobile rendering feature levels.
- Testing your project on-device from the Editor.
- Packaging a standalone build of your project.

Once you’ve completed this guide, you’ll be prepared to take an Android project from initial setup to testing and packaging.

## Android Development Prerequisites

The following is a list of development prerequisites:

```json
{
  "type": "include",
  "excerpt_id": 2773,
  "excerpt_assignment_id": 3327,
  "blocks": [
    {
      "type": "callout",
      "callout_type": "warning",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Since August 31, 2025, the Google Play Store requires both new apps and app updates to target Android 15 (API level 35). Apps built with versions of UE that target a lower API level won't submit successfully — neither for new submissions nor for updates to existing apps. To publish or update apps on Google Play, you must use UE 5.7 or newer, which provides target SDK 35 support.",
          "settings": {
            "is_hidden": false
          }
        },
        {
          "type": "paragraph",
          "content": "Existing apps that are not being updated must already target API level 34 to remain available to new users on devices running newer versions of Android. Apps targeting API level 33 or lower will only be served to devices on the same or older OS version.<br><br>For more information, see the <a href=\"https://developer.android.com/google/play/requirements/target-sdk\">Android documentation on Google Play's target API level requirement</a>.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Current UE Version: 5.8",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Android Studio Version: Koala 2024.1.2 Patch 1 September 17, 2024",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Android SDK:",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_list",
            "style": "unordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "Recommended target SDK: SDK 35",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Minimum target SDK for compilation: SDK 34",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Minimum install SDK level: SDK 26",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "callout",
                  "callout_type": "note",
                  "blocks": [
                    {
                      "type": "paragraph",
                      "content": "Different stores have their own target SDK minimum requirements, which may differ from that mentioned above.",
                      "settings": {
                        "is_hidden": false
                      }
                    }
                  ],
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
        [
          {
            "type": "paragraph",
            "content": "NDK Version:  r27c",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Build-tools: 35.0.1",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Java runtime: OpenJDK 21.0.3 2024-04-16",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "AGDE v23.2.91+  required for <a data-document-id=\"3235552\" href=\"https://dev.epicgames.com/documentation/unreal-engine/debugging-unreal-engine-projects-for-android-in-visual-studio-with-the-agde-plugin?application_version=5.8\">AGDE debugging</a>. ",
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
  "excerpt_hash_id": "0NMN",
  "settings": {
    "is_hidden": false
  }
}
```

Unreal Engine 5.8 supports Android devices meeting the following specifications:

```json
{
  "type": "include",
  "excerpt_id": 2774,
  "excerpt_assignment_id": 3328,
  "blocks": [
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Android 8 or higher",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "64-bit Arm-based CPU",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "UE 5.6 supports both 4KB and 16KB page sizes",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Compatible GPUs",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_list",
            "style": "unordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "Mali-T8xx, G5x, G6x, G7x, G6xx, G7xx, and G9xx series",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Adreno 5xx, 6xx, 7xx, and 8xx series",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "PowerVR Rogue (GM9446 and newer), and IMG B-series and newer (BXM, BXT, CXT, DXT)",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Samsung Xclipse 5xx and 9xx series",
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
        [
          {
            "type": "paragraph",
            "content": "Compatible Graphics APIs",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_list",
            "style": "unordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "OpenGL ES 3.2",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Vulkan 1.1 on Android 10 or later devices with compatible drivers",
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
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "onrX",
  "settings": {
    "is_hidden": false
  }
}
```

## Set Up Your Android Device

To set up your Android device for development, follow these steps:

1. On the device that you want to use for testing, open **Settings** and enable **Developer Mode** by tapping the **Build number** seven times. You may be prompted to verify your device pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/c3288e53-1916-486a-bcb3-21ee57405095)
2. In your device’s **Settings**, locate **Developer Options**.
3. In **Developer Options**, enable **USB Debugging**. ![Image](https://dev.epicgames.com/community/api/documentation/image/9ae90fa8-ba83-4f28-b793-175bc6ae8eca)
4. Plug your device into your computer, then allow your computer to access your device's data.
5. Permit your computer to install any needed drivers for your device.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For a deeper dive into setting up your Android device, see <a data-document-id=\"3235455\" href=\"https://dev.epicgames.com/documentation/unreal-engine/setting-up-your-android-device-for-developing-applications-in-unreal-engine?application_version=5.8\">Setting up Your Android Device for Development</a>.",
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

## Create a Project

To set up a mobile project, follow these steps:

1. Open **Unreal Editor**. In the **Project Browser**, click **Games**.
2. Select the game template that best suits your project.
3. Under **Project Defaults**, select either **Blueprint** or **C++**. Choose the option that best suits your project.
4. Set **Target Platform** to **Mobile**.
5. Set **Quality** **Preset** to **Scalable**.
6. Next to **Project Name**, enter a name for your project. Your Project Browser should now look similar to the image below. ![Image](https://dev.epicgames.com/community/api/documentation/image/506f60ae-0e65-4116-9712-260685538c3f)
7. Click **Create**.

Your project will open in Unreal Editor.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For a deeper dive into the project specifications shown in the images above, see <a data-document-id=\"4787862\" href=\"https://dev.epicgames.com/documentation/unreal-engine/setting-up-an-unreal-engine-project-for-mobile-platforms?application_version=5.8\">Creating a Mobile Project</a>. ",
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

## Set Up Android SDK, NDK, and JDK Using Turnkey

Unreal Engine includes Turnkey, an automation tool that installs everything required to build for Android without manual configuration. Turnkey includes the following:

- Android command-line tools.
- Android Studio.
- The SDK / NDK / JDK versions that are verified against your engine release.

To set up your SDK, NDK, and JK using Turnkey, follow these steps:

1. In the **Unreal Editor**, in the menu bar, click **Platforms > SDK Management > Android > Install SDK**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a8775e13-830e-45e7-95c7-d3813927cacb)
2. A toast will appear displaying **Installing Sdk for Android…** ![Image](https://dev.epicgames.com/community/api/documentation/image/34ed6cce-e093-4156-a21d-9caa3b6fc327)
3. Follow the on-screen prompts. Turnkey will: Install Android Studio (if not already present). Download the Android command-line tools. Install the SDK, NDK, and JDK versions required by your engine release. Set the `ANDROID_HOME, JAVA_HOME`, and related environment variables.

For more information on Android SDK setup, see [Setting Up Android SDK and NDK](https://dev.epicgames.com/documentation/unreal-engine/set-up-android-sdk-ndk-and-android-studio-using-turnkey-for-unreal-engine?application_version=5.6).

If you need to manage your Android toolchain manually — for example, to pin a specific Android Studio version or set up a headless build agent — see [Advanced Android SDK Setup](https://dev.epicgames.com/documentation/unreal-engine/advanced-setup-and-troubleshooting-guide-for-using-android-sdk?application_version=5.5) instead.

## Configure Your Project for Android

To configure your Unreal Engine Project Settings for Android, follow these steps:

1. In the menu bar, click **Edit > Project Settings**. The Project Settings window will open. ![Image](https://dev.epicgames.com/community/api/documentation/image/bcc0ea15-e56d-4bf0-b6f4-1809c41a007d)
2. In **Project Settings**, navigate to **Platforms > Android**.
3. Under **APK Packaging**, find the **Android Package Name** and fill it with an appropriate company and project name. The example below uses **com.EpicGames.AndroidQuickStart**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7f580ce7-2854-4a2f-a4a9-db15c3e87ece)
4. Under **APK Packaging**, find the **Minimum SDK Version** and **Target SDK Version** fields. Enter the target Android API device version for your project. The example below uses SDK Version 26 and SDK Version 35. ![Image](https://dev.epicgames.com/community/api/documentation/image/0b3271b7-5df5-47da-9175-f0b20e19fc5c)
5. Under **APK Packaging**, you’ll see a warning that reads **Project is not configured for the Android platform**. Click **Configure Now** to configure your project to write the required platform files.
6. If the **Accept SDK License** button is enabled, click it to accept Android's SDK license agreement. ![Image](https://dev.epicgames.com/community/api/documentation/image/ffc011ae-edbf-49b4-b1f0-d07ddfd83fcd)
7. Under Google Play Services, you’ll see a warning that reads **Project is not configured for the Google Play services**. Click the **Configure Now** button to configure your project to write the required files. ![Image](https://dev.epicgames.com/community/api/documentation/image/cb9ea3c7-9a5f-4cb9-8e36-8c163d555352)

Your project can now create Android builds and launch on an Android device.

## Launch on an Android Device

**Quick Launch** is the fastest way to test your project on a device. Quick Launch cooks, packages, and deploys your project in one step. To package a standalone APK for distribution or testing, see Package an Android Build.

To get started with Quick Launch, follow these steps:

1. Connect your Android device to your machine with a USB cable, or pair over Wi-Fi.
2. Confirm **Developer Mode** and **USB** **Debugging** are enabled, and accept the **Allow USB debugging?** prompt that appears on the device.
3. In the Editor, in the main toolbar, open the **Platforms** dropdown. Your device should appear in the **Quick Launch Current Level** section.
4. Click the device's name. ![Image](https://dev.epicgames.com/community/api/documentation/image/6ea6f94b-f3a4-42af-a4fb-214ceba8a278)

Unreal Engine will cook, package, and deploy the project to that device. You can monitor progress on the toast that appears in the bottom right-hand corner of the screen.

![Image](https://dev.epicgames.com/community/api/documentation/image/28ae9cff-218b-40f3-b2cd-e8c0e79faf74)

When the deployment has finished, the project should automatically start running on your Android device. If the project fails to automatically start, find your app on your device and tap it to launch manually.

## Package an Android Build

To package a standalone APK for distribution and testing, follow these steps:

1. In the menu bar, click **Platforms > Package Project > Android. Select Android (Multi:ASTC,DXT,ETC2)** option. ![Image](https://dev.epicgames.com/community/api/documentation/image/aeb05854-a7a9-4548-8eee-316d16c37e07)
2. Click on **Platforms > Package Project > Package Project**. ![Image](https://dev.epicgames.com/community/api/documentation/image/436276b6-a076-49f7-9f5e-040d3c94346c)
3. In the **Package project** dialogue, choose a destination folder to save your project and click **Select Folder**. ![Image](https://dev.epicgames.com/community/api/documentation/image/05068aac-e425-4125-abba-04294fd4cd34)

Unreal Editor will begin packaging your project. If you navigate to the destination folder, you’ll find the APK and OBB files necessary to install your game on an Android device. There are also a pair of `.bat` files for installing or uninstalling your build on a connected device.

![Image](https://dev.epicgames.com/community/api/documentation/image/47986c63-cdd6-4d14-b4a5-00c484615f91)

For more information on configuring the packaging settings for Android builds, see [Packaging Android Projects](https://dev.epicgames.com/documentation/unreal-engine/packaging-android-projects-in-unreal-engine?application_version=5.8).

## On Your Own

You’re now prepared to package and distribute your Unreal Engine projects to general Android devices.

Depending on your project's needs and the devices that you’re targeting, further configuration is required in order to optimize your builds. The following links provide more information for building your projects:

- [Related Document](en-us/unreal-engine/android-development-basics-for-unreal-engine.md)

- Related Document

- [Related Document](en-us/unreal-engine/debugging-unreal-engine-projects-for-android-using-android-studio.md)

- [Related Document](en-us/unreal-engine/mobile-rendering-features-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/packaging-and-publishing-android-projects-in-unreal-engine.md)
