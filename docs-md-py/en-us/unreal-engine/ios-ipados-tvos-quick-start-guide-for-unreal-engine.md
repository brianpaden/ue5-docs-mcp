# iOS, iPadOS, tvOS Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ios-ipados-tvos-quick-start-guide-for-unreal-engine

> Application Version: 5.8

This quick start guide explains the steps to build an **Unreal Engine** project for Apple's iOS, iPadOS, and tvOS platforms. Through this guide, you will:

- Set up Xcode on your Mac.
- Connect to your device in Xcode.
- Register your device with your Apple Developer account.
- Create a Provisioning Profile and Certificates for your project.
- Configure your project for iOS.
- Build and run your project on an iOS device.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This guide covers creating signed builds for C++ projects. For Blueprint-only projects on Windows, there is an alternate workflow for building iOS projects. Refer to <a data-document-id=\"3235362\" href=\"https://dev.epicgames.com/documentation/unreal-engine/packaging-ios-projects-in-unreal-engine?application_version=5.8\">Packaging iOS Projects</a> for more information.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Additionally, while this guide refers to iPhone and iOS as an example, note that the same setup steps are used for tvOS. To connect to a tvOS device, refer to the <a data-document-id=\"3235315\" href=\"https://dev.epicgames.com/documentation/unreal-engine/connecting-to-tvos-devices-in-unreal-engine?application_version=5.8\">Connecting to a tvOS Device</a> page.",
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

## Requirements

To build projects for Apple's platforms, you need the following:

- A computer running MacOS with Unreal Engine installed.
- An installation of Xcode that is compatible with your current version of Unreal Engine.
- An Apple Developer Account.
- An iOS device that is compatible with your current version of Unreal Engine.

The following software versions are compatible with the current version of Unreal Engine:

```json
{
  "type": "include",
  "excerpt_id": 2771,
  "excerpt_assignment_id": 3331,
  "blocks": [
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
          },
          {
            "type": "enhanced_list",
            "style": "unordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "Supported Target SDK versions: iOS/iPadOS/tvOS 17 or later.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Recommended macOS, Xcode, iOS base SDK versions:",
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
                        "content": "macOS Sequoia 15.x",
                        "settings": {
                          "is_hidden": false
                        }
                      }
                    ],
                    [
                      {
                        "type": "paragraph",
                        "content": "Xcode \n\n26.1.1",
                        "settings": {
                          "is_hidden": false
                        }
                      }
                    ],
                    [
                      {
                        "type": "paragraph",
                        "content": "Base iOS/iPadOS/tvOS SDK 26",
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
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "j1Z4",
  "settings": {
    "is_hidden": false
  }
}
```

The following iOS hardware versions are compatible with the current version of Unreal Engine:

```json
{
  "type": "include",
  "excerpt_id": 2772,
  "excerpt_assignment_id": 3332,
  "blocks": [
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "iOS 17",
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
                  "content": "iPhone 11 or later",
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
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "iPadOS 17",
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
                  "content": "iPad (6th generation) or later",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "iPad Air (3rd generation) or later",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "iPad Mini (5th generation) or later",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "iPad Pro (all models)",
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
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "tvOS 17",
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
                  "content": "Apple TV 4K (first generation) or later",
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
    },
    {
      "type": "callout",
      "callout_type": "note",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Apple requires apps uploaded to App Store Connect to be built with <a href=\"https://apps.apple.com/us/app/xcode/id497799835?mt=12\">Xcode 26</a> or later using base SDK <a href=\"https://developer.apple.com/ios/\">iOS 26</a>, <a href=\"https://developer.apple.com/ipados/\">iPadOS 26</a>, <a href=\"https://developer.apple.com/tvos/\">tvOS 26</a>, <a href=\"https://developer.apple.com/visionos/\">visionOS 26</a>, or <a href=\"https://developer.apple.com/watchos/\">watchOS 26</a> since April 28, 2026. ",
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
      "type": "callout",
      "callout_type": "note",
      "blocks": [
        {
          "type": "paragraph",
          "content": "To select iOS SDKs 15 and 16 in Unreal Engine 5.8, disable Metal Shader Stripping (<code class=\"inline-code\">r.Shaders.Symbols=1</code>) to avoid a corrupted library assertion under the Xcode 26 metal-strip toolchain. Disabling shader stripping significantly increases Metal shader library size, which can affect performance.",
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
      "type": "callout",
      "callout_type": "note",
      "blocks": [
        {
          "type": "paragraph",
          "content": "Apple A8/A8X-based devices (iPad Air 2, iPad Mini 4 and Apple TV HD) are not supported in Unreal Engine 5.8.",
          "settings": {
            "is_hidden": false
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "Eg86",
  "settings": {
    "is_hidden": false
  }
}
```

