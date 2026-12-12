# Input Overview

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/input-overview-in-unreal-engine

> Application Version: 5.8

The **PlayerInput** Object is responsible for converting input from the player into data that Actors (like PlayerControllers or Pawns)
can understand and make use of. It is part of an input processing flow that translates hardware input from players into game events and movement with PlayerInput mappings and InputComponents.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For an example of setting up Input, refer to the <a data-document-id=\"3229199\" href=\"https://dev.epicgames.com/documentation/unreal-engine/setting-up-user-inputs-in-unreal-engine?application_version=5.8\">Setting Up Inputs</a> documentation.",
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

## Hardware Input

Hardware input from a player is straightforward. It commonly includes key presses, mouse clicks or mouse movement, and controller button presses or joystick movement. Specialized input devices that don't conform to standard axis or button indices, or that have unusual input ranges, can be configured manually by using the [Raw Input Plugin](https://dev.epicgames.com/documentation/unreal-engine/rawinput-plugin-in-unreal-engine?application_version=5.8).

## PlayerInput

```json
{
  "type": "include",
  "excerpt_id": 2924,
  "excerpt_assignment_id": 3800,
  "blocks": [
    {
      "type": "paragraph",
      "content": "PlayerInput is a UObject within the PlayerController class that manages player input. It is only spawned on the client.  Two structs are\ndefined within PlayerInput.  The first, <strong>FInputActionKeyMapping</strong>, defines an ActionMapping. The other, <strong>FInputAxisKeyMapping</strong>, defines an AxisMapping.\nThe hardware input definitions used in both ActionMappings and AxisMappings are established in InputCoreTypes.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<b>$ ActionMappings</b> : Map a discrete button or key press to a \"friendly name\" that will later be bound to event-driven behavior. The end effect is that pressing (and/or releasing) a key, mouse button, or keypad button directly triggers some game behavior.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<b>$ AxisMappings </b>: Map keyboard, controller, or mouse inputs to a \"friendly name\" that will later be bound to continuous game behavior, such as movement.  The inputs mapped in AxisMappings are continuously polled, even if they are just reporting that their input value is currently zero.  This allows for smooth transitions in movement or other game behavior, rather than the discrete game events triggered by inputs in ActionMappings.",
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
          "content": "Hardware axes, such as controller joysticks, provide degrees of input, rather than discrete 1 (pressed) or 0 (not pressed) input.  That is, they can be moved to a small degree or a large degree, and your character's movement can vary accordingly. While these input methods are ideal for providing scalable amounts of movement input, AxisMappings can also map common movement keys, like WASD or Up, Down, Left, Right, to continuously-polled game behavior.",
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
      "type": "header",
      "content": "Setting Input Mappings",
      "level": 3,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Input mappings are stored in configuration files, and can be edited in the Input section of Project Settings.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "ordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "In the Level Editor, select <strong>Edit &gt; Project Settings</strong>.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 27046947,
            "caption": "",
            "alt_text": "",
            "image": {
              "id": 27046947,
              "file_name": "ProjectSettingsMenu.png",
              "file_size": 22885,
              "content_type": "image/png",
              "created_at": "2026-10-14T15:30:41.395+00:00",
              "height": 305,
              "width": 490,
              "storage_key": "f250eecd-c27d-4013-994a-f417b97a95dc",
              "context": "documentation"
            },
            "storage_key": "f250eecd-c27d-4013-994a-f417b97a95dc",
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
            "content": "Click <strong>Input</strong> in the <strong>Project Settings</strong> tab that appears.",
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
      "content": "In this window, you can:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<strong>Change the properties of (hardware) axis inputs:</strong>\n",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27047523,
      "caption": "",
      "alt_text": "Configure hardware axis inputs",
      "image": {
        "id": 27047523,
        "file_name": "axisconfig.png",
        "file_size": 92242,
        "content_type": "image/png",
        "created_at": "2026-10-14T17:21:41.338+00:00",
        "height": 666,
        "width": 1102,
        "storage_key": "8389bfae-cfaa-4825-81f8-2911cf14469b",
        "context": "documentation"
      },
      "storage_key": "8389bfae-cfaa-4825-81f8-2911cf14469b",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<strong>Add or edit ActionMappings:</strong>\n",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27047525,
      "caption": "",
      "alt_text": "Configure action mappings",
      "image": {
        "id": 27047525,
        "file_name": "actionmappings.png",
        "file_size": 109813,
        "content_type": "image/png",
        "created_at": "2026-10-14T17:22:14.407+00:00",
        "height": 666,
        "width": 1102,
        "storage_key": "9316d76a-e75e-4f7b-bed3-fd2071192632",
        "context": "documentation"
      },
      "storage_key": "9316d76a-e75e-4f7b-bed3-fd2071192632",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<strong>Add or edit AxisMappings:</strong>\n",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27047526,
      "caption": "",
      "alt_text": "Configure axis mappings",
      "image": {
        "id": 27047526,
        "file_name": "axismappings.png",
        "file_size": 112286,
        "content_type": "image/png",
        "created_at": "2026-10-14T17:22:39.261+00:00",
        "height": 666,
        "width": 1102,
        "storage_key": "3a7b47fe-6d89-4ef7-87f1-b8951952aa41",
        "context": "documentation"
      },
      "storage_key": "3a7b47fe-6d89-4ef7-87f1-b8951952aa41",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "rBLN",
  "settings": {
    "is_hidden": false
  }
}
```

