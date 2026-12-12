# Mover Project and Character Setup

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mover-01-project-and-character-setup

> Application Version: 5.8

To get started, you need a project and a character with a moveset that allows them to smoothly maneuver through a parkour-style obstacle course.

You’ll base your character off an existing example Pawn provided in the Mover plugin. This sample demonstrates several traversal abilities such as vaulting, dashing, double jumping, and crouching, and includes Blueprint logic that connects player input to those movement behaviors. You’ll use the sample Pawn as a foundation, using some of its included actions as well as building new actions from scratch with the Mover system.

## Create a Project and Add the Mover Plugin

To prepare a new project, create a new C++ project based on the First-Person Template, add the Mover plugin in Unreal Editor, and then add Mover to your code source.

To create a new game project from a template, follow these steps:

1. Open Unreal Engine and click **New Project**.
2. In the **Unreal Project Browser**, go to the **Games** project category, and select the **First Person** template.
3. In the **Project Defaults**, change the project type to **C++**. Keep all other defaults. ![New project window with C++ selected in Project Defaults.](https://dev.epicgames.com/community/api/documentation/image/cc696460-e321-48ca-a3a6-55d73313028d)
4. Name your project. This tutorial uses `ParkourGame` as the project name.
5. Click **Create**.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You’ll be working with reflected types in this tutorial, so remember to disable <b>Live Coding</b> in Unreal Editor for a more stable coding experience.",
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

To add Mover to your project, follow these steps:

1. When your project opens in Unreal Editor, go to **Edit > Plugins**.
2. In the search bar, search for `Mover`.
3. Enable the **Mover** and **Mover Examples** plugins. ![Mover and Mover Examples plugins in the Plugins window in Unreal Editor.](https://dev.epicgames.com/community/api/documentation/image/15517b47-c7d9-4f90-9388-9d9795afa8e5)
4. Restart Unreal Engine to finish adding the plugins to your project.

To add the Mover plugin to your `.Build.cs` file, follow these steps:

1. In Visual Studio, in the solution’s **Games > ProjectName > Source > ProjectName** folder, open your project’s `.Build.cs` file. It should be in **Games > ProjectName > Source > ProjectName**.
2. In `PublicDependencyModuleNames`, add: `Mover` `CableComponent` (used in the Grappling Hook Movement Mode) `GameplayTags` (UCommonLegacyMovementsettings uses Gameplay Tags internally)
3. Save the file and close Visual Studio (VS).
4. In Unreal Editor, go to **Tools > Refresh Visual Studio Project**.
5. Open your project in Visual Studio again and rebuild the project.

## Set Up a Pawn with a First-Person Camera

For this project, you’ll modify a character that is packaged with the Mover Examples plugin.

Instead of duplicating a sample Character Blueprint Class, you’ll duplicate a **Pawn** Blueprint Class. A Character is a subclass of Pawn that includes a CapsuleComponent and CharacterMovementComponent. A plain Pawn is more lightweight and requires you to implement your own movement logic, which you’ll do with the Mover plugin. The example Pawn has a third-person camera, so for this project, you'll create a first-person variation of the sample Pawn.

To create a new Pawn based from Mover’s AnimatedMannyPawnExtended Pawn, follow these steps:

1. In the **Content Browser**, in the **Content** folder, create a new folder named `Parkour` (or the name of your project) to store assets for your game.
2. In the **Parkour** folder, create another new folder named `Blueprints`. ![Folder structure in the Content Browser, showing the All > Content > Parkour > Blueprints folder.](https://dev.epicgames.com/community/api/documentation/image/0a24c022-f899-4e9f-8ddb-46da0bb90332)
3. Navigate to **All > Engine > Plugins > Mover Examples > Pawns**.
4. Right-click **AnimatedMannyPawnExtended** and select **Duplicate**. Name the copy `BP_ParkourPawn`.
5. Move the copy to your **Content > Parkour > Blueprints** folder. ![Image](https://dev.epicgames.com/community/api/documentation/image/329a987b-dfa9-4d62-b9e2-447589ad44e2)
6. Double-click the Pawn to open it in the Blueprint Editor.

To modify the Pawn to be first-person, follow these steps:

1. In the **Components** panel, keep **BP\_ParkourPawn** selected.
2. In the Details panel, turn on these settings to enable strafing: In the **Aiming** section, enable **Should Strafe** to prevent the Pawn from rotating to match its direction of movement. ![Should Strafe property in the Details panel](https://dev.epicgames.com/community/api/documentation/image/1fec09aa-3bde-47b5-ab44-ba8a37f88c93) In the **Pawn** section, enable **Use Controller Rotation Yaw** to make the character always face the camera’s direction.
3. In the **Component** panel, select **SpringArm**. ![The Pawn's Components panel, with SpringArm highlighted.](https://dev.epicgames.com/community/api/documentation/image/1381000e-0059-49ff-a0a7-7dd70f6a489e)
4. This Pawn is set up with a third-person camera, but the parkour game should be played in first person. In the **Details** panel, adjust the following settings to convert the setup from third-person to a first-person perspective: In the **Transform** section, set **Location** to **-2.0, 30.0, 165.0**. In the **Camera** section, set **Target Arm Length** to **0.0**. In the **Camera Settings** section, enable **Use Pawn Control Rotation** so the camera follows the player’s look input instead of inheriting rotation from the parent component. ![Details panel with Location, Target Arm Length, and Use Pawn Control Rotation properties highlighted.](https://dev.epicgames.com/community/api/documentation/image/47999ce9-2b8f-4744-b526-64da8bfb1e48)
5. Save and compile your Blueprint.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Because <b>AnimatedMannyPawnExtended</b> is a third-person character adapted for this tutorial series, the shortened Spring Arm creates a first-person view but causes the camera to clip through walls when the player presses against one. If you continue working on your project after completing this series, you can replace the character with a dedicated first-person character.",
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

Instead of a CharacterMovementComponent you may have worked with in other projects, this character uses an ExtendedCharacterMoverComponent which is part of the Mover plugin.

- **CharacterMovementComponent**: Provides a built-in locomotion system that manages predefined movement modes like walking and falling. With this system, you can modify movement behavior with exposed properties like speed or friction, or by subclassing the component and overriding its underlying movement logic.
- **ExtendedCharacterMoverComponent**: Replaces the built-in movement component with the Mover plugin’s modular system, so you can customize and extend behavior more directly.

## Create a Game Mode and Player Controller

Your C++ project comes with basic premade classes, including a GameMode class and PlayerController class. From these classes, you’ll derive Blueprints to use in your Parkour level.

To derive Game Mode and Player Controller Blueprints that you can use with your levels, follow these steps:

1. In the **Content Browser**, navigate to **All > C++ Classes > *ProjectName***.
2. Right-click on your project’s GameMode class and select **Create Blueprint class based on ParkourGameMode**.
3. Name this new blueprint `BP_ParkourGameMode`. ![Right-click ParkourGameGameMode and select Create Blueprint class from the context menu.](https://dev.epicgames.com/community/api/documentation/image/25c77a0d-8ad1-4fd9-a273-fbff1f080ac0)
4. For the **Path**, select your **Content > Parkour > Blueprints** folder, and then click the **Create** button.
5. Return to your **C++ Classes > ProjectName** folder and create a Blueprint class based on the provided **PlayerController** class.
6. Name the new Blueprint `BP_ParkourPlayerController` and create it in your **Content > Parkour > Blueprints** folder. ![Highlighting the new Game Mode and Player Controller Blueprints.](https://dev.epicgames.com/community/api/documentation/image/ac88c2ac-d914-4dbb-8051-f05dcb1a67a7)

To set up your Game Mode and project settings with the correct default classes, follow these steps:

1. Open your new GameMode Blueprint. In the **Details** panel, in the **Classes** section, change the **Player Controller Class** to **BP\_ProjectNamePlayerController**.
2. Set the **Default Pawn Class** to **BP\_ParkourPawn**. ![BP_ParkourGameMode properties](https://dev.epicgames.com/community/api/documentation/image/44de3fc0-194b-4801-9738-80f6b70da294)
3. Compile your GameMode Blueprint, and save your GameMode and (unchanged) PlayerController Blueprints.
4. Return to the main level editor, go to **Edit > Project Settings**.
5. In the left panel, in the **Project** section, select **Maps & Modes**.
6. Set the **Default GameMode** to your new GameMode Blueprint. Ensure the asset you select has the **BP** prefix. Close Project Settings. ![The Default GameMode dropdown list in Project Settings.](https://dev.epicgames.com/community/api/documentation/image/2c01d192-a830-4443-a7c2-0672508d8c36)
7. Next to the level’s **Details** panel, click the **World Settings** panel. In the **Game Mode** section, set the **GameMode Override** to **None** so the template level’s settings don’t override your default Game Mode. ![World Settings tab highlighting the GameMode Override option.](https://dev.epicgames.com/community/api/documentation/image/461cf4ea-d4a3-4294-815c-3aa267d8074d)
8. Save your level.

## Set Up Player Input

For the Parkour game, you’ll need the following moveset for your player:

- Forward, back, left, and right movement
- Look around (rotate the camera)
- Jump and double jump
- Sprint (make the character run faster while a key is continuously pressed)
- Dash (make the character quickly dash forward when a key is pressed)
- Use Grappling Hook (make the character fly towards grappling anchor point when a key is pressed)

Your character comes with some of these actions, and you’ll implement the rest.

### Create Input Actions

First, you’ll set up Input Action assets for each move the player can perform in the game.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For more information about the Enhanced Input system, see <a data-document-id=\"3229202\" href=\"https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine?application_version=5.8\">Enhanced Input</a> or the <a data-document-id=\"4776603\" href=\"https://dev.epicgames.com/documentation/unreal-engine/module-2-create-a-flashlight-with-enhanced-input?application_version=5.8\">Create a Flashlight with Enhanced Input</a> tutorial.",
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

To duplicate and modify existing Input Actions, follow these steps:

1. In the **Content Browser**, go to **Content > Parkour** and create a new folder named `Input`. In the Input folder, create another new folder named `Actions`.
2. Go to **Content > Input > Actions**. Duplicate **IA\_Jump**, name it `IA_ParkourJump`, move it to your new **Content > Parkour > Input > Actions** folder, and open it.
3. In the **Details** panel, next to **Triggers**, click the bin icon to delete both triggers. ![Image](https://dev.epicgames.com/community/api/documentation/image/0d25d46a-527d-48c4-a3d8-67954d4670dd)
4. Save and close the Input Action.
5. In the **Content Browser**, in **Content > Input > Actions**, duplicate **IA\_Look**, name it `IA_ParkourLook`, move it to your new **Actions** folder, and open it.
6. Next to **Modifiers**, click the plus icon (**+**) to add an element.
7. For the new modifier element, select **Dead Zone**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8c61604b-e553-44c0-a700-72112c0db188)
8. Keep the Dead Zone’s default values, and save and close the Input Action.
9. In the **Content Browser**, in **Content > Input > Actions**, duplicate **IA\_Move**, name it `IA_ParkourMove`, move it to your new **Actions** folder, and open it.
10. Change the **Value Type** to **Axis3D (Vector)**, and save and close the Input Action.

To create three new Input Actions, follow these steps:

1. In the **Content Browser**, in the **Content > Parkour > Input > Actions** folder, create three new Input Action assets: **IA\_Dash** **IA\_GrapplingHook** **IA\_Sprint** ![Image](https://dev.epicgames.com/community/api/documentation/image/7c7736a1-949c-4b78-ac4a-ca8b7ddcecb3)
2. Ensure these three Input Actions all have **Value Type** set to **Digital (bool)** and have no **Triggers** or **Modifiers**.

### Create an Input Mapping Context

The Input Mapping Context maps keyboard, mouse, or gamepad buttons to the Input Actions you created.

To set up a new Input Mapping Context with your actions, follow these steps:

1. Go to the **Content > Input** folder, duplicate **IMC\_Default**, and name it `IMC_Mover`.
2. Move **IMC\_Mover** to **Content > Parkour > Input** and open it.
3. Expand **Mappings > Default Key Mappings > Mappings**.
4. Edit the **IA\_Jump** action mapping: Use the dropdown-menu to change **IA\_Jump** to **IA\_ParkourJump**.
5. Edit the **IA\_Move** action mapping: Change **IA\_Move** to **IA\_ParkourMove**. Expand the **W** control binding and delete all **Modifiers**. Expand the **S** control binding and delete the S**wizzle Input Axis Values** modifier. ![Image](https://dev.epicgames.com/community/api/documentation/image/2ae2ed05-639a-4db3-9e45-be4d872bc791) Expand the **A** control binding, add a second element to the **Modifiers** list, and set the new modifier to **Swizzle Input Axis Values**. Expand the **D** control binding, add an element to the **Modifiers** list, and set it to **Swizzle Input Axis Values**. Delete the **Up**, **Down**, **Left**, and **Right** action mappings.
6. Edit the **IA\_Look** action mapping: Change **IA\_Look** to **IA\_ParkourLook**. Next to **IA\_ParkourLook**, click **+** to add another control binding. Click the **None** drop-down list, search for **Mouse XY 2D-Axis**, and select it.
7. Bind **IA\_GrapplingHook**: Next to the **Mappings** category heading, click **+** to add a new action mapping. In the new action mapping drop-down menu, select **IA\_GrapplingHook**. Expand the mapping. Click the **keyboard** button, and press **G**. ![Image](https://dev.epicgames.com/community/api/documentation/image/5081d84f-7602-41b8-9737-0b401e3cd48c) Expand the control binding, add a **Trigger**, and set it to **Pressed**.
8. Bind **IA\_Sprint**: Add a new action mapping and set it to **IA\_Sprint** (make sure to pick the IA\_Sprint action in your Parkour folder). Set the control binding to **Left Shift**. Add a **Trigger** and set it to **Down**.
9. Bind **IA\_Dash**: Add a new action mapping set to **IA\_Dash**. Set the control binding to **Left Ctrl**. Add a Trigger and set it to Pressed.
10. Save and close the Input Mapping Controller.

![Image](https://dev.epicgames.com/community/api/documentation/image/d757288f-ee5b-410f-a466-b7c8cf9c6dbd)

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can choose your own key mappings for your character’s actions. However, some key mappings (<b>Shift</b>, <b>Ctrl</b>, <b>Alt</b>, etc.) are used by Unreal Editor and therefore may not work when testing your game in the viewport or Play-in-Editor (PIE) mode. If using one of these mappings, test in standalone mode or use a different key during development and then switch to the desired key before packaging your game. Key mappings that are usually safe in PIE mode include letter and number keys, arrow keys, <b>Caps Lock</b>, <b>Enter</b>, <b>Backspace</b>, <b>Page Up</b>, <b>Page Down</b>, <b>Home</b>, and <b>End</b>.",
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
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you’d like to add gamepad support to your game, add these control bindings to your IMC:",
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
              "content": "Acton Mapping",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Key Value",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Triggers/Modifiers",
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
              "content": "IA_ParkourMove",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Left Thumbstick",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Modifiers: Dead Zone, Swizzle Input Axis Values (YXZ)",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [],
          [
            {
              "type": "paragraph",
              "content": "Gamepad D-pad Up",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Modifiers: Swizzle Input Axis Values (ZYX)",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [],
          [
            {
              "type": "paragraph",
              "content": "Gamepad D-pad Down",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Modifiers: Negate, Swizzle Input Axis Values (ZYX)",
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
              "content": "IA_ParkourLook",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Right Thumbstick 2D-Axis",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Modifiers: Negate",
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
              "content": "IA_ParkourJump",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Face Button Bottom",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "None",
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
              "content": "IA_GrapplingHook",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Right Trigger (Digital)",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "None",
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
              "content": "IA_Sprint",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Left Trigger (Digital)",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "None",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Left Thumbstick Button",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "None",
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
              "content": "IA_Dash",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "Gamepad Face Button Left",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "None",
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
  "settings": {
    "is_hidden": false
  }
}
```

### Add Actions to the Pawn

Give the set of actions and mapping context to your Pawn by referencing them in the Pawn’s Blueprint.

To make your Pawn use the new mapping context and input actions, follow these steps:

1. Open your character Blueprint (**BP\_ParkourPawn**). Ensure you’ve selected the **BP\_ParkourPawn** root component.
2. In the **Details** panel, in the **Input** section, set the **Move**, **Look** and **Jump Input Action** properties to your Parkour-Game versions. ![Image](https://dev.epicgames.com/community/api/documentation/image/a3e68e7e-ec70-45cb-8a50-62fa505b1848)
3. In the **Default** section, change the **Input Mapping Contexts Applied** array element to **IMC\_Mover**.
4. In the **My Blueprint** panel, in the **Functions** section, double-click **ApplyIMC**.
5. In the **Add Mapping Context** node, change the **MappingContext** to **IMC\_Mover**. ![Image](https://dev.epicgames.com/community/api/documentation/image/0ec8bf31-0b8a-4ea6-bd69-5f8b1f339ba0)
6. Go to the **Construction Script** tab. Drag off the **Parent: Construction Script** node’s exec pin and add a **Set Show Controls** node. Keep **Show Controls** disabled to hide the character’s on-screen controls widget. ![Image](https://dev.epicgames.com/community/api/documentation/image/ca485785-2b23-495b-9c6c-7d5434811e71)
7. In the **My Blueprint** tab, double-click the **EnhancedInputAction IA\_Dash** event to go to that node in the Event Graph.
8. This event is linked to the IA\_Dash in the `/MoverExamples/` folder, so delete it and connect your own: Click and delete the existing **IA\_Dash** event node. Right-click the graph, search for `IA_Dash` in the node actions list, and select the **IA\_Dash Enhanced Action Event** in your project's folder. ![Image](https://dev.epicgames.com/community/api/documentation/image/5bf1d826-e5fe-4d46-ab70-e10c71bd3b0b) In the **IA\_Dash** event node, click the arrow to see more options. Connect the **Started** exec pin to the **Set Is Dash Just Pressed** node. Connect the **Completed** exec pin to the **Set Is Dash Pressed** node.
9. Save and compile the Blueprint.

## Test Your Input Actions

In the main level editor, play the game and ensure your character can move, look around, and jump.

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To test actions with Unreal Engine-reserved keyboard keys like <b>Ctrl</b>, play your level in Standalone Game mode. Or, in your IMC, temporarily assign a different key to the action for testing.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27018874,
      "caption": "",
      "alt_text": "",
      "image": {
        "id": 27018874,
        "file_name": "image.png",
        "file_size": 69966,
        "content_type": "image/png",
        "created_at": "2026-09-09T20:28:15.432+00:00",
        "height": 250,
        "width": 460,
        "storage_key": "6439c46a-a099-41cf-b13c-4a44d4aede36",
        "context": "documentation"
      },
      "storage_key": "6439c46a-a099-41cf-b13c-4a44d4aede36",
      "context": "documentation",
      "width": 550,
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

[Video: V_IBtKHu](https://dev.epicgames.com/community/api/cms/videos/V_IBtKHu/embed.html)

If you press **Spacebar** twice, the character performs a double jump. Press **Ctrl** while running to dash forward. The logic that implements this and other actions is already part of the AnimatedMannyPawnExtended Pawn that you created your Pawn from. You’ll use Mover to implement sprinting, grappling, and wall running in later parts of this tutorial series.

## Next Up

Now that your character is set up with all of its actions, you can start adding logic to implement more character actions. First, you’ll use Mover to create a Movement Modifier that makes the Pawn sprint.

- [Related Document](en-us/unreal-engine/mover-02-sprint-movement-modifier.md)
