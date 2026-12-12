# Equip Your Character

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/coder-07-equip-your-character-with-cplusplus-tools

> Application Version: 5.8

## Before You Begin

Ensure you’ve completed the following objectives in the previous sections of [Code a First-Person Adventure Game](https://dev.epicgames.com/documentation/unreal-engine/code-a-firstperson-adventure-game-in-unreal-engine?application_version=5.8):

- Built a C++ first-person player character in [Create a Player Character With Input Actions](https://dev.epicgames.com/documentation/unreal-engine/coder-02-create-a-player-character-with-input-actions-in-cplusplus?application_version=5.8).
- Set up data-driven gameplay elements to manage item data in [Manage Items and Data](https://dev.epicgames.com/documentation/unreal-engine/coder-05-manage-item-and-data-in-an-unreal-engine-game?application_version=5.8).
- Created a pickup item and added it to your level in [Create a Respawning Pickup Item](https://dev.epicgames.com/documentation/unreal-engine/coder-06-create-a-respawning-pickup-item-in-unreal-engine?application_version=5.8).

### Create Reference Items With a New CreateItemCopy Function

Before you start creating a new equippable pickup item, you’ll first need to modify your **ItemDefinition** and **PickupBase** classes to support capturing a reference item from a wider variety of item types.

In the `InitializePickup()` function in your `PickupBase` class, you set a `ReferenceItem` of type `UItemDefinition`. This is too restrictive; setting a reference item this way won’t include the additional properties you’ll add to any new, specialized item classes derived from `UItemDefinition`.

To solve this, you’ll create a new virtual function in `ItemDefinition` that creates and returns a copy of that item. Because it’s a virtual function, you can override it in any classes that inherit from `UItemDefinition`. When `PickupBase` calls the function, the compiler determines the correct function to call based on the class it was called from.

Adding this function to the parent `ItemDefinition` class ensures it’s available if you decide to continue extending your project to include more item types that inherit from `UItemDefinition`.

To define a new `CreateItemCopy()` function for creating reference items, follow these steps:

1. Open `ItemDefinition.h`. In the `public` section, declare a new virtual const function named `CreateItemCopy()` that returns a `UItemDefinition` pointer. The function should take a `UObject` pointer named `Outer` so you can tell Unreal Engine what object owns the copy.
2. In `ItemDefinition.cpp`, add a function signature for the `CreateItemCopy()` function.
3. Inside the function, create a new `UItemDefinition` object pointer named `ItemCopy`, passing `Outer` as the owner. Inside,
4. Assign each field of `ItemCopy` to this class’s fields and then return `ItemCopy`:

Next, refactor your `InitializePickup()` function by removing the code that manually sets up `ReferenceItem` and replace that code with a `CreateItemCopy()` call.

To update `InitializePickup()` with your new `CreateItemCopy()` function, follow these steps:

1. Open `PickupBase.cpp` and go to `InitializePickup()`.
2. Delete these five lines that define and set `ReferenceItem`:
3. Set `ReferenceItem` by calling `TempItemDefinition->CreateItemCopy()` where the Other is `GetTransientPackage()`.

Save `PickupBase.cpp`. Your `InitializePickup()` function should now look like the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Initializes the pickup with values retrieved from the associated data table.\nvoid APickupBase::InitializePickup()\n{\n\t// Only initialize if the pickup has valid inputs \n\tconst FSoftObjectPath TablePath = PickupDataTable.ToSoftObjectPath();\n\tif (!TablePath.IsNull() &amp;&amp; !PickupItemID.IsNone())\n\t{\n\t\t/* Resolve the table soft reference into a usable data table.\n\t\t   Use the loaded table if available; otherwise load it now. */\n\t\tUDataTable* LoadedDataTable = PickupDataTable.IsValid()\n",
  "lines_of_code": 63,
  "id": 187194,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcxOTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--9f238f2955ba41e1bc1a2e3b586d6089c548a9811dcb6ec9c5834139c5423d54",
  "settings": {
    "is_hidden": false
  }
}
```

## Define Equippable Tool Data

In the previous section, you learned how to create interactable pickup objects in your level that are concrete representations of table data. In this section, you’ll learn how to build tools for your character to equip.

To set up a new equippable tool, you’ll create:

- `EquippableToolDefinition`: A Data Asset class derived from `ItemDefinition` that stores the tool’s data.
- `EquippableToolBase`: An Actor class to represent the tool in-game. It gives your character the animations, input mappings, and mesh so the character can hold and operate the tool.

To make your character able to pick up and equip tools, you’ll add:

- A place to store items.
- A way to know the type of each item in their inventory.
- A way to equip tools.

Remember, the `EquippableToolBase` actor represents the tool your character is holding and using, while the `PickupBase` actor represents the pickup item in your level. Your character has to collide with the pickup item before it can equip it, so you’ll also modify `PickupBase` to grant the item to the character after a successful collision.

Then, you’ll combine your new tool class with the pickups and Data Table you’ve already built to create a custom dart launcher and attach it to your character!

First, you’ll define your tool’s data in a new `ItemDefinition` class.

To create a new `EquippableToolDefinition` class, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class**. Go to **All Classes**, search for and select **ItemDefinition** as the parent class, and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d6a6977e-b879-45ea-8a10-7cd35efc3e50)
2. Name the class `EquippableToolDefinition` and click **Create Class**.
3. In Visual Studio, at the top of `EquippableToolDefinition.h`, ensure there's an include for `”ItemDefinition.h”`, then add the following forward declarations: `class UInputMappingContext`: Each equippable tool should hold a reference to an Input Mapping Context that you’ll apply to the character wielding that tool. `class AEquippableToolBase`: The Actor representing your tools in-game. You’ll create this in the next step.
4. In the `public` section, add a `TSubclassOf` property of type `AEquippableToolBase` named `ToolAsset`. Give this a `UPROPERTY()` macro with `EditDefaultsOnly` and `BlueprintReadOnly`. `TSubclassOf<AEquippableToolBase>` is a template wrapper around `UClass` that enables you to reference Blueprint subclasses of `AEquippableToolBase` while ensuring type safety. It’s useful in gameplay scenarios where you want to spawn different types of actors dynamically. You’ll use `ToolAsset` to dynamically spawn a tool actor when it gets equipped to your character.
5. Declare an override for the `CreateItemCopy()` function you declared in `UItemDefinition`. This override creates and returns a copy of the `UEquippableToolDefinition` class. Your complete `EquippableToolDefinition.h` file should look like the following:
6. In `EquippableToolDefinition.cpp`, add a function definition header for `CreateItemCopy()`.
7. Add an `if` statement to check if the Outer is null. If it is null and a fallback Outer is needed, copy the item with `GetTransientPackage()` as the Outer. `GetTransientPackage()` returns an engine-owned UPackage that is never saved to disk and lives for the lifetime of the editor or game session, so it's a good backup Outer for temporary UObjects.
8. Return a `DuplicateObject<T>(ExistingObject, Outer)` call to clone the equippable item definition asset and return the copy.
9. Save both `EquippableToolDefinition` class files. The code won't compile until you create `EquippableToolBase`.

## Set Up an Equippable Tool Actor

Next, start building your equippable tool Actor. This is the in-game representation that adds the tool’s animations, controls, and mesh to the character.

To create and set up a new base equippable tool Actor, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class**. Select **Actor** as the parent class and name the class **EquippableToolBase**.
2. Click **Create Class**. Unreal Engine automatically opens your new class’ files in VS.
3. At the top of `EquippableToolBase.h`, forward declare class `AAdventureCharacter`, `UInputAction`, and `UInputMappingContext`. The equippable tool needs to know what Character it's equipped to so it can bind tool-specific Input Actions to that Character.
4. In `EquippableToolBase.h`, add an `#include` for `EnhancedInputSubsystems.h`, `Animation/AnimBlueprint.h`, and `Components/SkeletalMeshComponent.h`.
5. In the class declaration’s `UCLASS` macro, add the `BlueprintType` and `Blueprintable` specifiers to expose this class to Blueprints.
6. In `EquippableToolBase.cpp`, add an `#include` for `AdventureCharacter.h`. and `InputMappingContext.h`.

### Declare Tool Animations

In `EquippableToolBase.h`, in the `public` section, add two `TObjectPtr` to `UAnimBlueprint` properties named `FirstPersonToolAnim` and `ThirdPersonToolAnim`. These are the first-person and third-person animations that the character uses when equipped with this tool.

Give these properties a `UPROPERTY()` macro with `EditAnywhere`and `BlueprintReadOnly`.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "public:\t\n\t// Sets default values for this actor&#39;s properties\n\tAEquippableToolBase();\n\n\t// --- New Code Start --- \n\t// First Person animations\n\tUPROPERTY(EditAnywhere, BlueprintReadOnly)\n\tTObjectPtr&lt;UAnimBlueprint&gt; FirstPersonToolAnim;\n\n\t// Third Person animations\n",
  "lines_of_code": 13,
  "id": 187203,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMDMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--74429046cd27648ffe53e141ed772c782c66d5317a5d3b93493b5c67895471e7",
  "settings": {
    "is_hidden": false
  }
}
```

### Create the Tool’s Mesh

To declare and set up a mesh component for equippable tools, follow these steps:

1. In `EquippableToolBase.h`, in the `public` section, add a `TObjectPtr` to a `USkeletalMeshComponent` named `ToolMeshComponent`. This is the tool’s skeletal mesh that the character sees when equipped. Give it a `UPROPERTY()` macro with `EditAnywhere` and `BlueprintReadOnly`.
2. In `EquippableToolBase.cpp`, modify the `AEquippableToolBase()` constructor function to create a default `USkeletalMeshComponent` and assign it to `ToolMeshComponent`. Then check if the `ToolMeshComponent` is not null to make sure your tool has a model when it's loaded.

### Declaring the Tool’s Owner

In `EquippableToolBase.h`, in the `public` section, create a `TObjectPtr` to an instance of your Character class named `OwningCharacter`. Give it a `UPROPERTY()` macro with `EditAnywhere` and `BlueprintReadOnly`.

This is the character this tool is currently equipped to.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// The character holding this tool\nUPROPERTY(EditAnywhere, BlueprintReadOnly)\nTObjectPtr&lt;AAdventureCharacter&gt; OwningCharacter;",
  "lines_of_code": 3,
  "id": 187206,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMDYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--5c6ab6d6026a94c07854642d2243e7f13ad32ee6b259703ac50904bdaa9e3160",
  "settings": {
    "is_hidden": false
  }
}
```

### Declare Input and a Use-Tool Function

Your tool comes with an Input Mapping Context and Input Action that it needs to give the character.

To set up the tool's controls, follow these steps:

1. To add the Input Mapping Context, in the `public` section, declare a `TObjectPtr` to a `UInputMappingContext` named `ToolMappingContext`. Give it a `UPROPERTY()` macro with `EditAnywhere` and `BlueprintReadOnly`.
2. Similar to when you implemented movement controls, you’ll add a function that implements a use-tool action and a new function that binds an input action to the function. In `EquippableToolBase.h`, in the `public` section, declare two virtual void functions named `Use()` and `BindInputAction()`. The `BindInputAction()` function takes a const `UInputAction` pointer and binds the given input action to the character’s `Use()` function. When you implemented character movement controls, you used the InputComponent’s `BindAction()` function that requires you to pass the exact name of the target function. You don’t know the full name of the function yet, so you need a custom `BindInputAction()` function that you can implement in each `EquippableToolBase` subclass to call `BindAction`, passing `[ToolChildClass]::Use`.
3. In `EquippableToolBase.cpp`, add function definition headers for the `Use()` and `BindInputAction()` functions. These won’t do anything in the parent class, so you can leave them blank for now. You’ll add logic to these when creating `EquippableToolBase` subclasses; for example, the `Use()` function should include tool-specific actions such as launching a projectile or opening a door.
4. Save your code and compile it from VS.

Your `EquippableToolBase.h` file should now look like the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;GameFramework/Actor.h&quot;\n#include &quot;EnhancedInputSubsystems.h&quot;     \n#include &quot;Animation/AnimBlueprint.h&quot;\n#include &quot;Components/SkeletalMeshComponent.h&quot;\n#include &quot;EquippableToolBase.generated.h&quot;\n",
  "lines_of_code": 61,
  "id": 187210,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--cdc2d816ad691007d39bbc2f952160d8652c9daca5fec792820cfd5f168f1109",
  "settings": {
    "is_hidden": false
  }
}
```

`EquippableToolBase.cpp` should now look like the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;EquippableToolBase.h&quot;\n#include &quot;InputMappingContext.h&quot;\n#include &quot;AdventureCharacter.h&quot;\n\n// Sets default values\nAEquippableToolBase::AEquippableToolBase()\n{\n \t// Set this actor to call Tick() every frame.  You can turn this off to improve performance if you don&#39;t need it.\n",
  "lines_of_code": 41,
  "id": 187211,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMTEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--8db7a23718e858386a7fe4df84d29301fc6139d9152e19b1403c6169e7fcad2f",
  "settings": {
    "is_hidden": false
  }
}
```

## Grant Items to a Character

You’ve defined tools your character can use, but they can't equip them yet. Next, you'll add an inventory system so the character can store and equip items when picking them up.

### Build an Inventory Component

Your character’s inventory should add functionality to the character but not exist in the game world, so you’ll use an **Actor Components** class to define an inventory that knows what items a character has, can swap tools, and can prevent the character from obtaining more than one of the same tool.

To create an inventory component for the character, follow these steps:

1. In Unreal Editor, go to **Tools > New C++ Class**. Select **Actor Component** as the parent class and name the class `InventoryComponent`. Click **Create Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/8969d824-8610-43bb-ae2e-b8121461d52d)
2. In VS, at the top of `InventoryComponent.h`, forward declare a `UEquippableToolDefinition`. This is the class you’ll be storing in your inventory.
3. In the `public` section, declare a new `TArray` of `UEquippableToolDefinition` pointers named `ToolInventory`. Give this the `UPROPERTY()` macro with `VisibleAnywhere`, `BlueprintReadOnly`, and `Category = "Tools"`. This inventory only stores tools, but you can expand this to include any type of item you want. A more generic implementation would store only `UItemDefinition` or `TSubclassOf<UItemDefinition>` values to build a more complex inventory with UI, icons, sound effects, cost, and other item properties.

Your complete `InventoryComponent.h` file should now look like the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;Components/ActorComponent.h&quot;\n#include &quot;InventoryComponent.generated.h&quot;\n\nclass UEquippableToolDefinition;\n\n",
  "lines_of_code": 33,
  "id": 187214,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--b21a5707c09f281e02e0b808a4ce2392b88348000d04f7e40f96760133db7dcd",
  "settings": {
    "is_hidden": false
  }
}
```

### Add Tool and Inventory Declarations to the Character

Now that you have a place to store your items, you’re ready to upgrade your character with logic that grants them items.

To add tool and inventory forward declarations and `#include` statements to your character class, follow these steps:

