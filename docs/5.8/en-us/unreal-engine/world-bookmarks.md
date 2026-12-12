# World Bookmarks

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/world-bookmarks

> Application Version: 5.8

## Overview

In Unreal Engine, viewport bookmarks and **World Bookmarks** serve different purposes. Viewport bookmarks (Ctrl+0 to Ctrl+9) store camera positions in the Level Editor viewport so you can jump between them. World Bookmarks are assets that capture the state of the editor, including the world, the camera, the loaded World Partition regions and Location Volumes, Data Layer states, and the Actor Editor Context, so you can return to a working context later or share it with your team.

A World Bookmark stores the state of the following editor systems:

- The active world
- Camera location, rotation, and field of view (FOV)
- Loaded regions and Location Volumes in a partitioned world
- Data Layer states
- Actor Editor Context
- Category

The **World Bookmarks** panel lists your bookmarks and lets you organize them into folders and categories. Every World Bookmark is an asset that you share through source control like any other asset; a bookmark is local only while it stays in an uncontrolled changelist. Favorites and recently used bookmarks are stored in your user settings, not in the asset.

If you delete a level that World Bookmarks reference, the editor asks whether to delete those bookmarks as well.

You can also capture and restore bookmarks as text with console commands, for example to attach a location to a bug report. See Using Console Commands below.

## Creating a World Bookmark

A bookmark captures the editor state at the moment you create it, so set up that state first: save the level, then position the viewport camera and load the regions and Data Layers you want the bookmark to restore.

