# Sprint Movement Modifier

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/mover-02-sprint-movement-modifier

> Application Version: 5.8

With the Mover plugin, you can build **Movement Modifiers** that change an Actor’s movement independently of the active Movement Mode. Movement Modifiers are useful for temporary gameplay effects such as sprinting, slowing movement, or buffs that adjust movement behavior.

In this part of the tutorial series, you’ll finish implementing the Pawn’s Sprint action by creating a new Movement Modifier class that temporarily changes the maximum speed of the Pawn.

Using a standard Character Movement Component, you would directly modify its maximum speed property and manually restore the original value. Using a **Sprint Movement Modifier**, the modifier adjusts the maximum speed when it’s active and restores the original speed setting when the modifier ends. In the Pawn’s Blueprint, you’ll tell Mover to apply and remove the modifier.

This approach makes temporary movement effects easier to manage:

- Movement Modifiers apply their changes independently, so multiple modifiers that affect the same setting can coexist instead of overwriting each other.

- You can configure a modifier to restore original settings when it ends, so you don’t need to manually keep track of and reset these values.

## Create a Sprint Movement Modifier Struct

The Mover plugin defines a base struct named `FMovementModifierBase` in `MovementModifier.h`. This struct provides several functions that control how a Movement Modifier behaves. To create a new Movement Modifier, derive a new struct from FMovementModifierBase and implement the functions you need.

The Unreal Editor’s New C++ Class Wizard doesn’t include Mover classes in the Choose Parent Class list, so you’ll start by creating an empty class and manually edit the files in Visual Studio to make a struct that inherits from FMovementModifierBase.

### Create the Class

To create a new, empty class that will become your Sprint Movement Modifier, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class**.
2. Select **None** as the parent class.
3. Name it `SprintModifier`.
4. Select **Public** and click **Create Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a0861da9-32c1-4e60-9d80-78779fe782c8)
5. The new class files open in Visual Studio. Refresh the project when prompted.

### Edit the Header to Inherit from MovementModifier

To turn the class into a struct that inherits from MovementModifier, follow these steps:

1. In `SprintModifier.h`, include the Mover plugin’s `MovementModifier.h` file to access the base struct.
2. In the class declaration line, change class to struct and add `: public FMovementModifierBase` to make it inherit from the struct in `MovementModifier`.
3. Before the class declaration, add `USTRUCT(BlueprintType)` to tell the Unreal Header Tool this is a struct and expose it to Blueprints. Adding the `USTRUCT` macro turns the plain C++ struct into a reflected Unreal Engine type.
4. Because this type now uses Unreal Engine’s reflection system, add `SprintModifier.generated.h` as the last include in the file as required by Unreal Engine.
5. Inside the struct, before the public section, add `GENERATED_BODY()`.
6. In the class and constructor declaration lines, rename your struct to `FSprintModifier` so it matches Unreal Engine naming conventions for structs.
7. Delete the destructor in the public section.
8. Save your files and close VS. In Unreal Editor, refresh your Visual Studio project to generate the new files, and then open VS again.
9. Rebuild your solution.

Take some time to look at the definition of the `FMovementModifierBase` struct in the `MovementModifier.h` file. This struct definition shows the data and functions that your movement modifiers can use or override.

To finish setting up the header file with the overrides you need for sprinting, follow these steps:

1. Override the `OnStart`, `OnEnd`, and `Clone` functions.
2. Declare the two protected functions that you’ll call to apply or remove temporary movement settings: `void ApplyMovementSettings(UMoverComponent* MoverComp)` `void RevertMovementSettings(UMoverComponent* MoverComp)`
3. Declare a public `float` variable named `SprintMaxSpeed`. Add a `UPROPERTY` macro with `EditAnywhere`, `BlueprintReadWrite`, and a category named `“Movement Modifier”`. Set its default value to `1600`. You’ll use this property to customize sprint speed from the level editor.

