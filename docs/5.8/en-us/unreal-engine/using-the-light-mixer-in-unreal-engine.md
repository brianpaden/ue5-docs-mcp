# Light Mixer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-light-mixer-in-unreal-engine

> Application Version: 5.8

The **Light Mixer** provides a dedicated interface tailored to the creative requirements for lighting. Artists can isolate lights, change their visibility, and have relevant settings readily available to achieve a desired look. Lights can also be grouped into collections for quicker access to groups of lights.

The Light Mixer focuses on management of standard [Light Types](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) and is complementary to the [Environment Light Mixer](https://dev.epicgames.com/documentation/unreal-engine/environment-light-mixer-in-unreal-engine?application_version=5.8), which focuses on environment lighting components, such as sky, clouds, atmosphere lights, and skylight.

The Light Mixer panel displays all the lights that exist in the currently loaded Level and its sub-levels. It even shows lights that are components of existing scene Actors or inside Blueprints. You can specify which light parameters you want to display in the panel and change their values directly within this panel.

![Light Mixer Panel](https://dev.epicgames.com/community/api/documentation/image/62380e87-4a6a-461b-bb1d-97eb7fb5682b)

## Light Mixer Interface

Open the Light Mixer from the Editor main menu by selecting **Window > Light Mixer**.

The **Light Mixer** interface consists of these elements:

![Light Mixer Interface](https://dev.epicgames.com/community/api/documentation/image/f5f9c082-eae9-4de9-88e7-3676afd09d26)

1. [Toolbar](https://dev.epicgames.com/documentation/unreal-engine/using-the-light-mixer-in-unreal-engine?application_version=5.8#toolbar)
2. [Light Mixer Panel](https://dev.epicgames.com/documentation/unreal-engine/using-the-light-mixer-in-unreal-engine?application_version=5.8)

### Toolbar

The **Toolbar** is where you can add different types of lights to the scene, and to the list of lights in this component panel.

![Light Mixer Toolbar](https://dev.epicgames.com/community/api/documentation/image/b3379788-bf24-46b0-b4c6-21b09afd4abc)

You can do the following from the Toolbar:

- Add Lights to the scene.
- Filter Lights using the Search bar.
- Sync the Lights in the Level with Light Mixer.
- Toggle Light Mixer options.
- Manage Light Collections.

### Sync Selection

The **Sync Selection** toggle synchronizes the Light selection in the Light Mixer to the Outliner selection.

![Light Mixer Toolbar Sync Selection button](https://dev.epicgames.com/community/api/documentation/image/aa91f24e-200b-400f-8cea-427361fc5b92)

If enabled, clicking items in the Light Mixer list also selects the same items in the Outliner.

[Video: 1_v6xh0bvx](https://dev.epicgames.com/community/api/cms/videos/1_v6xh0bvx/embed.html)

You can use **Alt + Click** to select items only in the Light Mixer list without selecting them in the Outliner.

If this option is disabled, selections will not synchronize unless you hold down the **Alt** key while clicking lights in the Light Mixer.

### Settings Menu

The Light Mixer **Settings** menu contains options to configure the list view and which world it shows.

![Light Mixer Panel toolbar setting menu](https://dev.epicgames.com/community/api/documentation/image/cfef35f0-fcee-46d3-843b-df60a00b0150)

The **Settings** menu contains the following options:

![Light Mixer settings dropdown menu options.](https://dev.epicgames.com/community/api/documentation/image/18465775-edd6-413e-bef3-c9b41b4a8d1a)

- **List View Options** to choose whether the Light Mixer panel shows lights in their folder hierarchy (**Folders**) or as a flat list (**No Folders**).
- **Open Generic Object Mixer Instance** opens a blank panel for development purposes. This underlying toolset is used to make panels similar to the Light Mixer and Environment Light Mixer panels composed of different objects that can be edited in a singular place.
- **Clear Solo States** removes the solo state from every light in the list.
- **Always Frame Selection** scrolls the list to a light when you select it in the viewport.
- **Project Settings** shows the Object Mixer settings inline, including **Sync Selection** and **Hybrid Row Policy**.
- **Choose World** sets which world the Light Mixer lists lights from.

## Managing Lights

The **Light Mixer** panel is where you can manage and edit Lights in your scene.

### Filtering Lights

Use the **Search Filter** at the top of the Light Mixer panel to filter lights or objects by name.

![Light Mixer Search Filter](https://dev.epicgames.com/community/api/documentation/image/71f3a189-e8d3-4b28-90b7-015b47c2a572)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For large scenes with many lights, filtering lights with search can speed up workflows.",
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

### Selecting Multiple Lights

You can select one or more Lights using the following keyboard shortcuts:

[Video: 1_3b5mq6k8](https://dev.epicgames.com/community/api/cms/videos/1_3b5mq6k8/embed.html)

- Individually select Lights by holding **Ctrl** and clicking them.
- Select groups of Lights by clicking one, then holding **Shift** and selecting another light in the list. Any objects between the first clicked and last clicked will be selected as a group.

You can deselect individual Lights or groups of Lights in the same manner.

### Editing Multiple Lights

By selecting multiple Lights at once, you can change the values of their shared attributes from within the Light Mixer panel without having to update each Light individually. Editing multiple Lights' attributes simultaneously can speed up your workflow for lighting and editing scenes. This includes being able to isolate lights and change light visibility to work on areas of your Level.

[Video: 1_2r8zyrea](https://dev.epicgames.com/community/api/cms/videos/1_2r8zyrea/embed.html)

### Light Visibility

Toggling the visibility (or muting) Lights will turn them off and on in a non-destructive way. Click the **Eye** icon to toggle the visibility of the selected Light or Lights.

[Video: 1_bpg9k7e6](https://dev.epicgames.com/community/api/cms/videos/1_bpg9k7e6/embed.html)

### Isolating Lights

There is an option to isolate (or **Solo**) any selected Light(s) so that only they are visible. This way, you can quickly see the lighting influences from one or more lights in the scene in a non-destructive way. Lights can be isolated individually or as a group when the parent object or folder is isolated.

Click the **Dash ( - )** icon under the **Headphones** column to toggle the **Visibility** flag of all unselected Lights in the scene. When a Light is set to Solo, the dash is replaced by the Headphones icon. Clicking the **Headphones** icon next to a light that is set to **Solo** will re-enable visibility of all other lights in the scene.

[Video: 1_2zaracrx](https://dev.epicgames.com/community/api/cms/videos/1_2zaracrx/embed.html)

### Adding Lights

Use the **Add** button to add directional, spot, point, or rectangular area lights to the scene, which you can then click and drag into place.

![Light Mixer toolbar Add lights dropdown selection.](https://dev.epicgames.com/community/api/documentation/image/fee1155c-d1c8-4bfb-bf18-7177a700e151)

Alternatively, you can drag any one of the light types directly from the menu into the scene to place it.

[Video: 1_1z2qd2a6](https://dev.epicgames.com/community/api/cms/videos/1_1z2qd2a6/embed.html)

## Light Context Menu

The right-click **Context Menu** looks and works similarly to the one used in the Outliner.

![Light Mixer panel component context menu.](https://dev.epicgames.com/community/api/documentation/image/f011a3bc-afd0-4331-b62c-03fd5b7d5503)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "One additional option provided by the Context Menu is to <strong>Select or Add Collection</strong>, which you can read about in the <a data-document-id=\"4987145\" href=\"https://dev.epicgames.com/documentation/unreal-engine/using-the-light-mixer-in-unreal-engine?application_version=5.8\">Light Collections</a> section below.",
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

### Edit Options

Use the **Edit** menu to **Cut**, **Copy**, **Paste**, **Duplicate**, **Delete**, and **Rename** lights. Alternatively, you can use keyboard shortcuts (like Ctrl+X, Ctrl+V, and so on) in place of the menu options.

### Replacing Lights

Use the **Replace Selected Actors With** option to replace a selected Light with another Light. You can even replace them with other Actors in the list that are not lights. All Actors in the list must have at least one light as a child component.

### Reparenting Lights

There are two ways to reparent one or more lights:

- **Drag and Drop Method** Select the Lights you want to reparent and drag them over the listed object you want them to be parented to.
- **Attach to Method** Select the Lights you want to re-parent. Right-click the selected Lights and, from the context menu, select **Attach To**. Select an Actor from the list you want to reparent the Lights to.

## Light Collections

[Collections](https://dev.epicgames.com/documentation/unreal-engine/filters-and-collections-in-unreal-engine?application_version=5.8) serve as a way to organize Assets into groups into non-destructive user-defined sets. In the Light Mixer panel, you can use this same workflow to make a collection of lights to speed up lighting workflows by organizing and isolating lights that you frequently change for easier access.

All the lights in the scene automatically belong to a default light collection called **All**. This particular collection category doesn't appear until another collection is created.

### Creating a Light Collection

Create Light Collections using the right-click **Context Menu** in the Light Mixer panel.

[Video: 1_6nzevkxv](https://dev.epicgames.com/community/api/cms/videos/1_6nzevkxv/embed.html)

1. Select one or more lights in the **Light Mixer** panel.
2. Right-click the selected lights to open the **Context Menu**.
3. Click **Select or Add Collection**.
4. In the text field, give the collection a **Name** and press **Enter** to confirm.

The newly created Light Collection will be listed between the Search Filter and Light Mixer Panel columns. There is no limit to the number of Light Collections you can create to help manage your scene.

![Light Mixer Light Collections](https://dev.epicgames.com/community/api/documentation/image/7673640f-890c-442f-bc0e-4cee1f84120b)

### Viewing a Light Collection

You can view a Light Collection by clicking its name in the **Collections** bar under the Search. Clicking a collection shows only the Lights and components belonging to that collection. The **All** collection restores all the lights to the Light Mixer panel.

### Adding Lights to a Light Collection

Add lights to Light Collections using the right-click **Context Menu**. The workflow is the same as creating a collection, except that you can choose from a list of existing Light Collections to add a light to instead of creating a new collection.

[Video: 1_mb0atfkq](https://dev.epicgames.com/community/api/cms/videos/1_mb0atfkq/embed.html)

From the **Context Menu** next to **Select or Add Collection**, under the text field, find an existing Light Collection from the list to add the Lights to, and check the box next to the Collection to add the Lights to it. You can also drag the selected lights onto a collection's button in the Collections bar.

Lights are not exclusive to a single Light Collection. You can have as many collections as you need and the same Lights can belong to any of them.

### Removing Lights from a Light Collection

Remove lights from Light Collections using the right-click **Context Menu**. The workflow is the same as creating a collection, except that you are changing the selection of collections the Light belongs to.

[Video: 1_ozbfs90b](https://dev.epicgames.com/community/api/cms/videos/1_ozbfs90b/embed.html)

In the **Context Menu** next to **Select or Add Collection**, under the text field, uncheck any Light Collections to remove the selected Lights from those collections.

### Deleting, Duplicating, and Renaming Light Collections

Right-click the tab of any Light Collection to **Delete**, **Duplicate**, or **Rename** that collection. You can undo these operations.

![Light Mixer light collection right-click options to delete, duplicate, and rename.](https://dev.epicgames.com/community/api/documentation/image/d9bfb802-5c76-44fe-8605-5dbb1f96a111)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <strong>All</strong> Light Collection is the only one that cannot be deleted, duplicated, or renamed. Right-clicking it will not expose these options.",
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

### Reordering Light Collections

Reorder Light Collections by left-clicking and dragging them to a new position.

[Video: 1_ozbfs90b](https://dev.epicgames.com/community/api/cms/videos/1_ozbfs90b/embed.html)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The <strong>All</strong> Light Collection is the only one that cannot be reordered.",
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

## Customizing Light Mixer

The Light Mixer provides a customizable list of light attributes to display in the panel. You can add and remove light attributes to fit the needs of your workflow by exposing the most important light information and the options you need most frequently for editing.

![Light Mixer panel overflow menu to add user-editable light attribute columns.](https://dev.epicgames.com/community/api/documentation/image/2131542d-227f-4068-8985-3abff725232c)

*The light attributes available to choose from to add to the Light Mixer panel.*

### Adding and Removing Light Attributes

The attributes columns list Light attributes for quick access without the need to go back and forth between the Details panel and Light Mixer panel.

[Video: 1_6bh0d82x](https://dev.epicgames.com/community/api/cms/videos/1_6bh0d82x/embed.html)

You can add and remove light attributes by moving the mouse over any **Column** header and clicking the **Overflow Menu** icon (it looks like three vertical dots), which opens a list of user-editable Light attributes. You can perform these actions in the attributes list:

- **Restore Default Columns** resets the columns to the Light Mixer's defaults.
- **Add** a column for the selected attribute by enabling the checkbox next to the Light attribute.
- **Remove** a column for the selected attribute by disabling the checkbox next to a Light attribute that has an enabled checkbox.
- **Search** for a particular attribute by starting to type when the attribute list is open. A search filter will replace the menu and then only display results that match your search terms.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Currently, when you add any attribute columns to the Light Mixer panel, columns are added in the order in which they appear in the list. Column placement will be configurable in a future release.",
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

## Lights as Components

The Light Mixer lists and displays Lights that are components of other Actors and Blueprints in the scene. You can edit the Lights contained within these other Actors and Blueprints like any other light in the scene, but you can't move or reparent them within the Light Mixer panel.

### Lights Contained Inside Other Actors

You can add Lights to scene Actors as components using Level's Details panel. These Lights will be listed as components in the Light Mixer Panel, along with their parent Actor.

![Scene Actor example with two Light Components being viewed in the Outliner and the Light Mixer.](https://dev.epicgames.com/community/api/documentation/image/1f5c04f1-b051-4b20-b632-69611e32d424)

This is an Actor in the scene that has two Point Lights as components.

![Scene Actor with two Light Components viewed in the Level's Details panel.](https://dev.epicgames.com/community/api/documentation/image/2751a0dc-0f22-4b54-bab9-abfa63bb94c8)

The Light Mixer recognizes that this Actor has two Lights as components and lists them in the Light Mixer panel, along with the Actor they are components of.

![Scene Actor with two Light Components viewed in the Light Mixer's list of lights as individual editable line entries.](https://dev.epicgames.com/community/api/documentation/image/56bcd199-5057-451c-ac21-cf771030b8f9)

If the Actor only has a single Light as a component, it collapses into a single editable line. To change this, set **Hybrid Row Policy** in the **Project Settings** section of the **Settings** menu.

![Scene Actor with a single Light Component viewed in the Light mixer's list of lights as a single editable line entry.](https://dev.epicgames.com/community/api/documentation/image/7c48f15a-431a-4819-ac54-3d98692585eb)

### Lights Contained Inside Blueprints

Lights contained within a Blueprint Actor as a component are listed in the Light Mixer. You can also click the Blueprint to open it for editing directly in the Blueprint Editor.

![Blueprint Asset example with two Light Components being viewed in the Level's Details panel and the Light Mixer.](https://dev.epicgames.com/community/api/documentation/image/3a3fd1ce-68d1-4380-bb75-d7675dafbd4e)

This is a Blueprint that has two Point Lights as child components of a Static Mesh component.

![Blueprint Editor showing a component with two Light Components.](https://dev.epicgames.com/community/api/documentation/image/6dd0e46b-2046-493e-aedc-8a5cab6cd535)

When this Blueprint is added to a Level, the Light Mixer recognizes that it contains Lights as components and lists them in the Light Mixer panel.

![Blueprint with two Light Components viewed in the Light Mixer's list of lights as individual editable line entries.](https://dev.epicgames.com/community/api/documentation/image/39ca6f82-75cd-4370-9256-ef1132dbe10d)

If the Blueprint only contains a single Light, it collapses into a single editable line.

![Blueprint with a single Light Component viewed in the Light mixer's list of lights as a single editable line entry.](https://dev.epicgames.com/community/api/documentation/image/3e201890-f806-4a78-9fea-eeed6695e3ab)
