# Level Instancing

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/level-instancing-in-unreal-engine

> Application Version: 5.8

Level Instancing is a level-based workflow designed to improve and streamline the level editing experience. Use the Level Instancing workflow with one or more Actors to create Level Instances that can be placed down and repeated across your world.

This workflow provides the following benefits:

- Level Instances are edited in-context, letting you immediately see how your changes will affect your world. Changes made to one instance are repeated across all instances when saved.
- Reuse a set of Actors as many times as you need: points of interest, houses, interiors, building floors, decoration sets, villages, and standalone gameplay setups. Level Instances are not prefabs. Every instance references the same source Level, and per-instance variation comes from Actor Filters and Property Overrides. For more information, see [Variants](https://dev.epicgames.com/documentation/unreal-engine/level-instancing-in-unreal-engine?application_version=5.8#variants).
- Pack dense, visual-only static setups such as building facades, static buildings, and interior decoration sets into a single optimized Actor. For more information, see [Packed Level Actors](https://dev.epicgames.com/documentation/unreal-engine/level-instancing-in-unreal-engine?application_version=5.8#creating-a-packed-level-actor).
- Production-ready process used across Epic Games' own large open-world titles and in the [City Sample](https://www.fab.com/listings/4898e707-7855-404b-af0e-a505ee690e68) and [Valley of the Ancient](https://www.fab.com/listings/0c19880e-21bd-42ba-8287-1caccc3951b1) demos. Level Instances are used for individual buildings, houses, and points of interest, and Packed Level Actors for hand-crafted hero buildings and rooftop assemblies.

![An image of the City Sample Skyline](https://dev.epicgames.com/community/api/documentation/image/6c946a40-c0a6-4420-8889-dba3275e1927)

_The City Sample skyline._

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Level Instances do not have streaming management or streaming strategies outside of a <b>World Partition</b> main world, although you can use them with standard <b>Level Streaming</b>. Use Level Instances in World Partition Levels with One File Per Actor (OFPA) enabled. A non-OFPA Level Instance that is not embedded streams as a separate Level for every placed instance, which costs performance, and HLODs are not generated for it. For more information, see Level Behavior.",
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

## Creating Level Instances

There are two types of Level Instances:

- **Level Instances**: Collections of Actors that are combined to create a sublevel. Multiple instances of a sublevel can be repeated across your project, something not possible in previous versions of Unreal Engine. Use this type for points of interest and standalone gameplay setups.
- **Packed Level Actors**: A single Blueprint Actor optimized for rendering. Packing converts the **Static Mesh Components** of the Actors in the source Level into **Instanced** **Static Mesh Components** (Hierarchical Instanced Static Mesh Components when a mesh has more than one instance and does not use Nanite) in a Blueprint named `BPP_<LevelName>` whose parent class is `APackedLevelActor`. Nested Level Instances are flattened into the result. Everything else in the source Level is discarded: other component types are not packed, and the Output Log reports `Component 'Name' was not packed` and `Consider using a regular ALevelInstance instead`. Use this type for dense, visual-only setups such as static buildings, facades, and interior decoration sets. A Packed Level Actor streams as one Actor, and its bounds decide which streaming cell loads it, so keep each one smaller than a streaming cell. You can place Packed Level Actors inside Level Instances like any other Actor.

### Creating a Level Instance

You create Level Instances from selected Actors in either the Viewport or the Outliner. You can also drag a Level from the Content Browser into a World Partition Level to create a Level Instance Actor that references that Level.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Build and review Level Instances in a dedicated editor-only Level that contains your project's lighting and post-processing, away from the full world. Add a shared base Level Instance with <b>Is Main World Only</b> enabled so that it loads only when you open the Level Instance on its own, and reuse that setup as a template for new Level Instances. For more information, see <a data-anchor-id=\"27956\" data-document-id=\"3225332\" href=\"https://dev.epicgames.com/documentation/unreal-engine/level-instancing-in-unreal-engine?application_version=5.8#main-world-only-level-instances\">Main World Only Level Instances</a>.",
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

After selecting the Actors, right-click one of them to open the context menu. Navigate to **Level** and, in the **Actor Selection** section, select **Create Level Instance...**. The **New Level Instance** dialog opens.

![Creating a Level Instance with the context menu](https://dev.epicgames.com/community/api/documentation/image/e26cfcd3-b002-42de-8266-c7abb0e229cd)

_Creating a Level Instance with the context menu._

The **New Level Instance** dialog has the following settings:

![The new Level Instance dialog box](https://dev.epicgames.com/community/api/documentation/image/7cb0b618-71ff-41b9-adcd-c8c078200195)

_The new Level Instance dialog box._

| Setting | Description |
| --- | --- |
| External Actors | Enables the One File Per Actor (OFPA) system for the new Level. In a World Partition Level this option is hidden and always enabled; in other Levels it is enabled by default. For more information, see the [One File Per Actor](https://dev.epicgames.com/documentation/unreal-engine/one-file-per-actor-in-unreal-engine?application_version=5.8) documentation. |
| Pivot Type | Sets where the pivot of the Level Instance is located: **Center Min Z**: The center of the Level Instance at its lowest Z value. This is the default. **Center**: The center of the Level Instance. **Actor**: The location of the Actor selected in **Pivot Actor**. **World Origin**: The world origin. |
| Pivot Actor | Selects the Actor that is the pivot point of the Level Instance when **Pivot Type** is **Actor**. |
| Choose Level Instance Template... | Selects the template for the new Level. This option appears only when your project defines Level Instance templates. |
| Always show dialog | Shows this dialog every time you create a Level Instance. When disabled, the editor reuses your last settings without opening the dialog. You can change this in **Editor Preferences > Content Editors > Level Instance**. |

Once you have selected your settings and click **Ok**, you are asked to save the new Level Instance.

This process creates a new **Level Instance** Actor in the level, which replaces the previously selected Actors. This Actor represents the Level that was just created and all transforms applied to this Actor are applied to the Level Instance.

![The new Level Instance Actor replaces the assets in the level](https://dev.epicgames.com/community/api/documentation/image/c79a75f7-2a2a-48ad-bfe4-2c47045fa864)

_The new Level Instance Actor replaces the assets in the level._

The Actors that make up the Level Instance remain visible in the **Outliner** as children of the Level Instance Actor. By default, you cannot select them outside of edit mode.

To select them, enable **Allow Read Only Selection of Level Instance Level Actors** in **Editor Preferences > Content Editors > Level Instance**; in the Viewport, use **Shift + Mouse Scroll Up** and **Shift + Mouse Scroll Down** to move the selection into and out of the Level Instance.

To hide the child Actors, enable the **Hide Level Instance Content** filter in the Outliner. Moving Actors into or out of a Level Instance still requires edit mode.

![The assets are now children of the Level Instance Actor](https://dev.epicgames.com/community/api/documentation/image/0464c366-e88e-45d4-8f9c-b27ad02e27b9)

_The assets are now children of the Level Instance Actor._

The Outliner and Viewport show the state of each Level Instance. A Level Instance's label turns green while you edit it and blue while you edit its Property Overrides, and a Level Instance Overrides column appears in the Outliner when Property Overrides are enabled. The Actor Coloration options Level Color and Level Instance Property Override color Actors in the Viewport by the Level Instance they belong to.

### Creating a Packed Level Actor

Like Level Instances, Packed Level Actors are generated from selected Actors and can be created by right-clicking in the Viewport or the Outliner.

After selecting the Actors, right-click one of them to open the context menu. Navigate to **Level** and, in the **Actor Selection** section, select **Create Packed Level Actor...**. The **New Packed Level Actor** dialog opens.

![Creating a Packed Level Blueprint with the context menu](https://dev.epicgames.com/community/api/documentation/image/59909805-64ae-4c46-9fb2-8e3262b203c4)

_Creating a Packed Level Actor with the context menu._

The dialog has the same settings as the **New Level Instance** dialog. Select your settings and click **Ok**. You are then asked to save the new Level and the new Packed Level Blueprint, which is saved as `BPP_<LevelName>` next to the Level. If the editor cannot create the Blueprint, it logs `Failed to create packed level blueprint. Creating non blueprint packed level instance instead.` and places a Packed Level Actor that is not backed by a Blueprint.

This process creates a new **Packed Level Actor** in the Level, associated with your Packed Level Blueprint. Packed Level Actors have fixed limits: the source Level never loads at runtime, Packed Level Actors never partially load in the editor, they do not support Actor Filters or Property Overrides, and they carry Data Layers on the Actor only.

### Level Instance Settings

The following settings control how Level Instances behave in the editor.

| Setting | Description |
| --- | --- |
| Enable Streaming | Enables streaming for Level Instances. Found in **Project Settings > Editor > Level Instance**. |
| Is Edit in Place Streaming Enabled | Allows editing Level Instances whose Level is partitioned with streaming enabled. Found in **Project Settings > Editor > Level Instance**. For more information, see Editing a Level Instance. |
| Always show dialog | Shows the **New Level Instance** dialog every time you create a Level Instance or Packed Level Actor. Found in **Editor Preferences > Content Editors > Level Instance**. |
| Pivot Type | Sets the default **Pivot Type** of the **New Level Instance** dialog. Found in **Editor Preferences > Content Editors > Level Instance**. |
| Allow Read Only Selection of Level Instance Level Actors | Allows selecting the Actors inside a Level Instance without entering edit mode. Found in **Editor Preferences > Content Editors > Level Instance**. |
| Keep Folders During Break | Sets the default of the **Keep Folders** option when breaking Level Instances. Found in **Editor Preferences > Content Editors > Level Instance**. |

The following console variables are useful when working with Level Instances:

| Console Variable | Description |
| --- | --- |
| `levelinstance.debug.forcelevelstreaming` | Forces every Level Instance to stream as Standalone instead of embedding. The default is 0. |
| `levelinstance.ShouldAutoUpdatePackedBlueprintsOnCommit` | Repacks every Packed Level Blueprint that shares a source Level when you save an edit, not only the one you edited. The default is 0. |
| `wp.Editor.DisableLevelInstanceEditorPartialLoading` | Disables partial loading of Level Instances in the editor. The default is 0. |
| `Editorpaths.Enabled` | Enables experimental Editor Path support. The default is 0. For more information, see Editor Paths. |

## Editing Level Instances

Once created, you can copy Level Instances and Packed Level Actors and place them across your world. Inside a World Partition Level with streaming enabled, embedded Level Instances load partially in the editor, following the loaded region, and load fully when you edit them. Packed Level Actors never partially load. To disable partial loading, set `wp.Editor.DisableLevelInstanceEditorPartialLoading` to 1.

### Editing a Level Instance

To edit a Level Instance, select it in the Viewport, right-click to open the context menu, and under **Level** select **Edit**.

You can also click **Edit** in the **Details** panel, or **Alt + double-click** the Level Instance in the **Outliner**.

For nested Level Instances, the **Edit** submenu (**Context**) lists the selected instance and its ancestors so you can choose which one to edit. Only one Level Instance can be edited at a time, entering edit mode clears the undo history, and the editor loads the instance synchronously while it displays `Loading Level Instance for edit...`.

You cannot edit in place a Level Instance whose Level is partitioned with streaming enabled; the editor reports `Level Instance can't be edited in place because it has streaming enabled`. To allow it, enable **Is Edit in Place Streaming Enabled** in **Project Settings > Editor > Level Instance**.

This grays out all other Actors in your world and makes them unselectable, so you can edit the Level Instance in context. Press **Shift + L** (**Toggle Context Restriction**) to turn the selection restriction off and on.

Entering edit mode loads the entire Level Instance synchronously, even if it was only partially loaded, so keep Level Instances to a manageable size. Prioritize one Level Instance per location over a single world-sized Level Instance, and use Editor-Only Data Layers to organize content by type. Outside edit mode you cannot edit, copy, or view the properties of the Actors inside a Level Instance, which also prevents copying Actors from one Level Instance into another one that you are editing. You can, however, change the visibility of those Actors from the Outliner without entering edit mode.

![All other Actors are grayed out while editing a Level Instance in the Viewport](https://dev.epicgames.com/community/api/documentation/image/0bf1ce00-7759-4b42-a44d-b495f5cecdbd)

_All other Actors are grayed out while editing a Level Instance in the Viewport._

When you finish, select the Level Instance Actor in the **Outliner** and click **Save** in the **Details** panel. **Save** is also available in the editor mode toolbar and in the context menu under **Level > Current Edit**. To discard your changes instead, click **Cancel**.

![Clicking Commit Changes in the Details Panel saves your Level Instance changes](https://dev.epicgames.com/community/api/documentation/image/abfa3d5d-da00-427d-a91d-f5cf2a4feb2b)

_Clicking Save in the Details panel saves your Level Instance changes._

To discard changes, click **Cancel** in the **Details** panel. If you moved Actors into or out of the Level while editing, you cannot discard the edit; the editor reports `Can't discard edit because some actors were moved from/to level while editing`.

Pressing **Esc** from the Details panel opens the prompt `Unsaved Level changes will get discarded. Do you want to save them now?` with **Yes**, **No**, and **Cancel**. Selecting **No** will discard your changes, and selecting **Cancel** will return you back to the Details panel to continue editing.

Any changes made to a Level Instance propagate to all copies of the Level Instance in your world.

### Editing a Packed Level Actor

To edit a Packed Level Actor, locate an instance of it in the **Outliner** and click **Edit** to edit its source Level in context, as for a Level Instance.

You can also open the Packed Level Blueprint in the Blueprint Editor by double-clicking it in the **Content Browser**. When you save an edit, the editor repacks the Blueprint you edited. Other Packed Level Blueprints that share the same source Level are repacked only if `levelinstance.ShouldAutoUpdatePackedBlueprintsOnCommit` is set to 1 (the default is 0).

To repack manually, use **Update Packed Blueprint** in the Actor's context menu, **Build > Packed Level Actor > Pack Level Actors**, or **Update Packed Blueprints** in the Content Browser.

![The Blueprint Editor window showing the selected Packed Level Actor.](https://dev.epicgames.com/community/api/documentation/image/eaee0df6-1a64-4d5e-b474-ee11caeed810)

_The Blueprint Editor window showing the selected Packed Level Actor._

Any changes to the source Level propagate to every Packed Level Actor that uses the Blueprint. Repacking updates only the Instanced Static Mesh Components of the Packed Level Blueprint, so components, variables, and graphs that you add in the Blueprint Editor persist across repacks.

### Breaking Level Instances

Breaking a Level Instance removes the Level Instance Actor or Packed Level Actor from the world and replaces it with the Actors that it contains. It does not delete the Level or the Packed Level Blueprint from the Content Browser.

To break one or more selected Level Instances, right-click one of them and select **Level > Break**. In the **Break Level Instance(s)** dialog, set **Depth** (use 1 to break only the top-level instance and keep nested Level Instances intact) and **Keep Folders** (keeps the Outliner folders of the released Actors), then click **Break Level Instance(s)** and confirm the prompt.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This operation cannot be undone.",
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

Not every Actor is released. The Level's default brush, its World Settings, and Actors with **Is Main World Only** enabled are dropped, and the released Actors inherit the Data Layers of the Level Instance Actor. You cannot break a Level Instance while it is being edited or overridden, or when a nested Level contains Level Blueprint logic; the editor reports `Failed to completely break Level Instance because some children have Level Scripts`.

### Editor Paths

By default, Actors outside a Level Instance cannot reference Actors inside it. Editor Paths (experimental) let objects in the persistent world or in a parent Level Instance reference objects inside a Level Instance, including nested ones, through the standard reference picker. The editor resolves the paths when it generates streaming for Play In Editor and when cooking, so the references point at the embedded Actors.

To enable Editor Paths, set `Editorpaths.Enabled` to 1 under `[SystemSettings]` in your project's `DefaultEngine.ini`. The default is 0.

## Variants

Level Instances are not prefabs. Every instance references the same source Level, and editing one changes all of them. Two features give individual instances controlled variation without duplicating the Level.

### Actor Filters

Actor Filters (experimental) include or exclude Actors per Level Instance using Data Layers. To enable them, turn on **World Partition Actor Filters** in **Editor Preferences > Experimental**.

In the source Level, Private Data Layers and Data Layer Instances that are set to support Actor filtering appear as filters on every Level Instance Actor that references the Level. Each filter has a default state, and each Level Instance Actor can override it. Actor Filters are static: the editor applies them when it generates streaming for Play In Editor and when cooking, and filtered-out Actors are removed from the game entirely. Use them for alternate layouts, decoration sets, lighting sets, decals, and style changes.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "&nbsp;&nbsp;For content that you need to toggle at runtime, use Runtime Data Layers instead.",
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

Actor Filters are available only on embedded Level Instances. They are not available on Standalone Level Instances or on Packed Level Actors.

To reuse a configured set of filters, right-click a Level in the **Content Browser** and select **New Blueprint...**. This creates a Blueprint named `BP_<LevelName>` with the Level preset. Set its filters, then place the Blueprint like any Level Instance.

### Property Overrides

Property Overrides (experimental) let you change properties of the Actors inside one Level Instance without changing the source Level or any other instance. Overrides work on World Partition Level Instances in World Partition worlds, including nested instances, and can be restricted with a policy class. They are not available on Packed Level Actors.

To enable Property Overrides, turn on the Level Instance Property Overrides editor flag, and set a policy class in your project's DefaultEngine.ini. There is no Project Settings entry for the policy class:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "[/Script/Engine.LevelInstanceSettings]\n\nPropertyOverridePolicyClass=/Script/Engine.LevelInstancePropertyOverrideSamplePolicy",
  "lines_of_code": 3,
  "id": 234616,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzQ2MTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyMDoxNiswMDowMCJ9--73433de4c6cdad22bbe0fc315c57853c2571ed7a61eadb8621e7b6d7e44c25db",
  "settings": {
    "is_hidden": false
  }
}
```

The sample policy allows every property to be overridden. To restrict overrides, create your own policy class and override `CanOverridePropertyImpl`; returning false prevents the property from being serialized as an override and makes it read-only in the Details panel.

To override properties, right-click the Level Instance and select **Level > Override**. The Level Instance enters override mode, which works like edit mode but highlights the instance in blue instead of green in the **Outliner**. Select Actors inside the Level Instance and change their properties, then click **Save** to keep the overrides or **Cancel** to discard them. To remove all overrides from an instance, click **Reset Overrides**.

### Main World Only Level Instances

Enable **Is Main World Only** on a Level Instance Actor to load it only when its owning Level is loaded directly as the main world. Use this for content that you want to see while working on a Level Instance by itself, such as base lighting in a building template, but that must not be included when the Level Instance is placed in the game world. Actors with **Is Main World Only** enabled are dropped when a Level Instance is embedded or broken.

## Level Instances at Runtime

### Data Layers

Level Instances and Packed Level Actors support World Partition: Data Layers.

The Actors inside a Level Instance inherit the Data Layers assigned to the **Level Instance Actor**. Actors inside the Level Instance can also have their own Data Layers, but only Data Layers that have an instance in the main world take effect. When you create a Level Instance, only non-private, non-external Data Layer assets that have an instance in the source world are copied into the new Level. External Data Layer assignments are removed from the moved Actors and are set on the Level Instance Actor only when all of the moved Actors shared them. Packed Level Actors carry Data Layers on the Actor only.

For example, a Level Instance that contains the assets to create a house point of interest can be assigned to a Neighborhood data layer. The Level Instance can also contain holiday themed items that are assigned to different holiday data layers that are only visible when that data layer is enabled.

### Level Behavior

Each Level Instance Actor defines how its content streams at runtime with the **Level Behavior** property, in the **Level** category (advanced) of the Details panel. The values are **Embedded** (the default) and **Standalone**. Packed Level Actors do not use Level Behavior: a Packed Level Actor is a single Actor and streams like any other Actor, based on its bounds.

Which behaviors a Level supports depends on whether the Level is partitioned, uses One File Per Actor (OFPA), and has streaming enabled:

| Partitioned | OFPA | Streaming Enabled | Embedded | Standalone |
| --- | --- | --- | --- | --- |
| No | No | N/A | Yes | Yes |
| No | Yes | N/A | Yes | Yes |
| Yes | Yes | No | Yes | Yes |
| Yes | Yes | Yes | Yes | Yes |

#### Embedded

When **Level Behavior** is **Embedded**, the Level Instance exists only in the editor. When the editor generates streaming for Play In Editor and when cooking, the Level Instance Actor is discarded and its Actors are added to the World Partition grid of the owning world, where they also join its HLODs. This is the default and the recommended way to stream Level Instance content.

Embedding requires the source Level to use One File Per Actor (OFPA) or, for a non-OFPA Level, to have been saved with Actor metadata. If a non-OFPA Level is not compatible, the Level Instance silently falls back to Standalone streaming and the streaming generation log reports `is not using external actors, resave level to add compatibility`; resave the Level to fix it. Embedded non-OFPA Levels support HLODs, but not Data Layers on the Actors they contain. To force every Level Instance to stream as Standalone for testing, set **levelinstance.debug.forcelevelstreaming** to 1.

Because embedded Actors are broken into the owning world, Level Instances do not support Level Blueprints. Static lighting with CPU Lightmass (experimental) supports World Partition Levels and Level Instances, including both lightmaps and volumetric lightmaps.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Some Actors that do not use OFPA are lost when a Level Instance is embedded. The Level's World Settings, its default brush, and Actors with <b>Is Main World Only</b> enabled do not exist at runtime, and the engine does not warn about it. Do not rely on these Actors, or set <b>Level Behavior</b> to <b>Standalone</b> when you need them.",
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

#### Standalone

When **Level Behavior** is **Standalone**, the Level Instance is kept as a block and streams as its own Level when the World Partition cell that contains the Level Instance Actor loads. Any Level can be Standalone, including Levels that use OFPA. If the Standalone Level is itself partitioned with streaming enabled, it runs its own World Partition as a sub-world partition and streams its content from its own grid, which suits large, distinct locations with their own streaming needs inside a larger world.

The HLODs of a Standalone Level Instance are visible before the Level streams in only when Standalone HLOD (experimental) is enabled. Actor Filters are not available on Standalone Level Instances.

Standalone streaming has an added runtime cost because every instance adds a Level to stream. Avoid a high density of Standalone Level Instances.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Embedded Level Instances with <a data-document-id=\"3225384\" href=\"https://dev.epicgames.com/documentation/unreal-engine/world-partition-data-layers-in-unreal-engine?application_version=5.8\">World Partition: Data Layers</a> approximate what dynamically loaded Levels did before. Use Actor Filters for static variation that is baked when streaming is generated, and Runtime Data Layers for content that you toggle in game.",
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
