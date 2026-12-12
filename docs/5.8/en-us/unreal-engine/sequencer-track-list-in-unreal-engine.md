# Tracks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sequencer-track-list-in-unreal-engine

> Application Version: 5.8

In Sequencer, Actor properties and other elements are accessed by the adding of tracks to your timeline. Depending on the track's type, they can be used to organize your tracks, create keyframes, or enable other auxiliary functions.

#### Prerequisites

- You have an understanding of [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/how-to-make-movies-in-unreal-engine?application_version=5.8) and its [Interface](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8).

## Track List

Below is a list of the main tracks you can add in Sequencer.

- Related Document

## Adding Tracks

Sequencer provides a variety of ways to add tracks to your timeline.

Clicking **Add Track (+)** in Sequencer's Outliner reveals the list of tracks to add to your sequence. Select any track here to add it to Sequencer.

![sequencer track list](https://dev.epicgames.com/community/api/documentation/image/4864830e-00f8-4d0b-bf9a-c1da1d2c7265)

Right-clicking in the empty region of the outliner will also bring up the track list.

![sequencer track list](https://dev.epicgames.com/community/api/documentation/image/50795a42-f164-425a-aab3-e4ce4b05db1d)

### Adding Actors

One of the most common track Sequencer uses is the [Object Binding Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-actor-tracks-in-unreal-engine?application_version=5.8). These are tracks that bind to **Skeletal Meshes**, **Static Meshes**, **Effects**, **Blueprints**, **Components** and other objects in a Level.

You can add Actors to your sequence by navigating in the **Add Track (+)** menu to the **Actor To Sequencer** submenu. Here you can choose any Actor currently in your Level to add to your sequence, or you can also search for a specific Actor using the search bar.

![actor to sequencer](https://dev.epicgames.com/community/api/documentation/image/ab19bad3-d3ee-4ee8-99e5-7b070734ce5a)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If an Actor is already selected in your Level, then it will be listed at the top of the <strong>Actor To Sequencer</strong> list for convenience.",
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

You can also drag Actors from other windows, like the  and add them into Sequencer.

![actor to sequencer drag drop](https://dev.epicgames.com/community/api/documentation/image/dbb54013-10df-4e51-b2a0-9503b147f9a4)

Actors can also be added as [Spawnables](animating-characters-and-objects/Sequencer/Overview/SpawnablesPossessables) by dragging them from the [Content Browser](https://dev.epicgames.com/documentation/unreal-engine/content-browser-in-unreal-engine?application_version=5.5) or [Place Actors](https://dev.epicgames.com/documentation/unreal-engine/placing-actors-in-unreal-engine?application_version=5.8) panels.

![actor to sequencer content browser place actor](https://dev.epicgames.com/community/api/documentation/image/ee3e0f6b-0f27-4861-a1ff-b835ef429ab4)

### Adding Components

Some tracks allow for components and other track types to be added under their main header track. This is done to access specific track functionality, such as transform, components, properties, and other similar features.

To add a component track, hover over the track and click **Add Track (+)** to view a list of tracks available for the selected track. Typically, this list will be filtered based on the types of tracks and components that track or Actor can support.

![add child track](https://dev.epicgames.com/community/api/documentation/image/9397e067-9a01-46d6-8f6a-b07b3abd4675)

As you can with most menus in Unreal Engine, you can type to filter the results in the **Add Track (+)** menu, making it easier to locate a specific property, component, or other track to add.

![type to filter tracks](https://dev.epicgames.com/community/api/documentation/image/881c50e2-ba72-4f7c-9e4e-22621b6e6957)

## Organization

Most tracks have properties that allow for them to be edited and displayed in different ways. These properties are saved in Sequencer and can be shared with others working on your project.

### Renaming

To assist in organization, all top-level tracks and components can be renamed in Sequencer. You can rename a track by triple-clicking on the track text, or right-clicking and selecting **Rename**, or by pressing **F2**.

![rename track](https://dev.epicgames.com/community/api/documentation/image/396bc178-1814-4d4c-b3b5-88571aff54eb)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When renaming a track bound to an Actor in the Level, the Actor in the level also renames.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26971057,
      "caption": "",
      "alt_text": "rename track renames actor",
      "image": {
        "id": 26971057,
        "file_name": "Rename3.gif",
        "file_size": 56192,
        "content_type": "image/gif",
        "created_at": "2026-06-26T12:39:59.467+00:00",
        "height": 240,
        "width": 599,
        "storage_key": "640fea49-6a70-4d69-8234-bc1053c96a36",
        "context": "documentation"
      },
      "storage_key": "640fea49-6a70-4d69-8234-bc1053c96a36",
      "context": "documentation",
      "width": null,
      "autoplay": true,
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

Most, but not all tracks can be renamed. Typically, you cannot rename a track if it is a property. However, some property tracks can be renamed, such as Transform.

![rename track restrict](https://dev.epicgames.com/community/api/documentation/image/59db1f66-77ca-42d3-8461-b449d93e96f5)

*Tracks in Green can be renamed, tracks in Red cannot.*

### Lock

Tracks can be locked to prevent keyframes on them and their subtracks from being edited. Right-click a track and select **Locked** to lock that track. When a track is locked, all keyable tracks under it will display with a red border denoting the lock state.

![lock track](https://dev.epicgames.com/community/api/documentation/image/ec4204b0-7f8e-468c-b89b-6ac6f9d41e37)

### Pin

You can **Pin** tracks so that they will appear in a separate outliner section at the top of your Sequencer outliner. Right-click a track and select **Pinned** to pin that track.

![pin track](https://dev.epicgames.com/community/api/documentation/image/b264e393-a6c4-4eec-abea-db69520d48ea)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Only one track can be pinned within each sequence.",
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

### Mute

Muting tracks causes them to become inactive and to not display any of their properties or keyframe results from Sequencer. Right-click a track and select **Mute** to mute that track.

![mute track](https://dev.epicgames.com/community/api/documentation/image/93a92080-1e07-410f-b807-d891a37979b5)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If the <strong><a data-document-id=\"3231543\" href=\"https://dev.epicgames.com/documentation/unreal-engine/cinematic-actor-tracks-in-unreal-engine?application_version=5.8\">Object Binding Track</a></strong> is muted, it will also hide the Actor in the viewport.",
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

### Solo

When you **Solo** a track, all other tracks will be muted, allowing for the soloed track to be viewed in isolation. Right-click a track and select **Solo** to solo that track.

![solo track](https://dev.epicgames.com/community/api/documentation/image/a51a35bb-c912-4729-9d75-286590984600)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Soloing and muting are editor-only operations and do not impact the Level at runtime, unless you are previewing through <strong><a href=\"building-virtual-worlds/level-editor/in-editor-testing\">Play In Editor</a></strong>.",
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

### Reordering

Tracks can be reordered in the outliner by dragging them above or below each other. Visual cues appear when dragging to indicate where the track will be placed.

![reorder tracks](https://dev.epicgames.com/community/api/documentation/image/cf31edb8-5e65-4c0f-b66a-d671210c3f28)

## Search and Filter

You can search and filter for specific track names using Sequencer's search field. Typing the full or partial name of a track will filter out tracks that do not match that name and will include child tracks as part of its search.

![search track](https://dev.epicgames.com/community/api/documentation/image/90c5b59b-44d9-48cd-8d8c-d8fb2dfb1c56)

Clicking the **Filters** button will also reveal a list of common track types that you can filter for.

![filter track](https://dev.epicgames.com/community/api/documentation/image/e8659893-72d7-44d5-a084-a1650901df35)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When a filter is applied, the <strong>Filter</strong> button will indicate with a red dot.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26971066,
      "caption": "",
      "alt_text": "filter indication",
      "image": {
        "id": 26971066,
        "file_name": "Filter2.png",
        "file_size": 8237,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:40:00.586+00:00",
        "height": 108,
        "width": 339,
        "storage_key": "f3d88e9e-0060-4250-aa7d-f6d82314ae9f",
        "context": "documentation"
      },
      "storage_key": "f3d88e9e-0060-4250-aa7d-f6d82314ae9f",
      "context": "documentation",
      "width": null,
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

## Adding Conditions

Adding a condition to a track creates custom logic that controls the active state of the track during playback. For example, you can use conditions to deactivate a track on certain platforms, or to deactivate a track when it's outside of the view distance.

To add a condition to a track, right-click the track, go to **Edit Track**, and select a condition from the **Condition** dropdown.

![The Condition dropdown](https://dev.epicgames.com/community/api/documentation/image/ba7d0242-f32e-4ffe-9a84-4df879b05b76)

```json
{
  "type": "include",
  "excerpt_id": 2903,
  "excerpt_assignment_id": 3363,
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can either pick an existing condition class, or create a custom condition class. The existing condition classes include the following:",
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
            "content": "<b>Group Condition</b>: Set multiple conditions using logic gates.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Platform Condition</b>: Set whether the section is active on different platforms.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Scalability Condition</b>: Set whether the section is active on different scalability levels, based on the engine scalability settings.",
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
      "content": "Every condition has the following options: ",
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
            "content": "<b>Editor Force True</b>: A checkbox that forces the condition to always be true while playing in the editor. In play outside of the editor, the checkbox status is ignored.  ",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Invert</b>: A checkbox that will invert the condition result behavior. For example, if the condition returns false, then the active state is set to true.  ",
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
      "content": "You can also create a custom condition class, either in the level sequence Director Blueprint or a custom Blueprint. Both options can be found in the Condition dropdown:",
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
            "content": "To create a custom condition in the Director Blueprint, click <b>Director Blueprint Condition</b> &gt; <b>Create New Condition Endpoint</b>.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "To create a custom condition Blueprint class, click <b>Condition Class</b> &gt; <b>Create new Condition Blueprint Class</b>.",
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
      "content": "Sections that have conditions have a condition icon on the left side of the section row.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970879,
      "caption": "",
      "alt_text": "The condition icon on the left side of the section row",
      "image": {
        "id": 26970879,
        "file_name": "image.png",
        "file_size": 4752,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:16:50.837+00:00",
        "height": 61,
        "width": 329,
        "storage_key": "951e7bd2-1d34-4595-8393-636d6a348b09",
        "context": "documentation"
      },
      "storage_key": "951e7bd2-1d34-4595-8393-636d6a348b09",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "By default, conditions work for sections that have been converted to ECS.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Creating a Custom Condition",
      "level": 4,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "When the user creates a custom condition in the Director Blueprint, it creates a new function named <b>Evaluate Condition</b>. For Blueprint asset conditionals, it will create a function override for <b>On Evaluate Condition</b>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970872,
      "caption": "",
      "alt_text": "The On Evaluate Condition node and the Return Node in the Blueprint editor",
      "image": {
        "id": 26970872,
        "file_name": "image.png",
        "file_size": 363015,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.628+00:00",
        "height": 948,
        "width": 1481,
        "storage_key": "ca4668dd-c690-4423-b732-fa0d00652a7d",
        "context": "documentation"
      },
      "storage_key": "ca4668dd-c690-4423-b732-fa0d00652a7d",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "On the <b>On Evaluate Condition</b> node, the<b> Condition Context</b> pin has a struct that breaks out into the following pins:",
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
            "content": "<b>World Context</b>: The world context object instance where the condition is being evaluated.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Binding</b>: The binding where this condition exists.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Bound Objects</b>: An array of the objects bound by the binding.",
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
      "type": "image",
      "image_id": 26970874,
      "caption": "",
      "alt_text": "The World Context, Binding, and Bound Object pins under Condition Context",
      "image": {
        "id": 26970874,
        "file_name": "image.png",
        "file_size": 67005,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.759+00:00",
        "height": 259,
        "width": 364,
        "storage_key": "87507ebb-2fe8-4182-8ec9-0329ae8bb240",
        "context": "documentation"
      },
      "storage_key": "87507ebb-2fe8-4182-8ec9-0329ae8bb240",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "To pass the result, pass the <b>Return Value</b> bool to the <b>Return Node</b>. Here are some examples:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970877,
      "caption": "This condition checks whether the binding is a static mesh actor and whether the static mesh is a cube.",
      "alt_text": "The example condition described in the caption",
      "image": {
        "id": 26970877,
        "file_name": "image.png",
        "file_size": 337693,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.853+00:00",
        "height": 594,
        "width": 1508,
        "storage_key": "6a07ce8d-9a2b-43e4-a08a-17e8637d44ea",
        "context": "documentation"
      },
      "storage_key": "6a07ce8d-9a2b-43e4-a08a-17e8637d44ea",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970876,
      "caption": "This condition checks the current game instance to see whether the player is hurt.",
      "alt_text": "The example condition described in the caption",
      "image": {
        "id": 26970876,
        "file_name": "image.png",
        "file_size": 268574,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.847+00:00",
        "height": 525,
        "width": 1423,
        "storage_key": "9521ff71-285e-4b63-9d9b-9e9968fa9c2c",
        "context": "documentation"
      },
      "storage_key": "9521ff71-285e-4b63-9d9b-9e9968fa9c2c",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Custom Director Blueprint conditions have the following settings:",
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
            "content": "<b>Scope</b>: Sets where the condition should get its result based on the world, on the binding, or on the owner object.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26970881,
            "caption": "",
            "alt_text": "The options under Scope (Global, Binding, Owner Object)",
            "image": {
              "id": 26970881,
              "file_name": "image.png",
              "file_size": 14190,
              "content_type": "image/png",
              "created_at": "2026-06-26T12:21:51.268+00:00",
              "height": 136,
              "width": 445,
              "storage_key": "5da3609b-0ce8-4836-abd5-89fbc7ccec4c",
              "context": "documentation"
            },
            "storage_key": "5da3609b-0ce8-4836-abd5-89fbc7ccec4c",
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
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Check Frequency: Sets whether the condition should be checked once, or on every tick.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26970880,
            "caption": "",
            "alt_text": "The options under Check Frequency (Once, On Tick)",
            "image": {
              "id": 26970880,
              "file_name": "image.png",
              "file_size": 12490,
              "content_type": "image/png",
              "created_at": "2026-06-26T12:20:50.196+00:00",
              "height": 117,
              "width": 428,
              "storage_key": "45bef6b6-5df3-4904-8b2e-c732649d3260",
              "context": "documentation"
            },
            "storage_key": "45bef6b6-5df3-4904-8b2e-c732649d3260",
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
    },
    {
      "type": "paragraph",
      "content": "Blueprint conditions don't have these settings by default, but they can access these settings using function overrides.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970878,
      "caption": "",
      "alt_text": "The function overrides for Get Check Frequency and Get Scope",
      "image": {
        "id": 26970878,
        "file_name": "image.png",
        "file_size": 129733,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.998+00:00",
        "height": 516,
        "width": 554,
        "storage_key": "f2abb6a3-bd1b-4d23-9fcd-d37e3b26c7ba",
        "context": "documentation"
      },
      "storage_key": "f2abb6a3-bd1b-4d23-9fcd-d37e3b26c7ba",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "5db9",
  "settings": {
    "is_hidden": false
  }
}
```