The complete header file should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;MovementModifier.h&quot;\n#include &quot;SprintModifier.generated.h&quot;\n\nUSTRUCT(BlueprintType)\nstruct PARKOURGAME_API FSprintModifier : public FMovementModifierBase\n",
  "lines_of_code": 32,
  "id": 196455,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTY0NTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOCswMDowMCJ9--141af79596f2507bac1018f2dbc34881a96e9e69f3af22d8b5e9099624b8eb09",
  "settings": {
    "is_hidden": false
  }
}
```

### Implement the OnStart and OnEnd Functions

To start implementing `SprintModifier`, you’ll add logic to handle the Movement Modifier’s lifecycle. `OnStart()` should check for proper input and then apply sprint movement. OnEnd() can simply revert to original settings.

To set up `SprintModifier.cpp`, follow these steps:

1. In `SprintModifier.cpp`, delete the destructor.
2. In the class constructor, add the `F` prefix in front of `SprintModifier`.
3. Add the following include statements after the `SprintModifier.h` include:

To implement your OnStart function override, follow these steps:

1. In `SprintModifier.cpp`, add a function definition for `OnStart()`.
2. Inside the function, check that the Mover Component has valid stance settings that you can modify. Add an `if` statement with a condition that calls `FindSharedSettings_Mutable<t>` to get the component’s shared stance settings object and save it in a new `UStanceSettings` object pointer.
3. In the `if` statement, call `ApplyMovementSettings`, passing the `MoverComponent`.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you expand this project with additional stances like crouching, OnStart is where you can check that the player is in an acceptable stance before applying sprint settings. Use the SyncState passed to OnStart to check the Pawn’s current stance. You’ll learn more about working with stances and Movement Modes when implementing the Grappling Hook and Wall Running Movement Modes.",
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

To implement `OnEnd()`, follow these steps:

1. Add a function definition for `OnEnd()`.
2. In the function, call `RevertMovementSettings`, passing the `MoverComponent`.

`SprintModifier.cpp` should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;SprintModifier.h&quot;\n#include &quot;MoverComponent.h&quot;\n#include &quot;DefaultMovementSet/Settings/CommonLegacyMovementSettings.h&quot;\n#include &quot;DefaultMovementSet/Settings/StanceSettings.h&quot;\n#include &quot;Engine/Blueprint.h&quot;\n#include &quot;GameFramework/Pawn.h&quot;\n#include &quot;MoveLibrary/MovementUtils.h&quot;\n\n",
  "lines_of_code": 26,
  "id": 196460,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTY0NjAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOCswMDowMCJ9--a4474f052bff0a52f4dc82a9894ea16ab5c3906f4b65af66ebd72b1378d00899",
  "settings": {
    "is_hidden": false
  }
}
```

### Implement the Clone Function

When you queue (or apply) a Movement Modifier, Mover creates a new copy of the modifier which becomes the active modifier in the movement system. It uses the `Clone()` function to create that copy. Every custom Movement Modifier must implement `Clone()` so Mover can correctly copy the derived type.

Add a function definition for `Clone()` and add the following code:

1. Create a new `FSprintModifier` by copying the current one and store the pointer in `CopyPtr`.
2. Return the copy.

### Apply and Revert Sprint Movement Speed

To finish your code, define the `ApplyMovementSettings` and `RevertMovementSettings` functions.

In `ApplyMovementSettings()`, you’ll get the Common Legacy Movement Settings object from the Mover Component, and set its `MaxSpeed` to the `SprintMaxSpeed`.

Add a function definition for `ApplyMovementSettings()` and add the following code:

1. Add an `if` statement to check if the Mover Component’s legacy movement settings are valid. The condition should call `FindSharedSettings_Mutable` to get `MoverComp`’s Common Legacy Movement Settings and save it in a new `UCommonLegacyMovementSettings` pointer.
2. Inside the `if` statement, apply the `SprintMaxSpeed` to the `MaxSpeed` setting in `MovementSettings`.

`RevertMovementSettings()` should:

- Retrieve the original Mover Component with default values.
- Look up the original movement settings in the original component.
- Retrieve the current movement settings.
- Set the current `MaxSpeed` to the original `MaxSpeed`.

With this method, you’ll be able to change the original component’s max speed and the modifier’s max speed in the level editor without needing to compile the code.

To get the original Mover Component and its configuration, retrieve it from the owning Actor’s **Class Default Object (CDO)**. In Unreal Engine, the CDO stores the class’ default property values and the engine uses the CDO as a template when creating new instances. Use `UMovementUtils::GetOriginalComponentType<T>(OwningActor)` to get the component of type `T` from the Actor’s CDO.

Add a function definition for `RevertMovementSettings()` and add the following code:

1. Add an `if` statement that retrieves the original default Mover Component (the CDO) and checks that it’s valid. The condition should declare a new const `UMoverComponent` pointer and set it to the result of calling `UMovementUtils::GetOriginalComponentType<UMoverComponent>` on the owning Actor.
2. In the `if` statement, declare a new const `UCommonLegacyMovementSettings` pointer to store the Mover Component’s original settings. To retrieve those settings, call `FindSharedSettings` on `CDOMoverComp`.
3. Declare a `MovementSettings` pointer to capture the current, modified movement settings. It should be the same as `MovementSetting`’s declaration in `ApplyMovementSettings()`.
4. Declare an `if` statement that checks if the original and current movement settings are not null.
5. In the `if` statement, make the current `MovementSettings`’s `MaxSpeed` value equal to `OriginalMovementSettings`’ `MaxSpeed` value.
6. Build your project.

