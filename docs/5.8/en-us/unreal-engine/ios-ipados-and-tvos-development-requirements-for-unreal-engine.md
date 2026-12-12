# iOS, iPadOS, and tvOS Development Requirements

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ios-ipados-and-tvos-development-requirements-for-unreal-engine

> Application Version: 5.8

This page contains the software development kit (SDK) requirements needed to develop Unreal Engine (UE) projects for iOS, iPadOS, and tvOS devices, as well as compatible hardware for the current version of UE.

## SDK Information

```json
{
  "type": "include",
  "excerpt_id": 2771,
  "excerpt_assignment_id": 3108,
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

## Compatible Devices

UE 5.5 supports iOS, iPadOS, and tvOS devices that support the operating system version 15 and higher for their respective SDKs and use an Apple A8 processor or later. The following are the minimum compatible device models:

```json
{
  "type": "include",
  "excerpt_id": 2772,
  "excerpt_assignment_id": 3109,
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

## Version History

| UE Version | Supported macOS Versions | Xcode Version |
| --- | --- | --- |
| 5.8 | macOS Sonoma 15 | Xcode 26 |
| 5.7 | macOS Sonoma 14.5 Latest macOS 14 | Xcode 16 |
| 5.6 | macOS Sonoma 14.5 Latest macOS 14 | Xcode 16 |
| 5.5 | macOS Ventura 13 Latest macOS 14 | Xcode 15.2 |
| 5.4 | macOS Ventura 13 Latest macOS 14 | Xcode 14.1 |
| 5.2-5.3 | macOS Monterey 12.5 Latest macOS Ventura 13 | Xcode 14.1 |
| 5.1 | macOS Monterey 12 Latest macOS 13 Ventura | Xcode 14, Xcode 13.4.1 |
| 5.0 | macOS Catalina 10.15.7 macOS Big Sur 11.6.4 Latest macOS Monterey 12 | Xcode 13, Xcode 12.4 |