1. To start, at the top of your character’s `.h` file, forward declare the `UItemDefinition`, `AEquippableToolBase`, `UEquippableToolDefinition`, and `UInventoryComponent` classes.
2. At the top of your character's `.cpp` file, add an `#include` for `EquippableToolDefinition`, `InventoryComponent.h`, and `EquippableToolBase.h`.

### Create the Character’s Inventory Component

In the character’s `.h` file, in the `public` section, declare a `TObjectPtr` to a `UInventoryComponent` named `InventoryComponent`. Give it a `UPROPERTY()` macro with `VisibleAnywhere` and `Category = "Inventory"`.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Inventory Component\nUPROPERTY(VisibleAnywhere, Category = &quot;Inventory&quot;)\nTObjectPtr&lt;UInventoryComponent&gt; InventoryComponent;",
  "lines_of_code": 3,
  "id": 187217,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--c7f12e660a657c915f1cac4035380ea16c0c08cc8527c77537e2a64b1a2d1d16",
  "settings": {
    "is_hidden": false
  }
}
```

In your character’s `.cpp` file, in the constructor function, after you create the Mesh Component subobject, create a default `UInventoryComponent` subobject named `InventoryComponent`. This ensures your inventory is set up properly when the Character spawns.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Sets default values\nAAdventureCharacter::AAdventureCharacter()\n{\n\t// Set this character to call Tick() every frame.  You can turn this off to improve performance if you don&#39;t need it\n\tPrimaryActorTick.bCanEverTick = true;\n\n\t// COMPONENT CREATION\n\t\t// Create a first-person camera component\n\t\tFirstPersonCameraComponent = CreateDefaultSubobject&lt;UCameraComponent&gt;(TEXT(&quot;FirstPersonCamera&quot;));\n\t\tcheck(FirstPersonCameraComponent != nullptr);\n",
  "lines_of_code": 19,
  "id": 187218,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--f838bda9e823aaf6fc4a01ad095ab3a7ab0264d623c225f5155c026a6a8acbbb",
  "settings": {
    "is_hidden": false
  }
}
```

