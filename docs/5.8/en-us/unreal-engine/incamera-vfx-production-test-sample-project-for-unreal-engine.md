# In-Camera VFX Production Test

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/incamera-vfx-production-test-sample-project-for-unreal-engine

> Application Version: 5.8

How to set up the In-Camera VFX Production Test sample, and explore the features, project structure, and settings used during production.

The In-Camera VFX Production Test is a Virtual Production sample that uses Unreal Engine and an LED Volume to feature traveling vehicle shots, multi-camera setups, and multi-user setup for making quick changes between takes. This sample was created in collaboration with filmmakers' collective [Bullitt](https://bullittbranded.com/). The team produced final pixels in-camera over four days on [Nant Studios](https://www.nantstudios.com/)' LED stage in Los Angeles.

[Video: The short produced from the project.](https://www.youtube.com/watch?v=WJgNEmhK4sk)

Exploring and modifying the sample will help you learn how you can:

- Structure your Virtual Production project so multiple artists can collaborate simultaneously on scenes during production.
- Use GPU Lightmass with Multi-User to bake lighting on one computer and share to all computers in the session for faster lighting changes.
- Render the inner frustum using mGPU on a multi-screen nDisplay cluster.
- Apply color correction and OCIO profiles to your nDisplay renders to achieve the desired look for each scene.
- Build the UI of your Remote Control Web Application to meet your production's needs and make quick changes on set from a tablet.
- Apply cvars to improve performance in the project.

This guide covers how the production team used Unreal Engine's features in the project to make the final result. Use this project as an example for designing your production. For learning the basics of in-camera VFX, refer to the [In-Camera VFX Quick Start](https://dev.epicgames.com/documentation/unreal-engine/incamera-vfx-quick-start-for-unreal-engine?application_version=5.8). For behind the scenes footage of this production, refer to the [Unreal Engine Spotlight](https://www.unrealengine.com/en-US/spotlights/taking-unreal-engine-s-latest-in-camera-vfx-toolset-for-a-spin).

## Stage Setup and Hardware

![The In-Camera VFX Production Test stage](https://dev.epicgames.com/community/api/documentation/image/5d96a762-ceee-4d2f-a27c-4e8dce7ece69)

_Click image to expand._

Four nDisplay nodes were used to render the following volume, with 2 LED panels assigned to each node:

- **Walls**: Total resolution of **15312 x 2112** over **5** LED panels.
- **Ceiling**: Total resolution of **4160 x 5280** over **3** LED panels.

This real production sample is both CPU-intensive and GPU-intensive so it can render on this large LED volume at a camera-ready resolution. The diagram below shows every device contributing to the production and the connections between devices on stage. To learn about the roles of each device in the shoot, refer to [In-Camera VFX Overview](in-camera-vfx-overview-in-unreal-engine.md) for details. To learn what hardware is recommended for an in-camera VFX shoot, refer to [In-Camera VFX Recommended Hardware](recommended-hardware-for-in-camera-vfx-in-unreal-engine.md).

![In-Camera VFX Production Test devices diagram](https://dev.epicgames.com/community/api/documentation/image/e8fa4aef-741b-4222-bd83-3e6b14069de2)

_Diagram showing what devices were used and how they communicated with each other on stage. Click image to expand._

## Getting Started

In addition to the [nDisplay Config](ndisplay-configuration-file-reference-for-unreal-engine.md) that represents the topology of the real stage used in production, a simple nDisplay Config is included in the project so you can view the scenes on a single computer without an LED volume. This section shows how to use the simple nDisplay Config to render the scene and make changes in a multi-user session on a single computer.

Follow these steps to launch an instance of the Unreal Editor and another instance of Unreal Engine with the nDisplay renderer in a multi-user session on your computer.

1. Access the [In-Camera VFX Production Test sample](https://fab.com/s/c9a039f679f8) from **Fab** and click **Add to My Library** for the project file to show in the **Epic Games Launcher**. Alternatively, you can search for the sample project using Fab in Launcher, or the Fab plugin for UE.
2. From the **Epic Games Launcher**, go to **Unreal Engine > Library > Fab Library** to access the project. > [!NOTE] > Sample projects only appear in **Fab Library** when you install the compatible engine version.
3. Click **Create Project** and follow the on-screen instructions to download the sample and start a new project. To learn more about accessing sample content from Fab, see [Samples and Tutorials](samples-and-tutorials-for-unreal-engine.md).
4. Go to the Unreal Engine folder on your computer and run Engine\Binaries\Win64\SwitchboardListener.exe to launch **SwitchboardListener** on your computer. The listener will minimize its window automatically on start to avoid issues with nDisplay devices. You can find the application in your OS's taskbar. The following is an example of a full path: `C:\Program Files\Epic Games\UE_4.27\Engine\Binaries\Win64\SwitchboardListener.exe`
5. In the Unreal Engine folder, run Engine\Plugins\VirtualProduction\Switchboard\Source\Switchboard\Switchboard.bat to launch **Switchboard** on your computer. If this is your first time running Switchboard, it will install any required dependencies before opening the application window. The following is an example of a full path: `C:\Program Files\Epic Games\UE_4.27\Engine\Plugins\VirtualProduction\Switchboard\Source\Switchboard\Switchboard.bat`
6. Create a new **Switchboard Configuration**. If this is your first time running Switchboard, the **Add New Switchboard Configuration** window appears when Switchboard launches. If you have run Switchboard before, click **Configs > New Config** in the top left corner of the window to open the **Add New Switchboard Configuration** window. ![Adding a new Switchboard configuration](https://dev.epicgames.com/community/api/documentation/image/5b07aa82-a085-4e56-bc01-2ec801061f9b)
7. In the **Add New Switchboard Configuration** window: Set **Config Path** to the name and location where you want to store your Switchboard Configuration file. Set **uProject** to the location of the In-Camera VFX Production Test sample project file, `TheOrigin.uproject`. Make sure **Engine Dir** is pointing to the **Engine** folder for your Unreal Engine. Click **Ok** to create the Switchboard Configuration. ![New Switchboard configuration paths](https://dev.epicgames.com/community/api/documentation/image/d989dfa4-64bf-41f2-96c6-0a2e8bbf3200)
8. Set **Level** to **CaveEntrance\_NantStudiosSimple**. ![Setting the Level in Switchboard](https://dev.epicgames.com/community/api/documentation/image/dab2eb01-7ef1-465e-9815-8ca9ef7c6d13)
9. Add an nDisplay device to Switchboard: Click **Add Device** and select **nDisplay** from the dropdown. ![Adding an nDisplay device](https://dev.epicgames.com/community/api/documentation/image/90218e54-ada4-440e-8d52-ee4be317ae78) In the **Add nDisplay Device window**, click **Browse** and navigate to Content\TheOrigin\Content\Stages\NantStudiosSimple\Config\NDC\_NantStudiosSimple.uasset in the sample project's folder. ![Browsing to the nDisplay device .uasset file](https://dev.epicgames.com/community/api/documentation/image/b053a9a0-db19-4676-b686-5415ead50e77) Click **OK** to see one nDisplay device added to Switchboard. ![The nDisplay device added to Switchboard](https://dev.epicgames.com/community/api/documentation/image/4ff79eed-d8a2-4103-b996-a1f62f1f1ca8)
10. Add an Unreal Engine device to Switchboard: Click **Add Device** again and select **Unreal Engine**from the dropdown. ![Adding an Unreal device](https://dev.epicgames.com/community/api/documentation/image/eed6206b-3d71-4f4d-8cef-c7d95db1cc6d) In the **Add Unreal Device** window, set the **IP Address** to the local computer: **127.0.0.1**. ![Setting the Unreal device local IP address](https://dev.epicgames.com/community/api/documentation/image/b4c4580d-80e4-4aea-8ac4-e5baefe7511c) Click **OK** and see one Unreal Engine device added to Switchboard. ![The Unreal device added to Switchboard](https://dev.epicgames.com/community/api/documentation/image/4fc10805-aaec-49ca-87e1-2bc8a58a6078)
11. Click the **Connect to Listener** button for the nDisplay **Render\_2** device to connect to SwitchboardListener. ![Connect to Listener button for nDisplay device in Switchboard](https://dev.epicgames.com/community/api/documentation/image/7665492c-38da-4704-a9a7-01faf43da953)
12. Click the **Start Unreal Engine**button for the nDisplay **Render\_2** device to launch the engine with the nDisplay renderer in a multi-user session. ![Start Unreal button for nDisplay device in Switchboard](https://dev.epicgames.com/community/api/documentation/image/b34c27aa-0fb8-4b98-8588-1fcea49f41d2)
13. All windows automatically minimize and the full screen nDisplay render appears. The view might be dark but you will change the view in a later step.
14. Open the minimized Switchboard window, and click the **Connect to listener** button for the Unreal Engine device to connect to SwitchboardListener. ![Connect to Listener button for Unreal device in Switchboard](https://dev.epicgames.com/community/api/documentation/image/fa259f99-7768-48d7-abe8-31d30d96d8d7)
15. Click the **Start Unreal Engine** button for the Unreal Engine device to launch an instance of the Unreal Editor in the Multi-User Session. ![Start Unreal button for Unreal device in Switchboard](https://dev.epicgames.com/community/api/documentation/image/a744e3a8-2db9-461b-952a-9166cd269fb9)
16. In the Editor, on the toolbar click **Open Level Snapshots Editor**. ![Open the Level Snapshots editor](https://dev.epicgames.com/community/api/documentation/image/10eadf55-d6c1-491b-a2c3-7b6f7c2cd19e)
17. In the Level Snapshots Editor, double-click the **CaveEntrance\_NantStudiosSimple\_SetupA** Level Snapshot and click **Restore Level Snapshot**. ![Restore the Setup A Level Snapshot](https://dev.epicgames.com/community/api/documentation/image/75caacdc-8728-4021-8563-86155964c50b)
18. In the Unreal Editor's **World Outliner panel**, select the nDisplay Root Actor **NDC\_NantStudios\_Simple** to see its updated position. ![Before Level Snapshot restore](https://dev.epicgames.com/community/api/documentation/image/0bc557af-9fea-4293-9ff1-58c3a7b53b00) _Before Level Snapshot restore_ ![After Level Snapshot restore](https://dev.epicgames.com/community/api/documentation/image/fb19f84a-8761-4b4b-9a3e-e7dd6323f8b2) _After Level Snapshot restore_
19. The nDisplay view updates with the changes you make in the Unreal Editor instance. ![nDisplay view updates](https://dev.epicgames.com/community/api/documentation/image/4b29ce3a-88b9-4cea-be46-03ffbdba2770)
20. Select **InnerCamera\_A** under the nDisplay Root Actor and move it around the scene to see the inner frustum move in the nDisplay view. [Video: V_PwMvcC](https://dev.epicgames.com/community/api/cms/videos/V_PwMvcC/embed.html)

These steps showed how to run the project on a single computer. You can use similar steps and modify the nDisplay Config that represents the real stage to test on your own LED volume.

## mGPU and Multi-Screen Cluster

![The In-Camera VFX Production Test shoot in progress](https://dev.epicgames.com/community/api/documentation/image/165170a1-99d6-49b2-aa98-9f597606ac0d)

The production leveraged multi-GPU to improve performance during the shoot. Rather than relying on a single GPU to render all viewports, a second GPU was dedicated to rendering only what appeared in-camera, to allow for the highest fidelity where it counted most. Refer to the [nDisplay Overview](ndisplay-overview-for-unreal-engine.md#multi-gpu-support) to learn how to use mGPU in a project.

> [!TIP]
> Unreal Engine includes the **Stage Monitor** tool so you can receive reports associated with specific events from all the nDisplay cluster nodes in one application. You can have the tool enter a critical state while filming so you can easily notice events that could affect your shot. For more on how to use this tool, refer to [Stage Monitor](stage-monitor-with-unreal-engine.md).

## Remote Control

With [Remote Control](remote-control-for-unreal-engine.md), the production team, while on set, was able to control the displays and virtual environment dynamically from a web application running on a tablet. Exposed controls from the project included lighting, color grading of the displays, and modifying the position and rotation of the stage in the virtual environment.

![Using Remote Control to control the stage](https://dev.epicgames.com/community/api/documentation/image/8ddc52c3-16ca-418f-97b7-b645f5e9cbd2)

### Using Remote Control

In the [Getting Started](incamera-vfx-production-test-sample-project-for-unreal-engine.md) section, you used an Unreal Editor instance to make changes to the scene and see the updates immediately in the nDisplay render. This section shows how to do the same thing using the Remote Control Web Application designed for the project.

Follow these steps to view the Remote Control Web Application designed for this project, and move the nDisplay Root Actor remotely:

1. In the **Content Browser**, go to **TheOrigin > Content > Tools > RemoteControl** and double-click **RCP\_NantStudios** to open the Remote Control Preset in the **Remote Control Panel**. ![Open the Remote Control Preset in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/1047100b-dfb4-4017-b40c-848afd88f631)
2. The Remote Control Panel shows all the exposed parameters in the [Remote Control Preset](remote-control-presets-and-web-application-for-unreal-engine.md). Launch the web application by clicking the angled arrow icon in the top right of the panel. ![Launch the web application from the Remote Control panel](https://dev.epicgames.com/community/api/documentation/image/c20a2486-bcba-4963-9721-a9852b1cf1f7) > [!TIP] > If there is no option to launch the web application in the Remote Control Panel, ensure the web application was built properly. You may need to modify the Remote Control section of the Project Settings to build it on your computer. Scan the Output Log in the Unreal Editor for errors.
3. You might need to rebind properties to work with the level and stage you have open. ![Rebinding properties in the Remote Control panel](https://dev.epicgames.com/community/api/documentation/image/a4978de0-7986-4a3e-8b85-4850eb9586f4)
4. Switch to the **Stage** tab of the Remote Control Web Application.
5. Move the joysticks to change the location of the nDisplay Root Actor. [Video: V_30z0sY](https://dev.epicgames.com/community/api/cms/videos/V_30z0sY/embed.html)

### Designing the Web Application

The [Remote Control Web Interface](remote-control-presets-and-web-application-for-unreal-engine.md) is a plugin that provides a companion web application to Remote Control. The web application includes a UI builder so you can create and customize your own web application without any code.

To switch to the UI builder of the Remote Control Web Application, toggle the **Control** button to **Design**, and modify the UI for the project. Save the **Remote Control Preset Asset** to save changes to the Remote Control Web Application's UI design.

![Remote Control Design mode to modify UI](https://dev.epicgames.com/community/api/documentation/image/cccddffd-f580-4831-91af-8f85757a58f3)

The following list describes the controls exposed in each tab of the Remote Control Web Application designed for this production.

- **Stage**: Combines the controls for the Stage Position and Rotation within the Level. ![Stage controls](https://dev.epicgames.com/community/api/documentation/image/3e93478b-d608-47ef-90b7-0d5cc025be2b)
- **Viewport Settings**: Combines the controls for the global Viewport Screen Percentage and per-viewport Screen Percentage parameters. ![Viewport settings controls](https://dev.epicgames.com/community/api/documentation/image/dd13f018-f0dc-4c7f-98b3-40215f5ee71c)
- **Color Correction**: Combines the controls for global Color Correction and per-viewport Color Correction parameters. ![Color correction controls](https://dev.epicgames.com/community/api/documentation/image/4c084251-964f-466b-bb4b-47a2e5835d7e)
- **LightCard**: Combines the controls for Light Cards. ![Light cards controls](https://dev.epicgames.com/community/api/documentation/image/f48c4f14-4df8-4efc-9d3a-90d32a00f932)
- **Snapshot**: Shows all Level Snapshots in the project, and combines controls for taking and applying Level Snapshots. See [Level Snapshots](level-snapshots-in-unreal-engine.md) for more details. ![Level Snapshot controls](https://dev.epicgames.com/community/api/documentation/image/7aea8003-9dcc-4c0e-b420-a6ccb9a0ae98)

## Color Grading and OCIO

In order to preserve accurate and consistent color across the pipeline, the art and stage teams leveraged [OpenColorIO (OCIO)](color-management-with-opencolorio-in-unreal-engine.md) to standardize color space conversions. These color space conversions accounted for display differences between monitors, LED panels, and production cameras.

A sample OCIO configuration and its look- up tables (LUTs) are included in the OCIO Plugin. This project has an example OCIO Configuration Asset that references this OCIO configuration and is assigned to both nDisplay Config Assets. You can find the OCIO Configuration Asset in **TheOrigin/Content/OCIO**.

> [!TIP]
> To learn more about creating OCIO configurations and color space conversions for your displays, see [In-Camera VFX Camera Calibration](camera-color-calibration-for-in-camera-vfx-in-unreal-engine.md).

Follow these steps to use your own OCIO configuration in the project:

1. In the **Content Browser**, right-click and select **Miscellaneous > OpenColorIOConfiguration** to create a new **OpenColorIO Configuration Asset**. ![Add an OCIO configuration asset](https://dev.epicgames.com/community/api/documentation/image/78c7225d-c586-41c7-a72e-0f14665c3ed0)
2. Double-click the new asset to open its editor.
3. In the Asset Editor, under the **Config** section, set the **Configuration File** field to the path of your OCIO configuration file on disk. ![Set the path to the OCIO configuration file](https://dev.epicgames.com/community/api/documentation/image/33066908-483c-4b9a-bfa6-d97003d71f43)
4. Click **Reload and Rebuild** to load the OCIO configuration.
5. When the OCIO configuration is successfully loaded, expand the **Color Space** section.
6. Add the Source and Destination color spaces you wish to use. The options available are determined by the OCIO config you specified. ![Add source and destination color spaces](https://dev.epicgames.com/community/api/documentation/image/fde1cbaa-a886-4155-b4b3-bce361d926f5)
7. To apply this configuration to your nDisplay viewport, open the level containing your **nDisplay Config Asset**, and search for **OCIO** in the **Details Panel** of the actor. Ensure that you have **Enable Viewport OCIO** set to true.
8. Expand **All Viewports Color Configuration:** Specify the Config asset you want to use. Set the Source and Destination color spaces. ![Set the Source and Destination color spaces](https://dev.epicgames.com/community/api/documentation/image/4b91f557-5099-4d16-badd-f9e7bc02dba1)

These steps demonstrate how to add your own OCIO configuration to the project. You can also set OCIO configurations per viewport and separately on the inner frustum. For more information, refer to [Color Management in nDisplay](color-management-in-ndisplay-in-unreal-engine.md).

## GPU Lightmass and Multi-User

The production team used the new [GPU Lightmass](gpu-lightmass-global-illumination-in-unreal-engine.md) feature to bake the scenes' lighting and thus minimize how long the production had to wait for lighting changes in their multi-GPU and multi-user environment. Light baking occurred on a single multi-GPU workstation and then was distributed over the network through the multi-user session. This meant that the scene could be baked quickly and reloaded on the LED walls without needing to close and relaunch the cluster.

Follow these steps to use GPU Lightmass to bake lighting for the scene:

1. In the **Toolbar**, click the arrow next to **Build** and select **GPU Lightmass** from the dropdown. ![Select GPU Lightmass in the Build dropdown menu](https://dev.epicgames.com/community/api/documentation/image/a9b49097-93c6-4123-bd85-accd6b9eacd0)
2. In the **GPU Lightmass** window, click **Build Lighting** to begin your bake. ![Build Lighting using GPU Lightmass](https://dev.epicgames.com/community/api/documentation/image/ac797baf-cbee-437e-8c7d-0990e2e41fe3)
3. When the lighting finishes building, in the main menu choose **File > Save All** to transmit the changes to the other computers in the multi-user session. ![Save All to transmit the baked lighting](https://dev.epicgames.com/community/api/documentation/image/8f0ffde8-0e7d-4582-9c68-3384c01f5e6f)

> [!TIP]
> Instead of sharing all changes with the other computers in the multi-user session, you can also choose what changes to transmit.
>
> 1. In the main menu, choose **File > Choose Files to Save…** ![Choose files to save](https://dev.epicgames.com/community/api/documentation/image/782e19e4-a107-4b56-bce1-01ac2bd3a490)
> 2. Select only the levels and build data you want to save and transfer. ![Select baked lighting files to save and transmit](https://dev.epicgames.com/community/api/documentation/image/7b295b7d-74b5-498c-aa7b-f640d850e504)
> 3. Click **Save Selected** to transmit the changes to the other computers in the multi-user session.

For more on the settings you can change for your lightmass bakes, refer to [GPU Lightmass](gpu-lightmass-global-illumination-in-unreal-engine.md).

> [!NOTE]
> Transferring GPU Lightmass bakes through the multi-user session is an experimental feature. Scenes that produce large BuildData files may experience issues with the transfer. If this happens, you can:
>
> 1. Check your updated levels and BuildData into source control.
> 2. Through source control, sync the changes to your render nodes to distribute the updated lightmaps.

## Level Snapshots

The production team used [Level Snapshots](level-snapshots-in-unreal-engine.md) to save configurations of the Actors in a Level for each scene. Once Level Snapshots were created, the team was able to restore the scene later to exactly how it was set up for a specific shot. Level Snapshots also track changes to the nDisplay Root Actor, so modifications to the inner frustum and color grading can be saved and applied to the nDisplay renders at any time.

The following sections describe how to use the filters and presets included in the project. To learn about creating your own filters and other features in the tool, refer to [Level Snapshots](level-snapshots-in-unreal-engine.md).

### Filtering with Level Snapshots

Included in the project is an example **Blueprint Level Snapshot Filter** that lets you filter Actors in the Level Snapshot changes by their Class. You can find the filter **LSF\_FilterByClass** in **TheOrigin/Content/Tools/LevelSnapshotFilters**. This section shows how to use this filter in the project.

![The Blueprint Level Snapshot Filter](https://dev.epicgames.com/community/api/documentation/image/5aaa2e30-f812-4083-95f8-3f3d5b8579ce)

_Diagram showing what devices were used and how they communicated with each other on stage. Click image to expand._

Follow these steps to filter Level Snapshot changes and apply them to your project:

1. In Unreal Editor's **Content Browser**, go to **TheOrigin > Content > StageLevels > NantStudiosSimple > StageLevels** and double-click **CaveEntrance\_NantStudiosSimple** to open the Level.
2. In the **Toolbar**, click the arrow next to the **Level Snapshots** button and select **Open Level Snapshots Editor** from the dropdown. ![Open Level Snapshot Editor](https://dev.epicgames.com/community/api/documentation/image/014c6718-141c-46e9-9f34-71d1c0df5928)
3. There are two Level Snapshots already created for the Level CaveEntrance\_NantStudiosSimple. Double-click **CaveEntrance\_NantStudiosSimple\_SetupA** to see how the Actors saved in the Level Snapshot differ from the current state of the Level. ![The In-Camera VFX Production Test Level Snapshots](https://dev.epicgames.com/community/api/documentation/image/6c87489e-9e4f-4bba-bcd0-6d833a104f3c)
4. Click **Filter Group**. ![The Setup A Level Snapshot selected](https://dev.epicgames.com/community/api/documentation/image/6f46d747-e112-401b-89ac-f6f2e3412c46)
5. Click **Add Filter** and in the dropdown choose **Blueprint Filters > LSF Filter by Class**. ![Add the LDF Filter by Class Blueprint filter](https://dev.epicgames.com/community/api/documentation/image/007da1ae-12bc-4d6e-b345-e1a5ac1f4588)
6. Click **LSF Filter by Class** in the Filter Group. ![Click the filter](https://dev.epicgames.com/community/api/documentation/image/8351638b-5f55-479e-b291-64ea2e159d9d)
7. In the **Default** section next to **Class**, click the dropdown and search for **Light Card**. ![Search for Light Card](https://dev.epicgames.com/community/api/documentation/image/077d0b50-3aec-4b72-809e-870f72016b8d)
8. Click the **Refresh Results** button to apply the filter changes. ![Refresh Results to apply filter](https://dev.epicgames.com/community/api/documentation/image/736e855f-c0dc-48af-bcbc-e44e8871b520)
9. Now, only changes to Light Card Actors are shown. To turn off the filter, right-click the filter and select **Ignore Filter**. ![Only changes to Light Card Actors shown](https://dev.epicgames.com/community/api/documentation/image/174c258e-6bfd-4cde-adf6-11ecaaa429d9)
10. Click **Refresh Results** and see the nDisplay Root Actor appear in the list again. ![Disabled filter means all Actors are shown](https://dev.epicgames.com/community/api/documentation/image/db5dc847-0d7b-4a15-be1b-3ecbca81a55a)

### Using Presets with Level Snapshots

With Level Snapshot Presets, you can set up logic using Blueprint and C++ filters and save it as a preset. Later, you can load the preset to use this logic again. Included in the project is an example Level Snapshot Preset located in **TheOrigin/Content/Tools/LevelSnapshotPresets**.

This preset strings multiple instances of the **Filter by Class** Blueprint Filter together with the OR boolean so only Actors that match any of those Classes will appear. The Classes used in the preset are: LightCards, Stages, Cameras, SyncTestBall, ColorCorrectRegion, and PostProcessVolume.

Follow these steps to use the Level Snapshot Preset in the project.

1. In the **Content Browser**, go to **TheOrigin > Content > StageLevels > NantStudiosSimple > StageLevels** and double-click **CaveEntrance\_NantStudiosSimple** to open the Level.
2. In the **Toolbar**, click the arrow next to the **Level Snapshots** button and select **Open Level Snapshots Editor** from the dropdown. ![Open Level Snapshot Editor](https://dev.epicgames.com/community/api/documentation/image/ac05b474-2a54-4ca1-9cd9-ad5eec5601d6)
3. There are two Level Snapshots already created for the Level CaveEntrance\_NantStudiosSimple. Click **Load/Save Filter** and choose **ExampleStagePreset**. ![Load the Example Stage Preset filter](https://dev.epicgames.com/community/api/documentation/image/d98ed122-f25d-468f-bfa7-afb9a83bb70f)
4. Double-click **CaveEntrance\_NantStudiosSimple\_SetupA** to see how the Actors saved in the Level Snapshot differ from the current state of the Level. ![The Preset Filter loaded](https://dev.epicgames.com/community/api/documentation/image/646a3261-7c77-4093-b6eb-c5657a238d09)
5. When the Level Snapshot is opened, only the Actors that fit the filter loaded from the preset are shown. ![The Setup A Level Snapshot filtered by the Preset](https://dev.epicgames.com/community/api/documentation/image/007fc6b4-f5a2-45a8-8159-ffd009b3c3eb)

## Project Structure

The In-Camera VFX Production Test is a great example to see how to structure an Unreal Project for Virtual Production. The following folders define the overall structure for the project's content and separate it into relevant categories.

- [Assets](incamera-vfx-production-test-sample-project-for-unreal-engine.md#assets)
- [Envs](incamera-vfx-production-test-sample-project-for-unreal-engine.md#environments)
- [OCIO](incamera-vfx-production-test-sample-project-for-unreal-engine.md#ocio)
- [StageLevels](incamera-vfx-production-test-sample-project-for-unreal-engine.md)
- [Stages](incamera-vfx-production-test-sample-project-for-unreal-engine.md#stages)
- [Tools](incamera-vfx-production-test-sample-project-for-unreal-engine.md#tools)

### Assets

This folder typically contains all assets for creating Characters, Environments, and FX. Level Assets are not included here. The following list is how the assets were categorized for this sample project.

- **Atlases**
- **Decals**
- **FX**
- **IES**
- **Landscape**
- **Materials**
- **MS\_Presets**
- **Props**
- **Rocks**
- **Scatter**
- **Sky**
- **Textures**
- **Vegetation**

### Environments

Three environments from the shoot are included in the project:

- CaveEntrance ![The Cave Entrance environment](https://dev.epicgames.com/community/api/documentation/image/1ae0b06f-4dc5-478d-9f5b-afd4c3f01e67)
- CavePath ![The Cave Path environment](https://dev.epicgames.com/community/api/documentation/image/e5d5818e-d488-4397-aac6-5e65f98dba6d)
- SpaceJunkyard ![The Space Junkyard environment](https://dev.epicgames.com/community/api/documentation/image/32dea540-927c-44da-9d0b-20ad09468929)

#### Environment Structure

Since source control only lets you exclusively check out binary assets, such as `.umap` files, each artist working on an environment at the same time must work in their own level. The solution to this is to divide an environment up into multiple [sublevels](managing-multiple-levels-in-unreal-engine.md) based on the type of Actors in each.

For example, a lighting artist would work in the lighting sublevel, and an FX artist in the FX sublevel. It is also common to have multiple GEO levels that divide the environment up into regions, each being worked on by a different artist. The number and types of sublevels used should be dependent on the needs of the production.

The following are the folders used for each environment in this project:

- **LevelSnapshots**: Level Snapshot Assets associated with the Level.
- **SubLevels**: In this project, each Level was separated into the Caustics, FX, Geo, and Lighting sublevels.
- **Level Asset**: Level Assets follow a {LevelName}\_{Descriptor} structure. The \_P suffix is given to the Persistent Level, which acts as a container for the sublevels. Open this Level Asset to view the full environment composed of all the sublevels.

### OCIO

This folder contains the OpenColorIO Configuration Assets. There is one Asset for this project: ExampleOCIO. For more details on using OCIO in this project, refer to the [Color Grading and OCIO section](incamera-vfx-production-test-sample-project-for-unreal-engine.md) on this page.

![The Example OCIO asset](https://dev.epicgames.com/community/api/documentation/image/96a6d755-ff38-421e-abad-71cfb31ddf07)

### Stage Levels

The folder contains all the Level Assets that have both the environment and stage Actors. Open these assets when you want to render with nDisplay. The stage levels are categorized by the stage used in the Level Asset. This sample project uses the following structure to match the stages:

- NantStudios CaveEntrance\_NantStudios CavePath\_NantStudios SpaceJunkyard\_NantStudios
- NantStudiosSimple CaveEntrance\_NantStudiosSimple CavePath\_NantStudiosSimple SpaceJunkyard\_NantStudiosSimple

### Stages

This folder contains the nDisplay Configurations which describe the topology of the LED volumes. The production used one stage for all the shots: Nant Studios. A simpler version of the stage is provided as well so you can render the front walls on a single desktop.

![The NantStudios LED stage](https://dev.epicgames.com/community/api/documentation/image/5149935d-64c8-491d-aa34-9b180e01c6e1)

_Click image to expand._

#### NantStudios

- **Config**: An nDisplay Config Asset for the stage that defines the topology of the LED volume and how to render on it. ![The NantStudios nDisplay Config asset](https://dev.epicgames.com/community/api/documentation/image/afdd0ebf-d9ef-44ca-a8b9-63ab44d12db1)
- **LEDMeshes**: Static Meshes and materials with the LED panel resolution used in the **nDisplay Config Asset**. ![NantStudios LED meshes](https://dev.epicgames.com/community/api/documentation/image/b0687272-586a-4419-a8d3-6f1b0aa9fa57)
- **LiveLinkPresets**: These are previously created configurations for Live Link that are required to load LiveLink sources on the nDisplay nodes at launch. The default preset is specified in **Project Settings > Live Link > Default Live Link Preset.** They can also be used to quickly reload different sources in an editor environment.
- **NantStudios\_Stage**: A Level Asset that contains only the Actors that represent the stage, such as the **nDisplay Root Actor**, **ICVFX Cameras**, and **Light Cards**.

#### Simple Nant Studios

- **Config**: An nDisplay Config Asset for the stage that defines the topology of the LED volume and how to render on it. The topology looks the same as the Nant Studios configuration, but only two of the front walls are set up to render.
- **NantStudiosSimple\_Stage**: A Level Asset that contains only the Actors that represent the stage, such as the **nDisplay Root Actor**, **ICVFX Cameras**, and **Light Cards**.

### Tools

This folder contains custom Blueprint controls, Level Snapshot Filters and Presets, and Remote Control Presets. The following list describes each tool.

- **CaveMaterialControl**: A blueprint controller for various Material Parameter Collections used by objects in the scene. Contains controls for things such as caustic speed, light shaft intensity, and global color shifts for the rocks.
- **HierarchicalInstanceConverter**
- **HolePunch**: A spherical actor used to create a hole in the geometry of the cave. This was used on the day of the shoot to create an additional light shaft.
- **InnerFrustumCamera**: A CineCameraActor with a LiveLinkComponent. This Blueprint simplifies the camera tracking by not requiring the user to manually add an instanced LiveLinkComponent to the scene actor.
- **LevelSnapshotFilters**: Custom Blueprint Filters for Level Snapshots.
- **LevelSnapshotPresets**: Presets of groups of filters for Level Snapshots.
- **RemoteControl**: Remote Control Presets.
- **SyncTestBall**: This tool creates a bouncing red ball used to test synchronization. Place the ball in the scene so that it appears on the seam between two walls. A visible tearing of the ball occurs at the seam if the synchronization is not functioning properly.

## Cvars

To improve performance while rendering with nDisplay on stage, the production team used the cvars in the table below to tweak settings. You can set cvars during an nDisplay session in Switchboard and have them applied to the cluster.

To set cvars in Switchboard:

1. Open Switchboard.
2. Under the **nDisplay Monitor** tab, in the **Console:** text box, enter the cvar and the desired value, if applicable.
3. Click **Exec**.

![The nDisplay Monitor Console](https://dev.epicgames.com/community/api/documentation/image/c25355d3-64d6-4d21-83d5-012dac816afe)

> [!NOTE]
> The following values are what were used for the In-Camera VFX Production Test. You might need to use different values depending on the content in your project and what look you want to achieve.

| Cvar | Value | Description |
| --- | --- | --- |
| `r.ExrReadAndProcessOnGPU` | N/A | Switches EXR playback between CPU and GPU. When enabled for the GPU, Unreal Engine 4 can load large, uncompressed EXR files directly into a Structured Buffer and process them on the GPU. |
| Ray Tracing |   |   |
| `r.RayTracing.ForceAllRayTracingEffects` | 0 | Forces all ray tracing effects either on or off. Options for value include: -1: Do not force (default) 0: Disable all ray tracing effects 1: Enable all ray tracing effects Setting this cvar to 0 turns off all the additional ray tracing features that are enabled by default. When using GPU Lightmass, which requires ray tracing, you can still use GPU-accelerated light baking. This cvar can also be useful for figuring out how much performance is required with ray tracing enabled. |
| `r.RayTracing.Reflections.MaxRoughness` | 0.2 | Sets the maximum roughness for visible ray tracing reflections (default = -1 (max roughness driven by post processing volume)). This guarantees that only Materials with roughness values lower than 0.2 will have ray-traced reflections. |
| `r.RayTracing.Reflections.MaxRayDistance` | 500 | Sets the maximum ray distance for ray traced reflection rays. When ray shortening is used, the skybox will not be sampled in the RT reflection pass and will be composited later, together with local reflection captures. Negative values turn off this optimization (default = -1 (infinite rays)). Using a value other than -1 will help reduce the amount of ray tracing that is done in a scene. |
| `r.RayTracing.Reflections.SortMaterials` | 0 | Determines whether reflected materials will be sorted before shading. Options: 0: Disabled 1: Enabled, using Trace > Sort > Trace (Default) |
| `r.DiffuseIndirect.Denoiser` | 2 | Denoising options (default = 1) |
| `r.RayTracing.Reflections` | 0 | Turn OFF only ray tracing reflections in your level. This is useful in case you still want to use ray-traced shadows or other ray tracing features, and not pay the cost of ray-traced reflections. Options: -1: Value driven by the postprocess volume (default) 0: Use traditional rasterized SSR. 1: Use ray-traced reflections. |
| `r.RayTracing.Geometry.Landscape` | 0 | Include landscapes in ray tracing effects (default = 1 (landscape enabled in ray tracing)) In order to optimize the levels that needed ray-traced reflections, we disabled landscape ray-tracing as it was not adding much to the final look, and disabling it gave us some performance boost. |
| `r.RayTracing.Reflections.ScreenPercentage` | 50 | Screen percentage the reflections should be ray traced at (default = 100). If your scene doesn't have very shiny and clean reflections you can reduce this value and you will gain some performance. |
| Upscaling Resolution |   |   |
| `r.ScreenPercentage` | 75 | Render in lower resolution and upscale for better performance (combined with the blendable post process setting). 75 is a good value for low aliasing and performance, verify with 'show TestImage'. In percent, use >0 and <=100, larger numbers are possible (supersampling) but the downsampling quality is improvable. Numbers <0 are treated like 100. |
| `r.TemporalAA.Algorithm` | 1 | Algorithm to use for Temporal AA Options: 0: Gen 4 TAAU (default) 1: Gen 5 TAAU (experimental) This will turn ON our new Gen5 TAAU in case some resolution upscaling is needed . |
| `r.TemporalAA.Upsampling` | 1 | Whether to perform primary screen percentage with temporal AA or not. Options: 0: Perform the spatial upscale pass independently of TAA (default). 1: TemporalAA performs the spatial and temporal upscale using the screen percentage method. |
| SSGI |   |   |
| `r.SSGI.Enable` | 0 | Whether to enable or disable Screen Space GI Options: 0: Disable 1: Enable Turns OFF Screen Space GI. |
| `r.SSGI.HalfRes` | 1 | Whether to perform SSGI at half resolution. Options: 0: Disable (defaults) 1: Enable |
| `r.SSGI.Quality` | 1 | Quality setting to control the number of rays shot with SSGI, between 1 and 4 (defaults to 4). |
| Volumetric Fog |   |   |
| `r.VolumetricFog.GridPixelSize` | 6 | XY size of a cell in the voxel grid, in pixels. Lower values produce better Volumetric Fog Quality but it will affect performance. |
| `r.VolumetricFog.GridSizeZ` | 96 | How many Volumetric Fog cells to use in the Z axis. Higher values can help increase accuracy and reduce noise but it can impact performance. |
| `r.VolumetricFog` | 0 | Whether to enable the Volumetric Fog feature. Options 0: Disabled 1: Enabled This can be used to quickly turn OFF Volumetric Fog and determine how much performance it uses. |
| Rendering |   |   |
| `ShowFlag.DirectLighting` | 0 | This cvar is useful for quickly disabling direct lighting in order to understand what is baked and what isn't, and its performance implications. Options: 0: Disable the showflag. 1: Enable the showflag. 2: Do not override this showflag (default). |
| `r.SetNearClipPlane` | 150 | Set the near clipping plane (in cm). This cvar will allow you to modify the Near Clip Plane in case you want to quickly remove any geometry that is in front of your render camera. |
| `r.TextureStreaming` | 0 | Defines whether texture streaming is enabled, which can be changed at run time. Options 0: Disabled 1: Enabled (default) |
| `r.Streaming.PoolSize` | 3600 | -1: Default texture pool size, otherwise the value is the size in MB. This cvar can be used to increase the texture pool size at runtime in order to allow higher mipmaps to be loaded, if the pool size originally was set too low and your hardware allows a higher texture pool size. |
| `r.DFShadowScatterTileCulling` | 1 | Whether to use the rasterizer to scatter objects onto the tile grid for culling. Options 0: Disabled 1: Enabled |
| `r.ForceLOD` | 5 | LOD level to force, -1 is disabled. This is useful for testing how much performance or quality can be gained by forcing a specific LOD on the scene. |