For software compatibility information about older versions of Unreal Engine, refer to the [iOS, iPadOS, and tvOS Development Requirements](https://dev.epicgames.com/documentation/unreal-engine/ios-ipados-and-tvos-development-requirements-for-unreal-engine?application_version=5.8) page.

## Set Up Xcode

To set up Xcode for mobile development in Unreal Engine, follow these steps:

1. If you do not already have Xcode installed on your Mac, download and install it from the App Store. You need to sign in with your Apple ID. If you need a specific version of Xcode, refer to [Apple Developer’s download archive](https://developer.apple.com/download/all/). ![Download Xcode from the App Store](https://dev.epicgames.com/community/api/documentation/image/cd40c31a-49bf-4154-b1df-868dec9bae9f)
2. Open Xcode. In the toolbar, open **Xcode** > **Settings**. ![Open Xcode > Settings](https://dev.epicgames.com/community/api/documentation/image/2f111418-6eb7-40e3-9927-a0b6df86c091)
3. Go to the **Components** tab. Verify that the Platform Support components for the platforms you are deploying to are downloaded. The Metal Toolchain is required for all platforms you are deploying to. ![Components settings in Xcode](https://dev.epicgames.com/community/api/documentation/image/f0e3eed9-7cf5-4a66-bbda-869d3b70022b)
4. Open the **Locations** tab and verify that the **Command Line Tools** path is set to the current version of Xcode. If this path isn't set, Unreal Editor won't open because the Metal shader compiler can't find Xcode. ![Make sure to set your Command Line Tools path](https://dev.epicgames.com/community/api/documentation/image/76662dc1-66e5-45d0-8989-9068045fc6dc)

## Create a Project

To set up a new mobile project in Unreal Engine, follow these steps:

![The New Project window, with a Top Down game template selected.](https://dev.epicgames.com/community/api/documentation/image/eb882149-0b2e-45dc-bfed-84848b7f5a13)

1. Open Unreal Editor. When the Home Panel appears, click **New Project**.
2. In the **New Project** window, click **Games**.
3. Configure your project as follows: **Project Template**: Choose the template best suited to your project **Target Platform**: Mobile **Quality Preset**: Scalable **Project Name**: Enter a project name You can create a project that uses either **Blueprints**or **C++**.
4. Click **Create**to create the project and open it in Unreal Editor.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The above specifications and project name are from the <a data-document-id=\"4787862\" href=\"https://dev.epicgames.com/documentation/unreal-engine/setting-up-an-unreal-engine-project-for-mobile-platforms?application_version=5.8\">Creating a Mobile Project</a> guide. Refer to that page for more details on these specifications.",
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

## Connect Your Device With Xcode and Register it With Your Apple Developer Account

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The following is a short summary of how to provision your Apple device for development. For fully detailed steps, see the <a data-document-id=\"4787962\" href=\"https://dev.epicgames.com/documentation/unreal-engine/set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine?application_version=5.8\">Set Up iOS, iPadOS, and tvOS Devices for Development</a> page.",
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

To use your iOS device for testing, you need to connect it to your computer, make sure it is recognized by Xcode, and register it in your Apple Developer Account as a testing device for your apps. The device registration will be used later for creating a Provisioning Profile.

To set up your device with Xcode, follow these steps:

1. Connect your Apple device to your computer with a USB cable.
2. Open Xcode, then click **Window** > **Devices and Simulators**.
3. Unlock your device to grant Xcode access to it. When you see the **Trust This Device** prompt on your iOS device, tap **Trust**, then provide your passcode. Xcode will fetch debug symbols for the device.
4. Log in to your Apple Developer account at [developer.apple.com](https://developer.apple.com). If you do not have an Apple ID and a developer account, create one.
5. Once you have logged in, click **Certificates, Identifiers & Profiles**.
6. Click **Devices**, then click **Register a Device**.
7. Fill out the following information about your device: Set the **Platform** to iOS, tvOS, watchOS. Set the **Device Name** to a unique, recognizable name. Look at the information about your device in **Xcode** in **Window** > **Devices and Simulators**. Copy the **Identifier**, then return to the Register a Device page and paste it into the **UUID** field. Click **Continue** when you are finished.
8. Double-check that the information about your device is correct. If you input the wrong UUID, you may see the wrong type of device listed. Click **Register** to finish registering your device with your Apple developer account. When registration is complete, click **Done**.

## Provisioning and Signing

The following is a summary of how to use modern Xcode workflows in Unreal Engine using Automatic Code Signing. For detailed steps, refer to [Provisioning Profiles and Signing Certificates](https://dev.epicgames.com/documentation/unreal-engine/setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects?application_version=5.8).

1. In Xcode, open **Settings > Accounts** and add your Apple ID. Select your team in the account details. This makes your developer credentials available system-wide so Unreal can use them for signing.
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

- [Related Document](en-us/unreal-engine/ios-ipados-and-tvos-development-requirements-for-unreal-engine.md)

- [Related Document](en-us/unreal-engine/set-up-ios-ipados-and-tvos-devices-for-development-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/setting-up-ios-tvos-and-ipados-provisioning-profiles-and-signing-certificates-for-unreal-engine-projects.md)

- [Related Document](en-us/unreal-engine/test-on-mac-with-designed-for-ipad-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/debugging-ios-projects-with-xcode-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/profiling-ios-projects-with-platformnative-tools.md)