### Check Existing Inventory

Before you attach the tool, check if the player already has the tool so you don’t equip it multiple times.

To check if the tool is already owned, follow these steps:

1. In the character’s `.h` file, in the `public` section, declare a function named `IsToolAlreadyOwned()` that takes a `UEquippableToolDefinition` pointer and returns true if that tool already exists in the player’s inventory.
2. In your character’s `.cpp` file `AdventureCharacter.cpp`, implement the `IsToolAlreadyOwned()` function. Inside, in a `for` loop, get each tool in the character’s inventory by accessing the `InventoryComponent->ToolInventory` array.
3. In an `if` statement, check if the `ToolDefinition->ID` from the tool passed to this function matches the `InventoryItem->ID`. If so, `return true` since the character already owns this tool. Otherwise, after the `for` loop, `return false` because `ToolDefinition` didn’t match any existing inventory items and is therefore a new item.

### Attach a Tool

To create and call `AttachTool()` to attach a new tool to the character, follow these steps:

1. In your character’s `.h` file, in the `public` section, declare a function named `AttachTool()` that takes a `UEquippableToolDefinition` pointer. This function attempts to equip the tool within the `ToolDefinition` to the player.
2. In the `protected` section, declare a `TObjectPtr` to an `AEquippableToolBase` named `EquippedTool`. Give it `VisibleAnywhere`, `BlueprintReadOnly`, and `Category = Tools UPROPERTY()` specifiers.
3. In your character’s `.cpp` file, implement `AttachTool()`. First, in an `if` statement, check if the Character already has the tool by calling `IsToolAlreadyOwned()`.

