# Game Features and Modular Gameplay

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/game-features-and-modular-gameplay-in-unreal-engine

> Application Version: 5.8

The **Game Features** and **Modular Gameplay** plugins help developers create standalone features for their projects. Building features with these plugins offers some of these benefits:

- Keep your project's codebase clean and readable.
- Avoid accidental interactions or dependencies between unrelated features. This is particularly important when developing live products that change feature sets over time.

## Setup

The following steps will put your project into a state where you can add one or more standalone, plugin-based features. Begin by activating the Game Features and Modular Gameplay plugins.

1. In Unreal Engine, Navigate to **Edit** > **Plugins**. Once the **Plugins** window opens, search for and enable the Game Features and Modular Gameplay plugins. ![enabling-the-modular-plugin](https://dev.epicgames.com/community/api/documentation/image/59092681-671e-43cf-8cd1-d8b9207340d1) *You can find both the Game Features and Modular Gameplay plugins in the Gameplay category.*
2. After enabling these plugins, the editor will inform you it needs to restart. Click **Restart Now**. ![restart-plugin](https://dev.epicgames.com/community/api/documentation/image/0105f341-96d0-48f1-b083-dba4875c5e06)
3. When the Editor restarts, navigate to the Plugins window, then click **Add** to launch the **New Plugin** window. ![creating-a-new-plugin](https://dev.epicgames.com/community/api/documentation/image/3a8cdde3-a420-4eb4-8e46-29ef7cda4f41)
4. Create a new plugin containing the feature you are building. Select **Game Feature**(**Content Only**), then name the plugin. ![new-plugin-window](https://dev.epicgames.com/community/api/documentation/image/f15907ea-569b-4082-b69e-78cb2645a071)
5. Use the **Content Browser** to navigate to your plugin's top-level content folder. Make sure that your plugin is saved under the `/Plugins/GameFeatures/` directory within your project. ![content-browser-plugin-folder](https://dev.epicgames.com/community/api/documentation/image/1379cf27-c5af-48b6-8dc6-daf0fa258448) *In our example, we have named the plugin MyStandAloneFeature*
6. Create a new **Data** Asset by right-clicking in the **Content Browser**, expanding **Miscellaneous** within the context menu, and selecting **Data Asset**. From the list of classes, choose `GameFeatureData` and name the new Asset whatever you named your plugin.

Once you have completed these steps, your standalone feature will be set up to load when the engine (or editor) starts. You can now begin developing the feature itself, and adding the **Actions** that will implement it.

## Game Feature Actions

Your standalone feature is now set up to load when the engine starts. You can now begin developing the feature by adding the **Actions** to implement it.

| Action | Description |
| --- | --- |
| **Add Cheats** | Extend the Cheat Manager by creating new "cheat codes" or extending existing ones. Cheat codes are helpful for debugging and are automatically removed from shipping builds. The `~` (tilde) key opens the console where you can enter these codes while running your project. |
| **Add Components** | Take a list of Actor subclasses and add a set of Components to them on an opt-in basis. This is the most common way to use the Game Features and Modular Gameplay plugins because Components are well-suited to encapsulating a wide range of behaviors. |
| **Add Data Registry** | Add one or more [Data Registries](making-interactive-experiences/data-driven/data-registries) to the project. Data Registries are efficient places to store and retrieve globally-registered data. |
| **Add Data Registry Source** | Add one or more [Data Tables](https://dev.epicgames.com/documentation/unreal-engine/data-driven-gameplay-elements-in-unreal-engine?application_version=5.8) to existing Data Registries. This action requires a DataTable Meta Source in the base registry. This action's name field is the unique name of the registry as defined in the registry asset and not its soft object path or asset name. |
| **Add World Partition Content** | Add [World Partition Content](building-virtual-worlds/world-partition) to the feature. |

## Adding an Action

To add an Action, open the Data Asset you just created. Expand the **ACTIONS** category to reveal an array called **Actions**. Add an element to that array and set it to the appropriate Action type. You can find further guidance for each Action type in the sections below.

![add-actions-window](https://dev.epicgames.com/community/api/documentation/image/379fcd25-cc2b-40d2-b9e6-74dc11731635)

*Pictured above is one of each type of Action. You can have as many Actions as you need for any given plugin.*

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "After adding Actions, if your Game Feature does not function as expected, you may need to restart the editor once. GameFeatureData Assets load during editor startup, meaning that failure to restart after creating a new GameFeatureData Asset will result in that Asset not functioning. You will only need to do this after initially creating the Asset; updating it during later sessions will not require a restart.",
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

### Adding Cheats

An Add Cheats Action registers a **Cheat Manager Extension** with the game. Developers can create their own debug commands (or "cheat codes") as part of a standalone feature, and make these commands available whenever the feature is in effect.

Cheat Managers and Cheat Manager Extensions are debugging tools, as a result they do not instantiate in Shipping builds.

### Adding Components

An Add Components Action goes through the list of paired Actor and Component classes you provide and attempts to add an instance of each Component to each matching Actor. You can specify whether the Components should be added on clients, servers, or both; by default, Components will be added in both cases.

To keep your feature fully encapsulated within the plugin, the Component(s) you add will come from the plugin itself. The Actor class will be a built-in Engine class, like **Pawn**, or a project-specific child of an Engine class, like a typical **MyPawn**. The Component(s) should handle all program logic and data storage related to your feature.

When you keep the required interaction with the project's Actor subclass to a minimum, it is easier to implement your feature in another project.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Using the base Actor class for an Add Components Action is unsupported. The system will ignore that part of the Action. Instead, we recommend you identify the most narrow subset of the Actor subclasses that require your Component and specify that class. If multiple classes should receive the Component and they do not have a common parent, then you can set up multiple Add Components Actions to cover all the appropriate base classes.",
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
  "switch_type": "programming_language",
  "switchable_blocks": {
    "blueprint": [
      {
        "type": "include",
        "excerpt_id": 2748,
        "excerpt_assignment_id": 2763,
        "blocks": [
          {
            "type": "paragraph",
            "content": "To receive Components from Add Components Actions, your Actor must register itself with the <strong>Game Framework Component Manager</strong>, generally in its <strong>Begin Play</strong> event. You can do this by getting the global Game Framework Component Manager and calling its <strong>Add Receiver</strong> function, passing the Actor in as the <strong>Receiver</strong> parameter. Actors only need one <strong>Add Receiver</strong> call, regardless of the number of active Game Features. To remove all Components associated with Game Features from the Actor, use the Game Framework Component Manager's <strong>Remove Receiver</strong> function.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26917260,
            "caption": "",
            "alt_text": "",
            "image": {
              "id": 26917260,
              "file_name": "AddReceiver.png",
              "file_size": 75182,
              "content_type": "image/png",
              "created_at": "2026-05-12T14:39:16.933+00:00",
              "height": 324,
              "width": 683,
              "storage_key": "6ed92a64-c5ee-486d-b8a3-62795c7e1efc",
              "context": "documentation"
            },
            "storage_key": "6ed92a64-c5ee-486d-b8a3-62795c7e1efc",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "<em>Registering to receive Components in an Actor's Begin Play event.</em>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "yWPy",
        "settings": {
          "is_hidden": false
        }
      }
    ],
    "cpp": [
      {
        "type": "include",
        "excerpt_id": 2749,
        "excerpt_assignment_id": 2764,
        "blocks": [
          {
            "type": "paragraph",
            "content": "To receive Components from Add Components Actions, your Actor must register itself with the <code>UGameFrameworkComponentManager</code> singleton instance, and pass itself into the <code>AddReceiver</code> function. This is generally done in <code>BeginPlay</code>. The code should look like this:",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "code_snippet",
            "description": null,
            "snippet_type": "cpp_programming",
            "title": null,
            "code_preview": "if (UGameFrameworkComponentManager* ComponentManager = GetGameInstance()-&gt;GetSubsystem&lt;UGameFrameworkComponentManager&gt;())\n\t{\n\t\tComponentManager-&gt;AddReceiver(this);\n\t}",
            "lines_of_code": 4,
            "id": 182861,
            "url_signature": "eyJzbmlwcGV0X2lkIjoxODI4NjEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTozNTo0NSswMDowMCJ9--599ceee09c1e7aaa175163372df64617ee7a0a24b7d19dd9d0811b102efa3ff6",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        "excerpt_hash_id": "qXWl",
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

### Adding Data Registries

The Add Data Registry Action can add an entire Data Registry to your project. Configure the Action with the path to the Data Registry Asset you want to add. For more information about Data Registries, see the [Data Registries](making-interactive-experiences\data-driven\data-registries) page.

### Adding Data Registry Sources

To add a data source that streams into a Data Registry, use an Add Data Registry Source Action. This action requires a DataTable Meta Source in the base registry. This action's name field is the unique name of the registry as defined in the registry asset and not its soft object path or asset name.

You must configure the paths to each data source, the name of the Data Registry that will load them, and the relevant priority and usage flags.

If the Game Feature is loaded at startup, the appropriate identifiers will populate dropdown lists.

For more information, see the [Data Registry Sources](making-interactive-experiences\data-driven\data-registries\#DataSources) section of the Data Registries page.
