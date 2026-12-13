# Switchboard

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/switchboard-in-unreal-engine

> Application Version: 5.8

Control multiple remote machines from one application with Switchboard.

**Switchboard** is a Python application for controlling multiple remote devices and relies on the companion application SwitchboardListener to communicate with them. **SwitchboardListener** is an Unreal Engine C++ application that runs a TCP socket server on each device to share JSON messages with Switchboard.

Switchboard's features include:

- Start Unreal Engine remotely on a device in a [Multi-User session](multi-user-editing-in-unreal-engine.md).
- Launch [nDisplay](working-with-media/integrating-media/nDisplay) on multiple devices.
- Record with embedded [Take Recorder](record-gameplay-in-unreal-engine.md) controls.
- Sync all devices to a specific changelist and build your Project and Unreal Engine from source.
- Connect to and control the following devices: [KiPro](https://www.aja.com/family/digital-recorders), [Live Link Face](recording-face-animation-on-ios-device-in-unreal-engine.md), [Shogun](https://www.vicon.com/software/shogun/), and [SoundDevices](https://www.sounddevices.com/).
- Add your own device plugins and extend Switchboard and SwitchboardListener for custom controls.

This page covers some of the features available in Switchboard. For getting started with Switchboard, follow the steps in the [Switchboard Quick Start](working-with-media/communicating-with-media-components/Switchboard/switchboard_quick_start). See the [Switchboard Settings Reference](working-with-media/communicating-with-media-components/Switchboard/switchboard_settings_reference) for specific details on all the settings available.

## Virtual Production Roles

The **Switchboard** application requires each user to occupy a **VP Role**, such as an **Editor** or **Render**, to differentiate and identify connected users.

1. On your primary workstation in the Unreal Editor, navigate to the Toolbar, and select the **VP Roles**, then select (**+**) **Add Role** from the drop-down menu. Give the new role a name. In this workflow example the primary workstation is named Editor. ![Image](https://dev.epicgames.com/community/api/documentation/image/c576c77f-fb6e-4d14-a11b-5b3b94de16c5) ![Image](https://dev.epicgames.com/community/api/documentation/image/dcb2af16-a4e2-4951-8865-a60625b80910)
2. Using the same steps, add a second **Role** for your secondary device to occupy. In this workflow example, the secondary workstation is named Render. ![Image](https://dev.epicgames.com/community/api/documentation/image/60a3a0f8-7ecc-4b0e-97cf-88f5ad066a00)
3. In the **Menu Bar**, navigate to **Edit** > **Project Settings**, and under the **Multi-User Editing** section,set the **Validation Mode** property to **Soft**, using the drop-down menu. ![Image](https://dev.epicgames.com/community/api/documentation/image/64897658-2a64-427c-a6f7-896981a116fa)

> [!NOTE]
> If your project contains any dirty packages, an error prompt displays when you join a multi-user session. You then have the opportunity to cancel the connection or to fix any present issues. If you choose to proceed any dirty packages will be deleted.

Your project is now ready to connect other devices using Switchboard.

## Take Recording with Switchboard

You can record takes in a connected Unreal device using the TakeRecorder functionality embedded in Switchboard. Switchboard uses [OSC](osc-plugin-overview-for-unreal-engine.md) to communicate with the Unreal Instance for recording. The Switchboard plugin includes a default **OSC Listener** to create this connection for you.

> [!TIP]
> Make sure the following settings are set up properly:
>
> - Enable **Start an OSC Server when the editor launches** in the **Virtual Production Editor** plugin.
> - The **OSC Server Port** in the **Virtual Production Editor** plugin matches the **OSC Client Port** in the [Switchboard Settings](working-with-media/communicating-with-media-components/Switchboard/switchboard_settings_reference).
> - The **OSC Server Address** is reachable by Switchboard.
>
> ![Virtual production editor settings](https://dev.epicgames.com/community/api/documentation/image/44bef405-1b5c-44c1-9389-4e8bb580aadc)
>
> *Click image to expand.*
>
> ![Virtual production editor port settings](https://dev.epicgames.com/community/api/documentation/image/1873a798-4e76-478a-8097-f532bfe15fe7)

In Switchboard, the status icon turns green if the OSC connection is successful for the device.

_Comparing the Switchboard status icons._

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/0f35264a-7824-491f-a99b-ba483fbf5740)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/cb945597-22a5-4e58-91d1-4b438cfd024b)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/9ac39e62-bbf7-48d5-81ea-bb415a090f55)

> [!TIP]
> The status icon will turn orange after starting Unreal Engine if the OSC connection is unsuccessful.
>
> ![Unsuccessful connection](https://dev.epicgames.com/community/api/documentation/image/3e9c66b5-00ce-4ebe-a0b1-5be2610e6fe2)

- At the top of Switchboard, you can set the **Sequence** name, **Slate** name, and **Take** number.
- The names should immediately be reflected in the **TakeRecorder** of the OSC-connected Unreal device.
- Press the red button on the right to start and stop recording.
- If a device is recording, its background is set to red in Switchboard.
- After each recording, the **Take** number is incremented. ![Switchboard device recording](https://dev.epicgames.com/community/api/documentation/image/8b55f43d-f19f-49d1-8bdd-08fb91c953a2)

> [!TIP]
> Check the Debug log to verify expected status changes for devices.
>
> ![Switchboard debug log](https://dev.epicgames.com/community/api/documentation/image/d649f119-d870-423a-be9f-8083cdc4de4c)

## Launching nDisplay with Switchboard

You can set up Switchboard to communicate with all your nDisplay devices. When you choose to add an nDisplay device in Switchboard, you add the location of your [nDisplay config file](working-with-media/integrating-media/nDisplay/Configuration). Switchboard parses the config file and converts the cluster nodes specified in the file to Switchboard devices. See [Switchboard Settings](working-with-media/communicating-with-media-components/Switchboard/switchboard_settings_reference) for more details on how the nDisplay devices can be further configured in Switchboard.

![nDisplay device list](https://dev.epicgames.com/community/api/documentation/image/91e3ea50-16a6-4e05-a516-da1f117b9eb6)

In addition to adding nDisplay devices, information on the status of the nDisplay cluster appears on the right side of the Switchboard window in the nDisplay Monitor panel. The following table describes the information included in the monitor. Whenever the values are unexpected, the color of the cell turns yellow as a warning.

You can execute commands remotely to the nDisplay cluster by entering a command in the **Console** text box (such as "stat fps" or "r.RayTracing.SceneCaptures 0") and clicking **Exec**.

![nDisplay monitor](https://dev.epicgames.com/community/api/documentation/image/ca9d81ac-cb97-45c4-8eb4-121772267e66)

| Column | Description |
| --- | --- |
| Node | The nDisplay [scene node](working-with-media/integrating-media/nDisplay/Configuration#scenenodeconfigurations). |
| Host | The device's IP address. |
| Connected | Displays **yes** or **no**. |
| Driver | The NVIDIA driver version. |
| PresentMode | The swap chain presentation mode. |
| Gpus | Indicates if the detected GPUs are being synchronized by a Quadro Sync card. |
| Display | Indicates if the detected displays are being synchronized. |
| SyncRate | The display refresh rate. |
| HouseSync | Indicates the presence of an external synchronization signal into the Quadro Sync card. |
| SyncSource | Indicates if the synchronization source is house sync or vsync. |
| Mosaics | Lists the display grid configuration. |
| Taskbar | Indicates whether the taskbar auto-hide setting is set or not. |
| InFocus | Indicates whether the nDisplay instance window is in focus. It is recommended to be in focus. |
| ExeFlags | Flags on the UnrealEngine executable. We recommend using the **Disable Fullscreen Optimizations** option. |
| OSVer | Operating system version. |
| CPUUtilization | Average CPU utilization. The number of overloaded cores are displayed in parentheses. |
| MemUtilization | Physical memory utilization |
| GpuUtilization | Average GPU utilization. Clock speed is specified in parentheses. |
| GpuTemperature | Max GPU Temperature in Celsius degrees across all sensors. |

## Syncing and Building

You can connect your source control to Switchboard, then sync and build your project and engine according to a certain changelist across all connected devices. You can see what changelists are on each connected device to know which ones need to be updated.

Follow these steps to add your source control information to Switchboard:

1. Open **Switchboard Settings**.
2. In the Switchboard Settings dialog, check the box next to **Source Control**.
3. In the section under **Source Control**: Set **P4 Project Path** to your project's Perforce Stream. If you want to build the engine from source, set **P4 Engine Path** to your engine's Perforce Stream. Setting this path is not required if you only plan to sync and build your project. Set **Workspace Name** to the name of your Perforce Workspace. ![Switchboard source control paths](https://dev.epicgames.com/community/api/documentation/image/be1fe822-f810-4c5e-ba7f-96320a9e5843)
4. In the section under **Project Settings**: Set **UProject** to the location of your Unreal Engine project. Set **Engine Dir** to the directory where the binary release of the engine is located. If you want to build the engine from source, check the **Build Engine** checkbox. If you are only building your project, leave it unchecked. ![Switchboard project paths](https://dev.epicgames.com/community/api/documentation/image/d4f2756e-9cdd-4eed-a50f-76ed24bb4ab6)

When your source control information is added, the Engine and Project changelists appear in Switchboard above the list of devices. This means that there is only one place where the current changelist for all devices is specified.

![Switchboard changelists](https://dev.epicgames.com/community/api/documentation/image/ae7b120d-72a9-4310-b88f-2e154e0ed6ea)

*In this screenshot, the Project changelist and Engine changelist are shown.*

Each device also shows what Engine and Project changelists it has. If a device's changelist is behind the one selected at the top of Switchboard, its text color turns red.

![Switchboard device changelist](https://dev.epicgames.com/community/api/documentation/image/02823f14-742e-4e35-b0ad-3fe2fa94aba1)

### Source Control Buttons

| Icon | Action | Description |
| --- | --- | --- |
| ![Refresh](https://dev.epicgames.com/community/api/documentation/image/44156741-e5d3-4d22-97ca-41d7c60b6988) | Refresh | Updates the source control information in Switchboard. |
| ![Sync](https://dev.epicgames.com/community/api/documentation/image/4249f451-fa9c-412a-9921-2bfadc5df481) | Sync | Syncs all connected devices to the changelist. If this button is on the device's row, Switchboard only syncs that device. Controls on the devices are locked during a sync. |
| ![Build](https://dev.epicgames.com/community/api/documentation/image/5b615d96-f87b-438f-80e4-c83fe44adf15) | Build | Builds on all connected devices. If this button is on the device's row, Switchboard only builds on that device. Controls on the devices are locked during a build. |
| ![Sync and Build](https://dev.epicgames.com/community/api/documentation/image/c62dcfe8-6d26-4c9c-becb-4a25cf04c435) | Sync and Build | Syncs and builds on all connected devices. If you enabled Build Engine in the settings, this option will sync and build the engine before the project. |

> [!TIP]
> If you don't want to sync the engine or the project, select the **--None--** entry in the changelist dropdown to ignore the engine or project in the next sync and build operation.
