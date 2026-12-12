# Onboarding Licensees

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/onboarding-licensees-in-unreal-engine

> Application Version: 5.8

## Term Definitions

Learn the following terms before proceeding.

| Term | License |
| --- | --- |
| Developer Portal | The main site where licensees can manage their organization, their license seats, and download offline installers for Unreal Engine and other Epic Games applications. |
| **Epic Pro Support** | The private site for dedicated custom license support for Unreal Engine and other Epic Games applications. |
| **Unreal Engine** | A complete suite of tools for creating interactive experiences. |
| **UE** | Acronym for Unreal Engine. |
| **Unreal Editor** | The interface used to develop with Unreal Engine. |
| **Epic Games Launcher** | A platform for installing Unreal Engine, including managing user projects and downloaded content. |
| **Datasmith** | A feature in Unreal Engine that provides import capabilities for data from a wide variety of CAD, BIM, and 3D content creation tools. |

## Quick Start

For the best experience in getting started with your Unreal Engine license, follow these steps in order, skipping any that you have already completed.

### 1. Set up your Developer Portal organization and allocate licenses

If you are just starting with your Unreal Engine license, your first step is to set up your organization in the Developer Portal. Your technical administrators are granted initial access, and can then assign license seats to members of your organization.

### 2. Set up Epic Pro Support access

If you have Epic Pro Support as part of your licensee agreement with Epic Games, you also need to sign into Epic Pro Support. Your technical administrators are granted initial access, and can then set up other members of your organization as Contacts, who gain access to Epic Pro Support.

### 3. Install Unreal Engine

