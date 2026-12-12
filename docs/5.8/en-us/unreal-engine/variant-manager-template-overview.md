# Variant Manager Template Overview

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/variant-manager-template-overview

> Application Version: 5.8

The **Variant Manager** is a specialized UI panel in the Unreal Editor that you can use to set up multiple different configurations of the actors in your level. Each of these configurations is referred to as a variant. The Variant Manager helps you to:

- Set up these **variants**.
- Organize the variants into categories called **variant sets**.
- Define what actor properties each variant should control, or what functions the variants should invoke.
- Activate or "switch on" different variants in the Unreal Editor.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "To use the Variant Manager, you must have the <strong>Editor &gt; Variant Manager</strong> plugin enabled for your project.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you start from a template in either the <strong>Architecture, Engineering, and Construction</strong> or <strong>Automotive, Manufacturing, and Product Design</strong> category, this plugin may be enabled for you by default.",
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

1. To enable the Variant Manager, use **Edit > Plugins** to open the Plugins browser. Search for the Variant Manager plugin and check its box to enable it. ![The Variant Manager plugin](https://dev.epicgames.com/community/api/documentation/image/2f036230-6a07-4736-816b-ad81455a7682)
2. Right-click in the **Content Drawer** and select **Level Variant Set** from the **Miscellaneous** list. ![Level Variant Sets](https://dev.epicgames.com/community/api/documentation/image/431d97d4-2b65-4e69-a270-5f4868e8e131)
3. When this is complete, you will have something that looks like this: ![Level Variant Set Asset](https://dev.epicgames.com/community/api/documentation/image/1b653850-b0dd-4638-9d14-531a963a4643)
4. Click the **+ Variant Set** button and name the new set: ![Variant Set](https://dev.epicgames.com/community/api/documentation/image/ea60e7e6-7e8a-496b-a9f7-b2348a36c42e)
5. After you create the variant set, click the **Add (+)** button next to its name to create a variant. ![Adding Variant](https://dev.epicgames.com/community/api/documentation/image/0ef9a79c-6d68-46c2-951a-efe3a4de5edc)
6. Right-click on the variant to rename it. Select **Set from viewport** in the menu to show it from the viewport. ![Set from Viewport](https://dev.epicgames.com/community/api/documentation/image/6cfb21fd-3113-458a-9887-2d1c5390679a)

## The Variant Manager Panel

The Variant Manager UI is an editor for a specialized type of asset called a **level variant sets asset**. Every time you double-click a level variant sets asset, the Variant Manager panel opens up for you to set up and work with the variants managed by that asset.

![The Variant Manager UI](https://dev.epicgames.com/community/api/documentation/image/6ddeeb6b-7bbe-4dbd-9c23-64f34971f6c8)

The UI of the Variant Manager is divided into four columns.

1. **Variants** panel: The panel on the left lists all the variants and variant sets being managed by this level variant sets asset. For example, the image above shows two variant sets: **Plant** and **Folder**. The Plant variant set contain several variants; visible in the image are variants named **Blue** and **Strip**.
2. **Actors** panel: Whenever you have a variant selected in the leftmost panel, the second panel (**Actors**) lists all of the actors that are bound to that variant. In the image above, the **Plant > Blue** variant is selected, so the actors list includes the static mesh actors for all the painted parts of the plant.
3. **Properties** panel: When you select one or more bound Actors in the second column, the third panel (**Properties**) shows you what properties of those actors are captured in this variant. In the image above, the variant captures the **Static Mesh** property.
4. **Values** panel: The rightmost panel (**Values**) shows the value saved in the variant for each property visible in the **Properties** panel.
5. **Dependencies** panel: Finally, the bottom panel (**Dependencies**) shows any constraints that are part of the selected variant. A dependency is a constraint that switches on other variants when the current variant is enabled. The current variant does not have any dependencies but does show that it is a part of the **Default** variant in the **Packages** variant set.

### Setting Up Variants

The overall workflow for setting up scene variants typically follows the columns described above from left to right.

1. Decide on what variants you'll need in your scene, and how to categorize your variants into variant sets. Based on those decisions, you use the controls offered by the left-hand column to set up the Variant Manager with these same variant sets and variants. By right-clicking and selecting options from the context menu, you can: Edit existing variants. Add new variants and variant sets. Move variants from one set to another. Assign thumbnail images to variants and variant sets. These thumbnail images can later be used as part of a user interface like the one seen in the [Product Configurator](https://dev.epicgames.com/documentation/unreal-engine/product-configurator-template-in-unreal-engine?application_version=5.8) template. Add any necessary dependencies.
2. For each of the variants you created above, you can bind one or more actors. Bind a new actor to a variant by clicking the **Add (+)** button in the header of the Actors column. You can also drag actors from the World Outliner panel on to the list of bound actors, or on to the variant in the left-hand column. It is also possible to bind and unbind actors by right-clicking the list in the Actors panel and using the context menu.
3. For each bound actor, choose which properties you want the Variant Manager to change.
4. For each captured property, you set the value that you want the Variant Manager to apply when the variant activates. You can set captured values at any time by editing them directly in the Values column of the Variant Manager. Alternatively, you can modify the property values elsewhere in the Unreal Editor UI, then update the saved value to match the property's current value by doing any of the following: Click the **Record the current value** icon next to the property value. ![Record the Current Value icon](https://dev.epicgames.com/community/api/documentation/image/288f5835-53f9-4f92-a015-a07d20fd3ef8) Right-click the property or its captured value and choose **Record Current Value** from the context menu. ![Record Current Value](https://dev.epicgames.com/community/api/documentation/image/e4e04f1d-0f23-4b01-886a-90cfcfabde5f)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you use <a href=\"working-with-content/datasmith\">Datasmith</a> to import scenes from third-party applications that support setting up variants, including Autodesk VRED and 3DExcite Deltagen, and you have variants already set up in your source scenes, Datasmith will automatically set up a <strong>Level Variant Sets</strong> asset and actor for you. All you'll have to do is create the Blueprint logic or UMG widgets in your project that can switch your variants on in response to user interaction.",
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

### Automatic Binding and Capturing

As an alternative to binding actor properties one-by-one using the approach outlined in the previous section, you can bind actors and capture their properties automatically as you modify them in the level.

To toggle automatic binding and capturing, use the toggle button at the top of the **Variants** column on the left of the Variant Manager UI.

|   |   |
| --- | --- |
| ![Auto-capture disabled](https://dev.epicgames.com/community/api/documentation/image/5140d0c7-a530-480d-89ad-8215f89bb34e) | ![Auto-capture enabled](https://dev.epicgames.com/community/api/documentation/image/ae2ee46f-59b9-4677-b8eb-c0d067fa871d) |

While automatic capturing is active, the Variant Manager listens for every change that you make to the actors in your level. Whenever you change a property that the Variant Manager can capture, it automatically captures the new value you have set for the modified property and saves it in the variant that you currently have selected. If the actor you modified was not already bound to the selected variant, it is bound automatically.

Automatic binding and capturing can make it faster and easier to set up your variants. Typically, you use it as follows:

1. Click the variant you want to modify in the left-hand **Variants** column to select it. Or, double-click the variant if you want to switch on its current state before you make changes.
2. Toggle the auto-capture button to its activated state.
3. Modify the actors that you want to bind to the variant you have selected. As you work, you should see the Variant Manager automatically bind every actor you modify and capture every new property value you set.
4. When your variant is set up the way you want it, you can either: Continue capturing properties for another variant by clicking or double-clicking the new variant in the left-hand **Variants** column. Stop capturing changes by toggling the auto-capture button back to its disabled state.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Be aware when you activate auto-capture mode. If you forget that you have it activated while you work in your Level, you may accidentally record undesired changes to the currently selected Variant.",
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

### Activating Variants in the Editor

Whenever you activate a variant, either at runtime or in the Unreal Editor, the Variant Manager iterates through the list of actors that you've bound to that variant. For each of these actors, it sets all captured properties to the values stored in the variant. It also calls any functions that you've configured the bound actor to call.

You can activate variants in the Unreal Editor when you have the Variant Manager UI open. Use either of the following methods:

- Double-click the variant you want to activate in the leftmost column.
- Right-click the variant you want to activate in the leftmost column, and choose **Switch on** from the context menu. ![Switch On](https://dev.epicgames.com/community/api/documentation/image/0c50e977-8ef6-49e5-9eda-153fee443584)

The Variant Manager uses a small status indicator to show which variants are switched on: that is, ones whose captured properties all match the values that are currently applied to the bound actors in the level. This happens when you switch on the variant, and it also can happen if you set the same property values manually in the level.

|   |   |
| --- | --- |
| ![Deactivated Variant](https://dev.epicgames.com/community/api/documentation/image/dbbacd47-83ee-4991-bbe5-f5f30e5b68d3) | ![Activated Variant](https://dev.epicgames.com/community/api/documentation/image/ad2fffae-19c0-45e2-bb45-a3e7e6adca5f) |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For details on activating variants at runtime, see <a data-document-id=\"3224324\" href=\"https://dev.epicgames.com/documentation/unreal-engine/variant-manager-template-overview?application_version=5.8\">Runtime Blueprint API</a> below.",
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

### Setting Up Dependencies

Once the variants and variant sets are established, you can create optional dependencies for any Variant. A dependency is a constraint you can add to a variant that switches on other dependent variants when it is enabled, such as creating a Default variant that will set other variants back to their initial setting:

![Example of Dependencies](https://dev.epicgames.com/community/api/documentation/image/b18fedb7-fa91-467e-bfa2-4d610d68da32)

Here is how to setup new dependencies for your Variants:

![Steps to create a dependency](https://dev.epicgames.com/community/api/documentation/image/75cdc758-0385-4dd1-a91c-43a5614786ce)

1. Select one of your variants and click the **Add (+)** button in the Dependencies panel to create a new dependency.
2. A dependency needs to know the variant set and the variant that you want to enable when your current selection switches on. Click the drop-down box under **Variant Set** and select the variant set that contains the variant you want to add to the dependency.
3. Select the variant to enable from the **Variant** drop-down.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The variant chosen for a dependency does not need to contain any bound actors",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26977411,
      "caption": "",
      "alt_text": "Dependencies example",
      "image": {
        "id": 26977411,
        "file_name": "20-dependencies-tip-example.png",
        "file_size": 151724,
        "content_type": "image/png",
        "created_at": "2026-07-13T15:57:53.560+00:00",
        "height": 800,
        "width": 1347,
        "storage_key": "d084fad3-9fb2-4be9-a89e-de8f4b11c0b1",
        "context": "documentation"
      },
      "storage_key": "d084fad3-9fb2-4be9-a89e-de8f4b11c0b1",
      "context": "documentation",
      "width": 800,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Here we can see dependencies used to create a variety of package setting options. Notice that the variant shown contains only dependencies and does not have any actor bindings.",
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

## About the Level Variant Sets Asset and Actor

Each level variant sets asset stores information about actors that live in a specific level. While you have that level open in the Unreal Editor, you can use the Variant Manager UI to activate different Variants. As you do, the bound actors in the Unreal Editor immediately update the values of their captured properties.

If you only need to activate variants in the Unreal Editor, but not at runtime, then the level variant sets asset is the only thing you need to set up.

However, variants are often most useful at runtime in a packaged project. For example, suppose you have a 150% BOM model of a car in an Unreal Engine level, with multiple variants that represent different trims. It may be useful to be able to switch between these different trim options in the editor. But if your goal is to create a car configurator that lets end users choose the trim they want, you'll also need to make your variants controllable by a viewer at runtime.

To do this, you'll need to drag your level variant sets asset into your level. This creates a new level variant sets actor in the level that links to the asset you used to create it. This special kind of actor offers a Blueprint interface that you can use to interact with your variants from Blueprint gameplay logic and UMG interfaces that you create in your project. For more information on using the Variant Manager to create a configurator, please see the [Product Configurator](https://dev.epicgames.com/documentation/unreal-engine/product-configurator-template-in-unreal-engine?application_version=5.8) template documentation.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Each level variant sets asset works only with the actors in a single Level. If you open a different level, the Variant Manager UI will no longer affect the objects in that new level.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you need to control actors in multiple different levels, you'll need to create a separate level variant sets asset for each level, and set each one up separately. Or, if you want them to control the same actors in the same ways, you can put all the actors that you need the level variants sets asset to control into a single sublevel, and add that sublevel to both of the levels that need those variants.",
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

## Runtime Blueprint API

The level variant sets actor offers a Blueprint API that you can use to interact with your variants and variant sets at runtime. This API supports two main uses:

- Switching on variants that you identify by name or by index. See [Activating a Variant](https://dev.epicgames.com/documentation/unreal-engine/variant-manager-template-overview?application_version=5.8) below.
- Querying data about the variant sets and variants that you have configured, including their display names. See [Accessing Variant Data](https://dev.epicgames.com/documentation/unreal-engine/variant-manager-template-overview?application_version=5.8) below.

### Activating a Variant

You can switch on any variant in your level variant set if you know either the name or the index value of both the variant and its parent variant set.

The simplest way to switch on a variant is to drag right from a reference to the level variant set actor, find the **Level Variant Sets** category, and choose either **Switch on Variant by Index** or **Switch on Variant by Name**.

![Switch on a Variant by index or by name](https://dev.epicgames.com/community/api/documentation/image/11961070-2de8-425c-b138-a6b86ea13a03)

### Accessing Variant Data

You can access the structure of all variant sets and variants that you've configured in the Variant Manager.

1. Drag right from a reference to the level variant set actor, find the **Level Variant Sets** category, and choose **Get Level Variant Sets**. ![Get Level Variant Sets](https://dev.epicgames.com/community/api/documentation/image/a70e4e25-8c0a-4567-915a-b8c9df055e15)
2. Once you have a reference to the level variant sets asset, drag right from the **Return Value** port and find the **Level Variant Sets** category to access the variant sets set up in the asset. ![Access the Variant Sets](https://dev.epicgames.com/community/api/documentation/image/1926249e-0d14-47b4-868e-b2e7e7aacf53) Use the **Get Variant Set** or **Get Variant Set By Name** node to retrieve a variant set from its index or its name. **Get Num Variant Sets** returns the total number of variant sets configured in the level variant sets asset. You can combine this with the **Get Variant Set** node to loop through all the variant sets: ![Iterate through all configured Variant Sets](https://dev.epicgames.com/community/api/documentation/image/aed61678-e0d0-4a30-bade-b10365bc6a61)
3. Once you have retrieved a reference to a variant set, drag right from its **Return Value** port and find the **Variant Set category** to work with the data the variant set contains. ![Access data in the Variant Set](https://dev.epicgames.com/community/api/documentation/image/7b317727-9376-44f5-bfe5-ef24e036853b) You can use the **Get Display Text** node to retrieve the name you set for the variant set in the Variant Manager UI. You can also access the variants within the variant set using a set of nodes similar to the ones you used to access the variant sets themselves. Use the **Get Variant** or **Get Variant By Name** node to retrieve a variant from its index or its name. **Get Num Variants** returns the total number of variants configured in this variant set. You can combine this with the **Get Variant** node to loop through all the variants in the variant set, just as shown above for looping through variant sets. ![Iterate through all Variants configured in the Variant Set](https://dev.epicgames.com/community/api/documentation/image/bb08e7f3-0bc6-43b6-b88d-f9aa711b4db4)
4. Once you have retrieved a reference to a variant, drag right from its **Return Value** port and find the **Variant** category to get its display name, switch it on, and access its bound actors. ![Access data in the variant](https://dev.epicgames.com/community/api/documentation/image/684a9129-4aef-4b0c-9ff9-e1ec2d833ef5)

This sample Blueprint graph uses the approach outlined above to iterate through all configured variant sets and variants. It prints the name of each variant set and each variant in order to the screen and the output log.

```json
{
  "type": "include",
  "excerpt_id": 2906,
  "excerpt_assignment_id": 3372,
  "blocks": [
    {
      "type": "code_snippet",
      "description": "",
      "snippet_type": "blueprint",
      "title": "accessallvariantdata",
      "code_preview": "Begin Object Class=/Script/BlueprintGraph.K2Node_VariableGet Name=&quot;K2Node_VariableGet_0&quot;\n\n   VariableReference=(MemberName=&quot;LevelVariantSetsActor&quot;,MemberGuid=52B0394D42785F96B24A3E91547CD032,bSelfContext=True)\n\n   NodePosX=2640\n\n   NodePosY=784\n\n   NodeGuid=DE7352A9462BF2FBD4AA3DBB3DD49825\n\n",
      "lines_of_code": 517,
      "id": 186682,
      "url_signature": "eyJzbmlwcGV0X2lkIjoxODY2ODIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1MjoyNiswMDowMCJ9--e281603968bbd71c56975d065d987c38803201304b46dbecd098d0766255bc51",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "R24a",
  "settings": {
    "is_hidden": false
  }
}
```

You could use the same kind of approach to iterate through your variant sets and variants to do something different. With a little imagination and general UMG knowledge, you can use this information to write a UI system that automatically creates UI widgets that reflect the variant sets and variants you have configured in your level variant sets asset.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For background information about working in Blueprints, see <a data-document-id=\"3227503\" href=\"https://dev.epicgames.com/documentation/unreal-engine/blueprints-visual-scripting-in-unreal-engine?application_version=5.8\">Blueprint Visual Scripting</a>. For more about creating user interfaces with UMG, see the <a data-document-id=\"3232310\" href=\"https://dev.epicgames.com/documentation/unreal-engine/creating-user-interfaces-with-umg-and-slate-in-unreal-engine?application_version=5.8\">UMG UI Designer documentation</a>.",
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
