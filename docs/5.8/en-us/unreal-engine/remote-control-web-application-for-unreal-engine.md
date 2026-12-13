# Remote Control Web Application

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-control-web-application-for-unreal-engine

> Application Version: 5.8

Learn how to control the engine through the companion Remote Control Web Application and use its built-in UI editor to create your own UI without any additional code to create or format it.

Parameters and functions exposed in the [Remote Control Preset](getting-started-with-remote-control-presets-in-unreal-engine.md) can be connected to widgets in a companion web application provided by the **Remote Control Web Interface** plugin to control the engine remotely. This web application has a built-in UI editor so you can customize its interface without any additional code to create or format it.

![Remotely editing post process contrast using a widget](https://dev.epicgames.com/community/api/documentation/image/e6a62cb1-6ed4-4231-9b79-cce3495e5bf5)

Since this is a web application, you can run multiple clients at the same time. Any properties that are modified in one client will have their changes propagated through the web server to all the other clients. This can help create a collaborative workflow in a live environment.

This page covers how to connect exposed properties and functions to widgets in the companion Remote Control web application, and build your own UI with the application's UI builder.

## Prerequisites

The **Remote Control Web Interface** uses NodeJS to provide a companion web app with default widgets, such as gauges, sliders, and color pickers, for controlling the engine remotely without any additional code.

Follow these steps to connect the web application to your project:

1. [Install NodeJS](https://nodejs.org/en/download/) on your machine. Minimum version: 8. Maximum version: 14.15.5.
2. Open your project in the Unreal Editor.
3. In the Editor's main menu, choose **Edit > Plugins** to open the **Plugins** window.
4. In the **Plugins** window, find the **Remote Control Web Interface** plugin in the **Messaging** category. Check its **Enabled** checkbox. ![Remote Control web interface plugin](https://dev.epicgames.com/community/api/documentation/image/f81bbfbf-a153-443e-af0e-991e6cc3de63)
5. Restart the engine.
6. Verify the web app launched successfully. In the Editor's main menu, choose **Window > Developer Tools > Output Log** and filter by "remote control web" to see a success log similar to: LogRemoteControlWebInterface: `[Success] Remote Control Web Interface is running - WebApp started, port: 7000` ![Success message displayed in the output log](https://dev.epicgames.com/community/api/documentation/image/745ccd0d-5f03-450f-a481-1c1f98a82c34)

## Getting Started with the Remote Control Web Application

Connect properties and functions in the Remote Control Panel to a web application. The web application will read any Remote Control Preset that you have open in your Unreal Engine session. The following browsers are officially supported: Chrome, Firefox, and Safari.

> [!TIP]
> To see updates in the Editor as you change property values in the web app, open **Edit > Editor Preferences** and, in the **Performance** section under **General**, disable **Use Less CPU when in Background**.
>
> ![Use Less CPU in the Background setting in the Editor Preferences](https://dev.epicgames.com/community/api/documentation/image/6f6d4bbf-55a7-4562-854c-515f46cd7ef4)

Follow these steps to launch the web application and add an exposed property:

1. Open your web browser on the same machine running the engine and enter the URL 127.0.0.1:7000. See the Remote Control Quick Start for details on how to expose the Remote Control API to other machines. ![Enter the URL in your browser](https://dev.epicgames.com/community/api/documentation/image/1e911f0a-5979-4a30-9337-8730758b5517) > [!NOTE] > You can change which port the **Remote Control Web Interface** uses for your project. In the Editor's main menu, choose **Edit > Project Settings…** to open the **Project Settings** window. In the **Project Settings** window, select **Remote Control** in the **Plugins** section to see its settings, where you can change the default port. > > ![Remote control web interface plugin](https://dev.epicgames.com/community/api/documentation/image/0c6bfbc7-7c61-4009-baea-68597e5be911) > [!TIP] > You can also launch the web application from the **Remote Control Preset**. See [Remote Control Panel Reference](remote-control-panel-reference-for-unreal-engine.md) for more details.
2. When the page loads, you should see a blank Remote Control application. Click the **Control** toggle in the web application to switch to **Design** mode so you can start adding widgets. ![Mode toggle in Control mode](https://dev.epicgames.com/community/api/documentation/image/163b01b3-6557-4897-b940-37e4889d370a) ![Mode toggle in Design mode](https://dev.epicgames.com/community/api/documentation/image/b8f1fb62-9b7a-472c-a8f4-a2ba551182be)
3. Select the **Properties** tab. ![Remote control properties tab](https://dev.epicgames.com/community/api/documentation/image/3d1a2a3c-e458-4806-9403-1f8d1ea736a4)
4. Drag and drop one of the exposed properties into the right panel. When you add a property from the **Properties** panel, a **Panel Widget** is created if one doesn't currently exist, and the associated widget for the property is added to the Panel Widget. In the following example, a Panel Widget was created and a Color Picker Widget added to the Panel Widget. The Color Picker is bound to the **Contrast** field for the scene's **PostProcessVolume**. ![Color Picker Widget bound to Post Process Volume Contrast property](https://dev.epicgames.com/community/api/documentation/image/e3548ac1-7760-4a85-b0fe-ba10e2289b85)
5. Switch to **Control** mode. ![Color Picker Widget in Control mode](https://dev.epicgames.com/community/api/documentation/image/e32ff580-e1d6-4b5e-baf2-e13503461d68)
6. Modify the exposed property in the web app and verify the associated property is updated in the Editor. ![Remotely editing post process contrast using a widget](https://dev.epicgames.com/community/api/documentation/image/d3b2c5b1-d3b2-49e2-8057-1a9436a72fc3)
7. Save your changes to the web application by saving the corresponding Remote Control Preset in the Unreal Editor. The next time you open the web application, the layout will be the same as when you last saved the Asset.

## Presets

You can have multiple remote presets available in the web application, but you can only have one Remote Control Preset open at a time. In **Design** mode, go to the **Presets** section to see the available remote presets on the left side of the window and select the one you want to view. The name of the currently opened Remote Control Preset is displayed in the top right of the window.

![Multiple presets in the Remote Control window](https://dev.epicgames.com/community/api/documentation/image/e2012ec6-a50a-47a2-a7f9-9b561bd1d82f)

## Tabs

You can have multiple Tabs in your web application. This is helpful for creating different views for the operators in a live environment.

- You can change a Tab's label and choose an icon from a library of icons to differentiate the Tabs.
- You can also duplicate a Tab to use as a starting point for a new interface.

![Multiple tabs](https://dev.epicgames.com/community/api/documentation/image/57cb018d-2c54-4111-8ff7-29605505eb32)

There are two unique tabs you can add to your web application that are already set up to work with other Unreal Engine tools: [Level Snapshots](level-snapshots-in-unreal-engine.md) and [Sequencer](real-time-compositing-with-sequencer-in-unreal-engine.md). The sections below describe these integrations with Remote Control.

### Level Snapshots Integration

In the Remote Control Web Application, you can take new snapshots of the level or switch to a previously taken snapshot remotely. For more details on using Level Snapshots in your project, see [Level Snapshots](level-snapshots-in-unreal-engine.md).

![Remote Control Level Snapshots](https://dev.epicgames.com/community/api/documentation/image/4d780b9f-cb44-40f8-81bd-433716a2d023)

> [!NOTE]
> The Level Snapshots plugin must be enabled to use this feature in the Remote Control Web Application.

### Sequencer Integration

In the Remote Control Web Application, you can view all the sequences in your project, filter them by name, and select a sequence to view. For more details on using sequences in your project, see [Sequencer](animating-characters-and-objects/Sequencer). By clicking the Play button icon to the right of a sequence, you can start or resume a sequence in the current level. There may be a short delay before the sequence begins to play.

> [!NOTE]
> Sequences in the page will be listed by their asset name and not the name listed in the outliner. Assets renamed after being placed in the world will still be listed by their name in the content browser.

![Remote Control Sequencer integration](https://dev.epicgames.com/community/api/documentation/image/08cd0de3-5aa6-4284-93bb-04485a09d8f9)

> [!NOTE]
> This tab shows all sequences in the project, but you can only play the sequences that exist in the current level. The filter is only based on the asset path, so you currently cannot filter based on which sequences are in the level.

## Widgets

Widgets are included in the web application to represent interactable data formats in the engine, and to provide formatting for the web page.

[Video: V_mULHjT](https://dev.epicgames.com/community/api/cms/videos/V_mULHjT/embed.html)

The following list shows all of the available widgets you can add to your UI:

- Button
- Color Picker
- Dial
- Dropdown
- Joystick
- Label
- List
- MiniColorPicker
- Panel
- Slider
- Spacer
- Tabs
- Text
- Toggle
- Vector

A **Panel** widget is used to contain all the other widgets and must be placed before placing other widgets. A **List** widget is used to contain **Panels** and provide multiple UIs in the same **Tab**.

[Video: V_O5Cilv](https://dev.epicgames.com/community/api/cms/videos/V_O5Cilv/embed.html)

## Properties

The properties and groups listed in the Properties tab of the Remote Control Web Application directly match the properties and groups in the Remote Control Preset.

![Comparing properties in Web Application and Preset](https://dev.epicgames.com/community/api/documentation/image/0c22447f-1873-4129-bc69-7eb59f2040cd)

Drag and drop a property from the left tray of the web application over the canvas area, to add a widget already bound to the property in your UI. If the property is released over a panel, it will automatically be added to it. If there are no panels it will create an empty one for you and wrap it inside.

![Add a property](https://dev.epicgames.com/community/api/documentation/image/6d8e0cf2-6326-46ee-8d2b-d6303175d713)

## Widget and Property Settings

When you select a widget in the web page during **Design** mode, a settings panel appears in the bottom left corner of the window. Different fields appear depending on the type of widget and data it represents.

For every widget type, you can change its label. If the widget is bound to a property, you can change which property it's connected to.

### Widget Modes

Some data formats, such as vectors, can be represented in multiple ways in the UI.

Follow these steps to change the mode for your widget.

1. Select the widget you want to view to open its settings panel.
2. In the widget's settings panel, select the mode you want to use. For example, with vectors, you can choose a **Joystick**, **Dial**, or **Sliders**. ![Select a widget's mode](https://dev.epicgames.com/community/api/documentation/image/96d1e060-b53b-4697-86fc-2b25924d34c9)
3. A game controller icon appears next to the property when you select a mode. Select this button to open the property in the mode you selected. ![Click game controller button to open property](https://dev.epicgames.com/community/api/documentation/image/39c97204-b10b-44e1-8fc4-1c42601209b0)
4. The mode appears at the bottom of the window. ![Widget mode appears at the bottom of the screen](https://dev.epicgames.com/community/api/documentation/image/b422a828-8675-4b09-9db7-69d1b63fa1d3)

### Deleting Widgets

You can delete widgets individually, or delete all the widgets in a Panel at the same time. To delete a widget, select the widget to open its settings panel and select **Delete Widget**. To delete all the widgets in the Panel, select the Panel to open its settings panel and select **Delete Widget**.

![Deleting widgets](https://dev.epicgames.com/community/api/documentation/image/6dcce634-b13f-4855-8b08-64b4b5e00205)
