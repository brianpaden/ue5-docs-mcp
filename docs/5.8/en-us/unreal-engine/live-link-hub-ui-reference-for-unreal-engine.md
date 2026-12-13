# Live Link Hub UI Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/live-link-hub-ui-reference-for-unreal-engine

> Application Version: 5.8

Learn how to use the Live Link Hub UI.

This reference provides information about the layout and functionality of each panel in the Live Link UI

## Live Link Hub UI

![Live Link Hub main UI](https://dev.epicgames.com/community/api/documentation/image/34bd69b4-03bb-4cdc-9263-ee0e816b187f)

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

### Unreal Devices

The Device connects to an Unreal Engine client and gives either the Editor or Live Link Hub a way to control recording.

For documentation on devices for ingesting offline video file, see [Capture Manager Devices](capture-manager-devices.md).

## Subject Details

### Outbound Name

You can modify the name of a subject. The modified outbound name will be what is received in the connected clients.

![The Outbound Name field](https://dev.epicgames.com/community/api/documentation/image/58cac68f-aac8-4419-92e4-08c47342b7cb)

### Translators

Translators provide a way for you to mutate animation role data into transform role data and vice versa.

Animation to Transform is a way for you to pick a single bone from an animation role’s hierarchy and stream just that bone’s transform. Transform Roles can be consumed by Live Link Controllers and Blueprints.

![Animation to Transform translator](https://dev.epicgames.com/community/api/documentation/image/07911b54-458f-437e-b089-26998b4a1646)

_Example Translator taking the "Hips" transform from a skeleton and converting it to a Live Link transform_

Transform to Animation takes a transform and reformats it as a single bone hierarchy. Animation roles can be consumed by Anim Instances

![Transform to Animation translator](https://dev.epicgames.com/community/api/documentation/image/f6560400-c96d-4514-b4ec-031d388b9d28)

_Example Translator taking a transform source and reformatting it as a single bone "root" animation role._

### Pre-processors

Pre-processors provide a way for you to modify all data flowing through a role. You can swizzle axes, add a world-space offset and/or rotation.

![Pre-processor swapping coordinate systems](https://dev.epicgames.com/community/api/documentation/image/f40adb14-399a-45f7-9e8d-96562ca71440)

_Example of a pre-processor showing swapping a right-handed coordinate system to UE’s left-handed coordinate system._

### Live Link Remappers

Live Link Remappers are code-only assets that provide a way for plugin developers to remap data in the same way as ULive LinkRetarget and ULive LinkRemap assets do in UE. Developers can provide users with bone name remapping and conversion functions (for example, Quaternion rotation to Euler rotation conversion.)

![Selecting a Live Link Remapper](https://dev.epicgames.com/community/api/documentation/image/b08026ab-e7cc-4ce0-b3dd-09eadf042633)

## Clients

Clients are the Unreal Engine sessions Live Link Hub is or has been connected to in the current session. You can add clients by navigating to the **Add Client** button. You can remove a client by clicking to highlight it and pressing delete on your keyboard.

![Add a client in the Clients panel](https://dev.epicgames.com/community/api/documentation/image/254b24ff-83ec-4363-91d7-0e427b0be23a)

## Virtual Subjects

Virtual subjects let you merge two or more subject’s data into a single subject for consumption in Unreal Engine.

To create a virtual subject, navigate to **Add Source** and select **Add Virtual Subject**.

### Attachments

A `LiveLinkHubAnimationVirtualSubject` provides a way for you to merge skeletal data and also reparent bones in the hierarchy using **Attachments**.

To create an attachment, add an entry to the attachments array in the details of a `LiveLinkHubAnimationVirtualSubject`:

![Adding an entry to the Attachments array](https://dev.epicgames.com/community/api/documentation/image/783037b6-5988-4f07-bf58-1f77ffd5672f)

In this entry you must define the parent subject and the bone to attach to, the child subject and the bone to be attached and any offsets you need.

If you have a system with separate motion capture gloves and body hardware, you can use attachments to merge the two subjects into a single subject and apply that to a skeletal mesh in Unreal Engine.

> [!NOTE]
> You will need a skeleton that is compatible with the merged bone hierarchy.

## Sync Parent

On a source you can set the Sync Parent and this will retime all of the data coming from that source. For example, this means you can take a 60fps source and retime it to 30fps. The Sync Parent’s frame rate will define the frame rate for all of a source’s subjects.

![Sync subject with 24 fps default rate and no timecode](https://dev.epicgames.com/community/api/documentation/image/3164cc4e-608e-495b-9339-0c0b2bd02418)

_This Rokoko subject has a default rate of 24fps and no timecode embedded._

![Sync subject retimed with timecode embedded](https://dev.epicgames.com/community/api/documentation/image/ed69b823-e472-4ed7-8af1-ee93ca78dd6f)

_The same subject in UE, with its rate retimed and timecode embedded._

## Plugins

Many third-party manufacturers of motion capture hardware publish Live Link plugins. These plugins (which can be loaded into an Unreal Engine project) can also be accessed by Live Link Hub.

Plugins you acquire from Fab are installed here:

```cpp
…/Engine/Plugins/Marketplace/…
```

If you are using UEFN or have a plugin installed in a non-default location, you can load your plugin into Live Link Hub by the following these steps:

1. Open the **Plugin Browser** window.
2. Click **Plugin Directories**
3. Add an entry to the **User Plugin Directories** array. The entry should point to a folder containing the plugin(s) you want to access. > [!NOTE] > Only uplugins with the `"SupportedPrograms": [ "Live Link Hub" ]` property will be Loaded.
4. Restart Live Link Hub.
5. The plugin’s sources will be available from the **Add Source** button. ![PLugin sources available in the Add Source dropdown](https://dev.epicgames.com/community/api/documentation/image/625af602-22ae-4fa6-b9e9-70fe7af48e51)

The list of External Directories is saved in an INI file, in the following location:

```cpp
%LocalAppData%\UnrealEngine\LiveLinkHub\Config\LiveLinkHubPlugins.ini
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

![Defining the file name template](https://dev.epicgames.com/community/api/documentation/image/909c87c9-a009-40d5-9c0d-7adac1ff7c40)

### Playback

To play a recording back, navigate to the **Playback** tab. Double-click on a recording to load it. All your current sources are temporarily removed and replaced by virtualized Sources and Subjects from your recording.

The play controls at bottom of the Recording panel provide ways for you to play, pause, and scrub.

You can duplicate, rename, and open a recording file’s location on disk using the right-click menu.

### Timing and Sync Settings

![Live Link Hub Timing and Sync settings](https://dev.epicgames.com/community/api/documentation/image/150d10bd-e623-4875-9bf9-84c76676df61)

You can use the **Timing and Sync settings** to determine whether Live Link Hub will automatically set a Timecode Provider and Custom Timestep (also referred to as Framelock or Genlock) on connected Unreal Editor clients. The default behavior is to not push this message to connected editor clients.

The supported types for Timecode Provider are:

- Live Link Timecode Provider
- System Timecode Provider

The supported types for Timestep Provider are:

- Live Link Custom Timestep
- Timecode Custom Timestep

Evaluation mode determines the Evaluation Mode in the Live Link panel of connected Unreal Engine clients. The best practice for synchronizing multiple sources of Live Link animation data is to use timecode. However, not all Live Link Sources carry timecode data so the default is Engine Time.

### Media Profile

![Live Link Hub Media Profile user interface](https://dev.epicgames.com/community/api/documentation/image/1d7c4366-768f-4490-b456-d9db2844b72f)

1. Timecode Settings
2. Timestep (Framelock) settings
3. Media Source and Outputs
4. Timecode and Genlock
5. Video Media Preview

You can use Live Link Hub’s media profile to control the timecode and timestep of connected editors. Use this functionality to ensure all recording devices are using the same timing information.

> [!NOTE]
> Live Link Hub cannot itself accept a custom timestep. It will always run at the vsync defined framerate, usually 60hz. You will always see the “No custom time step configured” message.