#### Spawn a Tool Actor

The `AEquippableToolBase` tool stored inside `ToolDefinition` is an Actor, so it may not be loaded when `AttachTool()` is called. To handle this, you’re going to spawn a new instance of the tool using the `SpawnActor()` function.

`SpawnActor()` is part of the **UWorld** object, which is the core object that represents the map and the actors in it. Access it by calling the `GetWorld()` function from any Actor.

In the `if` statement inside `AttachTool`, declare a new `AEquippableToolBase` pointer named **ToolToEquip**. Set this equal to the result of calling `GetWorld()->SpawnActor()`, passing the `ToolDefinition->ToolAsset` as the Actor to spawn and`this->GetActorTransform()` as the location to spawn it.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Only equip this tool if it isn&#39;t already owned\nif (!IsToolAlreadyOwned(ToolDefinition))\n{\n\t// Spawn a new instance of the tool to equip\n\tAEquippableToolBase* ToolToEquip = GetWorld()-&gt;SpawnActor&lt;AEquippableToolBase&gt;(ToolDefinition-&gt;ToolAsset, this-&gt;GetActorTransform());\n}",
  "lines_of_code": 6,
  "id": 187225,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMjUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--d993cd6435377869c8d99d7f9900de9eda99a3b26c7020d6ee082974910dadef",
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
      "content": "When you pass <code class=\"inline-code\">ToolDefinition-&gt;ToolAsset</code> to <code class=\"inline-code\">SpawnActor</code>, UE knows to look at <code class=\"inline-code\">ToolAsset</code>’s class type and spawn that type of Actor. (<code class=\"inline-code\">ToolAsset</code> is the <code class=\"inline-code\">EquippableToolBase</code> Actor associated with that <code class=\"inline-code\">ToolDefinition</code>.)",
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

#### Attach an Item to the Character

To attach the spawned tool actor to your character, follow these steps:

1. In `AttachTool`, after the `ToolToEquip` declaration, declare a new `FAttachementTransformRules` named `AttachementRules`. `FAttachementTransformRules` is a struct that defines how to handle location, rotation, and scale when attaching. It takes `EAttachmentRules` and a bool `InWeldSimulatedBodies` at the end to tell UE if physics is involved. When true, UE welds both bodies together so they can interact as one when moving around. Some popular attachment rules include `KeepRelative` (maintain relative transform to parent), `KeepWorld` (maintain world transform), and `SnapToTarget` (snap to parent's transform).
2. In your `AttachmentRules` definition, add `EAttachmentRule::SnapToTarget` and `true`.
3. Call `ToolToEquip->AttachToActor()` to attach the tool to the character, followed by `ToolToEquip->AttachToComponent()` to attach the tool to the right-hand socket of the first-person mesh component. `AttachToActor` attaches an Actor to a target parent Actor, and `AttachToComponent` attaches an Actor’s root component to the target component. They have the following syntax: `MyActor->AttachToActor(ParentActor, AttachmentRules, OptionalSocketName)`

#### Add the Item’s Animations to the Character

After attaching `ToolToEquip`, set the animations on the first and third-person meshes using `SetAnimInstanceClass()`, passing the tool’s first-person and third-person animations.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "\t\t// Attach the tool to this character, and then the right hand of their first-person mesh\n\t\tToolToEquip-&gt;AttachToActor(this, AttachmentRules);\n\t\tToolToEquip-&gt;AttachToComponent(FirstPersonMeshComponent, AttachmentRules, FName(TEXT(&quot;HandGrip_R&quot;)));\n\n\t\t// --- New Code Start ---\n\t\t// Set the animations on the character&#39;s meshes.\n\t\tFirstPersonMeshComponent-&gt;SetAnimInstanceClass(ToolToEquip-&gt;FirstPersonToolAnim-&gt;GeneratedClass);\n\t\tGetMesh()-&gt;SetAnimInstanceClass(ToolToEquip-&gt;ThirdPersonToolAnim-&gt;GeneratedClass);\n\t\t// --- New Code End ---",
  "lines_of_code": 9,
  "id": 187229,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMjksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--8ca2d67ede931df492c4461c048caabec77ab26cefaae4903ee15d4ffca921e0",
  "settings": {
    "is_hidden": false
  }
}
```

`SetAnimInstanceClass` dynamically changes the animation Blueprint at runtime for a skeletal mesh and is commonly used when equipping items and weapons with different sets of animations. `GeneratedClass` gets the actual `AnimInstance` class generated from the Blueprint.

#### Add the Item to Inventory

To make the tool belong to the character, follow these steps:

1. After setting the new animations, add the tool to the character’s inventory using `ToolInventory.Add()`.
2. Now that the tool is attached, set the `ToolToEquip->OwningCharacter` to this character.
3. You’ve finished attaching the new tool to the character, so set the `EquippedTool` to `ToolToEquip`.

#### Add an Item’s Controls to the Character

To add the tool’s **Input Action** and **Input Mapping Context** to the character, follow these steps:

1. In your character's .h file, in the `protected` section, declare a `TObjectPtr` to a `UInputAction` named `UseAction`. This is the “use tool” input action that you’ll bind to the tool’s `Use()` function.
2. You’ll implement the input action similar to how you set up `AAdventureCharacter::BeginPlay()` in the **Bind the Input Mapping to the Character** section of [Configure Character Movement](https://dev.epicgames.com/documentation/unreal-engine/coder-03-configure-character-movement-with-cplusplus-in-unreal-engine?application_version=5.8): getting the `PlayerController`, then the enhanced input local subsystem, using `if` statements to check for null pointers as you go. Add this code after `EquippedTool = ToolToEquip;`: This time, when you add the tool’s Input Mapping Context to the player subsystem, set the priority to `1`. The priority of the player’s main mapping context (`FirstPersonContext`) is lower (`0`), so when both mapping contexts have the same key binding, the input binding in `ToolToEquip->ToolMappingContext` takes priority over `FirstPersonContext`.
3. After adding the mapping context and between the two new `if` statements, call `ToolToEquip->BindInputAction()`, passing the `UseAction` to bind the character’s input action to the tool’s `Use()` function.

Your complete `AttachTool()` function should look like the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void AAdventureCharacter::AttachTool(UEquippableToolDefinition* ToolDefinition)\n{\n\t// Only equip this tool if it isn&#39;t already owned\n\tif (!IsToolAlreadyOwned(ToolDefinition))\n\t{\n\t\t// Spawn a new instance of the tool to equip\n\t\tAEquippableToolBase* ToolToEquip = GetWorld()-&gt;SpawnActor&lt;AEquippableToolBase&gt;(ToolDefinition-&gt;ToolAsset, this-&gt;GetActorTransform());\n\n\t\t// Attach the tool to the First Person Character\n\t\tFAttachmentTransformRules AttachmentRules(EAttachmentRule::SnapToTarget, true);\n",
  "lines_of_code": 37,
  "id": 187236,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyMzYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--705637bde0027cc5306ce408f6b78edae0d25dccc8295ae51f00467accda4f94",
  "settings": {
    "is_hidden": false
  }
}
```