## InputComponent

**InputComponents** are most commonly present in Pawns and Controllers, although they can be set in other Actors and Level Scripts if desired. The InputComponent links the AxisMappings and ActionMappings in your
project to game actions, usually functions, set up either in C++ code or Blueprint graphs.

The priority stack for input handling by InputComponents is as follows (highest priority first):

1. Actors with "Accepts input" enabled, from most-recently enabled to least-recently enabled.
2. Controllers.
3. Level Script.
4. Pawns.

If one InputComponent takes the input, it is not available further down the stack.

## Input Processing Procedure

![Image](https://dev.epicgames.com/community/api/documentation/image/cb146253-ee30-4e9b-9a14-f7a69b8d1b36)

### Example - Moving Forward

This example is taken from the First Person template provided with Unreal Engine.

1. **Hardware Input from Player:** The player presses W.
2. **PlayerInput Mapping:** The AxisMapping translates W to "MoveForward" with a scale of 1. ![Image](https://dev.epicgames.com/community/api/documentation/image/bcb0c28b-2696-4b87-9865-217a55bdd235)
3. **InputComponent Priority Stack:** Proceeding through the InputComponent priority stack, the first binding of the "MoveForward" input is in the AFirstPersonBaseCodeCharacter class. This class is the current player's Pawn, so its InputComponent is checked last. This step could also be accomplished in Blueprints by having an InputAxis MoveForward node in the Character's EventGraph. Whatever this node is connected to is what will execute when W is pressed. ![Image](https://dev.epicgames.com/community/api/documentation/image/54b32006-c3ca-4172-8514-abb0ac42dbbc)
4. **Game Logic:** AFirstPersonBaseCodeCharacter's MoveForward function executes. Blueprint Implementation: ![Image](https://dev.epicgames.com/community/api/documentation/image/326bb7db-4d05-4091-a7c6-45d24ed084e3)

## Touch Interface

By default, games running on touch devices will have two virtual joysticks (like a console controller). You can change this in your **Project Settings**, in the **Input** section, with the
**Default Touch Interface** property. This points to a Touch Interface Setup asset. The default one, **DefaultVirtualJoysticks** is located in shared engine content (`/Engine/MobileResources/HUD/DefaultVirtualJoysticks.DefaultVirtualJoysticks`).
There is also a Left Stick only version, **LeftVirtualJoystickOnly**, for games that do not need to turn the camera.

![Image](https://dev.epicgames.com/community/api/documentation/image/227d3cba-02ec-4848-8cfe-3a5a0add230c)

Note that you will need to check the **Show Engine Content** checkbox in the object picker **View Options** settings to see these.

![Image](https://dev.epicgames.com/community/api/documentation/image/be43e4c7-172f-45cf-9d86-99e26add5949)

If you do not want any virtual joysticks, just clear the Default Touch Interface property. Additionally, you can force the touch interface for your game independent of the platform it is running by checking
Always Show Touch Interface (or by running the PC game with -faketouches).

## Enhanced Input Plugin

For projects that require more advanced input features, like complex input handling or runtime control remapping, the experimental [Enhanced Input Plugin](https://dev.epicgames.com/documentation/unreal-engine/enhanced-input-in-unreal-engine?application_version=5.8) gives developers an easy upgrade path and backward compatibility with the engine's default input system. This plugin implements features like radial dead zones, chorded actions, contextual input and prioritization, and the ability to extend your own filtering and processing of raw input data in an Asset-based environment.

## Getting Started

To configure your project to use Enhanced Input, enable the Enhanced Input Plugin. You can do this by opening the **Edit** dropdown menu in the editor and selecting **Plugins**. Under the **Input** section of the Plugin List, find and enable the Enhanced Input Plugin, then restart the editor.

![Image](https://dev.epicgames.com/community/api/documentation/image/323a15df-3db8-4554-ba20-005f7e70fd7b)

The plugin will become active after you restart the editor.

Once the editor has restarted, you can set your project to use Enhanced Input Plugin classes instead of the default Unreal Engine input handlers. Go to the **Edit** dropdown menu and choose **Project Settings**. From there, locate the **Input** section (under the **Engine** heading) and find the **Default Classes** settings. These will initially contain the standard PlayerInput and InputComponent classes.

![Image](https://dev.epicgames.com/community/api/documentation/image/c864de54-e8ee-4d01-ab72-39b5a5e9fd8b)

To use Enhanced Input, change these settings to EnhancedPlayerInput and EnhancedInputComponent, respectively.

![Image](https://dev.epicgames.com/community/api/documentation/image/20774311-2719-4729-af41-cc1e981cf0f3)

## Core Concepts

The Enhanced Input system has four main concepts:

- **Input Actions** are the communication link between the Enhanced Input system and your project's code. An Input Action can be anything that an interactive character might do, like jumping or opening a door, but could also be used to indicate user input states, like holding a button that changes walking movement to running. Input Actions are separate from raw input; an Input Action is not concerned with the specific input that triggered it, but does know its current state and can report an input value on up to three independent floating-point axes. As an example, a "pick up item" Action might only need an on/off state, indicating whether or not the user is trying to pick something up, while a "walk" Action might require two axes to describe the direction and speed at which the user is trying to walk.
- **Input Mapping Contexts** map user inputs to Actions and can be dynamically added, removed, or prioritized for each user. You can apply one or more Contexts to a local player through its Enhanced Input Local Player Subsystem, and prioritize them to resolve collisions between multiple actions trying to consume the same input. A common example of this might be a single button that can open doors while the character is walking around in the world, or select an item while looking through the character's backpack. Whenever the character opens the backpack, you could add a "select item" Input Mapping Context that out-prioritizes the "open door" context, and then remove the "select item" context when the character closes the backpack. This would ensure that the user's inputs will be interpreted correctly based on the character's situation, and prevent the need to program code at the input-handling level with awareness of the door and backpack systems.
- **Input Modifiers** adjust the value of raw input coming from the user's devices. An Input Mapping Context can have any number of modifiers associated with each raw input for an Input Action. Common modifiers including dead zones, input smoothing over multiple frames, conversion of input vectors from local to world space, and several others are included in the plugin; developers can also create their own modifiers.
- **Triggers** use post-modifier input values, or the output magnitudes of other Input Actions, to determine whether or not an Input Action should activate. Any Input Action within an Input Mapping Context can have one or more Triggers for each input. For example, taking a photograph might require that the user hold down the Left Mouse Button for a quarter of a second while a separate Input Action for aiming the camera is active.

By combining these concepts, developers can quickly set up input systems ranging from simple to complex, and adjust these systems without having to change project code.

## Input Actions

Input Actions are the connection between the system and your project's code. You can create an Input Action by right-clicking in the **Context Browser**, expanding the **Input** option, and choosing **Input Action**. To trigger an Input Action, you must include it in an Input Mapping Context, and add that Input Mapping Context to the local player's **Enhanced Input Local Player Subsystem**.

![Image](https://dev.epicgames.com/community/api/documentation/image/566f88d1-64ca-4d52-8c98-1a2841ae249d)

To make your Pawn class respond to a triggered Input Action, you must bind it to the appropriate type of **Trigger Event** in SetupPlayerInputComponent. The following sample code overrides SetupPlayerInputComponent to bind two Input Actions, MyInputAction and MyOtherInputAction, to handler functions:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Make sure that we are using a UEnhancedInputComponent; if not, the project is not configured correctly.\n if (UEnhancedInputComponent* PlayerEnhancedInputComponent = Cast&lt;UEnhancedInputComponent&gt;(PlayerInputComponent))\n {\n    // There are ways to bind a UInputAction* to a handler function and multiple types of ETriggerEvent that may be of interest.\n\n    // This calls the handler function on the tick when MyInputAction starts, such as when pressing an action button.\n    if (MyInputAction)\n    {\n        PlayerEnhancedInputComponent-&gt;BindAction(MyInputAction, ETriggerEvent::Started, this, &amp;AMyPawn::MyInputHandlerFunction);\n    }\n",
  "lines_of_code": 17,
  "id": 231112,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzExMTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNToxNCswMDowMCJ9--84686c75e63b651f0d39cc8dc49ea1287fa44e72aa50ad183ba102990b29e460",
  "settings": {
    "is_hidden": false
  }
}
```

Binding Input Actions with the Enhanced Input Plugin replaces the built-in input system's Action and Axis bindings; if you are using the Enhanced Input Plugin, you should only bind Input Actions.
When binding Input Actions, you can choose between four different handler function signatures, as follows:

| Return Type | Parameters | Usage Notes |
| --- | --- | --- |
| void | `()` | Suitable for simple cases where you don't need any extra information from the Enhanced Input system. |
| void | `(const FInputActionValue& ActionValue)` | Provides access to the current value of the Input Action. |
| void | `(const FInputActionInstance& ActionInstance)` | Provides access to the current value of the Input Action, the type of trigger event, and relevant timers. |
| void | `(FInputActionValue ActionValue, float ElapsedTime, float TriggeredTime)` | Signature used when dynamically binding to a UFunction by its name; parameters are optional. |

Input Actions have built-in events that expose them to Blueprints Scripting; C++ developers do not have to create pass-through functions to give Blueprint Scripting developers access to Input Action events.
A typical handler function might take the following form:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void AMyPawn::MyFirstAction(const FInputActionValue&amp; Value)\n {\n    // Debug log output to confirm that the handler function is running.\n    UE_LOG(LogTemp, Warning, TEXT(&quot;%s called with Input Action Value %s (magnitude %f)&quot;), TEXT(__FUNCTION__), *Value.ToString(), Value.GetMagnitude());\n    // Use the GetType() function to determine Value&#39;s type, and the [] operator with an index between 0 and 2 to access its data.\n }",
  "lines_of_code": 6,
  "id": 231113,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzExMTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNToxNCswMDowMCJ9--3961526bed597c79c3cc26a096453e3134f223979114a01c891686fdf8d214e8",
  "settings": {
    "is_hidden": false
  }
}
```

For most use cases, using the `void (const FInputActionValue&)` signature is recommended.
Binding Input Actions to handler functions enables the Pawn to respond to them depending on the specific way that they are triggered.
The most common trigger types are likely to be Started for actions that happen once, immediately upon pressing a button, and Triggered for continuous actions that happen every frame while holding an input, but you can view the complete list at the API reference page for [ETriggerEvent](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/EnhancedInput/ETriggerEvent?application_version=5.8).

## Input Mapping Contexts

Input Mapping Contexts describe the rules for triggering one or more Input Actions. Its basic structure is a hierarchy with a list of Input Actions at the top level. Under the Input Action level is a list of user inputs that can trigger each Input Action, such as keys, buttons, and movement axes.

The bottom level contains a list of Input Triggers and Input Modifiers for each user input, which you can use to determine how an input's raw value is filtered or processed, and what restrictions it must meet in order to drive the Input Action at the top of its hierarchy.
Any input can have multiple Input Modifiers and Input Triggers. These will evaluate in order, using the output of each step as the input for the next.

To create an Input Mapping Context, right-click the **Context Browser**, expand the **Input** option, and choose **Input Mapping Context**.

![Image](https://dev.epicgames.com/community/api/documentation/image/b22e831d-cb78-4695-9702-e7e10fdcd1fe)

Populate your Input Mapping Context with all of the relevant Input Actions. For a simple project, you may be able to put all of your Input Actions into a single Input Mapping Context. More complex projects may work best with multiple Input Mapping Contexts, since a local player can have more than one active Input Mapping Context at a time.

As an example, a character who can swim, walk, and drive vehicles might have an Input Mapping Context for common actions that are always available and always mapped to the same user inputs, and separate Input Mapping Contexts for each mode of travel.
Developers could then place the vehicle-related Input Actions into a separate Input Mapping Context, which they can then add to the local player upon entering a vehicle, and remove from the local player upon exiting.

Doing this helps to reduce bugs by ensuring that inappropriate Input Actions cannot run (and don't waste CPU cycles), and by avoiding input collisions when a user input is used for different Input Actions by mutually-exclusive Input Mapping Contexts. See the sections on [Modifiers](https://dev.epicgames.com/documentation/unreal-engine/input-overview-in-unreal-engine?application_version=5.8#input-modifiers) and [Triggers](https://dev.epicgames.com/documentation/unreal-engine/input-overview-in-unreal-engine?application_version=5.8#input-triggers) for more details.

![Image](https://dev.epicgames.com/community/api/documentation/image/881216fe-7211-476c-be4f-382440b37439)

This Input Mapping Context shows an Input Action for running, which can be activated by multiple inputs, including a gamepad's left thumbstick deflection, combining both axes into a single input.
That input's raw value will go through a "dead zone" Input Modifier, and the resulting value will be sent to the "hold" Input Trigger to drive the "RunAction" Input Action.

![Image](https://dev.epicgames.com/community/api/documentation/image/3ce5b9dc-bafd-4003-b014-78b6592a6a86)

There are a large number of input bindings available in the dropdown list. To select your input binding more quickly, press the small button to the left of the dropdown, and then press the key or button you want to bind.

![Image](https://dev.epicgames.com/community/api/documentation/image/26e94e1d-f821-44f7-9c5b-0e4992d45e85)

This simple Input Mapping Context supports Input Actions for running and jumping.
Once you have populated an Input Mapping Context, you can add it to the Local Player associated with the Pawn's Player Controller . Do this by overriding the PawnClientRestart function and adding a code block like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Make sure that we have a valid PlayerController.\n if (APlayerController* PC = Cast&lt;APlayerController&gt;(GetController()))\n {\n    // Get the Enhanced Input Local Player Subsystem from the Local Player related to our Player Controller.\n    if (UEnhancedInputLocalPlayerSubsystem* Subsystem = ULocalPlayer::GetSubsystem&lt;UEnhancedInputLocalPlayerSubsystem&gt;(PC-&gt;GetLocalPlayer()))\n    {\n        // PawnClientRestart can run more than once in an Actor&#39;s lifetime, so start by clearing out any leftover mappings.\n        Subsystem-&gt;ClearAllMappings();\n\n        // Add each mapping context, along with their priority values. Higher values take priority over lower values.\n",
  "lines_of_code": 13,
  "id": 231114,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzExMTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozNToxNCswMDowMCJ9--76635ed2b4832e982f2be75262173d769fce361e2ded3699f582206f194dfac2",
  "settings": {
    "is_hidden": false
  }
}
```

With your Input Mapping Contexts added, your Pawn is able to respond to any Input Action events you bound in SetupPlayerInputComponent, or that Blueprint Scripting users have set up. If events occur during gameplay that warrant changing the set of available Input Mapping Contexts, you can use ClearAllMappings, AddMappingContext, and RemoveMappingContext to update the set of available commands dynamically.
Check the [IEnhancedInputSubsystemInterface](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/EnhancedInput/IEnhancedInputSubsystemInterface?application_version=5.8) API reference page for more information.

## Input Modifiers

Input Modifiers are pre-processors that alter the raw input values that Unreal Engine receives before sending them on to Input Triggers. The Enhanced Input Plugin ships with a variety of Input Modifiers to perform tasks like changing the order of axes, implementing "dead zones", converting axial input to world space, and several others.

Each input associated with an Input Action within an Input Mapping Context will go through a user-defined series of Input Modifiers before proceeding to the Input Trigger (or Input Triggers) for that input. Input Modifiers are applied in the order they are listed, and the output value from each Input Modifier becomes the input value for the next.
To see the complete list of Input Modifiers included with the Enhanced Input Plugin, check the [UInputModifier](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/EnhancedInput/UInputModifier?application_version=5.8) API reference page. If your project requires an Input Modifier that doesn't already exist, you can create your own UInputModifier class.

## Input Triggers

Input Triggers determine whether or not a user input, after passing through an optional list of Input Modifiers, should activate the corresponding Input Action within its Input Mapping Context. Most Input Triggers analyze the input itself, checking for minimum actuation values and validating patterns like short taps, prolonged holds, or the typical "press" or "release" events.

The one exception to this rule is the "Chorded Action" Input Trigger, which requires another Input Action to be triggered. By default, any user activity on an input will trigger on every tick.
To see the complete list of Input Triggers included with the Enhanced Input Plugin, check the list of UInputTrigger APIs on the [Enhanced Input API](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/EnhancedInput?application_version=5.8) reference page. If you need an Input Trigger that the Enhanced Input Plugin does not provide, you can create your own UInputTrigger class.
