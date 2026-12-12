# Live Link Hub UI Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/live-link-hub-ui-reference-for-unreal-engine

> Application Version: 5.8

This reference provides information about the layout and functionality of each panel in the Live Link UI

## Live Link Hub UI

![Live Link Hub main UI](https://dev.epicgames.com/community/api/documentation/image/7be926c1-95d4-4f4f-aeb2-0d92b984f75d)

1. **Data Devices**: Clicking on an individual device loads its details in the Details panel below.
2. **Details** **Source Details**: Use the panel to modify a source’s properties. **Device Details**: Use this panel to modify a device’s properties. **Subject Details**: Use this panel to modify a subject’s data with **Translators**, **Pre-processors**, and **Remappers**.
3. **Recording List**
4. **Clients**: Clicking to highlight a source will list its details in the panel below.
5. **Client Details**: A read-only list of a client’s IP, Hostname, UE Project Name, and the level open when first connected to Live Link Hub.
6. **Layout Dropdown**: Use this to switch between UI layouts.
7. **Session**, **Slate,**and **Take** input
8. **Record** button
9. **Timecode**
10. **Media Profile**: Open the media profile to view media and timing settings.
11. **Settings** and **Plugins**: Jump to the settings dialog.
12. **Hub Mode**: Switch between spoke and hub.
13. **Current Config Name**: The saved name of the currently loaded config.

## Devices

Devices are defined as external sources of data that DO NOT send real time animation. Live Link Hub comes with the following devices:

### Live Link Face

The Live Link Face device enables downloading of recorded media from the Live Link Face application on Android and iOS. It also provides a way for Live Link Hub to trigger recording on the connected phone.

### OBS Studio

The OBS Studio device enables Live Link Hub to control the recording of a connected OBS session. You can also override the file name of the recording with the slate and take from Live Link Hub.

### Unreal

The Unreal device connects to an editor client and gives either the Editor or Live Link Hub a way to control recording.

For documentation on devices for ingesting offline video file, see [Capture Manager Devices](https://dev.epicgames.com/documentation/unreal-engine/capture-manager-devices?application_version=5.8).

## Subject Details

### Outbound Name

You can modify the name of a subject. The modified outbound name will be what is received in the connected clients.

![The Outbound Name field](https://dev.epicgames.com/community/api/documentation/image/9de62bf5-d428-4111-b666-3ae479767845)

### Translators

Translators provide a way for you to mutate animation role data into transform role data and vice versa.

Animation to Transform is a way for you to pick a single bone from an animation role’s hierarchy and stream just that bone’s transform. Transform Roles can be consumed by Live Link Controllers and Blueprints.

![Animation to Transform translator](https://dev.epicgames.com/community/api/documentation/image/a16a0ca7-f064-4d22-a6ba-b4e6d51c90e6)

_Example Translator taking the "Hips" transform from a skeleton and converting it to a Live Link transform_

Transform to Animation takes a transform and reformats it as a single bone hierarchy. Animation roles can be consumed by Anim Instances

![Transform to Animation translator](https://dev.epicgames.com/community/api/documentation/image/223be555-776e-4e98-a610-fbcbf07263c1)

_Example Translator taking a transform source and reformatting it as a single bone "root" animation role._

### Pre-processors

Pre-processors provide a way for you to modify all data flowing through a role. You can swizzle axes, add a world-space offset and/or rotation.

![Pre-processor swapping coordinate systems](https://dev.epicgames.com/community/api/documentation/image/198c6593-6ff4-46a2-955e-701253c19c71)

_Example of a pre-processor showing swapping a right-handed coordinate system to UE’s left-handed coordinate system._

### Live Link Remappers

Live Link Remappers are code-only assets that provide a way for plugin developers to remap data in the same way as ULive LinkRetarget and ULive LinkRemap assets do in UE. Developers can provide users with bone name remapping and conversion functions (for example, Quaternion rotation to Euler rotation conversion.)

![Selecting a Live Link Remapper](https://dev.epicgames.com/community/api/documentation/image/695b3319-c74e-480c-8812-7ec0742b138c)

## Clients

Clients are the Unreal Engine sessions Live Link Hub is or has been connected to in the current session. You can add clients by navigating to the **Add Client** button. You can remove a client by clicking to highlight it and pressing delete on your keyboard.

![Add a client in the Clients panel](https://dev.epicgames.com/community/api/documentation/image/5be7a334-1cb9-42d7-a390-5a45ad337ba9)

## Virtual Subjects

Virtual subjects let you merge two or more subject’s data into a single subject for consumption in Unreal Engine.

To create a virtual subject, navigate to **Add Source** and select **Add Virtual Subject**.

### Attachments

A `LiveLinkHubAnimationVirtualSubject` provides a way for you to merge skeletal data and also reparent bones in the hierarchy using **Attachments**.

To create an attachment, add an entry to the attachments array in the details of a `LiveLinkHubAnimationVirtualSubject`:

![Adding an entry to the Attachments array](https://dev.epicgames.com/community/api/documentation/image/3e613b32-67cf-49a6-abf7-11a6e49d2ab1)

In this entry you must define the parent subject and the bone to attach to, the child subject and the bone to be attached and any offsets you need.

If you have a system with separate motion capture gloves and body hardware, you can use attachments to merge the two subjects into a single subject and apply that to a skeletal mesh in Unreal Engine.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You will need a skeleton that is compatible with the merged bone hierarchy.",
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

## Sync Parent

On a source you can set the Sync Parent and this will retime all of the data coming from that source. For example, this means you can take a 60fps source and retime it to 30fps. The Sync Parent’s frame rate will define the frame rate for all of a source’s subjects.

![Sync subject with 24 fps default rate and no timecode](https://dev.epicgames.com/community/api/documentation/image/44423a77-111a-459a-a455-43055e9cd436)

_This Rokoko subject has a default rate of 24fps and no timecode embedded._

![Sync subject retimed with timecode embedded](https://dev.epicgames.com/community/api/documentation/image/c559bbe8-8fe3-41c2-8ef3-98f184c003fd)

_The same subject in UE, with its rate retimed and timecode embedded._

## Plugins

Many third-party manufacturers of motion capture hardware publish Live Link plugins. These plugins (which can be loaded into an Unreal Engine project) can also be accessed by Live Link Hub.

Plugins you acquire from Fab are installed here:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "…/Engine/Plugins/Marketplace/…",
  "lines_of_code": 1,
  "id": 186082,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwODIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozODo1MiswMDowMCJ9--9f0d0a1875964bebb517f4822fbd8dc6492135c1560f313a5d97d8fc658146ec",
  "settings": {
    "is_hidden": false
  }
}
```

If you are using UEFN or have a plugin installed in a non-default location, you can load your plugin into Live Link Hub by the following these steps:

1. Open the **Plugin Browser** window.
2. Click **Plugin Directories**
3. Add an entry to the **User Plugin Directories** array. The entry should point to a folder containing the plugin(s) you want to access.
4. Restart Live Link Hub.
5. The plugin’s sources will be available from the **Add Source** button. ![PLugin sources available in the Add Source dropdown](https://dev.epicgames.com/community/api/documentation/image/de33b119-f29a-41b0-b2e1-81071fd1e081)

The list of External Directories is saved in an INI file, in the following location:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "%LocalAppData%\\UnrealEngine\\LiveLinkHub\\Config\\LiveLinkHubPlugins.ini",
  "lines_of_code": 1,
  "id": 186083,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwODMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozODo1MiswMDowMCJ9--3c2756c9484cc19a23af4ad701394690e8f95aeafc943ff73e47f9bbd541dff9",
  "settings": {
    "is_hidden": false
  }
}
```

## Saved Configurations

Live Link Hub allows users to save the state of the sources, subjects and clients. To load a previously saved config, go to **File** > **Open Config…**

To save a config, navigate to **File** > **Save Config**.

Selecting **New Config** will clear all the sources, subjects, and clients, as if the application has just been started.

Live Link Hub configs are stored as `.json` files. They are human-readable and can be opened and edited in a text editor.

## Live Link Hub Settings

To access the settings of Live Link Hub navigate to the **Settings** button and choose settings from the drop-down.

## Recording Live Link Data

Live Link Hub lets you record the raw data stream for easy playback. This feature is intended as a back-stop against data-loss and for easy QA of motion capture processes without needing to run all the hardware for QA and development tasks.

### Record

To begin recording simply press the record button. To end the recording press the same button again.

### Naming Tokens

When you save you will be prompted to give a file name. To automatically populate this filename you can set a filename template. Go to **Settings** > **Live Link Hub**. In the template section you can define a string that will generate the filename.

The session name, slate name, and take are defined on the top bar of the UI

![Defining the file name template](https://dev.epicgames.com/community/api/documentation/image/4f5c89c1-37e7-4d76-bf7d-2602e1395482)

### Playback

To play a recording back, navigate to the **Playback** tab. Double-click on a recording to load it. All your current sources are temporarily removed and replaced by virtualized Sources and Subjects from your recording.

The play controls at bottom of the Recording panel provide ways for you to play, pause, and scrub.

You can duplicate, rename, and open a recording file’s location on disk using the right-click menu.

### Timing and Sync Settings

![Live Link Hub Timing and Sync settings](https://dev.epicgames.com/community/api/documentation/image/e1696b3f-4848-4691-b77b-316c9835de19)

You can use the **Timing and Sync settings** to determine whether Live Link Hub will automatically set a Timecode Provider and Custom Timestep (also referred to as Framelock or Genlock) on connected Unreal Editor clients. The default behavior is to not push this message to connected editor clients.

The supported types for Timecode Provider are:

- Live Link Timecode Provider
- System Timecode Provider

The supported types for Timestep Provider are:

- Live Link Custom Timestep
- Timecode Custom Timestep

Evaluation mode determines the Evaluation Mode in the Live Link panel of connected Unreal clients. The best practice for synchronizing multiple sources of Live Link animation data is to use timecode. However, not all Live Link Sources carry timecode data so the default is Engine Time.

### Media Profile

![Live Link Hub Media Profile user interface](https://dev.epicgames.com/community/api/documentation/image/9be55c54-f6fa-4490-b983-50d19a713964)

1. Timecode Settings
2. Timestep (Framelock) settings
3. Media Source and Outputs
4. Timecode and Genlock
5. Video Media Preview

You can use Live Link Hub’s media profile to control the timecode and timestep of connected editors. Use this functionality to ensure all recording devices are using the same timing information.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Live Link Hub cannot itself accept a custom timestep. It will always run at the vsync defined framerate, usually 60hz. You will always see the “No custom time step configured” message.",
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