### Support Different Item Types with GiveItem()

You’ve got a way to attach tools, but because pickups and their item definitions can contain more than just tools, you need a way to know what kind of item your character is interacting with before calling `AttachTool()`.

You'll create a `GiveItem()` function to perform different actions based on the type of `ItemDefinition` passed in. You declared different types of items with the `EItemType enum` in `ItemData.h` and you can use that data now to differentiate between different item definitions.

To create a function that gives an item to the player based on its type, follow these steps:

1. In `AdventureCharacter.h`, in the `public` section, declare a function named `GiveItem()` that takes a `UItemDefinition()` pointer. Other classes call this function when attempting to give an item to the player.
2. In `AdventureCharacter.cpp`, add a function definition header for `GiveItem()`. In the function, start by declaring a `switch` statement that cases based on the `ItemType` of the item passed to this function.
3. Inside the switch statement, declare cases for `EItemType::Tool`, `EItemType::Consumable`, and a default case. In this tutorial, you’re only implementing the Tool-type item, so in the `Consumable` and `default` cases, log the type of item and break out of the switch case.
4. Inside the `Tool` case, cast the `ItemDefinition` to a `UEquippableToolDefinition` pointer named `ToolDefinition`.
5. Ensure the cast succeeded by checking if `ToolDefinition` is `null`. If it isn’t `null`, call `AttachTool()` to attach the tool to the character. Otherwise, `print` the error and `break`.