The final cpp should look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;SprintModifier.h&quot;\n#include &quot;MoverComponent.h&quot;\n#include &quot;DefaultMovementSet/Settings/CommonLegacyMovementSettings.h&quot;\n#include &quot;DefaultMovementSet/Settings/StanceSettings.h&quot;\n#include &quot;Engine/Blueprint.h&quot;\n#include &quot;GameFramework/Pawn.h&quot;\n#include &quot;MoveLibrary/MovementUtils.h&quot;\n\n",
  "lines_of_code": 57,
  "id": 196468,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTY0NjgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjozOCswMDowMCJ9--d1e8b7c60d47261c01af088739ebbc9a5675e7873d2982fd0d9c59b7e44c3572",
  "settings": {
    "is_hidden": false
  }
}
```

## Add Sprint to the Character’s Blueprint

Now that your sprint behavior is defined, you can wire it into the movement system so Unreal Engine applies the modifier in response to sprint input.

To apply the movement modifier when the Sprint action starts, follow these steps:

1. In Unreal Editor, open your Pawn’s Blueprint and go to the **Event Graph**.
2. In the **My Blueprint** panel, expand **EventGraph** and double-click **EnhancedInputAction IA\_Dash** to go to the area of the graph with input action events.
3. Above the **Capture Dashing Inputs** group, right-click in the empty area of the graph, search for `IA_Sprint`, and create a new **IA\_Sprint Enhanced Action Event** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/50784e22-84ab-4cd8-a32f-20bb60374095)
4. Click the arrow at the bottom of the node to see more options. When IA\_Sprint starts, you want to activate your Sprint Movement Modifier. So, from the **Started** exec pin, create a **Queue Movement Modifier** node. Unreal Engine automatically adds the Pawn’s **Mover Component** as the **Target**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c7c8f69-b44b-40f4-8255-e3b24061862d)
5. Set up a new variable for your SprintModifier struct: In the **My Blueprint** panel, in the **Variables** section, click **+** to add a new variable. Name it `MySprintModifier`. Change its type to **Sprint Modifier**. Drag it onto the **Queue Movement Modifier** node’s **Movement Modifier** pin.
6. The **Queue Movement Modifier** node returns a Movement Modifier Handle which is an identifier for that modifier. You’ll need to use it elsewhere in the graph, so set up a new variable to store this handle: Right-click the **Queue Movement Modifier** node’s **Return Value** pin and select **Promote to Variable**. In the **Variables** list, change the new **Movement Modifier Handle** variable’s name to `SprintModifierHandle`. ![Image](https://dev.epicgames.com/community/api/documentation/image/528479da-f7d1-4f33-8f73-56b3d1660441)

To remove the movement modifier when the Sprint action finishes, follow these steps:

1. From the Event node’s **Completed** pin, add a **Cancel Modifier from Handle** node. Pick the first node in the list, where the target is **Mover Component**. ![Image](https://dev.epicgames.com/community/api/documentation/image/7c692fa1-d323-4080-bf6c-97248ca3aa64)
2. Duplicate the **Extended Character Mover Component** (right-click > **Duplicate**) and set it as the **Target** of the **Cancel Modifier** node.
3. From the **Variables** list, drag **SprintModifierHandle** onto the **Modifier Handle** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/31f0e6d8-21ab-45dd-a04d-93334071849f)
4. Compile the Blueprint.

To confirm the correct default values in the struct, follow these steps:

1. In the **Variables** list, click **MySprintModifier**.
2. In the **Details** panel, expand the **Default Value** entry.
3. Ensure the **Sprint Max Speed** is set to **1600** and **Duration** is set to **-1.0**. A negative **Duration** value means the sprint effect is permanent until the action is stopped.
4. Save and compile the Blueprint.

## Test the Sprint Action

Now, when the player presses the Sprint key during gameplay:

1. **Queue Movement Modifier** adds your SprintModifier.
2. `OnStart()` runs and calls `ApplyMovementSettings()`.
3. `MaxSpeed` becomes 1600.

When they release the Sprint key during gameplay:

1. **Cancel Movement Modifier** removes that modifier.
2. `OnEnd()` runs and calls `RevertMovementSettings()`.
3. `MaxSpeed` returns to the original default value.

Try it out! Play your game and hold left **Shift** when running forward to make your character sprint.

[Video: V_zSzkFl](https://dev.epicgames.com/community/api/cms/videos/V_zSzkFl/embed.html)

## Next Up

You’ve learned how to use a Movement Modifier to change a setting in existing movement modes. Next, you’ll learn to add a new movement mode and implement the grappling hook action.

- [Related Document](en-us/unreal-engine/mover-03-grappling-hook-movement-mode.md)