The next step is to install Unreal Engine. You first need to verify your system meets the [hardware and software requirements](https://dev.epicgames.com/documentation/unreal-engine/hardware-and-software-requirements-for-container-deployments-in-unreal-engine?application_version=5.8). Then, the simplest recommended method is using the Epic Games Launcher, which you can download [here](https://launcher-public-service-prod06.ol.epicgames.com/launcher/api/installer/download/EpicGamesLauncherInstaller.msi?productName=enterprise). You can also use the UE offline installer provided to all paid licensees. If you intend to customize the source code or want to use distributed installation, you can find out more about your options below.

### 4. Install Datasmith Plugins (Optional)

Datasmith is a default feature in Unreal Engine. However, some formats such as 3ds Max, SketchUp Pro, and Revit, also require you to install [exporter plugins](https://www.unrealengine.com/datasmith/plugins) in the source application.

### 5. Launch Unreal Engine

You're now ready to get started and launch Unreal Editor. If you installed Unreal Engine using the Launcher, log in, click the Unreal Engine sidebar text, and click the yellow **Launch** button. You can also launch the editor from the **Library** tab, where you can select from multiple engine installations or load directly into your specific projects. See below for information about launching a custom or offline build of Unreal Editor.

### 6. Create a project

When you first open Unreal Editor, the **Project Browser** will appear. You can create a new project from a template here. You can also load one of the fully fleshed-out example projects from the **Samples** tab of the launcher.

### 7. Start your learning journey

There's a wealth of learning resources to help you get up to speed, including our [Online Learning Platform](https://learn.unrealengine.com/). There's also lots of help available from the [Unreal Engine Documentation](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-5-6-documentation?application_version=5.6).

For a more detailed explanation of installing, launching, and creating with Unreal Engine, see [Installing Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#installing-unreal-engine) on this page.

## Accessing and Managing Accounts

The first step toward getting yourself and your staff working with your Unreal Engine license is to set up everyone's access. This section is for technical administrators and provides more details than the information offered in the [Quick Start](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#quick-start) guide.

### Your Epic Games Account

Your gateway to the majority of features and services related to Unreal Engine is your Epic Games account, which is associated with your specific email address. You may have previously created an Epic Games account using your current professional email address, but if not, then you will need to [sign up for an account](https://www.unrealengine.com/id/register?).

All staff in your organization will also require their own Epic Games accounts to access all features and services for Unreal Engine. They will need to create individual accounts from [www.unrealengine.com](https://www.unrealengine.com/) to log in.

### Developer Portal

The Developer Portal is where you manage your subscription to Unreal Engine, including your organization and who is assigned to your license seats. After you subscribe to Unreal Engine, your primary technical contact identified during the license-signing process will receive an email from Unreal Engine Onboarding titled "Unreal Engine Subscription for [your organization name]", with the details of your subscription and instructions on how to log in to the Developer Portal.

To comply with the terms of your license agreement, only the members of your organization that you have assigned the license seats should be using Unreal Engine for development purposes.

### Epic Pro Support

If you have the optional Epic Pro Support as part of your license agreement with Epic Games, our staff will grant the initial Epic Pro Support access to the primary technical contact identified during the license-signing process. This individual will be granted administrative permissions and have the ability to extend Epic Pro Support access to additional staff.

Look for an email message titled "Welcome to the Epic Pro Support community!" which is automatically sent after your access is enabled.

Follow the link in the email to log in to Epic Pro Support with the Epic Games account credentials related to your professional email address. You may experience login issues if you are already logged in to the Epic Games ecosystem with a different Epic Games account that does not have Epic Pro Support access.

Upon the first login, complete the onboarding process to set up your profile and notification settings, and then your access is complete. You can now review knowledge articles, search for posts submitted by other developers, or post your own support requests.

### Epic Games Account Security

For your account's security, we require that you enable **two-factor authentication**. To do so, go into your [account settings](https://www.epicgames.com/account/personal) and click on the **Password & Security** tab. Scroll to the bottom, click the **Send email verification** link to confirm your email address, and then (based on your preference) click to choose either **Enable Authenticator App** or **Enable Email Authentication**.

## Installing Unreal Engine

### Unreal Engine Hardware and Software Requirements

Before installing the Unreal Engine, make sure your system can run it. You’ll want to review the requirements of using Unreal Engine for your development needs. The hardware and software specifications are based on the equipment we use for our own development needs, and any additional software that may be required for general usage or specific needs of development. You will find recommended system specifications for Unreal Engine use on Windows, Mac, and Linux below. For more information, see the [Installing Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/install-unreal-engine?application_version=5.8) documentation.

#### Recommended Hardware

This section describes the recommended hardware for working with Unreal Engine.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 71,
        "excerpt_assignment_id": 918,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Operating System</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Windows 10 64-bit version 1909 revision .1350 or higher, or versions 2004 and 20H2 revision .789 or higher.",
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
                        "content": "Windows 11 is compatible with UE5 and fits in the recommended specs.",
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
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Processor</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Quad-core Intel or AMD, 2.5 GHz or faster",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Memory</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "32 GB RAM",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Graphics RAM</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "8 GB or more",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Graphics Card</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "DirectX 11 or 12 compatible graphics card with the latest drivers.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "callout",
            "callout_type": "tip",
            "blocks": [
              {
                "type": "paragraph",
                "content": "Although some features have a minimum requirement of DirectX 11, we recommend DirectX 12 for most games. ",
                "settings": {
                  "is_hidden": false
                }
              },
              {
                "type": "paragraph",
                "content": "DirectX11 is better for older PCs, especially laptops with integrated graphics. However, DirectX12 provides a higher frame rate, multi-core processing support, and parallel and asynchronous computing. ",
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
        "excerpt_hash_id": "j1V",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 77,
        "excerpt_assignment_id": 919,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Recommended Operating System</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Latest macOS 13 Ventura ",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Recommended  Processor</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Apple Silicon M3",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Minimum Processor</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "M1 or M2 depending on rendering features",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Recommended Memory</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "32 GB or more",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Minimum Memory</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "16 GB",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Graphics Card</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Metal 1.2 Compatible Graphics Card",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "17Y",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "include",
        "excerpt_id": 82,
        "excerpt_assignment_id": 920,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Recommended Operating System</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Ubuntu 22.04",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Processor</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Quad-core Intel or AMD, 2.5 GHz or faster",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Memory</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "32 GB RAM",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Graphics Card</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "GeForce 2080",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Graphics RAM</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "8 GB or more",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>RHI Version</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Vulkan: AMD (RADV 24.0.9+) and NVIDIA (560+)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "6kr",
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

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To get the most out of rendering features in Unreal Engine 5, such as Nanite and Lumen, see the Requirements for UE5 Rendering Features section.",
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

#### Minimum Software Requirements

The minimum requirements for running Unreal Engine and Unreal Editor are listed below.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 72,
        "excerpt_assignment_id": 921,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Running the Engine",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Operating System</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Windows 10 version 1703 (Creators Update)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>DirectX Runtime</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "<a href=\"https://www.microsoft.com/en-us/download/details.aspx?id=8109\">DirectX End-User Runtimes (June 2010)</a>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "EgN",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 78,
        "excerpt_assignment_id": 922,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Running the Engine",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Minimum Operating System</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Ventura 13.5",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "gXz",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "include",
        "excerpt_id": 81,
        "excerpt_assignment_id": 923,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Running the Engine",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": " ",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Operating System</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Rocky Linux 8 / Redhat Linux 8 or newer",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Linux Kernel Version</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "kernel 4.18 or newer",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Additional Dependencies</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "glibc 2.28 or newer",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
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
                "content": "If either Unreal Editor or installations of UE games take a very long time on startup, check that your <code>glibc</code> is version 2.35 or newer, as earlier versions have a slow implementation of <code>dlopen</code>.",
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
        "excerpt_hash_id": "JgB",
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

The requirements for programmers developing with UE are listed below.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 73,
        "excerpt_assignment_id": 924,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Developing with the engine",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "All 'Running the Engine' requirements (automatically installed)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                []
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "Visual Studio Version",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual Studio 2022",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "iOS App Development",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "iTunes Version",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "  <a href=\"http://www.apple.com/itunes\">iTunes 12 or higher</a>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "callout",
            "callout_type": "tip",
            "blocks": [
              {
                "type": "paragraph",
                "content": "Although Visual Studio is recommended for Windows development, Unreal Engine also supports VS Code and Rider.",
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
        "excerpt_hash_id": "0NQ",
        "settings": {
          "is_hidden": false
        }
      },
      {
        "type": "include",
        "excerpt_id": 74,
        "excerpt_assignment_id": 925,
        "blocks": [
          {
            "type": "header",
            "content": "Software Installed by the Prerequisite Installer",
            "level": 2,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "Unreal Engine includes a prerequisite installer that installs everything needed to run the editor and engine, including several DirectX components and Visual C++ redistributables. When you install Unreal Engine through the Epic Games Launcher, the Launcher automatically installs these prerequisites for you. However, you may need to run the prerequisite installer yourself if you build Unreal Engine from source, or if you need to prepare a computer with all the Unreal Engine prerequisites for a specific purpose—for example, if you are setting up a fresh computer to act as a <a data-document-id=\"3224924\" href=\"https://dev.epicgames.com/documentation/unreal-engine/unreal-swarm-in-unreal-engine?application_version=5.5\">Swarm Agent</a>.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "You can find the installer in the <code class=\"inline-code\">Engine/Extras/Redist/en-us</code> folder under your Unreal Engine installation location.",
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
                "content": "Support for 32-bit platforms was removed in Unreal Engine 5.",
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
            "type": "paragraph",
            "content": "If you use Perforce to get the Unreal Engine source code, you'll also find precompiled binaries in the same <code class=\"inline-code\">Engine/Extras/Redist/en-us</code> folder of the Perforce repository. The source for the installer is under <code class=\"inline-code\">Engine/Source/Programs/PrereqInstaller</code>.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The following table lists the software that is installed by the prerequisite installer.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "DirectX Components",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Visual C++ Redists",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "XInput 1.3 (April 2007)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual C++ 2010 CRT",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "X3DAudio 1.7 (February 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual C++ 2010 OpenMP library",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "XAudio 2.7 (June 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual C++ 2012 CRT",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "D3D Compiler 4.3 (June 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual C++ 2013 CRT",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "D3DCSX 4.3 (June 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual C++ 2015 CRT",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "D3DX9 4.3 (June 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Microsoft Visual C++ 2015-2022 Redistributable",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "D3DX10 4.3 (June 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                []
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "D3DX11 4.3 (June 2010)",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                []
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
                "content": "The most important DirectX components from that list are the XInput, X3DAudio, and XAudio dependencies. These aren't included in standard installations of DirectX (and aren't distributed with Windows by default), so they have to be installed manually or distributed with the application.",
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
        "excerpt_hash_id": "onE",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 79,
        "excerpt_assignment_id": 926,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Developing with the Engine",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Recommended Xcode Version</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "15.4 or newer",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Minimum Xcode Version</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Xcode 15.2",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "MgJ",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "include",
        "excerpt_id": 83,
        "excerpt_assignment_id": 927,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "Developing with the Engine",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": " ",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Operating System</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Ubuntu 22.04, Rocky Linux 8",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Compiler</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "clang 18.1.0",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "Optional",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                []
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>IDE</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Visual Studio Code, Rider",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "mR4",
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

#### Graphics Card Drivers

We recommend using the latest stable releases for your graphics card driver.

- [Download NVIDIA drivers](https://www.nvidia.com/Download/index.aspx?)
- [Download AMD drivers](https://www.amd.com/en/support)
- [Download Intel drivers](https://download%20intel%20drivers/)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you experience performance issues, <a href=\"https://software.intel.com/en-us/vtune\">VTune</a> can be an extremely useful tool for finding problems; however, it only works on Intel CPUs. One of the most common bottlenecks is disk I/O, so getting a RAID 0 disk array and extra RAM can help.",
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
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 75,
        "excerpt_assignment_id": 928,
        "blocks": [
          {
            "type": "header",
            "content": "Performance Notes",
            "level": 2,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The spec below represents a typical system used at Epic Games (a Lenovo P620 Content Creation Workstation, standard version). This provides a reasonable guideline for developing games with Unreal Engine 5:",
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
                  "content": "Operating System: Windows 10 22H2",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Power Supply: 1000W power supply unit",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "RAM: 128GB DDR4-3200",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Processor: AMD Ryzen Threadripper Pro 3975WX Processor - 128MB Cache, 3.5 GHz base / 4.2 GHz turbo, 32 Cores / 64 Threads, 280w TDP",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "OS Drive: 1 TB M.2 NVMe3 x4 PCI-e SSD",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "DATA Drive: 4 TB Raid Array - 2 x 2TB NVMe3 x4 PCI-e SSD in Raid 0",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "GPU: Nvidia RTX 3080 - 10GB",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "NIC 1GBPS on-board + Intel X550-T1 10G PCI-e Ethernet adapter",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "TPM Compliant",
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
        "excerpt_hash_id": "LX0",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "include",
        "excerpt_id": 85,
        "excerpt_assignment_id": 929,
        "blocks": [
          {
            "type": "header",
            "content": "Performance Notes",
            "level": 2,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "The spec below represents a typical system used at Epic (a Lenovo P620 Content Creation Workstation, standard version). This provides a reasonable guideline for developing games with Unreal Engine 5:",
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
                  "content": "Operating System: Ubuntu 22.04",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Power Supply: 1000W power supply unit",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "RAM: 128GB DDR4-3200",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Processor: AMD Ryzen Threadripper Pro 3975WX Processor - 128MB Cache, 3.5 GHz base / 4.2 GHz turbo, 32 Cores / 64 Threads, 280w TDP",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "OS Drive 1 TB M.2 NVMe3 x4 PCI-e SSD",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "DATA Drive 4 TB Raid Array - 2 x 2TB NVMe3 x4 PCI-e SSD in Raid 0",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "GPU: Nvidia RTX 3080 - 10GB",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "NIC 1GBPS on-board + Intel X550-T1 10G PCI-e Ethernet adapter",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "TPM Compliant",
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
        "excerpt_hash_id": "xNO",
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

#### Requirements for UE5 Rendering Features

Some of Unreal Engine's rendering features require more than the minimum specifications.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 76,
        "excerpt_assignment_id": 930,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "UE5 Feature",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "System Requirements",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Lumen Global Illumination, Lumen Reflections, and MegaLights</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_list",
                    "style": "unordered",
                    "items": [
                      [
                        {
                          "type": "paragraph",
                          "content": "Windows 10 build 1909.1350 and newer with DirectX 12 support.",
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
                                "content": "<b>SM6</b> must be enabled in the Project Settings.",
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
                          "content": "One of the following graphics cards:",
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
                                "content": "AMD RX-6000 series or newer.",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "Intel® Arc™ A-Series Graphics Cards or newer.",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "NVIDIA RTX-2000 series or newer.",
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
                        "content": "Lumen Hardware Ray Tracing now requires SM6 to be set in Project Settings.",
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
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3224921\" href=\"https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.5\">Lumen Technical Details</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Nanite Virtualized Geometry and Virtual Shadow Maps</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_list",
                    "style": "unordered",
                    "items": [
                      [
                        {
                          "type": "paragraph",
                          "content": "All versions of Windows 10 build 1909.1350 and newer, and Windows 11 with support for<a href=\"https://devblogs.microsoft.com/directx/gettingstarted-dx12agility\"> DirectX 12 Agility SDK</a> are supported.",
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
                                "content": "Windows 10 version 2004 and 20H2 — The revision number should exceed or be equal to .789.",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "DirectX 12 (with Shader Model 6.6 atomics), or Vulkan (VK_KHR_shader_atomic_int64).",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "\n<b>SM6</b> must be enabled in the Project Settings. (On by default in new projects.)\n\n<br>",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "Windows 10 version 1909 — The revision number should exceed or be equal to .1350.",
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
                          "content": "Latest graphics drivers.",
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
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3225913\" href=\"https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5\">Nanite Virtualized Geometry</a> and <a data-document-id=\"3225183\" href=\"https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.5\">Virtual Shadow Maps</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Temporal Super Resolution</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Runs on any video card that supports Shader Model 5, but the limit of 8UAVs per shader has performance implications. Temporal Super Resolution shaders compile with 16bit types enabled on D3D12 that supports Shader Model 6.",
                    "settings": {
                      "is_hidden": false
                    }
                  },
                  {
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3225866\" href=\"https://dev.epicgames.com/documentation/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.8\">Temporal Super Resolution</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "XAO",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 80,
        "excerpt_assignment_id": 931,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "UE5 Feature",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "System Requirements",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Lumen Global Illumination and Reflections with Software Ray Tracing</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Apple computers with an Intel and AMD Based GPU and/or Apple Silicon M1+.",
                    "settings": {
                      "is_hidden": false
                    }
                  },
                  {
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3224921\" href=\"https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.5\">Lumen Technical Details</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Lumen Global Illumination and Reflections with Hardware Ray Tracing and MegaLights</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Not currently supported.",
                    "settings": {
                      "is_hidden": false
                    }
                  },
                  {
                    "type": "paragraph",
                    "content": "\nTo learn more, see <a data-document-id=\"3224921\" href=\"https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.5\">Lumen Technical Details</a>.\n\n",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Nanite Virtualized Geometry and Virtual Shadow Maps</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Apple Silicon M2+ (beta support).",
                    "settings": {
                      "is_hidden": false
                    }
                  },
                  {
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3225913\" href=\"https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5\">Nanite Virtualized Geometry</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Temporal Super Resolution</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "paragraph",
                    "content": "Apple computers with an Intel and AMD Based GPU and/or Apple Silicon M1+.",
                    "settings": {
                      "is_hidden": false
                    }
                  },
                  {
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3225866\" href=\"https://dev.epicgames.com/documentation/unreal-engine/temporal-super-resolution-in-unreal-engine?application_version=5.8\">Temporal Super Resolution</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "<br>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "akJ",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "include",
        "excerpt_id": 86,
        "excerpt_assignment_id": 932,
        "blocks": [
          {
            "type": "enhanced_table",
            "widths": null,
            "rows": [
              [
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "UE5 Feature",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_table_header",
                    "content": "System Requirements",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<b>Lumen Global Illumination, Lumen Reflections, and MegaLights</b>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_list",
                    "style": "unordered",
                    "items": [
                      [
                        {
                          "type": "paragraph",
                          "content": "<strong>SM6</strong> must be enabled in the Project Settings.",
                          "settings": {
                            "is_hidden": false
                          }
                        }
                      ],
                      [
                        {
                          "type": "paragraph",
                          "content": "One of the following graphics cards:",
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
                                "content": "NVIDIA RTX-2000 series or newer.",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "AMD RX-6000 series or newer.",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "Intel® Arc™ A-Series Graphics Cards or newer.",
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
                        "content": "Lumen Hardware Ray Tracing now requires SM6 to be set in Project Settings.",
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
                    "type": "paragraph",
                    "content": "To learn more see, <a data-document-id=\"3224921\" href=\"https://dev.epicgames.com/documentation/unreal-engine/lumen-technical-details-in-unreal-engine?application_version=5.5\">Lumen Technical Details</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Path Tracing</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_list",
                    "style": "unordered",
                    "items": [
                      [
                        {
                          "type": "paragraph",
                          "content": "<strong>SM6</strong> must be enabled in the Project Settings.",
                          "settings": {
                            "is_hidden": false
                          }
                        }
                      ],
                      [
                        {
                          "type": "paragraph",
                          "content": "One of the following graphics cards:",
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
                                "content": "NVIDIA RTX-2000 series or newer.",
                                "settings": {
                                  "is_hidden": false
                                }
                              }
                            ],
                            [
                              {
                                "type": "paragraph",
                                "content": "AMD RX-6000 series or newer.",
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
                    "type": "paragraph",
                    "content": "To learn more, see <a data-document-id=\"3225088\" href=\"https://dev.epicgames.com/documentation/unreal-engine/path-tracer-in-unreal-engine?application_version=5.5\">Path Tracer</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ],
              [
                [
                  {
                    "type": "paragraph",
                    "content": "<strong>Nanite Virtualized Geometry and Virtual Shadow Maps</strong>",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ],
                [
                  {
                    "type": "enhanced_list",
                    "style": "unordered",
                    "items": [
                      [
                        {
                          "type": "paragraph",
                          "content": "GPU which supports the VK_KHR_shader_atomic_int64 Vulkan extension.",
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
                                "content": "<strong>SM6</strong> must be enabled in the Project Settings. (On by default in new projects.)",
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
                          "content": "Latest Graphics Drivers.",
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
                    "type": "paragraph",
                    "content": "To learn more see, <a data-document-id=\"3225913\" href=\"https://dev.epicgames.com/documentation/unreal-engine/nanite-virtualized-geometry-in-unreal-engine?application_version=5.5\">Nanite Virtualized Geometry</a> and <a data-document-id=\"3225183\" href=\"https://dev.epicgames.com/documentation/unreal-engine/virtual-shadow-maps-in-unreal-engine?application_version=5.5\">Virtual Shadow Maps</a>.",
                    "settings": {
                      "is_hidden": false
                    }
                  }
                ]
              ]
            ],
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "BLW",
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

### Acquiring Unreal Engine

Unreal Engine is available through a variety of sources, depending on your needs and use case.

- Most software that you are familiar with is provided as an executable program stored in binary (computer-readable) files. Unreal Engine is available in a binary format, which is easiest to get started with. This does come with the limitation that each release is provided as-is, meaning that you cannot modify it except with plugins, or by updating when Epic Games releases a new version.
- The alternate approach is source code, which is also provided by Epic Games for Unreal Engine. You can download the engine source code, make changes, updates, or improvements you want, then compile the code into a usable build. This approach provides you a lot of control, but is also more complicated to get started with, and requires you to have programming experience.

The binary build of Unreal Engine is available for you to download using the Epic Games Launcher, and the source-code build is available to you using GitHub. We recommend these options, however, as a subscription licensee, alternate access options are also available to you if required, including Perforce access, distributed installation, or an offline installer.

Use the following flow diagram to determine which is right for you, and then read the associated paragraphs below to proceed.

![Choosing Unreal Engine Builds](https://dev.epicgames.com/community/api/documentation/image/155a13f6-a085-4c20-9524-8d237b0c2767)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Developing for consoles requires a source code build of the Unreal Engine and cannot use the pre-compiled version obtained through the Epic Games Launcher.",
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

The following sections describe each way to acquire Unreal Engine in detail:

- [A: Epic Games Launcher](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#a-epic-games-launcher)
- [B: UE5 Offline Installer](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#b-ue5-offline-installer)
- [C: UE5 Distributed Installation](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#c-ue5-distributed-installation)
- [D: GitHub](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#d-git-hub)
- [E: Perforce](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#e-perforce)

#### A: Epic Games Launcher

Accessing the binary build of Unreal Engine using the Epic Games Launcher is the recommended approach for most customers. The launcher will manage your downloads, notify you of updates, and handle the installation of plugins and other downloadable content. The only drawbacks might be for organizations that do not allow internet access or enforce restrictive software policies for their staff.

The Epic Games Launcher is also available from the **Download** button on [www.unrealengine.com](http://www.unrealengine.com/). If you want to hide the navigation options for various video games that are normally available on the Launcher, you can download it [here](https://launcher-public-service-prod06.ol.epicgames.com/launcher/api/installer/download/EpicGamesLauncherInstaller.msi?productName=enterprise). This specific download link enables a setting which hides the video game navigation options. These can be re-enabled in the Launcher settings if desired.

Once you have installed the Epic Games Launcher, you can log in to it with your Epic Account credentials. While on the **Unreal Engine** tab, you can click the yellow button on the right to install the latest version of the Unreal Engine, or you can navigate to the **Library** page for more control over the version you want to install.

![Epic Games Launcher Install Engine](https://dev.epicgames.com/community/api/documentation/image/d846e5f1-005a-49bb-a687-180a400061f2)

It is important to note that new versions of Unreal Engine are released multiple times a year. Each of these major version releases is a separate installation, not updates to the previous version. For example, if you have UE 5.5 installed, and a new version of UE is released and you choose to install it, you will keep the previous 5.5 installation and add the new version as a separate new installation. This is represented on the Epic Games Launcher's **Library** page as different engine slots, where new slots can be added by clicking the **Add (+)** button.

![Epic Games Launcher Engine Versions](https://dev.epicgames.com/community/api/documentation/image/de613271-da99-4d74-8f2b-a417828c2053)

Major versions receive smaller hotfix updates, represented by a point number, like .2 and .3. For example, a hotfix update to UE 5.5 would appear as 5.5.1. The Launcher will provide a notification when a hotfix is available, and the update for these will apply directly to the existing installation. When you install an engine version, the Launcher installs it with the latest available hotfix updates applied.

![Epic Games Launcher Update](https://dev.epicgames.com/community/api/documentation/image/34f7f5ca-3d85-464c-8e77-4c7eeabf2ea1)

When installing Unreal Engine, you can choose where it installs to (this can be important since the file size for the Unreal Engine is multiple gigabytes) and you are provided installation options. The **Options** provide a way for you to configure what you need to download, such as code required to develop for particular platforms.

Once you have installed an engine version, see [Running UE from the Epic Games Launcher](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#running-ue-from-the-epic-games-launcher) to open and begin creating with UE.

We recommend you get started by learning the basics of Unreal Editor through [Getting Started with Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#getting-started-with-unreal-engine).

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "While on the Unreal Engine tab of the Epic Games Launcher, don't forget to explore the <b>News</b>, <b>Samples</b>, <b>Fab</b>, <b>Twinmotion</b>, and <b>RealityScan </b>pages to discover additional resources.",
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

#### B: UE5 Offline Installer

For businesses where Unreal Engine is used on computers without an internet connection, we provide an offline solution with a standalone version of Unreal Engine, available to all subscription licensees for download on the Developer Portal. It has an install wizard, and supports remote and silent installation. Documentation on how to use the installer is available as a PDF on the Developer Portal.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Offline installation limits access to the Fab marketplace for asset and plugin acquisition.",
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

#### C: UE5 Distributed Installation

The traditional installation workflow for Unreal Engine is that the end-user directly downloads it, then either installs or compiles the engine on their local computer, depending on the choice of binary or source code. However, we are aware that this workflow is not appropriate for all organizations.

It is possible for you to download the engine to a single computer, then mirror the installation out to other computers. We have prepared a document to provide more information regarding this installation process [here](https://dev.epicgames.com/documentation/unreal-engine/academic-installation-of-unreal-engine?application_version=5.8). The document was written specifically for academic institutions, but the installation information is applicable to other organizations.

#### D: GitHub

If you require the ability to modify source code for Unreal Engine, downloading the source code through GitHub is our default recommendation.

For GitHub access, you need to successfully link your Epic Games account with your GitHub account. Once you have done so, you can access Unreal Engine source code through GitHub. You can find more details below:

1. [Link your GitHub account](https://www.unrealengine.com/ue4-on-github).
2. [Download Unreal Engine source code](https://dev.epicgames.com/documentation/unreal-engine/downloading-source-code-in-unreal-engine?application_version=5.8).
3. [Build the Unreal Engine source code](https://dev.epicgames.com/documentation/unreal-engine/building-unreal-engine-from-source?application_version=5.8).

#### E: Perforce

For businesses that require source code access but whose needs are not met by GitHub, we can provide access to Epic Games' Perforce (P4V) proxy server for Unreal Engine development. You can then download the source code for Unreal Engine directly from Epic Games' Perforce depot.

If you require Perforce access, contact your Epic Games Business Development representative for a custom licensee agreement that includes access to the Perforce depot. Once this is approved, the login credentials for the Perforce server are provided to your team's technical administrator by Epic Games. Only one set of login credentials is provided to each team.

For more information, see [Accessing Unreal Engine with Perforce](https://dev.epicgames.com/documentation/unreal-engine/accessing-unreal-engine-with-perforce?application_version=5.8).

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Please note that only one authorized user should log into the Perforce account. <b>Multiple users logging into the same account is a violation of the Perforce terms of service.</b> ",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Epic Games's guidance is for a single user or automation to use the account to sync engine builds to your local Perforce depot, and allow your staff access with their own individual Perforce accounts licensed by your company.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you don’t already have a Perforce license for your team, it is<a href=\"https://www.perforce.com/products/helix-core/free-version-control\"> free for up to 5 users</a> or you can<a href=\"https://www.perforce.com/how-buy\"> explore licensing options</a>.\n\n",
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

### Optional Setup for Datasmith

Datasmith is a core part of Unreal Engine, and is enabled by default when creating a new project from any of the categories of **Film, Television, and Live Events**; **Architecture**, **Engineering**, and **Construction**; or **Automotive, Product Design, and Manufacturing** (see the [Creating a New Project](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#creating-a-new-project) section below for more details). If you are working with a project of a different category and want to enable Datasmith, in the Unreal Editor navigate to **Edit > Plugins > Importers**, enable the required Datasmith components, then restart Unreal Engine.

Some formats, such as 3ds Max, SketchUp Pro, and Revit, also require you to install plug-ins in the source application. If you intend to export your assets from these applications, follow the link to get the [Exporter Plugins](https://www.unrealengine.com/en-US/studio/downloads) and install them.

## Getting Started with Unreal Engine

Unreal Engine offers a wealth of resources to help you and your staff succeed with your projects — everything from learning to use the Unreal Editor to tutorials that teach proficiency with advanced development techniques. This section will guide you through the information you need on that journey, and we recommend you share it with all staff who use Unreal Engine.

- [Launch Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#launch-unreal-engine)
- [Creating a New Project](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#creating-a-new-project)
- [Learning Resources](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#learning-resources)
- [Support Resources](https://dev.epicgames.com/documentation/unreal-engine/onboarding-licensees-in-unreal-engine?application_version=5.8#support-resources)

### Launch Unreal Engine

#### Running UE from the Epic Games Launcher

If you used the Epic Games Launcher to install Unreal Engine, you can launch UE by logging into the launcher, and clicking the yellow **Launch** button. Alternatively, you can launch UE from the **Library** tab, where you can also manage your engine installations or directly open a specific project.

![Epic Games Launcher Launch Button](https://dev.epicgames.com/community/api/documentation/image/c1857c5d-a9b2-41a2-b389-20f6be5bcaef)

If you installed Unreal Engine using compiled source code or a standalone offline build, navigate to the directory where you installed Unreal Engine, and locate the executable in the following path:

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "paragraph",
        "content": "<code class=\"inline-code\">\\Engine\\Binaries\\Win64\\UnrealEditor.exe</code>",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "paragraph",
        "content": "<code class=\"inline-code\">/Engine/Binaries/Mac/UnrealEditor.app</code>",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "paragraph",
        "content": "<code class=\"inline-code\">Engine/Binaries/Linux/UnrealEditor</code>",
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

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You may want to create a desktop shortcut for easier access in the future.",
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

You have several options for how to launch the Unreal Editor executable.

#### Running UE from the Executable

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 107,
        "excerpt_assignment_id": 933,
        "blocks": [
          {
            "type": "enhanced_list",
            "style": "ordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "Navigate to your <code class=\"inline-code\">[LauncherInstall][VersionNumber]\\Engine\\Binaries\\Win64</code> directory.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Right-click on the <code class=\"inline-code\">UEEditor.exe</code> executable and choose <b>Create shortcut</b>.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Rename the shortcut to something like <b>MyProject - Editor.exe</b> as this reflects that this shortcut runs the MyProject game editor.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Right-click on the newly created shortcut and choose <b>Properties</b>.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Add the name of the game to run as an argument at the end of the <b>Target</b> property:",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "code_snippet",
                  "description": "",
                  "snippet_type": "shell",
                  "title": "",
                  "code_preview": "[LauncherInstall][VersionNumber]\\Engine\\Binaries\\Win64\\UEEditor.exe &quot;[ProjectPath][ProjectName].uproject&quot;",
                  "lines_of_code": 1,
                  "id": 35079,
                  "url_signature": "eyJzbmlwcGV0X2lkIjozNTA3OSwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjM3KzAwOjAwIn0=--9474ac6052399dff8918689ad4c291ca0935a93b2e1357fe5f1d203b87a5ddd9",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Press <b>OK</b> to save the changes.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Double-click the shortcut to launch the editor.",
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
        "excerpt_hash_id": "PqN",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 108,
        "excerpt_assignment_id": 934,
        "blocks": [
          {
            "type": "paragraph",
            "content": "The editor must be run from the command prompt to load a specific project directly (see above) or with no arguments (see below) to access the Project Browser. <br>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "QRy",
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

#### Running UE from the Command Line

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 105,
        "excerpt_assignment_id": 935,
        "blocks": [
          {
            "type": "enhanced_list",
            "style": "ordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "From a command prompt, navigate to your <code class=\"inline-code\">[LauncherInstall][VersionNumber]\\Engine\\Binaries\\Win64</code> directory.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Run the <code class=\"inline-code\">UEEditor.exe</code>, passing it the path to your project.",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "code_snippet",
                  "description": "",
                  "snippet_type": "shell",
                  "title": "",
                  "code_preview": "UEEditor.exe &quot;[ProjectPath][ProjectName].uproject&quot;",
                  "lines_of_code": 1,
                  "id": 35077,
                  "url_signature": "eyJzbmlwcGV0X2lkIjozNTA3NywidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjM3KzAwOjAwIn0=--29fcd4a68f53e28735541f604beef3da5ee01705eee92cfe308ecceda076c9e3",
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
        "excerpt_hash_id": "qkE",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 106,
        "excerpt_assignment_id": 936,
        "blocks": [
          {
            "type": "enhanced_list",
            "style": "ordered",
            "items": [
              [
                {
                  "type": "paragraph",
                  "content": "From a command prompt, navigate to your <code class=\"inline-code\">[LauncherInstall]/[VersionNumber]/Engine/Binaries/Mac</code> directory.",
                  "settings": {
                    "is_hidden": false
                  }
                }
              ],
              [
                {
                  "type": "paragraph",
                  "content": "Run the <code class=\"inline-code\">UEEditor.app</code> passing it the path to your project:",
                  "settings": {
                    "is_hidden": false
                  }
                },
                {
                  "type": "code_snippet",
                  "description": "",
                  "snippet_type": "shell",
                  "title": "",
                  "code_preview": "open UEEditor.app --args &quot;[ProjectPath]/[ProjectName].uproject&quot;",
                  "lines_of_code": 1,
                  "id": 35078,
                  "url_signature": "eyJzbmlwcGV0X2lkIjozNTA3OCwidXJsX2V4cGlyZXNfYXQiOiIyMDI2LTEyLTA2VDAyOjI1OjM3KzAwOjAwIn0=--5bde636d8ead0d613bb80d5da3bbfe612203b9091a15f919974ef2e725ab9ee5",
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
        "excerpt_hash_id": "Ram",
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

#### Running UE with No Arguments (Stand-alone)

If the editor is not set to open the most recent project at startup, running the editor executable without any arguments will launch the Project Browser. From here, you can create a new project, open your existing projects, or open content examples and sample games.

### Creating a New Project

When you launch Unreal Engine, the **Unreal Project Browser** opens automatically. The Project Browser provides a starting point from which you can manage your existing projects, access templates to use when creating projects, or open projects created from sample games and showcases. This is where you can:

- Create a new project.
- Open an existing project.
- Manage existing projects.

The diagram below illustrates the steps to create a new project in Unreal Engine.

![Unreal Project Browser](https://dev.epicgames.com/community/api/documentation/image/b4d88226-5f1f-43d8-bb81-ac75f20bb7c9)

_Creating a new project in Unreal Engine from the Project Browser window._

To create a new project, follow these steps:

1. Select the **development category** (1) that best matches your industry and project goals. You can select from the following categories: Games Film, Television, and Live Events Architecture, Engineering, and Construction (AEC) Automotive, Product Design, and Manufacturing (APM)
2. Select a **template** (2) for your project. The templates you can choose from are based on the category you selected in step 1.
3. Configure the **Project Defaults** (3). In this section, you can select your target platform (that is, the hardware where your game or application will run, like a computer or a mobile device), configure quality and ray tracing settings, and more.
4. Select where you want to store your project, and give your project a name (4).
5. Click **Create** (5) to finish creating your new project. Unreal Engine creates a new project with the settings you configured, and then automatically opens the project.

Once you have created your project, you can reload it when launching Unreal Editor either by selecting it on the launcher from the **My Projects** section or by creating a desktop shortcut with the target properties such as:

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "include",
        "excerpt_id": 946,
        "excerpt_assignment_id": 625,
        "blocks": [
          {
            "type": "paragraph",
            "content": "<code class=\"inline-code\">UNREAL_ENGINE_ROOT\\Engine\\Binaries\\Win64\\UnrealEditor.exe \"PROJECT_DIR\\PROJECT_NAME.uproject\"</code>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "zPB",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "macos": [
      {
        "type": "include",
        "excerpt_id": 947,
        "excerpt_assignment_id": 626,
        "blocks": [
          {
            "type": "paragraph",
            "content": "<code class=\"inline-code\">UNREAL_ENGINE_ROOT/Engine/Binaries/Mac/UnrealEditor.app \"PROJECT_DIR/PROJECT_NAME.uproject\"</code>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "5b8",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "linux": [
      {
        "type": "callout",
        "callout_type": "note",
        "blocks": [
          {
            "type": "paragraph",
            "content": "  Launching projects directly from shortcuts is not available on Linux.",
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
  },
  "settings": {
    "is_hidden": false
  }
}
```

### Learning Resources

We provide a wide variety of resources to help you begin developing with Unreal Engine. A good way to find the resources most applicable to your development needs is to visit the [Getting Started](https://dev.epicgames.com/community/unreal-engine/getting-started/games) page in the UE Dev Community. The resources available include:

- Documentation
- Sample Projects
- Learning Resources
- Epic Games Dev Community
- Unreal Engine Videos

![Getting Started](https://dev.epicgames.com/community/api/documentation/image/47bdf241-9b20-4a4c-b753-edd4ab8a8c01)

#### Unreal Engine Documentation

The [Unreal Engine Documentation](https://docs.unrealengine.com/) features quick-start guides, feature overviews and tutorials, reference pages, scripting and programming guides, release notes, and more.

We recommend you get started by learning the basics of Unreal Editor through Getting Started with Unreal Engine. Once you have a basic familiarity with the engine, you can search for information on the docs site to learn more about specific topics.

For information about using Datasmith, see the [Datasmith](https://dev.epicgames.com/documentation/unreal-engine/datasmith-plugins-for-unreal-engine?application_version=5.5) documentation.

##### Other Product Documentation

Epic Games has other products and services you can leverage for your development needs. You can explore these through the documentation for these products, like:

- [MetaHuman](https://www.unrealengine.com/en-US/metahuman)
- [Fab](https://www.fab.com/)
- [Twinmotion](https://www.twinmotion.com/en-US)
- [Fortnite](https://dev.epicgames.com/community/fortnite/getting-started/uefn)

#### Sample Projects and Games

Working from a blank project can be intimidating if you are intending to build interactive functionality, but templates are still only starting points. Epic Games offers complete examples you can learn from, and customize to your own requirements.

We offer a large range of example projects and games, accessible through the **Samples**tab on the Launcher.

![Epic Games Launcher Feature Samples](https://dev.epicgames.com/community/api/documentation/image/c4f872e1-2a7d-4c5d-b662-7b7a51aa1b22)

When you open one of these samples, you are redirected to its listing on Fab, where you can click **Add to My** **Library**. This makes it available for you to use to create projects.

![Fab City Sample](https://dev.epicgames.com/community/api/documentation/image/8ea12f0f-1ca8-4c61-ae7a-e52baaf47d2a)

Return to the Launcher and click the **Library** tab. Find the sample in the content listed, then click **Create Project**.

![Epic Games Launcher Library](https://dev.epicgames.com/community/api/documentation/image/af49751a-df02-4d29-9ac5-42b334b9b460)

After the project installs, you can open it from the Project Browser or the Library page.

#### Learn Unreal Engine

If you want additional resources to learn more about working with Unreal Engine, our [online Learning content](https://dev.epicgames.com/community/unreal-engine/learning) offers a variety of on-demand options:

- You can improve your skills by working through courses, learning paths, and tutorials presented by both Epic Games and Epic Developer Community members.
- You can watch videos about Unreal Engine and its features. These include: Live stream, training, and demonstration videos. Recordings of demonstration and technical talks from GDC and other events.

Once you've mastered the basics, you can filter the content by topics such as Films & TV, Architecture, Virtual Production, Game Development, and more, to find the learning path that's right for you.

![Unreal Engine Learning](https://dev.epicgames.com/community/api/documentation/image/b90f29a5-8747-4c07-982d-2df0306e91d5)

### Support Resources

When you need specific answers to questions that arise during your development process using Unreal Engine, there are several options available to you to get the support you need.

#### Epic Pro Support

Unreal Engine licensees can optionally have access to premium support through Epic Pro Support as part of the license agreement. This is an exclusive support website where you can ask questions, get answers from Epic Games staff, and learn from the interactions of other developers with our staff.

To learn more about how to make the best use of our support site and grant access to additional staff, take a look at the various knowledge base articles which have been prepared.

#### Community Resources

Subscription licensees who have not purchased Epic Pro Support may also find it helpful to engage with our public community for discussions with other developers and to quickly search for known solutions. Visit the [Unreal Engine Forums](https://forums.unrealengine.com/) to engage in discussions with fellow developers.

#### Reaching Out to Epic Games Directly

Do you still have questions or issues? Get in touch, and we'll get you up and running as quickly as possible.

1. Contact us through our [support page](https://dev.epicgames.com/support).
2. Contact your Epic Games Business Development representative for any questions about your license or to activate additional benefits.
3. Email us at [developer-access@unrealengine.com](mailto:developer-access@unrealengine.com) for general questions about the account or onboarding help.