1. From the main menu, select **Window > World Partition > World Bookmarks**.
2. In the **World Bookmarks** panel, click **+**. ![World Bookmark window with the plus sign button in the upper right of the window.](https://dev.epicgames.com/community/api/documentation/image/041e5007-70f9-429f-bc51-80a2e4108168)
3. Select or create a folder for the bookmark and click **Save**. The new bookmark appears in that folder and is selected in the World Bookmarks panel. ![Image of the World Bookmark icon in a folder in the Content Browser.](https://dev.epicgames.com/community/api/documentation/image/a90548ed-cbbd-4c83-a1dc-01494f2e99c7)

You can also create a bookmark from the Content Browser with **Add > World > Bookmark**, or by right-clicking a folder in the World Bookmarks panel and selecting **Create Bookmark**. In the Content Browser, double-clicking a bookmark opens it in the asset editor rather than loading it; to load it from there, right-click the bookmark and select **Load Bookmark**.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If the level is unsaved or Play In Editor is running, the editor can’t capture the state and creates an empty bookmark. Save the level, then right-click the bookmark and select <b>Update Bookmark</b> to capture the current editor state. Use Update Bookmark any time you want to recapture an existing bookmark.&nbsp;&nbsp;",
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
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "World Bookmarks are assets, so you can move, rename, delete, and share them like other assets.",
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

## World Bookmark Settings

### Individual Settings

Select a bookmark in the **World Bookmarks** panel (**Window > World Partition > World Bookmarks**) to show its properties in the panel’s details view. Each World Bookmark stores the following:

- **World**: The level the bookmark belongs to. Read-only.
- **Category**: The category used to group and filter bookmarks.
- **Camera**: The location, rotation, and field of view of the active viewport.
- **World Partition**: The loaded editor regions and Location Volumes.
- **Data Layers**: Which Data Layers are loaded and which are not.
- **Actor Editor Context**: The current folder, current Data Layers, and content bundle. **Apply Context on Load** controls whether the context is restored when you load the bookmark. The context itself is read-only.

You can edit Category, Camera, World Partition, Data Layers, and Apply Context on Load directly in the details view. World and the Actor Editor Context are read-only. To recapture every value from the current editor state, right-click the bookmark and select **Update Bookmark**.

![Image of World Bookmark settings menu.](https://dev.epicgames.com/community/api/documentation/image/5f2cb745-5488-4aab-9ade-fd0ae21e1824)

### Global Bookmark Settings

In the **World Bookmarks** panel, click the **Settings** (cog) icon to change how the panel lists bookmarks. These settings change only the panel view, not the bookmarks themselves.

To show or hide the list columns (Favorite, Recently Used, Name, World, and Category), right-click the column header. The World column is hidden by default.

To define the categories that bookmarks can use, go to **Project Settings > Editor > World Bookmark > Bookmark Categories** and give each category a name and a color. These are saved to DefaultEditor.ini so your whole team shares them. You can also create a category from a bookmark’s **Category** dropdown by selecting **New Category...**.

![Image of the global settings icon (cog).](https://dev.epicgames.com/community/api/documentation/image/a7767737-27e2-4461-b785-0f0d33c129ff)

| Setting Name | Description |
| --- | --- |
| View Type |   |
| **List** | Provides a list of all the bookmarks according to the show settings. |
| **Tree** | Provides a tree view of the World Bookmarks asset locations. |
| Show |   |
| Show Only For Current World | Displays only bookmarks that belong to the current world. This is on by default, so bookmarks for other maps are hidden until you clear it. |
| Show Only Uncontrolled Bookmarks | Displays only local bookmarks that are kept in an uncontrolled changelist. |
| Show Only Favorite Bookmarks | Displays only bookmarks that were flagged as favorite. |
| Show Only Last Recently Used Bookmarks | Displays only bookmarks that you used recently. |
| Last recently used items | Sets how many recently used bookmarks to show, from 0 to 10. The default is 5. |

## Loading and Managing Bookmarks

To load a bookmark, double-click it in the **World Bookmarks** panel. The editor restores the bookmark’s world, camera, loaded regions, and Data Layer states. Right-click a bookmark for these options:

- **Load Bookmark**: Restores the full bookmark.
- **Update Bookmark**: Recaptures the current editor state into the bookmark.
- **Play From Here**: Restores the world and camera only, then starts Play In Editor.
- **Move Camera Here**: Moves the viewport camera to the bookmark’s camera position without changing loaded regions or Data Layers.
- **Add to Favorite / Remove from Favorite**: Flags the bookmark so you can filter the panel to your favorites.
- **Find in Content Browser, Rename, Delete, Move to New Folder**: Standard asset management.

If the bookmark belongs to a different world, the editor asks you to confirm, then prompts you to save any unsaved packages before it opens that world. Move Camera Here also opens the other world first. Loaded regions are additive: the bookmark’s regions load, and nothing that is already loaded is unloaded. Data Layers in the bookmark are loaded or unloaded to match it, any other Data Layers reset to their initial loaded state, and all Data Layers reset to their initial visibility.

### Default and Home Bookmarks

The editor can apply a bookmark for you automatically:

- Default Bookmark (World Settings > Bookmark) applies whenever the level opens. The bookmark must belong to that level; otherwise the editor clears the setting and shows an Invalid default bookmark notification.
- Home Bookmark (Editor Preferences > General > World Bookmark) applies when the editor starts without a map.

Both are controlled by **Enable Default Bookmarks** and **Enable Home Bookmark** in Editor Preferences, which are on by default.

## Using Console Commands

You can also capture and restore World Bookmarks as text. Enter these commands in the editor console. The available commands are WorldBookmark.Capture, WorldBookmark.CaptureToClipboard, WorldBookmark.Restore, and WorldBookmark.RestoreFromClipboard.

![Image of command line options for World Bookmarks.](https://dev.epicgames.com/community/api/documentation/image/b527446e-51c7-409e-b527-4f985e992af5)

**WorldBookmark.Capture** captures the current editor state as a bookmark and prints it to the Output Log:

![Image of command line showing the world bookmark capture command.](https://dev.epicgames.com/community/api/documentation/image/a0e32eb0-dbb0-4d22-8296-13d1d9d6b13f)

**WorldBookmark.CaptureToClipboard** captures the current editor state and copies it to the clipboard as a text argument that you can restore with **WorldBookmark.Restore** or **WorldBookmark.RestoreFromClipboard**.

`WorldBookmark.Restore` restores a bookmark from an argument created with `WorldBookmark.Capture`. For example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "WorldBookmark.Restore BMAMgBAAD5AAAAeJyFj9FOwjAUhl9l6TV0hbWOcbc0w5sJi0S9MMbUrjFLSk/TVsWQvbsdKIGg8a75z/ef83WHfBBBeTR/3KFnroX3S7FRaI7StXSdDemdcUroqsUP4HRbtV0Atx46aIQ+hmhgr2MnXXTOh0Y5D4Y3TXojrD/Nqq3YWK1ijH9NUT/6T6GU8fhBgYMJahvOfcTFfD/hoLWSoQMTly7BDOhLaa3+vFy4MjWI+Kfg3tSfQrV6V/pQwydvHiknzpXkPqtBiu/7OZ3mOKPJeMYoxaRI2IxleMqO7C2EH3ac5ZgVyYRMML1KCCbkSC1W96V51dGqIP1T/wVQI52J======================================================",
  "lines_of_code": 1,
  "id": 233897,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM4OTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozMDozMiswMDowMCJ9--bb5a66e12b3d725e45f031baee66570def0368b50f76dd6623a5a0b501b0aa6b",
  "settings": {
    "is_hidden": false
  }
}
```

`WorldBookmark.RestoreFromClipboard` restores a bookmark from the argument currently in your clipboard.

Restoring from the console skips the World Bookmarks panel’s confirmation when the bookmark belongs to a different world and goes straight to the prompt to save unsaved packages.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "There is a known issue where loaded regions restored from a text argument lose their vertical extent, because the export writes each region’s maximum Z as its minimum Z. When region height matters, share the bookmark asset instead of the text.",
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

## Best Practices

World Bookmarks work best as part of a wider World Partition workflow. The following practices come from the World Building Guide and from how Epic teams use bookmarks on large worlds.

### Start in a Ready-to-Work Context

Set a default bookmark for each level in **World Settings > Bookmark > Default Bookmark**. Everyone who opens the level starts at that camera position with the same regions and Data Layers loaded, rather than an empty world. Set a personal **Home Bookmark** in **Editor Preferences > General > World Bookmark** to open your usual working area when the editor starts without a map.

### Load Only What You Need

The editor does not stream content around the camera. In a large partitioned world, load only the regions you are working in, using the World Partition Editor or Location Volumes. Loading very large areas in a dense world is not limited by a memory budget and can crash the editor.

A World Bookmark captures the loaded regions and Location Volumes at the time you create or update it, so you can return to a working set in one step instead of reloading it by hand. Create a bookmark for each area you return to often, and update it when your working set changes.

### Organize Bookmarks with Categories

Define a shared set of categories in **Project Settings > Editor > World Bookmark > Bookmark Categories**, and agree on them with your team the same way you would plan your Scene Outliner folders and Data Layers. Categories such as Performance, VFX, or Scripted Events let you filter the World Bookmarks panel to the bookmarks relevant to your task. You can also open a bookmark from the editor’s **Open Asset** dialog by searching for its name.

### Share Bookmarks Through Source Control

World Bookmarks are assets, so they follow the same source control rules as the rest of your project. Submit them through Unreal’s **Source Control > View Changelist** window so that they are validated with the rest of your content. To keep a bookmark to yourself, leave it in an uncontrolled changelist; the **Show Only Uncontrolled Bookmarks** filter in the World Bookmarks panel lists these.

### Test and Report from a Bookmark

To test a specific location, right-click a bookmark in the World Bookmarks panel and select **Play From Here** to start Play In Editor at that camera position. To report a bug, run **WorldBookmark.CaptureToClipboard** and paste the result into the report; anyone with the project can restore the exact location, loaded regions, and Data Layer states with **WorldBookmark.RestoreFromClipboard**.

## Use Cases

Sharing a bookmark gives your teammates the exact location and camera settings, which saves time when you collaborate. For example, if VFX in an area are causing slowdowns, create a bookmark there and pass it to the relevant team. If you find a bug in a complex scene, run `WorldBookmark.CaptureToClipboard` and paste the result into the bug report so others can restore the same location.

Categorizing bookmarks by purpose, such as VFX or scripted events, speeds up navigation. For example, to monitor performance across a demo level, create bookmarks at several locations and assign them a Performance category so you can revisit them quickly.