Your complete `GiveItem()` function should look like the following:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "void AAdventureCharacter::GiveItem(UItemDefinition* ItemDefinition)\n{\n\t// Case based on the type of the item\n\tswitch (ItemDefinition-&gt;ItemType)\n\t{\n\tcase EItemType::Tool:\n\t{\n\t\t// If the item is a tool, attempt to cast and attach it to the character\n\n\t\tUEquippableToolDefinition* ToolDefinition = Cast&lt;UEquippableToolDefinition&gt;(ItemDefinition);\n",
  "lines_of_code": 29,
  "id": 187241,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNDEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--d00d815e8f86fe615feef9e28e192d3f872642425434d1a3b5f9cdbdfb94aa75",
  "settings": {
    "is_hidden": false
  }
}
```

Last, you need an in-game trigger to set your item-granting logic in motion. When a character collides with a pickup, the pickup should call the character’s `GiveItem()` function to grant the pickup’s `ReferenceItem` to the character.

To call `GiveItem()` after a collision with the tool pickup, follow these steps:

1. In `PickupBase.cpp`, in `OnSphereBeginOverlap()`, after checking if the Character is valid, call `Character->GiveItem(ReferenceItem)` to grant the item to your character.

Now that you’ve set up your tool data and actor, you can use these to build a real tool for your character to equip in-game!

## Implement a Dart Launcher

For your first equippable tool, you’ll create a dart launcher that can launch projectiles. In this section, you’ll start by creating the tool for your character to hold and use. In the next section of this tutorial, you’ll implement projectile logic.

### Set up a New DartLauncher Class

To derive a new dart launcher class from `EquippableToolBase`, follow these steps:

1. In the Unreal Editor, go to **Tools > New C++ Class**.
2. Go to All Classes, search for **EquippableToolBase**, and select it as the parent class.
3. Name the class `DartLauncher`. Create a new folder named `Tools` in your project's `Public` folder to store the code for your tools. Click **Create Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a382dd08-ded9-463f-b6f2-91bbb7d5800f)
4. In Visual Studio, at the top of `DartLauncher.h`: Add the `BlueprintType` and `Blueprintable` specifiers to the `UCLASS()` macro. Add a `public` section, and declare overrides for both the `Use()` and `BindInputAction()` functions from `AEquippableToolBase`. Your complete `DartLauncher.h` class should look like the following:
5. In `DartLauncher.cpp`, at the top of the file, add an include statement for `”AdventureCharacter.h”`. You’ll need this in the `BindInputAction()` function.

Next, you'll start adding new logic to the dart launcher.

### Implement Tool Controls

Now that you’re working in a specific tool and know what function you’re binding, you can implement `BindInputAction()`.

To bind the tool's Use function, follow these steps:

1. In `DartLauncher.cpp`, add a function definition header for the `Use()` function.
2. Inside `Use()`, add a debug message that notifies when the player triggers the function.
3. Add a function definition header for `BindInputAction()`. Inside the function, in an `if` statement, get the player controller for the `OwningCharacter` by using `GetController()`, and then cast it to `APlayerController`. This is similar to how you added a mapping context in the `AAdventureCharacter::BeginPlay()` function.
4. Bind the `Use` function similar to how you bound your movement actions in the **Binding Movement Actions** section of [Configure Character Movement](https://dev.epicgames.com/documentation/unreal-engine/coder-03-configure-character-movement-with-cplusplus-in-unreal-engine?application_version=5.8): In another `if` statement, declare a new `UEnhancedInputComponent` pointer named `EnhancedInputComponent`. Set this equal to the result of calling `Cast()` on the `PlayerInputComponent` passed to this function while casting it to `UEnhancedInputComponent`.
5. Use `BindAction` to bind the `ADartLauncher::Use` action to the `InputToBind` action that’s passed to this function using `BindAction()`. This binds the InputAction to `Use();` so that when the given action happens, `Use()` is called.
6. Save your code and compile it.

Your `BindInputAction()` function and your complete `DartLauncher.cpp` class should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n\n#include &quot;Tools/DartLauncher.h&quot;\n#include &quot;AdventureCharacter.h&quot;\n\n\nvoid ADartLauncher::Use()\n{\n\tGEngine-&gt;AddOnScreenDebugMessage(-1, 5.0f, FColor::Yellow, TEXT(&quot;Using the dart launcher!&quot;));\n",
  "lines_of_code": 25,
  "id": 187249,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNDksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--c900e4f8fe80cc8c89a2e4d30e631c2b98105390797c35bbf6a06c4cdea73644",
  "settings": {
    "is_hidden": false
  }
}
```

### Adapt an Animation Blueprint For Your Character

The first-person template includes a sample Animation Blueprint for weapon-type items, but you’ll need to make a few changes to the Blueprint so it can work with your dart launcher.

To add a tool-holding Animation Blueprint to your character, take the following steps:

