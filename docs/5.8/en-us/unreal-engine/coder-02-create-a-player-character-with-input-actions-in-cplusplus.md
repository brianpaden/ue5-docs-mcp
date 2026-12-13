# Create a Player Character With Input Actions

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/coder-02-create-a-player-character-with-input-actions-in-cplusplus

> Application Version: 5.8

Learn how to start building a C++ character with Input Actions.

## Before You Begin

Ensure you've completed these objectives from the previous section,  [Set Up and Compile Your Project](coder-01-set-up-and-compile-a-cplusplus-project-in-unreal-engine.md):

- Created a project based on the First Person template with a custom Game Mode C++ class.
- Verified your project is using the Enhanced Input system.

## Set Up a New Character

You’ve set up a new C++ project with a custom Game Mode. Now, you’ll add a new Character class, extend it to Blueprints, and set it as the default player pawn in your Game Mode.

### Create a C++ Character Class

Actor assets are any object that can be placed in a level. Pawns are Actors that can be controlled by players or AI, and Characters are a special type of Pawn that are used as player characters. To learn more about these Actor classes, see the [Actors](actors-in-unreal-engine.md), [Pawns](pawn-in-unreal-engine.md), and Characters class information in UE’s Gameplay Framework documentation.

To create a new Character class and add C++ to your project, follow these steps:

