# Puzzles: Switches and Cubes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/designer-05-puzzles-switches-and-cubes-in-unreal-engine

> Application Version: 5.8

In this tutorial, you’ll create a platforming puzzle by building two common gameplay objects:

- A pressure-plate switch.
- A physics cube that reacts to the player.

You’ll use level design and game mechanics such as **time**, **physics**, and **damage** to adjust the puzzle’s **difficulty** and introduce **consequences** for player actions.

## Before You Begin

This tutorial assumes you already have an understanding of the following topics, which are covered in the previous sections of the [Design a Puzzle Adventure](https://dev.epicgames.com/documentation/unreal-engine/design-a-puzzle-adventure-game-in-unreal-engine?application_version=5.8):

- Materials
- Blueprints and variables
- Blueprint Interfaces

You’ll need the following assets created in [Create a Key](https://dev.epicgames.com/documentation/unreal-engine/designer-02-create-a-key-in-unreal-engine?application_version=5.8).

- `M_BasicColor_Blue`

## An Approach to Gameplay Design

Regardless of genre, compelling gameplay makes players feel something; the excitement of player-versus-player or the comfort of a farming simulator. That emotional response contributes to player engagement. If a game isn’t engaging, players are less likely to continue playing — which can impact your project’s success.

As a game designer, it’s your job to engineer gameplay through level design and game mechanics. You can design a level intuitively but, for the purpose of this tutorial, let’s use formulas to visualize the process.

### Level Design

Through level design, you can increase or decrease the **difficulty** of a task. For example, in a platformer, jumping onto a platform is a task. If you place a platform at the upper limit of a character’s jump distance, you’re increasing how difficult it is to reach the platform and complete the task.

However, if there are no **consequences** for failing, even a high-difficulty task will likely make the player feel safe.

![Player-investment-based-on-feeling-safe-with-no-consequences](https://dev.epicgames.com/community/api/documentation/image/64e6790b-dc03-4945-845c-fc9a243e08d6)

A feeling of safety is useful in tutorial sections of gameplay, where the player can learn controls without consequences.

However, a constant feeling of safety may not be useful for your game. For example, without tension, a boss fight might feel boring, resulting in a lack of player engagement.

To make the player feel *tense*, you could introduce consequences by using the game mechanic **damage**.

### Game Mechanics

**Damage** numerically represents the player’s chances of losing something valuable, such as:

- Equipment
- Powerups
- Level progress
- A playable character or non-playable companion.

The difficulty of the task combined with the severity of the consequences can impact how much tension the player feels:

![Expected-player-response-to-game-consequences](https://dev.epicgames.com/community/api/documentation/image/e253b271-1204-4145-9f17-40287b7cb423)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Unnecessarily difficult tasks with low consequences or payoff can cause player <i>frustration</i>.",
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

The amount of tension when performing a task can impact the amount of satisfaction the player feels when they meet a win condition. Satisfaction, especially when combined with a reward, creates motivation to continue playing.

![Emotional-progression-path-chart-during-gameplay](https://dev.epicgames.com/community/api/documentation/image/4de43284-58c9-4dac-ac65-99b5d777b9dd)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "A <b>win condition</b> is a condition that the player must meet to successfully complete a task.",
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

## Create a Switch

![Video-of-cube-dropping-onto-a-platform-that-changes-color](https://dev.epicgames.com/community/api/documentation/image/5e96d86e-6b7c-405d-8cc0-9c1183d142f9)

A **switch** is a gameplay object that produces an effect when something interacts with it.

By learning how to create a switch, you can design gameplay functionality such as pressing a button to open a door. In this case, you’ll use the switch to change color on collisions with in-game actors.

### Build with Logic

Your switch will activate when an object or player overlaps it. Before you begin building, let’s draft the logic that powers this interaction by answering the questions: *what* needs to happen to *who* — and *when*?

Here’s a breakdown of the switch’s logic:

- At runtime, the switch is off.
- If a player steps on the switch, then the switch turns on.
- If a player steps off the switch, then the switch turns off.

Since the switch has two states (**on** and **off**), you can use materials to visualize each state at runtime. During testing, this will quickly verify that the logic is working correctly.

### Create Materials

For the switch’s off state, you'll use `M_BasicColor_Blue` and for the on state you’ll create an **emissive** material.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "An emissive material emits light.",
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

To create the emissive material, follow these steps:

1. In the **Content Browser**, at **AdventureGame > Designer > Materials**, right-click and select **Material**. ![Right-click-menu-in-content-drawer-showing-material-selected](https://dev.epicgames.com/community/api/documentation/image/b546e755-1206-421a-b829-14a706755bea)
2. Name the new material `M_EmissiveColor` and double-click it to open the Material Editor.
3. In the **Material Graph**, right-click and search for **Vector Parameter**. Click it to populate it to the graph and name it `Color`. This controls the color of the material’s light. ![Emissive-color-emitter-in-blueprints](https://dev.epicgames.com/community/api/documentation/image/5057e722-bc82-40aa-8ca5-4bb9a6df8314)
4. On the **Color** node, click the color swatch to open the **Color Picker**.
5. Choose your own color or set it to **Hex sRGB** `27F774FF` to follow along. ![Color-picker-chart-with-hex-color-shown](https://dev.epicgames.com/community/api/documentation/image/3873bdfe-a2df-4666-bbe0-e0553bc838c7)
6. Right-click and search for two more nodes: a **constant** and a **multiply** node.
7. Connect the **Color** node to the **A** pin of the **Multiply** node. Then, connect the **C****onstant** to the **B** pin of the **Multiply** node. Finally, connect the **Multiply** node to the **Emissive Color** pin of the **M\_EmissiveColor** node. ![In-Blueprints-the-color-node-flowing-to-emissive-color-node](https://dev.epicgames.com/community/api/documentation/image/f7cedd7b-4cec-4a29-a02d-cdcede08cf96)
8. The **Value** of the constant controls the material’s emissive power or brightness. Adjust it as preferred or set it to `25` to follow along. ![Emissive-color-node-with-details-panel](https://dev.epicgames.com/community/api/documentation/image/890b4cfa-17da-4908-88c5-03d4a5408e57)
9. **Save** and close the material.

Your Materials folder should now look like this:

![A-collection-of-basic-colors-in-the-content-drawer-materials-folder](https://dev.epicgames.com/community/api/documentation/image/819d1c79-05ce-4081-bd39-1ef3766f3e0d)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Because <code class=\"inline-code\">M_EmissiveColor</code> is the only emissive material in this tutorial, you don’t need to create any instances. However, material instances are an elegant way of keeping your project modular and working efficiently in a development environment.",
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

Next, you’ll build the switch.

### Set Up a Blueprint Class

The switch will be a Blueprint that consists of a static mesh and a box collision. The box collision will detect contact with the player, which triggers the switch’s on and off states.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "<a data-document-id=\"3229725\" href=\"https://dev.epicgames.com/documentation/unreal-engine/collision-in-unreal-engine---overview?application_version=5.8\">Collision</a> is the detection of two objects coming into contact at runtime. Box collisions, along with sphere and capsule collisions, are volumes used to make these detections. For example, hitboxes are an example of using collision shapes to detect a successful attack.",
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

To begin, follow these steps:

1. In the **Content Browser**, at **AdventureGame > Designer > Blueprints**, create a new folder called `Activation`.
2. Inside Activation, right-click to create a new **Blueprint Class**. ![Right-click-menu-selecting-blueprint-class](https://dev.epicgames.com/community/api/documentation/image/a18b3af7-64ee-4f90-96ec-7eb84bcb4402)
3. In the **Pick Parent Class** dialog, select **Actor**. ![Pick-parent-class-dialog-box](https://dev.epicgames.com/community/api/documentation/image/1534d391-1d2e-443a-ad0d-ffc0d70764c8)
4. Name the new Blueprint `BP_Switch` and double-click it to open `BP_Switch` in the Blueprint Editor.
5. In the **Components** tab, create a static mesh by clicking **Add**, search for `cube`, and select it.
6. Name the cube `Switch`. ![Viewport-with-switch-cube](https://dev.epicgames.com/community/api/documentation/image/29bc9b27-609f-4dd3-ba75-81ce89e6066c)
7. In the **Details** panel, under **Transform**, adjust **Switch**’s scale to `2.0`, `2.0`, `0.1`. ![Details-panel-showing-scale-settings](https://dev.epicgames.com/community/api/documentation/image/015e0ad5-eb37-4f91-b56e-b5bfa4889fa6)
8. In the **Components** tab, with **Switch** selected, create a box collision by clicking **Add** and search for `box collision`.
9. Name it `Trigger`. ![Trigger-component-inside-of-platform-but-taller-than-platform](https://dev.epicgames.com/community/api/documentation/image/2bf2b54f-986b-42b3-9eca-2da6fadfaaa5)
10. In the **Details** panel, under **Location**, adjust the box collision’s **Z** value to `200`.
11. Under **Scale**, adjust its scale to `1.5`, `1.5`, `5.0`. This box collision is thicker than the static mesh to easily capture collisions. ![Scale-inputs-for-the-trigger-component](https://dev.epicgames.com/community/api/documentation/image/acc8c8b7-06bb-496d-84f5-70c9ba67cf08)
12. **Save** and **Compile** the Blueprint.

Your Blueprints folder should now look like this:

![Five-folders-in-the-blueprints-folder](https://dev.epicgames.com/community/api/documentation/image/f927e21a-3398-4a43-bd3b-b34fe3229977)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To avoid losing work if compiling fails, <b>Save</b> and then <b>Compile</b> a Blueprint after any significant change.",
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

Next, you’ll create variables to control the switch’s behavior.

### Create Variables

Through variables, `BP_Switch` can reference the material that you just created. Instead of hardcoding a particular material into the switch, you can swap out materials on the fly — which you’ll do later in this tutorial.

To create the on and off materials, follow these steps:

1. In the **MyBlueprint** tab, under **Variables**, create two new variables by clicking the **+** button twice.
2. Name one `OnMaterial` and the other `OffMaterial`.
3. Set their pin type to **Material Interface (Object Reference)**. ![Adding-variables-in-the-my-blueprint-tab](https://dev.epicgames.com/community/api/documentation/image/289ad91a-8b6d-4e2c-9931-e1079b3b6de9)
4. Select **OnMaterial**. In the **Details** panel, next to **Category**, create a new category called `Setup`.
5. Click **Compile** to get access to its **Default Value**. Under **Default Value**, select `M_EmissiveColor`. This variable is done for now. ![On-material-shown-for-emissive-color](https://dev.epicgames.com/community/api/documentation/image/936ed0ae-2efb-4ed4-bf33-1ab9b6bcfaae)
6. Select **OffMaterial**. In the **Details** panel, add it to the **Setup** category. ![Image](https://dev.epicgames.com/community/api/documentation/image/4e8d2cf1-74b8-4f62-82a1-96d58906319f)
7. Under **Default Value**, select `M_BasicColor_Blue`.
8. **Save** and **Compile**.

Now that the Blueprint can reference the materials, you’ll use logic to instruct the switch when to use them.

### Implement Your Logic

You should have a box collision, a static mesh, and two materials. Now the switch’s logic can be written as:

- At runtime, **Switch** should display **OffMaterial**.
- If **Trigger** detects a collision, then set **Switch**’s material to **OnMaterial**.
- If **Trigger** stops detecting a collision, then set **Switch**’s material to **OffMaterial**.

To build this logic, you’ll use a construction script to instruct `BP_Switch` to use **OffMaterial** at runtime:

1. In the **Construction Script** tab, drag off the **Exec** pin on the Construction Script node and search for **Set Material (Switch)**. Click to create it. ![Construction-script-node-and-set-material-node](https://dev.epicgames.com/community/api/documentation/image/18dc4e29-4473-459b-82f6-c40196a54d9a)
2. On the **Set Material** node, drag off the **Material** pin and search for **Get OffMaterial**. Select it. ![Set-material-node-connecting-to-off-material-node](https://dev.epicgames.com/community/api/documentation/image/5d8e96f6-312c-44a5-9a83-7bd81098184e)
3. **Save** and **Compile**.

You’ll handle the remaining logic in the **EventGraph**. To instruct the switch to turn on and off upon overlap, follow the steps below:

1. In the EventGraph, delete the **Event BeginPlay**, **Event ActorBeginOverlap**, and **Event Tick** nodes. You won't need them.
2. In the **My Blueprint** tab, under the **Components** heading, right-click on **Trigger** and select **Add Event > Add OnComponentBeginOverla****p**. ![File-path-for-trigger-add-event-to add-on-component](https://dev.epicgames.com/community/api/documentation/image/6fe9788d-636d-4436-a8ca-503daa641cf0)
3. Repeat this process to add an **OnComponentEndOverlap** node as well. ![Image-of-the-on-component-end-overlap-node](https://dev.epicgames.com/community/api/documentation/image/a7e7f76a-8b34-4f33-a088-c17d51081bd5)
4. From the **Exec** pin of the **OnComponentBeginOverlap(Trigger)** node, drag and search for **Set Material (Switch)**. ![Image-of-the-blueprint-with-the-set-material-node](https://dev.epicgames.com/community/api/documentation/image/ec513f34-f70f-4c1c-b811-6e7ad76e6b37)
5. From the **Material** pin of the **Set Material** node, drag and search for **Get OnMaterial**. ![Image-showing-the-get-on-material-node](https://dev.epicgames.com/community/api/documentation/image/69fe4ea4-e8ea-430d-ad67-727091aa2e36)
6. From the **Exec** pin of the **OnComponentEndOverlap(Trigger)** node, drag and search for **Set Material (Switch**).
7. From the **Material** pin of the **Set Material** node, drag and search for **Get OffMaterial**.
8. Your switch is done for now, **Save** and **Compile**.

Your **Construction Script** graph should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "blueprint",
  "title": "Construction Script",
  "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_FunctionEntry Name=&quot;K2Node_FunctionEntry_0&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_FunctionEntry&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch:UserConstructionScript.K2Node_FunctionEntry_0&#39;&quot;\n   FunctionReference=(MemberParent=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.Actor&#39;&quot;,MemberName=&quot;UserConstructionScript&quot;)\n   NodeGuid=52953C7743212A667C886C859E74CDE5\n   CustomProperties Pin (PinId=849584C24727EE90223539888ED35DCD,PinName=&quot;then&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;exec&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,LinkedTo=(K2Node_CallFunction_0 9ACD126F4C7D8CCD40E11AB28E67A176,),PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\nEnd Object\nBegin Object Class=/Script/BlueprintGraph.K2Node_CallFunction Name=&quot;K2Node_CallFunction_0&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_CallFunction&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch:UserConstructionScript.K2Node_CallFunction_0&#39;&quot;\n   FunctionReference=(MemberParent=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.PrimitiveComponent&#39;&quot;,MemberName=&quot;SetMaterial&quot;)\n   NodePosX=448\n   NodePosY=-16\n   NodeGuid=8AA1681B4076252B868A1E81C8359361\n",
  "lines_of_code": 32,
  "id": 196303,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTYzMDMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0NiswMDowMCJ9--483d083dfd7c26e8af8aff3ac962117e757af275944359fe8d309c38ecb3e735",
  "settings": {
    "is_hidden": false
  }
}
```

Your **EventGraph** should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "blueprint",
  "title": "EventGraph Code",
  "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_ComponentBoundEvent Name=&quot;K2Node_ComponentBoundEvent_0&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_ComponentBoundEvent&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch:EventGraph.K2Node_ComponentBoundEvent_0&#39;&quot;\n   DelegatePropertyName=&quot;OnComponentBeginOverlap&quot;\n   DelegateOwnerClass=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.PrimitiveComponent&#39;&quot;\n   ComponentPropertyName=&quot;Trigger&quot;\n   EventReference=(MemberParent=&quot;/Script/CoreUObject.Package&#39;/Script/Engine&#39;&quot;,MemberName=&quot;ComponentBeginOverlapSignature__DelegateSignature&quot;)\n   bInternalEvent=True\n   CustomFunctionName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;\n   NodePosY=272\n   NodeGuid=610EFE59473B35FAC7582288D4ECF2DC\n   CustomProperties Pin (PinId=C43DF91D4B94D8AF3A860EB7DB8AA706,PinName=&quot;OutputDelegate&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;delegate&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=&quot;/Script/Engine.BlueprintGeneratedClass&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch_C&#39;&quot;,MemberName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\n",
  "lines_of_code": 88,
  "id": 196304,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTYzMDQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0NiswMDowMCJ9--45eec36838ea83dc7ea2903178f2e3f7fa73c8a9efc422941e3dce756a6816a4",
  "settings": {
    "is_hidden": false
  }
}
```

Now you can test your project to see if your switch functions correctly.

Drag an instance of `BP_Switch` from the **Content Browser** into **Room 1**. Click the three-dot menu in the **Playmode** toolbar, and select **Current Camera Location**. This ensures you enter PIE mode from your current location in the viewport, instead of running through the entire level to test one feature.

![Menu-showing-current-camera-option-under-spawn-player-at-section](https://dev.epicgames.com/community/api/documentation/image/69f61b76-f75a-4a2b-a973-eefd9f60acd8)

In PIE mode, when you step onto the switch, it should light up. When you step off, it should return to blue.

![PIE-clip-of-player-stepping-on-platform-that-lights-up](https://dev.epicgames.com/community/api/documentation/image/990e17d8-484a-41ac-9aed-f00c5029d69e)

### The Benefit of Modular Development

Let’s say you want two switches instead of one, but you want the second switch to light up red instead of green. You could build a new switch with the same logic and assign a red material, but that would cost you development time and create more overhead for your project.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "<b>Overhead</b> refers to the expenditure of resources (processing power, time, storage amounts, and so on).",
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

Since **platforms** (computers and consoles) have finite processing power, game developers usually want to work modularly to reduce overhead.

Because you’ve used Blueprints and variables to build your switch, you’re already working modularly. Let’s see your work in action:

1. Open `BP_Switch` in the **Blueprint Editor** by double-clicking it in the **Content Browser**.
2. Under **Variables**, select **OnMaterial** and click the **eye** icon so that it’s open. ![Off-material-with-eye-icon-closed-or-off](https://dev.epicgames.com/community/api/documentation/image/f2a6fe05-1105-4468-baa2-5e87593eae2b)
3. Select **OffMaterial** and we’ll do the same thing in a different way; in the **Details** panel enable **Instance Editable**. You’ll notice that the eye icon opens; it’s now a public and editable variable. ![Material-interface-as-instance-editable](https://dev.epicgames.com/community/api/documentation/image/522b6d8a-6d07-4648-bae8-e20e517d367f)
4. **Save**, **Compile**, and close it.

You should already have one instance of `BP_Switch` in the level, so drag in a second instance. With either switch selected in the viewport, the **Details** panel has a new UI category called **Setup**. **Setup** displays your public and editable variables as parameters that you can change on the fly from the viewport.

Try changing the materials to anything you want and testing how the switches react in PIE mode. You’ll notice that each instance of your switch can hold unique On and Off materials without creating new switches from scratch — speeding up your development and reducing overhead.

![Gif-clip-of-changing-instance-color-from-blue-to-red](https://dev.epicgames.com/community/api/documentation/image/a3047802-12a2-4141-a644-d8ec8acd7b0a)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you want your viewport to look exactly like ours, delete the second instance of your switch before you proceed with this tutorial.",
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

### Create Single and Multiple Activations

Your switch currently turns on and off indefinitely. In certain cases, it’s valuable to only activate it once. For example, in a hallway that leads to loot, you might want a switch to activate a trap that the player must avoid. If the player successfully avoids the trap and collects the loot, the switch should not activate the trap again.

Rather than discard what you’ve built already, you’ll add a **boolean** to permit only one use of your switch.

To do this, follow these steps:

1. In the Blueprint Editor for `BP_Switch`, under **Variables**, click the **+** button to add a new variable.
2. Name it `ActivateOnce` and set the pin type to **Boolean**.
3. In the **Details** panel, check the **Instance Editable** box.
4. Click the dropdown menu next to **Category** and select **Setup**.
5. Click **Compile** to access the variable’s **Default Value** and verify that it is unchecked. This means that **ActivateOnce** will not be on by default for this Blueprint. ![Variable-type-showing-boolean-option](https://dev.epicgames.com/community/api/documentation/image/4ae213dc-2614-43d2-ba14-6acf73488bf2)
6. In the EventGraph, right-click and search for a **Branch** node.
7. From the **Condition** pin on the **Branch** node, drag out and search for **Get ActivateOnce**. ![In-blueprints-the branch-node-connected-to-activate-once](https://dev.epicgames.com/community/api/documentation/image/df80e0f4-f301-4951-9eda-7d5ddbffc741)
8. Drag the **Exec** pin of the **On Component End Overlap (Trigger)** node to the **Exec** pin of the **Branch** node. It should disconnect from the SetMaterial node. ![GIF-of-on-component-connecting-to-branch-node](https://dev.epicgames.com/community/api/documentation/image/527146f6-5020-432f-a332-6ddecd81526e)
9. Connect the **False** pin of the **Branch** node to the **Exec** pin of the **Set Material** node. This means that when the object moves off of the switch, a decision is made: if **ActivateOnce** is **True**, the switch stops detecting collision. If **ActivateOnce** is **False**, the switch works indefinitely. ![Blueprint-of-the-final-event-graph](https://dev.epicgames.com/community/api/documentation/image/5e6f703b-f81c-408b-9709-788bf995adf6)
10. **Save**, **Compile**, and close the Blueprint.
11. Select `BP_Switch` in the viewport. In the Details panel, **ActivateOnce** should be an toggleable checkbox for this instance. Enable it to see how it works. ![Final-details-panel-settings-with-viewport](https://dev.epicgames.com/community/api/documentation/image/0049fcbf-d01b-419f-b5e2-061c3b8b6b56)

Your **EventGraph** should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "blueprint",
  "title": "EventGraph Snippet",
  "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_ComponentBoundEvent Name=&quot;K2Node_ComponentBoundEvent_0&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_ComponentBoundEvent&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch:EventGraph.K2Node_ComponentBoundEvent_0&#39;&quot;\n   DelegatePropertyName=&quot;OnComponentBeginOverlap&quot;\n   DelegateOwnerClass=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.PrimitiveComponent&#39;&quot;\n   ComponentPropertyName=&quot;Trigger&quot;\n   EventReference=(MemberParent=&quot;/Script/CoreUObject.Package&#39;/Script/Engine&#39;&quot;,MemberName=&quot;ComponentBeginOverlapSignature__DelegateSignature&quot;)\n   bInternalEvent=True\n   CustomFunctionName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;\n   NodePosY=272\n   NodeGuid=610EFE59473B35FAC7582288D4ECF2DC\n   CustomProperties Pin (PinId=C43DF91D4B94D8AF3A860EB7DB8AA706,PinName=&quot;OutputDelegate&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;delegate&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=&quot;/Script/Engine.BlueprintGeneratedClass&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch_C&#39;&quot;,MemberName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\n",
  "lines_of_code": 105,
  "id": 196305,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTYzMDUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0NiswMDowMCJ9--c23f9948df6de94b741f5e10072bd581c42deacc02e2afbaa4515ec72a93d749",
  "settings": {
    "is_hidden": false
  }
}
```

Click **Play** to test your variable in game. With **ActivateOnce** enabled, the switch should stay lit even after walking off of it.

![GIF-clip-of-player-stepping-on-platform-and-it-changes-color](https://dev.epicgames.com/community/api/documentation/image/2fc98506-fe38-477c-9e05-88fa215e45ac)

## Activate Switches with Physics

Later in this tutorial, your player will need to hold the switch down while they navigate the rest of the level. For this purpose, you’ll create the second gameplay object of this puzzle; the physics cube. This incorporates the game mechanic, **physics**, into the puzzle you design.

To create a physics cube using Blueprints, follow these steps:

1. In the **Content Browser**, navigate to **AdventureGame > Designer > Blueprints > Activation**, right-click and create a new **Blueprint Class**.
2. In the **Pick Parent Class** dialog, select **Actor**.
3. Name the new Blueprint `BP_Cube`.
4. Double-click it to open `BP_Cube` in the Blueprint Editor.
5. In the **Components** tab, create a static mesh by clicking **Add**, search for `cube`, and select it.
6. Name the mesh `Cube`. ![Viewport-with-the-cube-component-selected](https://dev.epicgames.com/community/api/documentation/image/e108c23c-a8bb-42a6-a60f-d78c77f93069)
7. In the **Details** panel, under **Static Mesh**, search for and select **SM\_ChamferCube**. ![Detials-panel-showing-sm-chamfer-cube-option](https://dev.epicgames.com/community/api/documentation/image/f789c1a8-6417-4e39-9cf1-e026b5c25ce6)
8. Under **Transform**, set the Location property's **Z** value to `50.0`.
9. Under **Materials**, set **Element 0** to `M_BasicColor_Blue`. ![Details-panel-open-with-m-basic-color-blue-selected](https://dev.epicgames.com/community/api/documentation/image/6ef7bb23-2c9a-4fc0-9f51-ed762aed9afd)
10. Under **Physics**, enable **Simulate Physics**. This setting enables the use of UE’s [Chaos Physics](https://dev.epicgames.com/documentation/unreal-engine/physics-in-unreal-engine?application_version=5.8) Engine, letting the cube react to the player’s pushing. ![Details-tab-with-enable-physics-checkbox-selected](https://dev.epicgames.com/community/api/documentation/image/dd05a201-8d91-4a31-9682-161abcd269fa)
11. **Save** and **Compile**.

To test functionality, drag an instance of `BP_Cube` into your level, near your switch. Press **Play** to enter PIE mode and use **WASD** letter keys to push `BP_Cube` onto a switch to turn it on.

![GIF-clip-of-player-pushing-a-cube-onto-the-platform-with-a-color-change](https://dev.epicgames.com/community/api/documentation/image/85bb8dcd-328d-4452-adba-c12ff1beca1f)

### Debug

If you push the cube onto the switch, it turns on, but you might notice a problem. If you walk off the switch, the switch turns off even if the cube is still overlapping it.

![GIF-clip-showing-player-steps-off-platform-which-turns-off-with-cube-on-still](https://dev.epicgames.com/community/api/documentation/image/5eb3fc7b-e745-4164-b9ef-9d08ce48c409)

Look at the current logic to find the error:

- If Trigger stops detecting a collision, then set Switch’s material to OffMaterial.

The switch turns off when **Trigger** stops detecting any collision, even if there is still one actor overlapping it. To solve this problem, instruct **Trigger** to check for any overlapping actors before proceeding:

- If Trigger stops detecting a collision, and if there are no actors overlapping it, then set Switch’s material to OffMaterial.

To make this adjustment to your Blueprints, follow these steps:

1. In the Blueprint Editor for `BP_Switch`, right-click and create a **Branch** node.
2. Drag off the **Condition** pin, search for and create an **Is Empty (Array)** node. ![Blueprint-showing-is-empty-node](https://dev.epicgames.com/community/api/documentation/image/1940e9d8-d4b5-4f5a-b8fe-821c99364cf3)
3. From the **Target Array** pin of the **Is Empty** node, search for and create **Get Overlapping Actors (Trigger)**.
4. Set the **Class Filter** to **Actor**. ![Setting-the-class-filter-to-actor](https://dev.epicgames.com/community/api/documentation/image/78b39761-6884-48d9-9da9-a2bc98b89e62)
5. Connect this logic to the existing nodes by dragging from the **False** pin of the first **Branch** node and connect it to the **Exec** pin of the second **Branch** node.
6. Connect the **True** pin on the second **Branch** node to the **Exec** pin of the **Set Material** node.
7. **Save** and **Compile**.

Your **EventGraph** should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "blueprint",
  "title": "EventGraph Snippet",
  "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_ComponentBoundEvent Name=&quot;K2Node_ComponentBoundEvent_0&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_ComponentBoundEvent&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch:EventGraph.K2Node_ComponentBoundEvent_0&#39;&quot;\n   DelegatePropertyName=&quot;OnComponentBeginOverlap&quot;\n   DelegateOwnerClass=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.PrimitiveComponent&#39;&quot;\n   ComponentPropertyName=&quot;Trigger&quot;\n   EventReference=(MemberParent=&quot;/Script/CoreUObject.Package&#39;/Script/Engine&#39;&quot;,MemberName=&quot;ComponentBeginOverlapSignature__DelegateSignature&quot;)\n   bInternalEvent=True\n   CustomFunctionName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;\n   NodePosY=272\n   NodeGuid=610EFE59473B35FAC7582288D4ECF2DC\n   CustomProperties Pin (PinId=C43DF91D4B94D8AF3A860EB7DB8AA706,PinName=&quot;OutputDelegate&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;delegate&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=&quot;/Script/Engine.BlueprintGeneratedClass&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch_C&#39;&quot;,MemberName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\n",
  "lines_of_code": 142,
  "id": 196306,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTYzMDYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0NiswMDowMCJ9--ec0be00a151a6589c39add9a814a4a3205d83b5f3d2a84f93c0f8b229c53ac46",
  "settings": {
    "is_hidden": false
  }
}
```

To adjust **Trigger**’s collision settings, follow these steps:

1. In the **Components** tab, select **Trigger**.
2. In the **Details** panel, expand **Collision Presets**. Set the **Collision Presets** dropdown to **Custom**.
3. In the **Collision Enabled** dropdown, select **Collision Enabled (Query and Physics)**.
4. In the **Object Type** dropdown, select **WorldDynamic**. ![Collision-presets-menu-in-the-details-tab](https://dev.epicgames.com/community/api/documentation/image/91140e80-d658-46ec-840e-c42bd25a3545)
5. Next to **WorldDynamic**, add a checkmark next to **Ignore**. ![Image](https://dev.epicgames.com/community/api/documentation/image/36f88677-b8ac-4a67-b960-0c712eef36ae)
6. **Save** and **Compile**.

Now, you've set up the switch's collision box to not block anything and not interfere physically with characters or objects, but detect when something steps into the box and triggers and overlap event.

Play the game to test your solution. The switch should stay lit as long as any actor overlaps it, regardless if one moves off.

## Control Other Objects With the Switch

So far, you’ve created a switch that turns on and off. That’s excellent for visualizing if the switch is functioning correctly, but it could be more useful. Next, you’ll use the switch to activate other objects within the level.

First, you’ll create a **Blueprint interface** with two functions; each one representing the on and off state of the switch. These functions are used like events signaled between objects.

To set up a Blueprint Interface with two functions, follow these steps:

1. In the **Content Browser**, navigate to **AdventureGame > Designer > Blueprints > Core**, right-click, and highlight **Blueprint**. Then, select **Blueprint Interface**. ![Image-showing-file-path-of-blueprint-to-blueprint-interface](https://dev.epicgames.com/community/api/documentation/image/c2033e70-58b9-4f94-82d5-433a0da885eb)
2. Name the interface `BPI_Interaction`. Double-click to open the Blueprint Interface window. ![Image-showing-asset-of-bpi-interaction](https://dev.epicgames.com/community/api/documentation/image/76ea2cef-64f8-4345-bb93-aa1c71e8a5c9)
3. In the **MyBlueprint** panel, a new function should already exist. Name it `fnBPISwitchOn`. ![Image-showing-fn-bpi-switch-node](https://dev.epicgames.com/community/api/documentation/image/a55a77ed-9614-49a5-a1b5-cc6c3700bd5e)
4. Click **Add**, and then function to create a second function. Name it `fnBPISwitchOff`.
5. Your interface is complete. Save, **Compile**, and close it.

Next, you’ll create an **array** that contains all objects you want the switch to activate. In this tutorial, you’ll use an array to manage which objects your switch activates, rather than creating unique logic for each new object.

To create the array of objects the switch should trigger, follow these steps:

1. In the **My Blueprint** tab of `BP_Switch`, under **Variables**, click the **+** button to create a new variable.
2. Name it `InteractObjectList` and set the pin type to **Actor (Object Reference)**.
3. In the **Details** panel, next to **Variable Type**, set the container type to **Array**. ![Dropdown-menu-of-actor-types](https://dev.epicgames.com/community/api/documentation/image/69ad6524-d0a5-4a85-80d3-8b42ea15c194)
4. To make it a UI parameter, check **Instance Editabl****e** and add it to the **Setup** category.
5. **Save** and **Compile**.

Using logic, you’ll instruct the switch to iterate through each object in the array (which is currently empty) and signal it using the `BPI_Interaction` interface you created earlier. To do this, you’ll use a **For Each Loop**.

To signal all items in the array, follow these steps:

1. In the **EventGraph**, drag out from the **Exec** pin of the **Set Material** node (of the **On Component Begin Overlap** node), and search for **For Each Loop**. ![Event-graph-showing-for-each-loop](https://dev.epicgames.com/community/api/documentation/image/6ea385b6-7427-4b06-9a2e-cef8df308204)
2. To instruct which objects to perform the event for, drag out the **Array** pin on the **For Each Loop** and search for **Get InteractObjectList**. ![Showing-blueprint-with-get-interact-object-node](https://dev.epicgames.com/community/api/documentation/image/10c1466a-9414-42c1-8344-a4bae944dc19)
3. Finally, drag out the **Loop Body** pin on the **For Each Loop** and search for **fnBPISwitchOn**. This is the event you’re calling. ![Blueprint-showing-fnBPI-switch-node](https://dev.epicgames.com/community/api/documentation/image/64d3bad3-a7f9-435e-be33-fe8f5d35ea95)
4. Connect the **Array Element** pin on the **For Each Loop** to the **Target** pin on the **fnBPISwitchOn** node. ![BP-showing-the-array-connected-to-the-target](https://dev.epicgames.com/community/api/documentation/image/aafe5eb9-ebac-41ee-9789-18e7a11ac8de)
5. The same must be done for **On Component End Overlap (Trigger)**. To speed up the process, select the For Each Loop and Interact Object List node and copy it using **right-click > Copy** or **Ctrl + C**. Press **Ctrl + V** to paste it in the graph. ![Showing-clip-of-copy-pasting-nodes](https://dev.epicgames.com/community/api/documentation/image/b42c6017-dcf6-4f34-84f2-0db48617314d)
6. Connect the **Exec** pin of the **Set Material** node to the **Exec** pin of the new **For Each Loop**.
7. From the **Loop Body** pin of the **For Each Loop**, drag out and search for **fnBPISwitchOff**. Connect the **Array Element** pin to the **Target** pin.
8. Your switch is done for now. **Save**, **Compile**, and close it.

Your **EventGraph** should now look like this:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "blueprint",
  "title": "EventGraph Snippet",
  "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_ComponentBoundEvent Name=&quot;K2Node_ComponentBoundEvent_0&quot; ExportPath=&quot;/Script/BlueprintGraph.K2Node_ComponentBoundEvent&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch:EventGraph.K2Node_ComponentBoundEvent_0&#39;&quot;\n   DelegatePropertyName=&quot;OnComponentBeginOverlap&quot;\n   DelegateOwnerClass=&quot;/Script/CoreUObject.Class&#39;/Script/Engine.PrimitiveComponent&#39;&quot;\n   ComponentPropertyName=&quot;Trigger&quot;\n   EventReference=(MemberParent=&quot;/Script/CoreUObject.Package&#39;/Script/Engine&#39;&quot;,MemberName=&quot;ComponentBeginOverlapSignature__DelegateSignature&quot;)\n   bInternalEvent=True\n   CustomFunctionName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;\n   NodePosY=272\n   NodeGuid=610EFE59473B35FAC7582288D4ECF2DC\n   CustomProperties Pin (PinId=C43DF91D4B94D8AF3A860EB7DB8AA706,PinName=&quot;OutputDelegate&quot;,Direction=&quot;EGPD_Output&quot;,PinType.PinCategory=&quot;delegate&quot;,PinType.PinSubCategory=&quot;&quot;,PinType.PinSubCategoryObject=None,PinType.PinSubCategoryMemberReference=(MemberParent=&quot;/Script/Engine.BlueprintGeneratedClass&#39;/Game/AdventureGame/Designer/Blueprints/Activation/BP_Switch.BP_Switch_C&#39;&quot;,MemberName=&quot;BndEvt__BP_Switch_Trigger_K2Node_ComponentBoundEvent_0_ComponentBeginOverlapSignature__DelegateSignature&quot;),PinType.PinValueType=(),PinType.ContainerType=None,PinType.bIsReference=False,PinType.bIsConst=False,PinType.bIsWeakPointer=False,PinType.bIsUObjectWrapper=False,PinType.bSerializeAsSinglePrecisionFloat=False,PersistentGuid=00000000000000000000000000000000,bHidden=False,bNotConnectable=False,bDefaultValueIsReadOnly=False,bDefaultValueIsIgnored=False,bAdvancedView=False,bOrphanedPin=False,)\n",
  "lines_of_code": 200,
  "id": 196307,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxOTYzMDcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyNDo0NiswMDowMCJ9--0be81c0928e340e30bad3bb7ea48e2a950575f12756f1afd5608b20bfe96cf87",
  "settings": {
    "is_hidden": false
  }
}
```

You’ve now laid the groundwork for activating a unique list of objects in your level when a player overlaps the switch. In the next tutorial, you’ll create the third gameplay object of this challenge — a moving platform.

## Next Up

- [Related Document](en-us/unreal-engine/designer-06-puzzles-moving-platforms-in-unreal-engine.md)