1. In the **Content Browser**, go to the **Content > Variant\_Shooter > Anim** folder, right-click the `ABP_FP_Pistol` Animation Blueprint, and select **Duplicate**.
2. Name this copy **ABP\_FP\_DartLauncher**, drag it into the **Content > FirstPerson > Anims** folder, and select **Move Here**. ![Image](https://dev.epicgames.com/community/api/documentation/image/3b34b551-b263-4eca-a037-fcda28233279)
3. Open the new Animation Blueprint.
4. Near the top of the Event Graph, zoom in to the group of nodes that begins with an **Event Blueprint Begin Play** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/344b3a2c-9fb5-4683-adff-12ae68450f5b) This Blueprint gets **First Person Mesh** and **First Person Camera** variables from `BP_FPShooter`, so you’ll change this to use your Character Blueprint instead (this tutorial uses `BP_AdventureCharacter`).
5. Click each of these nodes and press **Delete**: **Cast To BP\_FPShooter** **First Person Mesh** variable getter **First Person Camera** variable getter
6. Right-click on the **Event Graph**, then search for and select a **Cast To BP\_AdventureCharacter** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/0f2cd1cd-50b6-4115-a313-060d5fc7249b)
7. Connect the execution pins from **Event Blueprint Begin Play** to the new node, and then to the **Set First Person Mesh** node.
8. Connect the **Try Get Pawn Owner** node’s **Return Value** pin to the **Cast To** node’s **Object** pin. ![Image](https://dev.epicgames.com/community/api/documentation/image/05b3146c-e7e6-4400-a1f3-710484191122)
9. To create a new node off of **Cast To BP\_AdventureCharacter**, click the **As BP My Adventure Character** pin and drag to an empty spot in the graph. ![Image](https://dev.epicgames.com/community/api/documentation/image/1ee148bd-230d-404f-999a-ed2261618046)
10. Search for and **Get Mesh** and select it under **Variables > Character**. Connect the new node’s **Mesh** pin to the **Set First Person Mesh** node.
11. For the camera, drag another node from the **As BP My First Person Character** pin, and search for and select **Get Component by Class**.
12. On the new node, set the **Component Class** to **Camera Component**. Then, connect the **Return Value** pin to the **Set First Person Camera** node. ![Image](https://dev.epicgames.com/community/api/documentation/image/e1b89809-8861-4143-9699-44aa38582b6b)
13. Save your `ABP_FP_DartLauncher` Blueprint and compile it.

### Define Dart Launcher Controls

Your dart launcher needs an input action and input mapping context so the character can shoot projectiles from the tool.

To create player controls for your dart launcher tool, follow these steps:

1. In the **Content Browser**, go to the **Input > Actions** folder.
2. Create and set up a “use tool” Input Action: Click **Add**, go to **Input**, and select **Input Action**. Name it **IA\_UseTool**. ![Image](https://dev.epicgames.com/community/api/documentation/image/d3f1673d-96c3-4459-97e2-5bd56c21855a) Double-click **IA\_UseTool** to open it. In its **Details** panel, ensure its **Value Type** is **Digital (bool)**. Next to **Triggers**, click the **plus** button (**+**), then select **Pressed** from the list of triggers. ![Image](https://dev.epicgames.com/community/api/documentation/image/e8a18dc8-80a1-4e06-b5bf-0139c21fe9b4) Save and close the Input Action.
3. Back in the **Content Browser**, go to the **Input** **folder**.
4. Create and set up a new Input Mapping Context that maps the left mouse button and gamepad right trigger to the dart launcher's Use action: Create a new **Input Mapping Context** named **IMC\_DartLauncher**. ![Image](https://dev.epicgames.com/community/api/documentation/image/f26eb843-af14-48b3-86ce-2e79ed0ba862) Open **IMC\_DartLauncher**. Click the plus button next to **Mappings**. In the dropdown list, select `IA_UseTool`. Click the arrow to expand the mapping. Click the keyboard button, then press your left mouse button to bind that button to `IA_UseTool`. Next to **IA\_UseTool**, click **+** to add another binding. In the dropdown list, expand **Gamepad** and select **Gamepad Right Trigger Axis**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6e6e89d2-39c4-4863-a85e-6232fccf8005) Save and close the Input Mapping Context.

### Assign the Use Input Action

To assign `IA_UseTool` to the character's **Use Action** variable, follow these steps:

1. Open your character's Blueprint.
2. In the **Details** panel, in the **Input** section, set **Use Action** to `IA_UseTool`. ![Image](https://dev.epicgames.com/community/api/documentation/image/2e72834e-5f6f-4370-97aa-b6dba51e2aa7)
3. Compile and save your Blueprint.

### Create the DartLauncher Blueprint

Now you can bring everything together in a new DartLauncher Blueprint.

To create the Dart Launcher Blueprint from the DartLauncher class, follow these steps:

1. In the **Content Browser**, go to your **C++ Classes** > ***ProjectName***> **Public** > **Tools**folder, right-click your **DartLauncher**class, and create a new Blueprint class.
2. Name it `BP_DartLauncher`. Right-click your **FirstPerson** > **Blueprints**folder to create a new folder named `Tools` to store your equippable items, then finish creating the Blueprint.
3. In the Blueprint's **Details** panel, set the following default properties: Set **First Person Tool Anim** to `ABP_FP_DartLauncher`. Set **Third Person Tool Anim** to `ABP_TP_Pistol`. Set **Tool Mapping Context** to `IMC_DartLauncher`. Leave **Owning Character** empty. ![Image](https://dev.epicgames.com/community/api/documentation/image/b93e6091-9187-4317-8348-3c9fcbfc5524)
4. In the **Components** tab, click the **Tool Mesh Component**. In the **Details** panel, set the **Skeletal Mesh Asset** to `SKM_Pistol`. ![Image](https://dev.epicgames.com/community/api/documentation/image/284b7245-cf53-4a82-ab73-ac820899cfec)
5. In the **Rendering** section, expand **Advanced** and set the **First Person Primitive Type** to **First Person** so the dart launcher is also part of the first-person rendering pass like your character's mesh.

### Create the Dart Launcher Data Asset

To create a Data Asset to store this Blueprint’s data, follow these steps:

1. In the **Content Browser**, in the **FirstPerson > Data** folder, create a new Data Asset and pick **Equippable Tool Definition** as the Data Asset instance. Name this asset `DA_DartLauncher`.
2. Inside `DA_DartLauncher`, in the **Details** panel, set the following properties: Set **Tool Asset** to `BP_DartLauncher`. Set **ID** to **tool\_001**. Set **Item Type** to **Tool**. Set **World Mesh** to `SM_Pistol`. ![Image](https://dev.epicgames.com/community/api/documentation/image/5e2c2a1e-1a0c-4e21-a9bd-f45485387c2a)
3. Enter a **Name** and **Description**.
4. Save your Data Asset.

### Create a Data Table for Tools

Although this tool could go in your `DT_PickupData` table, it’s helpful to organize your tables to track specific things. For example, you could have different tables for items that specific classes can equip, or tables of items that different enemies drop when defeated. In this tutorial, you’ll have a table for consumables and a table for tools.

To create a new Data Table to track your tool items, follow these steps:

1. In the **Content Browser**, go to the **FirstPerson > Data** folder, and create a new **Data** **Table**.
2. Select **ItemData** as the row structure.
3. Name the table `DT_ToolData`, then open it. ![Image](https://dev.epicgames.com/community/api/documentation/image/d7c59d89-51f7-456e-9c6c-633255120a75)
4. Inside `DT_ToolData`, click **Add** to create a new row for your dart launcher.
5. With the new row selected, set the following fields: Change the **Row Name** and **ID** to `tool_001`. Set **Item Type** to **Tool**. Enter the same **Name** and **Description** you set in the Data Asset. Set **Item Base** to the `DA_DartLauncher`. ![Image](https://dev.epicgames.com/community/api/documentation/image/c3966500-e337-4da3-9f4b-e0e522fcca23)
6. Save and close the Data Table.

## Test a Dart Launcher Pickup In Game

You’ve modified your pickup class to grant an item to the user, created an equippable item class that gives the player a new mesh, animations, and controls, and set up an equippable dart launcher tool.

It’s time to bring it all together and create the in-game pickup that triggers all the equippable item logic you’ve set up in this part of the tutorial. `PickupBase` handles picking up an object, and `EquippableToolBase` handles giving an item to the player.

In the **Content Browser**, go to **Content > FirstPerson > Blueprints** and drag a new `BP_PickupBase` into the level. Set the **Pickup Item ID** to `tool_001`and the **Pickup Data Table** to `DT_ToolData`.

![Image](https://dev.epicgames.com/community/api/documentation/image/54773534-781e-4db6-8efd-7233a39c2dd5)

Click **Play** to test out your game. When the game begins, your pickup should initialize to the dart launcher. When you run over your pickup, your character should start holding the tool!

![Image](https://dev.epicgames.com/community/api/documentation/image/601bd269-9142-4853-b4b5-1ea9276fbcaa)

## Next Up

In the final section, you’ll implement projectile physics in your dart launcher and make it launch foam darts!

- [Related Document](en-us/unreal-engine/coder-08-implement-a-projectile-in-unreal-engine.md)

## Complete Code

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "PickupBase.cpp",
  "code_preview": "// ok so just remember that ItemDataRow is the table row while TempItemDefinition is the Data Asset\n\n// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;PickupBase.h&quot;\n#include &quot;ItemDefinition.h&quot;\n#include &quot;Data/ItemData.h&quot; \n\n// Sets default values\nAPickupBase::APickupBase()\n",
  "lines_of_code": 179,
  "id": 187267,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNjcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--302b35a6a6e189553db736676b96ceec9c1904033c911448726d551c883120c4",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "ItemDefinition.h",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;Engine/DataAsset.h&quot;\n#include &quot;Data/ItemData.h&quot;\n#include &quot;ItemDefinition.generated.h&quot;\n\n// Defines an item definition built from data table data.\n",
  "lines_of_code": 32,
  "id": 187250,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--f76f1f063330001e092178aa241e3acbf43663465f0035ade913eef0d8f0ca6e",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "EquippableToolDefinition.h",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;ItemDefinition.h&quot;\n#include &quot;EquippableToolDefinition.generated.h&quot;\n\nclass AEquippableToolBase;\nclass UInputMappingContext;\n",
  "lines_of_code": 25,
  "id": 187251,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--60325763103fb6c797cfe33f8235ef1acbfc83490728e52dab7baa5c5e05ef16",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "EquippableToolDefinition.cpp",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#include &quot;EquippableToolDefinition.h&quot;\n\nUEquippableToolDefinition* UEquippableToolDefinition::CreateItemCopy(UObject* Outer) const\n{\n\t// If we need an Outer, use GetTransientPackage\n\tif (!Outer)\n\t{\n\t\tOuter = GetTransientPackage();\n",
  "lines_of_code": 15,
  "id": 187252,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--2cb713afe14a89d19f8dcc03054da02bac7ee10fc64dd59a12aa4ef0079e64bd",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "InventoryComponent.h",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;Components/ActorComponent.h&quot;\n#include &quot;InventoryComponent.generated.h&quot;\n\nclass UEquippableToolDefinition;\n\n",
  "lines_of_code": 33,
  "id": 187253,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--f4d0f3bc65345484f089b88924f9091de3c3aa2c5ed4753a081e94dcd74e8927",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "N",
  "snippet_type": "cpp_programming",
  "title": "DartLauncher.h",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;EquippableToolBase.h&quot;\n#include &quot;DartLauncher.generated.h&quot;\n\n\nUCLASS()\n",
  "lines_of_code": 21,
  "id": 187254,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--8dbc88464a3f72a1b370dcb396c6853f18b42b8c7cd25bd02810a6db00fca07e",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "DartLauncher.cpp",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n\n#include &quot;Tools/DartLauncher.h&quot;\n#include &quot;AdventureCharacter.h&quot;\n\n\nvoid ADartLauncher::Use()\n{\n\tGEngine-&gt;AddOnScreenDebugMessage(-1, 5.0f, FColor::Yellow, TEXT(&quot;Using the dart launcher!&quot;));\n",
  "lines_of_code": 25,
  "id": 187255,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--e9ea0db2a871c8ccef63bf7c347f708ee2ebb59bdf9ac39dbf9b183395aafc38",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "EquippableToolBase.h",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;GameFramework/Actor.h&quot;\n#include &quot;EnhancedInputSubsystems.h&quot;      // CHAT GPT SAID NOT NEEDED?\n#include &quot;Animation/AnimBlueprint.h&quot;\n#include &quot;Components/SkeletalMeshComponent.h&quot;\n#include &quot;EquippableToolBase.generated.h&quot;\n",
  "lines_of_code": 61,
  "id": 187256,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--d3ef51b56f0554acca2d5162c325e99c84a844b158f8f94c51a557a2e58a9247",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "EquippableToolBase.cpp",
  "code_preview": "\n// Copyright Epic Games, Inc. All Rights Reserved.\n\n\n#include &quot;EquippableToolBase.h&quot;\n#include &quot;InputMappingContext.h&quot;\n#include &quot;AdventureCharacter.h&quot;\n\n// Sets default values\nAEquippableToolBase::AEquippableToolBase()\n",
  "lines_of_code": 44,
  "id": 187257,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--da676feef56104f591b7d285a3848154a5017a98233b2e8bd6e8a43d5f485117",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "AdventureCharacter.h",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n#pragma once\n\n#include &quot;CoreMinimal.h&quot;\n#include &quot;Camera/CameraComponent.h&quot;\n#include &quot;GameFramework/Character.h&quot;\n#include &quot;EnhancedInputComponent.h&quot;\n#include &quot;EnhancedInputSubsystems.h&quot; \n#include &quot;InputActionValue.h&quot;\n",
  "lines_of_code": 113,
  "id": 187258,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--e28b6ea62020aebb0d9877f74d8dc06f1c25e17a47c3e027e7a0928a5ece7681",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "AdventureCharacter.cpp",
  "code_preview": "// Copyright Epic Games, Inc. All Rights Reserved.\n\n\n#include &quot;AdventureCharacter.h&quot;\n#include &quot;InventoryComponent.h&quot;\n#include &quot;EquippableToolDefinition.h&quot;\n#include &quot;EquippableToolBase.h&quot;\n\n// Sets default values\nAAdventureCharacter::AAdventureCharacter()\n",
  "lines_of_code": 233,
  "id": 187259,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODcyNTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0MiswMDowMCJ9--aece0095bf8c5e7f4ecc3dc1d3e22a82934c85035b5edd1de8fb314669c1404f",
  "settings": {
    "is_hidden": false
  }
}
```