1. In the editor’s main menu, go to **Tools** > **New C++ Class**.
2. In the **Choose Parent Class** window, select **Character**, and click **Next**. ![Image](https://dev.epicgames.com/community/api/documentation/image/3ba4e2c2-e3ee-4eee-882b-25fa249a9e3c)
3. Enter a name for the new class (this tutorial uses `AdventureCharacter`), select **Public**, then click **Create Class**. ![Image](https://dev.epicgames.com/community/api/documentation/image/818f26e0-1af2-4c8d-9c5b-788bd67db7ef)
4. Unreal Engine automatically opens the new class files in Visual Studio (VS). Return to VS to find your new files. > [!NOTE] > If VS doesn’t automatically prompt you to refresh your project, in Unreal Editor, go to **Tools**> **Refresh Visual Studio**.

### Extend Your C++ Character to Blueprints

Just like you did with your Game Mode, derive a blueprint from the AdventureCharacter C++ class:  to create a Blueprint for that character in the `Blueprints` folder.

1. In the **Content Browser**, in the **C++ Classes** folder, right-click your Character class and select **Create Blueprint class based on*****<CharacterName>**.* ![Image](https://dev.epicgames.com/community/api/documentation/image/ce6cc5fc-2941-4eaf-8e40-fb14e5474343)
2. Name the Blueprint. This tutorial uses `BP_AdventureCharacter`.
3. For the **Path**, select **Content > FirstPerson > Blueprints**, and click **Create Adventure Character**.
4. In the Blueprint's tab, click **Save**.

### Change the Default Player Character

To use your new character in-game, set it as the Default Pawn Class used in your project's Game Mode.

To set your Character as the default player character, follow these steps:

1. If your Game Mode Blueprint isn’t already open, in the **Content Browser**, double-click your GameMode Blueprint to open it in the Blueprint Editor.
2. In the Blueprint’s **Details** panel, expand **Classes**. This is where you can set different default classes for this Game Mode to use.
3. Change **Default Pawn Class** to your Character Blueprint (`BP_AdventureCharacter`). ![Image](https://dev.epicgames.com/community/api/documentation/image/38463170-18d3-4c6f-9868-5f846ba88031) > [!TIP] > If your Blueprint isn't in the list, go back to the **Content Browser**, select your Character Blueprint, then in the Game Mode Blueprint, click **Use Selected Asset in Content Browser** next to **Default Pawn Class**. > > ![Image](https://dev.epicgames.com/community/api/documentation/image/0b515029-4529-4001-b289-32324e93996c)
4. In the top-left corner of the window, click **Compile**, and click **Save**. ![Image](https://dev.epicgames.com/community/api/documentation/image/62d398a3-260d-47d1-9b67-376dc712b15a)

If you return to the level editor and play the game, you won't be able to move or look around. This is because your new character doesn't have a body, camera, or actions yet. You'll use C++ to add these features in the following sections of this tutorial series.

## Exploring Input Actions

The default character in the First Person template uses a set of preexisting Input Actions that combine with Blueprints to make the character move, jump, and look around.

![Image](https://dev.epicgames.com/community/api/documentation/image/4cf5bdfb-b214-4ab8-9201-979d2119320d)

_Showing the moveset of the default first-person character._

Open up and explore these Input Actions to learn how they power this character’s movements.

In the **Content Browser** asset tree, go to the **Content** > **Input** > **Actions** folder. You’ll see three Input Actions named `IA_Jump`, `IA_Look`, and `IA_Move` that correspond to jumping, looking, and moving around, respectively.

![Image](https://dev.epicgames.com/community/api/documentation/image/ae5a843b-cb68-4040-aec6-ddac3e80d08b)

Double-click `IA_Jump` to open it and see its **Details** panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/a238ea4c-4640-4273-92bd-98150b195581)

The character’s Input Actions use the following properties to define what type of action it is and what it does:

| **Property** | **Description** |
| --- | --- |
| **Value Type** | Determines what type of value this input action contains. Choose a Value Type depending on the type of movement you want to capture with this Input Action. For example, `IA_Jump` is a **Digital (bool)** type, meaning it has an on and off state (jumping or not jumping) corresponding to a bool value. **Axis1D** is a float value to capture one-dimensional movement (scrolling in and out) or a scalar adjustment (changing movement speed). **Axis2D** is a vector of two floats that captures two-dimensional movement, such as WSAD controls. **Axis3D** is a vector of three floats that captures three-dimensional movement, such as flying or swimming controls. |
| **Triggers** | Create triggers to represent the action’s possible states so you can build logic with these triggers in Blueprints or code. When the button mapped to `IA_Jump` is **Pressed** or **Released**, the corresponding trigger fires an event. |
| **Modifiers** | Modifies the raw input value that UE receives before it sends them to any input triggers. |

## Exploring Input Mapping Contexts

Input actions don’t work alone; they need an Input Mapping Context to know what button should trigger them and in what context. This is a collection of mappings that describe the rules for triggering an Input Action. You can create and customize multiple Input Mapping Contexts and turn them on and off dynamically to suit the needs of your game.

The default character already has an Input Mapping Context that you can find in the Content Browser in **Content** > **Input**. Double-click `IMC_Default` to open it and view its **Details** panel.

![Image](https://dev.epicgames.com/community/api/documentation/image/00763906-3532-4889-917e-1c85452cce98)

`IMC_Default` contains three **Mappings** that map each of the three Input Actions to user inputs. Each mapping pulls in the Input Action’s triggers and modifiers.

### Mapping a Jump Action

Expand the **IA\_Jump** mapping. You’ll see it has two control bindings: **Space Bar** and **Gamepad Face Button Bottom**. If you press either of these buttons in-game, **IA\_Jump** is triggered.

![Image](https://dev.epicgames.com/community/api/documentation/image/772352d1-7a01-4749-9291-88869cd7f59c)

### Mapping 2D Movement with Keyboard Keys

Next, expand **IA\_Move** to view its nine bindings corresponding to the WASD keys, arrow keys, and gamepad left thumbstick.

![Image](https://dev.epicgames.com/community/api/documentation/image/96718b29-bb36-4a2d-a778-d350838d8210)

Creating two-dimensional movement from several individual keys requires a bit more setup than the simple boolean jump.

A key press is one-dimensional, returning a value of 0 when not pressed or 1 when pressed. This works perfectly for the D or Right arrow keys because they should move our character in a positive direction along the X axis (in other words, to the right). However, we need our character to move forward, left, and backwards as well. In other words, we want values 0 to 1 and 0 to -1 on both the X axis and Y axis.

So, to get values that create movement in all directions, the Input Actions use **Modifiers** to transform the input value to a different axis or to a negative value.

For example, expand the **A** control binding and its **Modifiers** to see how it’s configured. You’ll see it has the **Negate** modifier. This means that when the key is pressed, the value of 1.0 gets negated to -1.0, which moves your character down the X axis, or to the left.

![Image](https://dev.epicgames.com/community/api/documentation/image/bf0f1279-0c46-424d-b5d1-eb4adba28f2a)

Expanding the **Negate** modifier lets you specify whether you want to negate X, Y, or Z axis values. These are all enabled by default, but you can restrict negation to specific axes depending on your needs.

![Image](https://dev.epicgames.com/community/api/documentation/image/0b398728-4ab7-47f9-bc12-93edca390418)

Now, expand the **S** control binding. To create backwards movement on the Y axis, this binding has two modifiers: a **Swizzle Input Axis Values** that changes the input from X to Y axis, and a **Negate**.

![Image](https://dev.epicgames.com/community/api/documentation/image/685b1b30-eae8-4bbf-be27-fec8537c5d7d)

Expand the **Swizzle Input Axis Values** modifier. The **Order** option specifies how axis values should be reordered. In this case, the Input Action is using **YXZ**, so the X and Y axis are swapped from the default XYZ ordering.

### Mapping 2D Movement on a Gamepad

The gamepad thumbstick uses a 2D-axis for input rather than a 1D button press, so this mapping only needs one control binding to handle thumbstick movement.

If you expand the **Modifiers** for **Gamepad Left Thumbstick 2D-Axis**, you’ll see the **Dead Zone** and **Scalar** modifiers.

![Image](https://dev.epicgames.com/community/api/documentation/image/239ff4d3-9fe5-4daf-9b2e-f2d0d6d0be21)

**Dead Zone** specifies the thresholds above and below which input is ignored. Use it to filter out small input values near the center of the thumbstick that are often unintentional due to the stick not centering perfectly or slight finger pressure.

**Scalar** specifies how much to multiply each of the X, Y, and Z axis values by so you can control how fast your character moves in each direction.

### Mapping Look Controls on Gamepad and Mouse

Expand the `IA_Look` action mapping. This Input Action is bound to the **Gamepad Right Thumbstick 2D-Axis** control.

![Image](https://dev.epicgames.com/community/api/documentation/image/3756bc2e-d01e-4671-8a84-e1c0f2e910ef)

It only needs a **Dead Zone** modifier to filter out errors.

The default character has a separate mapping context for mouse-based camera controls. Go back to the **Content Browser** and open `IMC_MouseLook`. This IMC creates bindings for the `IA_MouseLook` Input Action which is identical to `IA_Look`.

By using separate thumbstick and mouse Input Actions, you can have different modifiers for each input and treat them as separate input paths. However, in this tutorial, you’ll combine everything into one Input Mapping Context.

Expand the **IA\_MouseLook** action mapping. This Input Action is bound to the **Mouse XY 2D-Axis** control.

![Image](https://dev.epicgames.com/community/api/documentation/image/53e9f67d-447a-4d7f-913c-33713b009f95)

The mouse control binding already uses a 2D axis, so the only modifier it needs is a Y-axis **Negate** to make the character look down when you move the mouse up. This is traditional for first-person games, but you can delete this modifier to invert your look controls.

## Modify an Input Mapping Context

Since you’re just starting out in a new project, combine all input mappings into one Input Mapping Context.

To create your own IMC based on the default player’s mapping contexts, follow these steps:

1. In the **Content Browser**, in the **Content** > **Input** folder, right-click `IMC_Default` and select **Duplicate**.
2. Name the mapping context `IMC_Adventure`, then double-click it to open it.
3. Under **Mappings**, expand the **IA\_Look** mapping.
4. Click the **plus (+)**button next to **IA\_Look** to add a new control binding. ![Image](https://dev.epicgames.com/community/api/documentation/image/41de344c-8627-4ae5-b9c3-06b68c9a28af)
5. Click **None** to open the key value dropdown list, expand **Mouse**, and select **Mouse XY 2D-Axis**. ![Image](https://dev.epicgames.com/community/api/documentation/image/31cc84a8-05cd-49ee-8362-66da75fd695e)
6. In the mouse control binding, click the **+** button next to **Modifiers**, and change **None** to **Negate**.
7. Expand the **Index [0]** modifier and deselect **X** and **Z**. This modifier should only negate the Y axis.
8. Click **Save** and close the mapping context.

> [!NOTE]
> To invert your camera controls, you can add or remove Negate modifiers from your thumbstick or mouse control bindings.

## Next Up

In the next section, you’ll learn how the default character's Blueprint connects player input to character movement and start to recreate this in code.

- [Configure Character Movement](coder-03-configure-character-movement-with-cplusplus-in-unreal-engine.md) — Learn how to bind player input to character movement in C++.
