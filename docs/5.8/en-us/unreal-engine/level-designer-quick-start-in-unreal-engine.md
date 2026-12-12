# Level Designer Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/level-designer-quick-start-in-unreal-engine

> Application Version: 5.8

![Finished](https://dev.epicgames.com/community/api/documentation/image/cd47b4df-de0d-431b-8d02-ec72825caf5b)

_At the end of this guide, you'll have a room similar to the one pictured above._

The focus of the Unreal Editor Quick Start Guide is to walk you through the basics of working with Unreal Engine 5.

After going through this tutorial, developers will know the following:

- How to navigate viewports.
- How to create a new level.
- How to place and edit actors in levels.
- How to build and run levels.

## 1. Required Setup

In the **Project Browser**, you can create new projects based off several different template types, or open any previously created projects or samples that you have downloaded. Let's create a new project.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "enhanced_list",
        "style": "ordered",
        "items": [
          [
            {
              "type": "paragraph",
              "content": "\nAfter <a data-document-id=\"3222143\" href=\"https://dev.epicgames.com/documentation/unreal-engine/install-unreal-engine?application_version=5.5\">Installing Unreal Engine</a> and launching the Unreal Editor, the <strong>Project Browser</strong> appears. <strong>Under New Project Categories</strong>, select a development category. For this quick start, let's create a project from the <strong>Games</strong> category, then click <strong>Next</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369105,
              "caption": "",
              "alt_text": "Select Category on Windows.",
              "image": {
                "id": 26369105,
                "file_name": "02-select-category.png",
                "file_size": 608032,
                "content_type": "image/png",
                "created_at": "2026-01-08T19:55:33.333+00:00",
                "height": 951,
                "width": 1491,
                "storage_key": "7770bea3-b127-4abd-a452-8ae76c4e4728",
                "context": "documentation"
              },
              "storage_key": "7770bea3-b127-4abd-a452-8ae76c4e4728",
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
              "content": "\nIn the second page of the Project Browser,  select the <strong>Blank</strong> template, then click <strong>Next</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369108,
              "caption": "",
              "alt_text": "Select the Blank template on Windows",
              "image": {
                "id": 26369108,
                "file_name": "03-select-category-1.png",
                "file_size": 610144,
                "content_type": "image/png",
                "created_at": "2026-01-08T19:56:52.672+00:00",
                "height": 951,
                "width": 1491,
                "storage_key": "28b0d6bd-3b33-4617-9c5b-b36a3c7d5394",
                "context": "documentation"
              },
              "storage_key": "28b0d6bd-3b33-4617-9c5b-b36a3c7d5394",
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
              "content": "\nOn the final page of the Project Browser, select the <strong>Blueprint</strong> and <strong>With Starter Content</strong> settings, enter a Folder location and Name for your project, then click <strong>Create Project</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369111,
              "caption": "",
              "alt_text": "Select Blueprint and With Starter Content on Windows",
              "image": {
                "id": 26369111,
                "file_name": "04-select-category-2.png",
                "file_size": 611848,
                "content_type": "image/png",
                "created_at": "2026-01-08T19:58:04.012+00:00",
                "height": 951,
                "width": 1491,
                "storage_key": "1db11af9-1b5e-4ebd-ab2c-7c9563eff9c4",
                "context": "documentation"
              },
              "storage_key": "1db11af9-1b5e-4ebd-ab2c-7c9563eff9c4",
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
    "macos": [
      {
        "type": "enhanced_list",
        "style": "ordered",
        "items": [
          [
            {
              "type": "paragraph",
              "content": "\nAfter <a data-document-id=\"3222143\" href=\"https://dev.epicgames.com/documentation/unreal-engine/install-unreal-engine?application_version=5.5\">Installing Unreal Engine</a> and launching the Unreal Editor, the <strong>Project Browser</strong> appears. <strong>Under New Project Categories</strong>, select a development category. For this quick start, let's create a project from the <strong>Games</strong> category, then click <strong>Next</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369113,
              "caption": "",
              "alt_text": "Select Category on Mac.",
              "image": {
                "id": 26369113,
                "file_name": "ProjectBrowser1_Mac.png",
                "file_size": 108346,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:00:19.324+00:00",
                "height": 632,
                "width": 1064,
                "storage_key": "fe1b0f01-e5da-4705-90f7-db09702de1a3",
                "context": "documentation"
              },
              "storage_key": "fe1b0f01-e5da-4705-90f7-db09702de1a3",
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
              "content": "\nIn the second page of the Project Browser,  select the <strong>Blank</strong> template, then click <strong>Next</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369116,
              "caption": "",
              "alt_text": "Select the Blank template on Mac",
              "image": {
                "id": 26369116,
                "file_name": "ProjectBrowser2_Mac.png",
                "file_size": 239754,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:01:31.106+00:00",
                "height": 600,
                "width": 1076,
                "storage_key": "5512a4b2-4c74-462b-957f-deffc74d3bb2",
                "context": "documentation"
              },
              "storage_key": "5512a4b2-4c74-462b-957f-deffc74d3bb2",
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
              "content": "\nOn the final page of the Project Browser, select the <strong>Blueprint</strong> and <strong>With Starter Content</strong> settings, enter a Folder location and Name for your project, then click <strong>Create Project</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369120,
              "caption": "",
              "alt_text": "Select Blueprint and With Starter Content on Mac",
              "image": {
                "id": 26369120,
                "file_name": "ProjectBrowser3_Mac.png",
                "file_size": 101693,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:02:33.534+00:00",
                "height": 601,
                "width": 1076,
                "storage_key": "106f6838-7e7a-402c-84d5-b63c424eed57",
                "context": "documentation"
              },
              "storage_key": "106f6838-7e7a-402c-84d5-b63c424eed57",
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
    ]
  },
  "settings": {
    "is_hidden": false
  }
}
```

## 2. Navigating the Viewport

With the project open and ready to go, the first thing you may notice is the [Viewport](https://dev.epicgames.com/documentation/unreal-engine/editor-viewports-in-unreal-engine?application_version=5.8) in the center of the Unreal Editor.

![Table and chairs](https://dev.epicgames.com/community/api/documentation/image/a2d12865-f1ba-40b0-aec3-f96bf288a7f6)

Inside the Viewport is where you will do most of your level construction. The template project that we selected in the previous step includes a small sample [Level](https://dev.epicgames.com/documentation/unreal-engine/levels-in-unreal-engine?application_version=5.8) and some assets for us to get started with. Using this little area as a point of reference, take a moment to get used to the [Viewport Camera Controls](https://dev.epicgames.com/documentation/unreal-engine/viewport-controls-in-unreal-engine?application_version=5.8) by using the most common methods of navigating the Viewport in Unreal Engine 5.

### Standard Controls

```json
{
  "type": "include",
  "excerpt_id": 1081,
  "excerpt_assignment_id": 2624,
  "blocks": [
    {
      "type": "paragraph",
      "content": "These controls represent the default behavior when clicking and dragging in the viewports with no other keys or buttons pressed. These are also the only controls that can be used to navigate the orthographic viewports.",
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
              "content": "Control",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Action",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "enhanced_table_header",
              "content": "Perspective",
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
              "content": "<strong>LMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera forward and backward and rotates left and right.",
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
              "content": "<strong>RMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Rotates the viewport camera.",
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
              "content": "<strong>LMB + RMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves up and down.",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "enhanced_table_header",
              "content": "Orthographic (Top, Front, Side)",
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
              "content": "<strong>LMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Creates a marquee selection box.",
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
              "content": "<strong>RMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Pans the viewport camera.",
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
              "content": "<strong>LMB + RMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Zooms the viewport camera in and out.",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "enhanced_table_header",
              "content": "Focusing",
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
              "content": "<strong>F</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Focuses the camera on the selected object. This is essential to make the most out of tumbling the camera.",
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
  "excerpt_hash_id": "JLY",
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
      "content": "To switch to an <a href=\"https://www.youtube.com/watch?v=RoiQOwCg-4Q\">Orthographic View</a>, click the <strong>Perspective</strong> drop-down then select an Orthographic View Mode.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26369005,
      "caption": "Click image for full size.",
      "alt_text": "Orthographic views",
      "image": {
        "id": 26369005,
        "file_name": "06-orthographic-views.png",
        "file_size": 79160,
        "content_type": "image/png",
        "created_at": "2026-01-08T19:37:05.229+00:00",
        "height": 471,
        "width": 422,
        "storage_key": "f6a87dc5-fb87-4820-b3c5-e85ee6f900ec",
        "context": "documentation"
      },
      "storage_key": "f6a87dc5-fb87-4820-b3c5-e85ee6f900ec",
      "context": "documentation",
      "width": 300,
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

### WASD Fly Controls

```json
{
  "type": "include",
  "excerpt_id": 1082,
  "excerpt_assignment_id": 2625,
  "blocks": [
    {
      "type": "paragraph",
      "content": "All of these controls are only valid in a Perspective viewport, and by default you must hold <strong>RMB</strong> to use the WASD game-style controls.",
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
              "content": "Control",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Action",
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
              "content": "<strong>W</strong> / <strong>Numpad8</strong> / <strong>Up</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera forward.",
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
              "content": "<strong>S</strong> / <strong>Numpad2</strong> / <strong>Down</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera backward.",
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
              "content": "<strong>A</strong> / <strong>Numpad4</strong> / <strong>Left</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera left.",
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
              "content": "<strong>D</strong> / <strong>Numpad6</strong> / <strong>Right</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera right.",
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
              "content": "<strong>E</strong> / <strong>Numpad9</strong> / <strong>Page Up</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera up.",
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
              "content": "<strong>Q</strong> / <strong>Numpad7</strong> / <strong>Page Dn</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Moves the camera down.",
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
              "content": "<strong>Z</strong> / <strong>Numpad1</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Zooms the camera out (raises FOV).",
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
              "content": "<strong>C</strong> / <strong>Numpad3</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Zooms the camera in (lowers FOV).",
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
  "excerpt_hash_id": "6YG",
  "settings": {
    "is_hidden": false
  }
}
```

### Orbit, Dolly, and Track

```json
{
  "type": "include",
  "excerpt_id": 1083,
  "excerpt_assignment_id": 2626,
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unreal Editor supports Maya-style pan, orbit, and zoom viewport controls, making it much easier for Maya artists to jump into the tool. If you are unfamiliar, here is a breakdown of the keys:",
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
              "content": "Command",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Description",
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
              "content": "<strong>Alt + LMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Tumbles the viewport around a single pivot or point of interest.",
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
              "content": "<strong>Alt + RMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Dollies (zooms) the camera toward and away from a single pivot or point of interest.",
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
              "content": "<strong>Alt + MMB + Drag</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Tracks the camera left, right, up, and down in the direction of mouse movement.",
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
          "content": "The use of the F key is not limited to Maya-style controls. You can always press F to focus on a selected object or group of objects.",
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
  "excerpt_hash_id": "m9W",
  "settings": {
    "is_hidden": false
  }
}
```

## 3. Create a New Level

Next we will create a new [Level](https://dev.epicgames.com/documentation/unreal-engine/levels-in-unreal-engine?application_version=5.8) that we will use to build our game environment in. While there are several different ways in which you can create a new Level, we will use the **File Menu** method, which lists level selection options.

```json
{
  "type": "switch",
  "switch_type": "operating_system",
  "switchable_blocks": {
    "windows": [
      {
        "type": "enhanced_list",
        "style": "ordered",
        "items": [
          [
            {
              "type": "paragraph",
              "content": "\nInside the Unreal Editor, click the <strong>File Menu</strong> option then select <strong>New Level...</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369378,
              "caption": "",
              "alt_text": "Create New Level on Windows",
              "image": {
                "id": 26369378,
                "file_name": "07-file-menu-windows.png",
                "file_size": 61859,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:23:40.206+00:00",
                "height": 792,
                "width": 515,
                "storage_key": "1a8fef58-2cff-474b-9071-27cfc8d60c56",
                "context": "documentation"
              },
              "storage_key": "1a8fef58-2cff-474b-9071-27cfc8d60c56",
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
              "content": "\n\nThis opens the <strong>New Level</strong> dialog window.",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369383,
              "caption": "",
              "alt_text": "New level dialog window on Windows",
              "image": {
                "id": 26369383,
                "file_name": "08-new-level-windows.png",
                "file_size": 110964,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:24:53.918+00:00",
                "height": 639,
                "width": 895,
                "storage_key": "bf122a76-ac0c-4622-b57f-9c7096b46759",
                "context": "documentation"
              },
              "storage_key": "bf122a76-ac0c-4622-b57f-9c7096b46759",
              "context": "documentation",
              "width": null,
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "paragraph",
              "content": "\nThe <strong>Default</strong> level includes some of the commonly-used assets for constructing levels, the <strong>VR-Basic</strong> level includes some assets for constructing levels with the VR Editor, and <strong>Empty Level</strong>\n is a completely blank level with no assets. For the purposes of this \nguide you are going to start from scratch with a completely blank slate.\n\n\n\n",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "\nClick the <strong>Empty Level</strong> to select it.\n\n",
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
    "macos": [
      {
        "type": "enhanced_list",
        "style": "ordered",
        "items": [
          [
            {
              "type": "paragraph",
              "content": "\nInside the Unreal Editor, click the <strong>File Menu</strong> option then select <strong>New Level...</strong>.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369404,
              "caption": "",
              "alt_text": "Create New Level on Mac",
              "image": {
                "id": 26369404,
                "file_name": "FileMenu_Mac.png",
                "file_size": 202077,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:27:36.514+00:00",
                "height": 477,
                "width": 241,
                "storage_key": "a90e1ec0-84e0-4ebe-b121-3183a927ab3f",
                "context": "documentation"
              },
              "storage_key": "a90e1ec0-84e0-4ebe-b121-3183a927ab3f",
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
              "content": "\n\n\nThis opens the <strong>New Level</strong> dialog window.\n\n",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26369408,
              "caption": "",
              "alt_text": "New level dialog window on Mac",
              "image": {
                "id": 26369408,
                "file_name": "NewLevel_Mac.png",
                "file_size": 305902,
                "content_type": "image/png",
                "created_at": "2026-01-08T20:28:40.289+00:00",
                "height": 882,
                "width": 1054,
                "storage_key": "52bc446c-ddb4-4a2a-8863-4bad6ab9a6c5",
                "context": "documentation"
              },
              "storage_key": "52bc446c-ddb4-4a2a-8863-4bad6ab9a6c5",
              "context": "documentation",
              "width": null,
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "paragraph",
              "content": "\nThe <strong>Default</strong> level includes some of the commonly-used assets for constructing levels, the <strong>VR-Basic</strong> level includes some assets for constructing levels with the VR Editor, and <strong>Empty Level</strong>\n is a completely blank level with no assets. For the purposes of this \nguide you are going to start from scratch with a completely blank slate.\n\n\n\n\n\n",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "\n\nClick the <strong>Empty Level</strong> to select it.\n\n\n\n",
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
  },
  "settings": {
    "is_hidden": false
  }
}
```

## 4. Placing Actors in the Level

In this step, we will begin placing [Actors](https://dev.epicgames.com/documentation/unreal-engine/actors-and-geometry-in-unreal-engine?application_version=5.8) (for example, lights or geometry) into our empty level. We will cover the two most common ways of adding Actors to the level: through [Select Mode](https://dev.epicgames.com/documentation/unreal-engine/select-mode-in-unreal-engine?application_version=5.8) and through the [Content Browser](https://dev.epicgames.com/documentation/unreal-engine/content-browser-in-unreal-engine?application_version=5.5). After completing this step, you will know how to place Actors inside your own levels and can begin manipulating those Actors to create your environment.

1. In the **Place Actors** panel on the left, click the [Geometry](https://dev.epicgames.com/documentation/unreal-engine/geometry-brush-actors-in-unreal-engine?application_version=5.8) category and select the **Box**. ![Modes panel](https://dev.epicgames.com/community/api/documentation/image/91dad2f6-83da-47c6-a5d4-5e7c33ecffe6)
2. **Left-click** and drag the **Box** into the **Level Viewport**. ![Place box](https://dev.epicgames.com/community/api/documentation/image/3ad201cb-0b8f-4f54-92d3-b6896970d293) When you release the **Left Mouse Button**, the **Box** is added to the level. ![Place](https://dev.epicgames.com/community/api/documentation/image/0ebb86b6-2808-4127-af60-f0df85264be5)
3. In the [Details](https://dev.epicgames.com/documentation/unreal-engine/level-editor-details-panel-in-unreal-engine?application_version=5.8) panel (lower-right window of the editor), with the **Box** still selected, set **Location** and **Rotation** all to **0**.
4. Set the **Scale** to **4 x 4 x 0.1**. ![Resize floor](https://dev.epicgames.com/community/api/documentation/image/7817a540-3f6b-4059-8a57-47b3cf9031ec) We will use this as the floor on which the player can walk around.
5. In the **Place Actors** panel select the **Lights** tab, then drag-and-drop a **Directional Light** into the level on top of the floor. ![Place light](https://dev.epicgames.com/community/api/documentation/image/7e73203e-c2d9-46c4-b7c9-2f09ef7961d5)
6. On the [Translation Tool](https://dev.epicgames.com/documentation/unreal-engine/editor-viewports-in-unreal-engine?application_version=5.8), click and drag the Z-Axis (blue) on the gizmo up, away from the surface of the floor. ![Move light](https://dev.epicgames.com/community/api/documentation/image/2b12de44-6431-47b0-9bdb-df351ec88203) If the **Directional Light** becomes unselected, you can re-select it by **Left-clicking** on it in the **Level Viewport**.
7. In the **Place Actors** panel, select the **Visual Effects** tab and drag-and-drop an [Volumetric Cloud](https://dev.epicgames.com/documentation/unreal-engine/volumetric-cloud-component-in-unreal-engine?application_version=5.8) into the level. ![Place fog](https://dev.epicgames.com/community/api/documentation/image/bff99785-a01a-41c0-8eca-50ef40505260) The **Volumetric Cloud** Actor will add a basic sky to the level and the level will become illuminated instead of dark.
8. In the **Place Actors** panel, select the **Basic** tab and drag-and-drop a [Player Start](https://dev.epicgames.com/documentation/unreal-engine/player-start-actor-in-unreal-engine?application_version=5.8) into the level. ![Place start](https://dev.epicgames.com/community/api/documentation/image/df6d1db9-22d7-4873-bc27-fbb80888581e)
9. In the **Place Actors** panel, select the **Volumes** tab and drag-and-drop a [Lightmass Importance Volume](https://dev.epicgames.com/documentation/unreal-engine/lightmass-basics-in-unreal-engine?application_version=5.5) into the level. ![Place volume](https://dev.epicgames.com/community/api/documentation/image/46cfbab8-33bd-4761-9ee8-324c91695b1f) The **Lightmass Importance Volume** is used to control and concentrate lighting and shadowing effects within the volume. When placing the Lightmass Importance Volume in the level, the default size of the volume does not cover our playable area, so we will need to scale it up.
10. Inside the **Level Viewport**, press **R** to switch to the [Scale Tool](https://dev.epicgames.com/documentation/unreal-engine/viewport-controls-in-unreal-engine?application_version=5.8#moving-rotating-and-scaling-objects-in-the-level).
11. Click and drag the white box in the center of the **Scale Tool** so that the **Lightmass Importance Volume** encapsulates the floor. ![Scale volume](https://dev.epicgames.com/community/api/documentation/image/7ac1037c-1676-4b51-834b-81376163d7d6)
12. Inside the **Content Browser** under **Content** > **StarterContent** > **Props**, drag-and-drop the **SM\_TableRound** into the level. ![Place table](https://dev.epicgames.com/community/api/documentation/image/56b26ad8-cfd1-450a-9bb3-385eae5def95) Try to place the table in the center of the floor using the **Move Tool** (press **W** if it is not selected).
13. Also under **Content** > **StarterContent** > **Props**, drag-and-drop the **SM\_Chair** into the level. ![Add chair](https://dev.epicgames.com/community/api/documentation/image/b50a2c2a-f38a-48dd-b98a-9c16c2231387)
14. With the **SM\_Chair** selected inside the **Level Viewport**, press **E** to access the Rotation Tool. ![Rotate](https://dev.epicgames.com/community/api/documentation/image/9537b93f-07c3-46ad-9c33-87784aa65bb0)
15. **Left-click** and drag the blue axis arc (the gizmo will update to show degrees) and rotate the chair to face the table. ![Rotate](https://dev.epicgames.com/community/api/documentation/image/f10cfd27-10c6-4673-a9aa-4c1d8c9fa025)
16. Using the placement methods above, create a small scene by adding more Actors from the **Modes Panel** and **Content Browser**. ![Place things](https://dev.epicgames.com/community/api/documentation/image/5c89a82f-a80f-4264-bc1c-4d4f6b3e216c) Try adding some lights, props, walls and a roof (found under the **Content** > **StarterContent** > **Architecture** folder).

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Need help punching out the holes for windows and doors? Check out our video on <a href=\"https://youtu.be/RGxf2SiUBt8\">Adding Windows & Doors</a>.",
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

## 5. Editing Placed Actors

With several different **Actors** placed inside our level, the next step involves [Editing Actor Properties](https://dev.epicgames.com/documentation/unreal-engine/actor-snapping-in-unreal-engine?application_version=5.8) that can change the look or the way the Actor functions in the level, giving us a more customized looking level. We will start with editing the properties of our **Directional Light Actor** then shift our focus to applying [Materials](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-materials?application_version=5.8) to some of the [Static Mesh Actors](https://dev.epicgames.com/documentation/unreal-engine/static-mesh-actors-in-unreal-engine?application_version=5.8) that you have placed in your level.

Once you have finished this step, you will have seen where to access and modify the properties of Actors, so that you can begin editing and experimenting with different settings inside your own levels.

1. Select the **Directional Light Actor** by **Left-clicking** on it in the Viewport. ![Select the Directional Light](https://dev.epicgames.com/community/api/documentation/image/ed725438-3deb-4ea4-ab17-8a6f44a6e321)
2. In the **Details Panel** under the **Light** category, enable **Atmosphere Sun Light**: ![Enable sun](https://dev.epicgames.com/community/api/documentation/image/97c8b6b8-48d1-4ed9-9bb9-c5517d02d2cd) Depending on the rotation of your Directional Light Actor, the sky color will change. If you rotate the Viewport around, you will see that the sun now aligns with the Directional Light Actor. This is a real time process, so you can rotate the Directional Light Actor (press **E** to switch to **Rotation Mode**) and the sky will change color from night to sunrise, daytime, and sunset.

Next we will change the **Material** on one of your placed **Static Mesh Actors** by first selecting it.

1. With your Actor selected, in the **Details** panel under **Materials**, click the drop-down box under **Element 0**. ![Material](https://dev.epicgames.com/community/api/documentation/image/71b6bf54-f0f9-4c1a-b80a-90f91c00eeec)
2. In the pop-up window, select the **M\_Brick\_Clay\_New** Material. ![Material](https://dev.epicgames.com/community/api/documentation/image/5de7186a-fdfc-4e59-a90f-90b9d98292d4)
3. All **Actors** in your level have many properties for you to adjust inside the **Details** panel. Explore changing their settings! ![Before bake](https://dev.epicgames.com/community/api/documentation/image/47caf1f5-047b-4847-98c2-ce4f23208719) Try changing the **Light Color** of your lights, applying more **Materials** or changing the **Scale** of the Actors in your level.

## 6. Running the Build Process

By now you may have noticed the "Preview" labels in the shadows and the light leaking under walls.

![Before bake](https://dev.epicgames.com/community/api/documentation/image/bf201ae7-87b9-4dd5-bf08-57d31f8ce415)

This is because all the lights in the scene are static and use precomputed, or baked lighting, which has not been calculated yet. The "Preview" text is there to remind you that what you are seeing in the viewport currently is not what you will see in the game.

In this step, we will go through the **Build** process which will build all levels (precompute lighting data and visibility data, generate any navigation networks and update all brush models). We will also take a look at **Light Quality** settings inside of the **Build Options**, which we can use to adjust the quality of our lighting when it is built.

1. From the Main Toolbar, click the down-arrow next to the **Build** option. ![Build options button](https://dev.epicgames.com/community/api/documentation/image/dd1b2f77-9368-4278-a1d1-d24d7e2b588e)
2. Under **Lighting Quality**, choose the **Production** setting. ![Production lighting](https://dev.epicgames.com/community/api/documentation/image/35f7f9f9-fb77-4c7e-906c-973abc4099f9) This will give us the highest quality lighting but is the slowest in terms of computation time and will increase the time it takes to **Build** the game. Our level is small, so it should not impact us too much, but keep this in mind when you are working on larger levels as you may want to leave it on a mid-low level setting while creating your level and switching it to **Production** in a "final pass" on your level.
3. Wait for the **Build** to complete. ![Wait](https://dev.epicgames.com/community/api/documentation/image/24147e48-303f-4e35-8f4b-92b7dd1e611a) You will see the progress in the lower-right corner of the Unreal Editor as seen in the image above. Once the **Build** process is complete, the level lighting will update to give you a better indication of the final result. ![Built](https://dev.epicgames.com/community/api/documentation/image/5459bf05-2458-4ae8-959c-55f262953a1b)
4. From the Main Toolbar, click the **Play** Button to play in the editor. ![Play in editor](https://dev.epicgames.com/community/api/documentation/image/98842d1c-7b02-4863-9eeb-eae50c4d4c36) Using **WASD** to move and the **Mouse** to turn the camera, you can fly around your level.

## 7. On Your Own!

At this point, you should have created a **Build** of the level lighting and previewed your game with the **Play** in Editor feature. Each of the steps leading up to this point have been aimed at getting you quickly up to speed on how to perform the most common actions when constructing levels inside the Unreal Editor.

Using the methods that were provided during the course of this guide, try to do the following on your own:

![Update](https://dev.epicgames.com/community/api/documentation/image/1e81d6a7-7802-4385-a9e5-2404b67d806a)

- Change the lighting of the level to a moonlit, night scene.
- Add another room, attached to the first room.

![Update](https://dev.epicgames.com/community/api/documentation/image/d299bd2c-64a2-4bcd-b434-264d13faeaff)

![Update](https://dev.epicgames.com/community/api/documentation/image/2f33a1af-e682-4ad3-8a16-b0275bfcbb68)

- On the attached room, try to make it elevated and join them with stairs.
- Add some bushes, a couch, shelves and a front door.

![Update](https://dev.epicgames.com/community/api/documentation/image/602f497c-ef03-4fdf-bfd6-c8077809f387)

- Add different kinds of lights with different colors.
- Use different Materials on some of your Actors.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more information on the topics covered in this quick start guide, see the <a data-document-id=\"3224463\" href=\"https://dev.epicgames.com/documentation/unreal-engine/building-virtual-worlds-in-unreal-engine?application_version=5.8\">Building Virtual Worlds</a>.",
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

As for specifics covered in this quick start:

- For more information on the Level Editor, see: [Level Editor](https://dev.epicgames.com/documentation/unreal-engine/level-editor-in-unreal-engine?application_version=5.8)
- For more information on Viewports, see: [Viewports](https://dev.epicgames.com/documentation/unreal-engine/editor-viewports-in-unreal-engine?application_version=5.8)
- For more information on the Editing Modes available in Unreal Editor, 5 see: [Level Editor Modes](https://dev.epicgames.com/documentation/unreal-engine/level-editor-modes-in-unreal-engine?application_version=5.8)
- For more information on the Content Browser, see: [Content Browser](https://dev.epicgames.com/documentation/unreal-engine/content-browser-in-unreal-engine?application_version=5.5)
- For more information on the Details Panel, see: [Details Panel](https://dev.epicgames.com/documentation/unreal-engine/level-editor-in-unreal-engine?application_version=5.8)
- For more information on Building, see: [Lightmass](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.5)
- For more information on Lighting, see: [Lighting the Environment](https://dev.epicgames.com/documentation/unreal-engine/lighting-the-environment-in-unreal-engine?application_version=5.5)
