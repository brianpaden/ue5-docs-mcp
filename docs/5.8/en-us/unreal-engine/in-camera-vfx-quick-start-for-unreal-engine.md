# In-Camera VFX Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/in-camera-vfx-quick-start-for-unreal-engine

> Application Version: 5.8

A guide to your first steps working with in-camera VFX in an LED Volume

This Quick Start page shows the process of setting up a project in Unreal Engine to work with in-camera VFX. At the end of this guide, you will:

- Have a synchronized cluster of nDisplay nodes.
- Have an inner and outer frustum for in-camera VFX.
- Have a real-time camera tracking system integrated via Live Link XR.
- Have a green screen inner frustum with chroma key markers that can be toggled on.
- Be able to launch all clustered nodes and test on set.

## Step 1 - Set up Your Project for In-Camera VFX

The easiest way to set up an in-camera VFX project is to use the In-Camera VFX Example project.

1. Open the **Epic Games Launcher**.
2. In the **Samples** tab, find the [In-Camera VFX Example](https://www.fab.com/listings/1ccaf0a1-acce-4a3b-831e-a9cf4af35f6d) project.
3. On the project page, click **Free**.
4. Click **Create Project**.
5. Specify the location on your machine to save the project and select **Create**.
6. Launch **Unreal Engine** and open the **In-Camera VFX Example** project.

In the example project, under **Content > Maps**, you can see **Main** level. For learning about in-camera VFX with Unreal Engine, open the **Main** level. The example project and levels automatically enable the necessary plugins, provide helpful blueprints, configure additional settings, and include sample configuration files.

### Plugins

- **Aja or Blackmagic Media Player:** Provides support for SDI capture cards.
- **Camera Calibration** A tool for creating lens distortion profiles and nodal offsets.
- **Color Correct Regions:** Color correction and shading constrained to a volume.
- **ICVFX:** A plugin that enables a base suite of in-camera VFX plugins.
- **Level Snapshots:** Store alternative layouts for convenient, non-destructive variations of the current level with filtering abilities.
- **Live Link:** Unreal Engine's API for ingesting live data, such as motion capture and camera tracking.
- **Live Link Over nDisplay:** The primary node receives Live Link data and redistributes the tracking data in an efficient and synchronized manner.
- **Live Link XR:** Unreal Engine's API for ingesting live data from XR devices, such as Vive Trackers.
- **Multi-User Editing:** Multiple editors can be in a shared session.
- **Media Framework Utilities:** Utility plugins related to live video, timecode, and genlock on SDI capture cards.
- **nDisplay:** Unreal Engine's technology for rendering on multiple displays.
- **nDisplay Support for Level Snapshots:** Enables support for saving and restoring nDisplay Root Actor properties with Level Snapshots.
- **OpenColorIO (OCIO):** Provides support for OpenColorIO.
- **OSC:** Provides functionality to send and receive OSC messages between remote clients or applications.
- **Remote Control API:** A suite of tools to control the Engine remotely through a REST API, WebSockets, and C++.
- **Remote Control Web Interface:** Provides a remote web interface and UI builder for remotely controlling the Editor.
- **Switchboard:** Application for launching instances of Unreal Engine, nDisplay nodes, and other Virtual Production devices in a multi-user session.
- **Timed Data Monitor:** Utilities to monitor inputs that can be time synchronized.
- **Virtual Production Utilities:** Utility plugins useful for Virtual Production.

### nDisplay Root Actor

The [nDisplay Config Asset](ndisplay-3d-config-editor-in-unreal-engine.md) defines the relationship between the computers in the nDisplay cluster and the topology of the LED volume. The nDisplay Root Actor is an instance of the nDisplay Config Asset in the level, and is created by dragging the nDisplay Config Asset into the level.

Sample nDisplay Config Assets are included in the example project. You can find them in the Content Browser under nDisplayConfigs. For more information on the settings exposed in the nDisplay Root Actor, refer to [nDisplay Root Actor Reference](ndisplay-root-actor-reference-for-unreal-engine.md).

## Step 2 - Create LED Panel Geometry

> [!NOTE]
> This section provides an example of how to create a representation of a curved LED wall. Each LED Volume can be different, so modify these steps to match the dimensions and layout of your display.

These steps show how to create the geometry to represent the real-world LED panels.

In this example, a curved wall is created with two meshes. Each mesh is mapped to an nDisplay viewport. There are a few factors which define how an LED stage should be separated into meshes:

1. **Angle:** The maximum ideal angle of curvature should be 90 degrees per mesh. A curve greater than 90 degrees per mesh can cause visual degradation. In addition, no single viewport (and therefore mesh) can cover more than 179 degrees.
2. **Resolution:** UHD (3840 x 2160) is a sensible upper limit to render on a single GPU nDisplay viewport. For machines with multiple GPUs, you can have multiple viewports that span across a larger display resolution. Either way, separate your stage mesh based on the resolution of the LED panels in increments of the maximum resolution at which you want each machine and viewport to render. Refer to your LED manufacturer for details on your per-panel resolution.
3. **Control:** You might want to separate control between the ceiling and side walls, if you only use ceiling panels for lighting and reflections and they never appear in-camera. This is especially true if the LED panels are different models and require different color management. Color management is controlled per viewport, so you must break out these different panels into their own meshes.

These are considerations for how to separate the topology into meshes (and therefore viewports). It is common for a single machine to render multiple viewports, such as a ceiling and a wall. The important thing is that they are separate viewports on the single node.

Each mesh should have two UV sets in a particular order. The first UV set is used for calculating the projection for the PICP\_Mesh projection policy for nDisplay. The second UV set is used to ensure that the chroma key tracking markers move appropriately across seams between two viewports.

Each square on this example mesh represents an LED panel that is 500mm x 500mm with 2.6mm pixel pitch.

![Mesh representation of a curved LED wall](https://dev.epicgames.com/community/api/documentation/image/035e373e-8b75-44ee-91b1-c38e31fa334d)

_Mesh representation of a curved LED wall_

*Mesh representation of a curved LED wall. Click image to enlarge.*

The meshes should be modeled in a position and orientation to match the real-world LED panels. In this example, they are modeled upright. The geometry should be modeled to scale in cm.

Create the UV sets with the following specifications:

- The first UV set should be scaled to cover the entire UV space in the range 0-1. This UV set should be unfolded as evenly as possible to avoid stretching. The scaling can be non-uniform. Ensure there is no padding around the edges of the UVs, and that the UVs do not go beyond the range 0–1. ![First UV set for the mesh](https://dev.epicgames.com/community/api/documentation/image/ea828bf1-4839-48a1-b650-f7067aeb9655)
- The second UV set should have the UVs aligned so that they match at the same seams as the actual hardware configuration. They should also have the same aspect ratio as the meshes. ![Second UV set for the mesh](https://dev.epicgames.com/community/api/documentation/image/ae3c9bb1-c0fc-4808-b433-f9cfe2c16f57)

When the meshes are created, export the geometry from the 3D modeling software and import them into the Unreal Engine project. [Download this example mesh](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/f2754cf6-790d-4c65-9adf-b1c092252604/examplecurvedwallmesh_ndisplay.fbx) and drag the file to the **Content Browser** into the **Content/nDisplayConfigs/Meshes** folder to follow the steps in the next section.

Once the meshes are imported into your Unreal Engine project, enable **Use Full Precision UVs** on each mesh to prevent UV artifacts appearing. Follow these steps for each imported mesh:

1. Double-click the imported mesh to open it in the Static Mesh Editor.
2. In the **Details** panel under **LOD 0**, expand **Build Settings** and enable **Use Full Precision UVs**. ![Enable Use Full Precision UVs in the Details panel](https://dev.epicgames.com/community/api/documentation/image/5b2a0ddf-de02-4964-84ab-81faa9f09b5c)
3. Click the **Apply Changes** button. ![Apply Changes](https://dev.epicgames.com/community/api/documentation/image/b2ac2bdd-0d47-44c4-9500-a42db66db929)
4. Click **Save**.
5. Close the Static Mesh Editor.

## Step 3 - Define the LED Screens in Your Project

You will need to customize the layout and geometry of the screens in the project to reflect what you have on set. These meshes should be in the same physical position and dimensions as your LED wall in the real world in relation to your tracking system. The tracking system used on set will have a zero point. These meshes should be placed in the same world coordinates as they relate to the tracking system. Work with your tracking provider to find out where the zero point is and measure relative to this zero point to find the offsets.

> [!NOTE]
> These examples do not use the loopback address 127.0.0.1, because its use cannot be combined with other non-loopback addresses, such as those belonging to other machines, in the same Switchboard configuration. Loopback may be used, but only in a simple configuration where it is the only address used, and every device is local to the machine running Switchboard. Mixing loopback and non-loopback addresses in a multi-machine setup leads to connectivity errors.

Follow these steps to modify and customize the layout and geometry of the screens in the engine:

1. In the **Content Browser**, navigate to the **nDisplayConfigs** folder.
2. Right-click in the folder to open the Create Asset menu and choose **nDisplay > nDisplay Config**. ![nDisplay Config in the Create Asset menu](https://dev.epicgames.com/community/api/documentation/image/9e4e7032-add5-42a2-b410-994e7051af0f)
3. In the **Pick a starting point for your nDisplay Config** window that appeared, choose **Create New Config** and click **Finish**. ![Create New Config](https://dev.epicgames.com/community/api/documentation/image/a3026c5d-8031-4519-812a-116d371eac9b)
4. Name the new nDisplay Config Asset **NDC\_ICVFXQuickStart**. ![Name the new nDisplay Config Asset](https://dev.epicgames.com/community/api/documentation/image/da6a0118-6ddf-4a48-9b61-75a798fb04c1)
5. Double-click the **NDC\_ICVFXQuickStart** Asset to open it in the **nDisplay 3D Config Editor**. ![Open the new Asset in the nDisplay 3D Config Editor](https://dev.epicgames.com/community/api/documentation/image/f297dfc6-334c-4290-8dc7-fbd443b28a29)
6. In the **Components** panel, right-click the **nDisplayScreen** Component and select **Delete** to remove the component from the list. ![Delete nDisplay Screen Component](https://dev.epicgames.com/community/api/documentation/image/a90b8b8d-6885-47df-a722-9ecd70c1b7ed)
7. Click **Add Component** and add two **Static Mesh** Components to the Components panel. ![Add two Static Mesh Components](https://dev.epicgames.com/community/api/documentation/image/4f00fa7d-9f0a-49b8-8153-4c3f95cb1e91)
8. Name one of the Static Meshes **CurvedWall\_Left**, and in its **Details** panel assign **ExampleCurvedWallMesh\_nDisplay\_WallLeft** to its **Static Mesh** parameter. Name the other **CurvedWall\_Right**, and assign **ExampleCurvedWallMesh\_nDisplay\_WallRight** to its **Static Mesh** parameter. ![Name the Static Meshes](https://dev.epicgames.com/community/api/documentation/image/0df5616a-539e-49cc-aebd-7237bd1a3d0c)
9. Select both **Static Mesh** Components and rotate them so they're curving towards the View Origin Component. You will not see a preview of the projections on the meshes until Projection Policies have been set in a later step. ![Place and rotate the Static Mesh Components](https://dev.epicgames.com/community/api/documentation/image/1b0f2076-de98-4dcb-959b-dd4dd3c9662d)
10. In the **Cluster** panel, click the **Add New** button and choose **Add New Cluster Node**. ![Add New Cluster Node](https://dev.epicgames.com/community/api/documentation/image/f6bd1122-aedc-4c29-b43a-4a6c96a9ba5d) > [!TIP] > If you are using the NVIDIA Quadro Sync II with NVIDIA Quadro GPUs, select the **Cluster** item in the **Cluster** panel and set **Type** to **Nvidia (2)**. > > ![Set Cluster Type to Nvidia 2](https://dev.epicgames.com/community/api/documentation/image/09dabf40-b17d-4db6-8a73-2996b7ae87e5)
11. A **Cluster Node** represents a host computer. In the **Add New Cluster Node** window that appears: Set **Host IP Address** to your computer's external IP address. You must use your computer's external IP address instead of the default localhost IP address 127.0.0.1, if you want to add more computers to your nDisplay cluster later, because you cannot use both loopback and non-loopback addresses in a multi-machine setup. These steps use the IP address 192.0.2.0 as an example. Enable **Fullscreen** to achieve synchronization and genlock. Click **Add**. ![Setting the Host IP Address](https://dev.epicgames.com/community/api/documentation/image/d5541439-896e-4385-b179-b9a5bd956fe6)
12. A **Cluster Node** is created and a new viewport is assigned to the node. Select the viewport in the **Cluster** panel to open its **Details** panel. ![Select the viewport in the Cluster panel](https://dev.epicgames.com/community/api/documentation/image/c66b17e4-e68b-4123-8461-9a1b83e6756a)
13. In the **Details** panel, set **View Origin** to **DefaultViewPoint**. This allows the associated component to control the point of projection for the outer frustum. ![Set View Origin to Default View Point](https://dev.epicgames.com/community/api/documentation/image/32ec5037-ddfa-4ae2-84eb-8b91742083c0)
14. Under the **Projection Policy** section of the **Details** panel for the viewport, set **Type** to **Mesh** and select your **CurvedWall\_Left** mesh from the list. Only Static Mesh Components added to the Components panel will show in the mesh list. ![Set Projection Policy Type to Mesh and select a mesh](https://dev.epicgames.com/community/api/documentation/image/2e25bcf4-de9d-4ced-93e6-2f578d14268d)
15. See the test scene appear on the mesh in the viewport and in the **Output Mapping** panel. ![Set the test scene](https://dev.epicgames.com/community/api/documentation/image/a8f9ab23-12d3-42c8-8dce-66691b2c606d)
16. Create a viewport for the other wall mesh. Right-click the **Cluster Node** and choose **Add New Viewport**. ![Add a new viewport](https://dev.epicgames.com/community/api/documentation/image/b59ca69b-72f4-4d31-bc6f-32b5fc5bbb2b)
17. In the **Add New Viewport** window that appears: Set **View Origin** to **DefaultViewPoint**. Under **Projection Policy**, set **Type** to **Mesh**. Under **Projection Policy**, set **Mesh** to **CurvedWall\_Right**. Click **Add**. ![Setting up the other wall mesh viewport](https://dev.epicgames.com/community/api/documentation/image/d7b77b43-e206-4bdf-acae-2202d7b455ed)
18. A second viewport is created and the test scene appears on the wall mesh in the viewport and in the Output Mapping panel. ![The second viewport](https://dev.epicgames.com/community/api/documentation/image/4449f3b5-859b-40ee-abaf-1b4c94b6e30c)
19. In the **Components** panel, add an **ICVFXCamera** Component. This component will give you inner-frustum controls and capabilities. ![Add an in-camera VFX camera component](https://dev.epicgames.com/community/api/documentation/image/619c9460-3e79-4d82-93be-0f4add54933d)
20. Select the created **ICVFXCamera** Component and manipulate it within the **Preview Viewport**. You will see an inner-frustum projection preview on your projection meshes. ![The inner-frustum projection preview](https://dev.epicgames.com/community/api/documentation/image/e34f6d7a-2005-404f-91a7-4d2ed14e25ae)
21. **Compile** and **Save** the asset.
22. Drag the **NDC\_ICVFXQuickStart** Asset into the level to create an [nDisplay Root Actor](ndisplay-root-actor-reference-for-unreal-engine.md) and preview the level in the cluster. [Video: V_i83fgK](https://dev.epicgames.com/community/api/cms/videos/V_i83fgK/embed.html)
23. **Save** the project.

> [!TIP]
> This section showed how to create your own nDisplay Config Asset and set it up with the previously created meshes. An example nDisplay Config Asset is already included in the project with a quad mesh layout. You can find this asset in the **Content Browser** at **nDisplayConfigs/nDisplayBasicExample**.

## Step 4 - Launch Your Project with Switchboard

![Diagram of nDisplay system and connected devices for in-camera VFX](https://dev.epicgames.com/community/api/documentation/image/46d029d4-3dfc-4d43-b1c1-13b3a00c8680)

*Diagram shows how nDisplay works with a network and display devices for in-camera VFX. Click image to enlarge.*

In an nDisplay setup, there is a *primary* computer and a *cluster* of additional computers. The primary computer is the centralized location for managing and dispatching input information. The primary computer also ensures all PCs in the cluster are synchronized and receive input and data at the same time. For more information on an nDisplay setup, see [nDisplay Overview](ndisplay-overview-for-unreal-engine.md).

[Switchboard](switchboard-in-unreal-engine.md) is an external application that allows a single operator to control nDisplay clusters. Switchboard has additional features such as advanced logging, system monitoring, and integration with external software to simultaneously trigger third-party motion capture software take recording with [Take Recorder](record-gameplay-in-unreal-engine.md).

Follow the steps below to launch the nDisplay cluster with Switchboard:

1. In the toolbar, click the **Switchboard** button. If this is your first time launching Switchboard, a command prompt appears and installs required dependencies. ![Launch Switchboard](https://dev.epicgames.com/community/api/documentation/image/a0e12def-2f43-4323-b1db-5be603ebdf77)
2. In the toolbar, click the three dots next to the **Switchboard** button and in the dropdown menu choose **Launch SwitchboardListener**. This companion application must be run on every machine in the cluster to be able to connect to Switchboard. ![Launch Switchboard Listener](https://dev.epicgames.com/community/api/documentation/image/dd6cfeaf-d038-4f47-a3e6-25e4e169ca99)
3. Create a new **Switchboard Configuration** for the project. If this is your first time running Switchboard, the **Add New Switchboard Configuration** window appears when Switchboard launches. If you have run Switchboard before, click **Configs > New Config** in the top left corner of the window to open the **Add New Switchboard Configuration** window.
4. In the **Add New Switchboard Configuration** window: Set **Config Path** to **ICVFXQuickStart**. Set **uProject** to the location of the In-Camera VFX Example Project on your computer. Set **Engine Dir** to the location of Unreal Engine. Click **OK**. ![Add a new Switchboard config](https://dev.epicgames.com/community/api/documentation/image/d8a3c4d7-04e9-4ff4-a27a-69663563ee1a)
5. In Switchboard, set **Level** to **Main**. ![Set Switchboard Level to Main](https://dev.epicgames.com/community/api/documentation/image/93590214-a9fb-4038-be14-727173d6d163)
6. Click **Add Device > nDisplay** to open the **Add nDisplay Device** window. ![Add an nDisplay device](https://dev.epicgames.com/community/api/documentation/image/a05ca588-dbd0-440b-b66c-60d9fc5d0204)
7. In the **Add nDisplay Device** window, click the **Populate** button to see a list of available nDisplay Config Assets from the project. Select the nDisplay Asset created in the previous section, **NDC\_InCameraVFXQuickStart**, and click **OK**. ![Add the QuickStart Asset](https://dev.epicgames.com/community/api/documentation/image/c927a4e7-2908-4cc8-874a-dabcd8ebd972)
8. The cluster node appears under **nDisplay Devices**. Click its **Connect to listener** button to connect to the Switchboard Listener. ![Click Connect to listener on the new node](https://dev.epicgames.com/community/api/documentation/image/c16f9db7-9ab3-495a-8701-8738d8f3859b) Click its **Start Unreal Engine** button to launch the engine with the nDisplay renderer. ![Start Unreal button](https://dev.epicgames.com/community/api/documentation/image/ad88827e-68d2-48ce-8a0b-0b2e475faf4f)
9. When nDisplay launches, all windows are minimized on the computer and the nDisplay view appears.

## Step 5 - Join Multi-User Session

The Multi-User Editing system enables robust collaboration to support any type of change. Multiple operator machines in the same Multi-User session can perform different tasks and modify the scene in real-time. In an nDisplay setup, Multi-User is responsible for synchronizing changes across the various instances of Unreal Engine on the cluster nodes to ensure that creative updates to the scene appear immediately and simultaneously on the LED wall during a shoot.

Follow the steps below to connect your Unreal Editor to the nDisplay renderer through Multi-User.

1. In Switchboard, click the **Stop Unreal Engine** button on the nDisplay node. ![Stop Unreal button](https://dev.epicgames.com/community/api/documentation/image/8e26ca0d-bcd1-4686-a26e-483dcbfcbb51)
2. Click the **Settings** button to open the **Switchboard Settings** window.
3. Under the **Multi User Server** section: Set **Server Name** to **ICVFXQuickStart\_MU\_Server**. Enable **Auto Join** so any Unreal Engine instances or nDisplay nodes automatically attempt to connect. Enable **Auto Launch**. The **Multi User Server Executable** will not start without it enabled. ![The Multi User Server settings](https://dev.epicgames.com/community/api/documentation/image/f291191c-d00f-4c15-9d4d-87c06b14e891)
4. Close the **Settings** window.
5. Set **Multiuser Session** to **ICFVXQuickStart\_Session\_001**. ![Set the multi user session](https://dev.epicgames.com/community/api/documentation/image/35e33cb9-8b5d-4bb3-93e1-806fbb89239d)
6. Click the **Start Unreal Engine** button next to the nDisplay node to relaunch it. ![Start Unreal button](https://dev.epicgames.com/community/api/documentation/image/a5b62161-95a6-496d-99a0-4d1da864e3a0)
7. Wait for the nDisplay node to finish launching before going to the next step.
8. In the Editor's **Toolbar**, click the **Browse** button to open the **Multi-User Browser**. ![Browse button in the Toolbar](https://dev.epicgames.com/community/api/documentation/image/f3a159a7-26a5-4712-801f-9ff45eb362e8)
9. In the **Multi-User Browser**, double-click **ICVFXQuickStart\_Session\_001** to connect your Unreal Editor to the multi-user session started with nDisplay. > [!NOTE] > If the Unreal Editor displays a message about in-memory changes and prevents you from joining your multi-user session, it means that something in your editor may have an unsaved change and your project doesn't match the current state of the project running with nDisplay. All projects joining a multi-user session should be in the exact same state. To fix this, make sure to save the project before launching nDisplay.
10. The Multi-User Browser will now change to show you the session you are currently connected to and the Level each user has active. The Clients category will show you which nodes and Editor instances are connected. History will list transactions that have been made over a Multi-User session. Details will show more information about the currently selected transaction in the History category.
11. Changes you make in the Editor are now transmitted to the nDisplay node. Move the **Default View Point** Component for **NDC\_ICVFXQuickStart** to see the nDisplay view update with the changes in the Editor.

## Step 6 - Use Live Link for Camera Tracking

Live Link is a framework in the Unreal Engine for ingesting live data, including cameras, lights, transforms, and basic properties. For in-camera VFX, Live Link plays a critical role in distributing the tracked camera information and can be enabled to work with nDisplay to carry the tracking information to each cluster node. Unreal Engine supports many camera-tracking partners through Live Link, such as Vicon, Stype, Mo-Sys, and Ncam, as well as several other professional tracking solutions. Live Link also supports XR devices such as Vive Trackers and Controllers as a Live Link source.

> [!NOTE]
> It's important for this step that you have a Live Link source available. This guide will show how to set up Live Link XR in your project so you can use a VR headset and controllers for tracking. You can use similar steps to enable other Live Link sources. Refer to [Live Link XR](livelinkxr-in-unreal-engine.md) for more details.

To track the inner camera frustum via Live Link XR with nDisplay:

1. In Unreal Editor's **main menu**, choose **Window > Virtual Production > Live Link** to open the Live Link panel. ![The editor with Live Link highlighted in the Window dropdown](https://dev.epicgames.com/community/api/documentation/image/879b34fe-7f86-45be-bbf3-325b18ab7d70)
2. In the Live Link panel, click the **Add Source** button. In the dropdown, choose **Live Link XR Source**.
3. In the **Connection Settings** panel that appears, enable **Track Controllers** and **Track HMDs** and click **Add**. ![The connection settings](https://dev.epicgames.com/community/api/documentation/image/6bc1789c-5c52-4b16-aa33-e04c53e4a950)
4. When the Live Link XR Source is added, connected XR devices appear under the XR section of the Subject panel. ![Connected XR devices](https://dev.epicgames.com/community/api/documentation/image/2589ccc9-921c-4be6-b58c-c5f01c09976c)
5. In the Subject panel, select the XR device you're using for tracking to open its Details panel. In the Details panel, enable **Rebroadcast Subject** to share the tracking data with other computers in the Multi-User Session.
6. Click **Presets** and select **Save as Preset**.
7. In the main menu, select **Edit > Project Settings**.
8. In **Project Settings,** under **Plugins**, select **Live Link**.
9. Add the Live Link preset to **Default Live Link Preset** to make the preset automatically apply when the project runs. ![Set the Default Live Link Preset](https://dev.epicgames.com/community/api/documentation/image/e4131283-c42c-47ae-b14a-b5b47c13bd3a)
10. In the **Outliner**, select **DemoDisplay3\_innerFrustum** to open its **Details** panel.
11. Click **Add Component** and choose **Live Link Controller** to add a **Live Link Component Controller** to the Cine Camera Actor.
12. In **DemoDisplay3\_innerFrustum**'s **Component** section, select **LiveLinkComponentController** to view its settings.
13. Under **Live Link**, set the **Subject Representation** parameter to your Live Link Subject. In this example, the Live Link Subject is a SteamVR Controller. ![Set the Live Link Subject Representation](https://dev.epicgames.com/community/api/documentation/image/ea75bc1c-9d31-4a8b-93f3-7d17e738c0be)
14. Select the ICVFX Camera Component of the NDC\_ICVFXQuickStart Actor to open its Details panel. Set Cine Camera Actor to DemoDisplay3\_innerFrustum. ![Set the Cine Camera Actor](https://dev.epicgames.com/community/api/documentation/image/4be5038c-8d09-4550-bc5d-31312d765ea8)
15. When you move the XR device, the camera in the editor mimics the movement. The inner frustum also appears in the nDisplay preview when the camera faces the meshes.
16. Save the project.
17. Restart the nDisplay cluster to see the changes in the nDisplay renderer.

## Step 7 - Enable Green Screen and Chroma Key

You can change what displays in the inner frustum on the LED panels from the virtual world to a green screen with chroma key markers.

Follow these steps to make the green screen visible and to modify the chroma key markers:

1. In the **Outliner,** select **NDC\_ICVFXQuickStart**.
2. In the **Details** panel, select the **ICVFXCamera** Component to view its settings.
3. In the **Details** panel under **Chromakey**, enable **Enable Inner Frustum Chromakey**. ![Enable inner frustum chromakey](https://dev.epicgames.com/community/api/documentation/image/1c281381-2f4f-4f9c-a8dc-b06e9c5788c2)
4. The inner frustum turns green and tracking markers are rendered on top. ![Inner frustum showing tracking markers](https://dev.epicgames.com/community/api/documentation/image/564b1141-203a-4064-940e-7c4e83015c4e) *Click image for full size.*
5. Change the parameters in the **Chromakey** section to modify the color, marker placement, and custom marker alpha textures. For more details on the settings, refer to [nDisplay Root Actor Reference](ndisplay-root-actor-reference-for-unreal-engine.md).

> [!TIP]
> This section showed how to enable chroma key for the inner frustum. An example nDisplay Config Asset with chroma key enabled is already included in the project with a quad mesh layout. You can find this asset in the **Content Browser** at **nDisplayConfigs/nDisplayExample\_Chromakey**.

## Step 8 - Add Light Cards

Light Cards can be found in the nDisplay plugin content. Light Card Actors should be spawned to a separate layer to take advantage of nDisplay's Light Card control features and parented to the Config Actor's outer frustum viewpoint for optimum effect.

Follow the steps below to add Light Cards to your project.

1. In the **Content Browser**, click **Settings** and enable both **Show Engine Content** and **Show Plugin Content**. ![View Options for the Content Browser](https://dev.epicgames.com/community/api/documentation/image/797dc21a-370f-476d-8e2b-46c1652df61a)
2. In the **Sources** panel, open the **nDisplay Content/LightCard** folder. ![Open the nDisplay Content Lightcard folder](https://dev.epicgames.com/community/api/documentation/image/12256d24-669f-46bf-acf8-f57e4373ed60)
3. Drag the Blueprint **LightCard** into your level. In the **Outliner**, parent the **LightCard** actor to **NDC\_ICVFXQuickStart**. ![Dragging a Lightcard into the level](https://dev.epicgames.com/community/api/documentation/image/bf216569-0dea-4321-a1e8-24fd6349679b) > [!TIP] > The splines visualise the position of the lat/long location of the Light Card. For a better projection to the outer frustum, place the **Light Card** Actor in the same location as the View Origin Component in the nDisplay Root Actor.
4. In the main menu, choose **Window > Layers** to open the **Layers** panel. ![The Layers panel](https://dev.epicgames.com/community/api/documentation/image/ff1b3f7e-5e37-453e-9fc0-84d895653b56)
5. In the **Layers** panel, right-click and choose **Create Empty Layer** from the dropdown. Name the Layer **ICVFXQuickStart\_LightCards**. ![Create and name a Layer](https://dev.epicgames.com/community/api/documentation/image/0cebb6ed-e31e-45a4-ba92-1027363c1267)
6. In the **Outliner**, select the **Light Card**. Right-click the **ICVFXQuickStart\_LightCards** layer and choose **Add Selected Actors to Selected Layers**. ![Add Lightcard Actors to the Layer](https://dev.epicgames.com/community/api/documentation/image/0c6cfefb-afca-4626-ac72-4dbcb73d2ebf)
7. In the **Outliner**, select **NDC\_ICVFXQuickStart** to open its **Details** panel.
8. In the **Details** panel under **Light Cards**, add an **Array element** to the **Layers** parameter. ![Add an Array element to the Layer](https://dev.epicgames.com/community/api/documentation/image/c6eddea3-c537-40b1-bfe4-c87eb5aa03b6)
9. Set the **Layer Array element** to **ICVFXQuickStart\_LightCards**. ![Set the Layer Array element to your Lightcard](https://dev.epicgames.com/community/api/documentation/image/84ef2058-3460-4ebf-ba92-216d9aca0f96)

For more details on the Light Card settings, refer to [nDisplay Root Actor Reference](ndisplay-root-actor-reference-for-unreal-engine.md).

## Step 9 - Shoot with Multi-Frustum

Multiple inner frustums can appear in the nDisplay Config Asset. In this step we'll add a second **ICVFXCamera** component to the NDC\_ICVFXQuickStart nDisplay Config Asset and set it up for multi-frustum shooting.

Follow the steps below to add another ICVFX Camera Component to the nDisplay Config Asset.

1. Stop all nDisplay nodes before the next step.
2. In the **Content Browser**, double-click the **NDC\_ICVFXQuickStart** Asset. Currently, there will already be an **ICVFXCamera** Component present in the **Components** panel. ![Open the Camera Component](https://dev.epicgames.com/community/api/documentation/image/f32c90f1-8fc7-43e2-9d03-d2ffa45663f6)
3. Click **Add Component** and add another **ICVFXCamera** Component. Ensure both are parented to the **Root Component** in the Component hierarchy. Name the two **ICVFXCamera** Components as follows: **ICVFXCamera\_ACam** **ICVFXCamera\_BCam** ![Naming the cameras](https://dev.epicgames.com/community/api/documentation/image/6447c539-b7be-484b-9eed-f9469797c3c6)
4. Select the new **ICVFXCamera** component and manipulate it in the viewport to see the multiple frustum projections. [Video: V_18l7aH](https://dev.epicgames.com/community/api/cms/videos/V_18l7aH/embed.html)
5. **Compile** and **Save** the nDisplay Config Asset.
6. The nDisplay Root Actor created from this Asset automatically is updated with the second camera in the level.
7. In the **Outliner**, select **NDC\_ICVFXQuickStart** to open its **Details** panel. In the **Details** panel under **In-Camera VFX**, expand **Inner Frustum Priority** and change the order of the cameras. The camera listed first is rendered on top of the other when they overlap. ![Demonstrating frustum priority](https://dev.epicgames.com/community/api/documentation/image/f31d9cba-33ad-4559-82a5-9764e487bfac)
8. Add a new **CineCamera Actor** to your level to reference it from the **ICVFXCamera** component. Add a **LiveLinkComponentController** to the new **CineCamera Actor** and connect a **Live Link Subject** to the Component.

> [!TIP]
> This section showed how to add another camera with its own inner frustum to the nDisplay Config Asset. An example nDisplay Config Asset with two cameras is already included in the project with a quad mesh layout. You can find this asset in the **Content Browser** at **nDisplayConfigs/nDisplayExample\_multiFrustum**.

## Step 10 - Apply OpenColorIO Configuration

This section shows how to create an **OCIO Configuration Asset** from a plugin content OCIO config file and assign it to the **nDisplay Root Actor** viewports.

Follow these steps to use an OCIO configuration in the project:

1. In the **Outliner**, select **NDC\_ICVFXQuickStart** to open its Details panel.
2. In the **Details** panel under **OCIO**, check **Enable Viewport OCIO**.
3. Expand **All Viewports Color Configuration**. Set **Configuration Source** to **ExampleOCIO**. Set **Source Color Space** to **Utility - Raw**. Set **Destination Color Space** to **Output -sRGB Monitor**.

![Set the destination color space settings](https://dev.epicgames.com/community/api/documentation/image/d2914bd0-d610-42a2-b703-567e1102a8c1)

These steps showed how to add an OCIO configuration to the project. You can also set OCIO configurations per viewport and separately on the inner frustum. For more on how to do this, refer to [Color Management in nDisplay](working-with-media/integrating-media/nDisplay/ColorManagement).

## Step 11 - Control the Scene Remotely

The **Remote Control Web Interface** is a customisable web application that utilises the **Remote Control API**. This section shows how to create a **Remote Control Preset** and make changes to your level from a web browser interface.

Follow the steps below to create your own Remote Control Preset and Remote Control Web Application.

1. In the **Content Browser**, right-click and choose **Remote Control > Remote Control Preset** to create a new **Remote Control Preset** Asset. ![Create a new Remote Control Preset](https://dev.epicgames.com/community/api/documentation/image/6257d42c-8d36-4a8c-aa20-73d868a54a63)
2. Double-click the **Remote Control Preset** Asset to open the **Remote Control Panel**. ![The Remote Control Panel](https://dev.epicgames.com/community/api/documentation/image/ec6ed1fe-32b1-44f8-aedc-2e0536c3be30)
3. In the **Outliner**, select the actor **CR\_Mannequin\_Body** to open its **Details** panel.
4. In the **Details** panel under the **Transform** section, click the **Expose** button to expose the **Location** and **Rotation** properties to the Remote Control API. ![Expose the Locaton and Rotation properties to the Remote Control API](https://dev.epicgames.com/community/api/documentation/image/6e126722-3392-4bf5-8d14-27b304d11762)
5. In the **Remote Control Panel**, click the **Launch Web App** button to launch a web browser that will connect to the **Remote Control Web Application**. On your local computer, the web app is accessible at **127.0.0.1:7000**. ![Launch the web browser to connect to the Remote Control Web Application](https://dev.epicgames.com/community/api/documentation/image/da8a2767-d2e2-4610-bf7e-29c14343d64c)
6. In the **Remote Control Web Application**, switch the **Control** toggle to **Design** mode. ![Toggle between Control and Design](https://dev.epicgames.com/community/api/documentation/image/3121be12-239d-44b7-b12a-516259af7fc4)
7. Select the **Properties** tab.
8. Click and drag **Relative Location** to the empty canvas. A blue circle in the **Properties** tab appears next to the property when a property has been added to the interface. ![Click and drg the Relative Location widget](https://dev.epicgames.com/community/api/documentation/image/2c46bd57-f541-4c2d-9b09-283cf9c090ab)
9. Click and drag **Relative Rotation** to the same canvas.
10. Select the **Relative Location Widget** in the canvas to open its settings.
11. In the widget settings for **Relative Location**, set **Widget** to **Joystick** to change the look of the widget. ![Set the widget to joystick](https://dev.epicgames.com/community/api/documentation/image/5c5c618d-dbeb-4208-a839-5a9f4cdc3743)
12. Select the **Relative Rotation Widget** to open its settings.
13. In the widget settings for **Relative Rotation**, set **Widget** to **Sliders**.
14. Toggle from **Design** mode to **Control** mode to lock the interface.
15. With your Editor viewport visible, interact with the UI controls to see how it affects your level. [Video: V_HpmJ5F](https://dev.epicgames.com/community/api/cms/videos/V_HpmJ5F/embed.html)

## Step 12 - On Your Own

This guide covered setting up displays on LED screens, launching your project on multiple computers, and incorporating camera tracking into the project. Additional example nDisplay Config Assets are included in the project in the nDisplayConfigs folder that show how to set up your cluster in other configurations including with multi-node and mGPU.

Multi-display setups require syncing capabilities at both software and hardware levels. Not only should the generated content be ready at the same time on all PCs, using the same timing information for simulation, but the display swap (the changing out of the current image for the next image in the video card buffer) needs to also happen at the correct time to prevent tearing artifacts in the display. See [synchronization in nDisplay](synchronization-in-ndisplay-in-unreal-engine.md) for information on setting up display sync and genlock on the machines to create a seamless view across the multiple displays.

In addition to synchronizing the displays, the engine's timecode and frame generation needs to match the input from the camera. See [Timecode and Genlock](working-with-media/integrating-media/ProVideoIO/TimecodeGenlock) for steps on how to sync the timecode and genlock the engine between all the devices.

To be able to control the scene and displays during a film shoot, you can try several of the How-Tos for in-camera VFX:

- On-stage scene modification in real-time with [Multi-User Editing](getting-started-with-multi-user-editing-in-unreal-engine.md).
- Live compositing using [Composure](working-with-media/integrating-media/Composure/QuickStart).
- Match the lighting and shadows between the real-world set and the environment displayed on the LED walls with [Color Correct Regions](color-correct-regions-in-unreal-engine.md).
- Save and restore Actor states for each take with [Level Snapshots](level-snapshots-in-unreal-engine.md).
- Calibrate the display of content on your LED wall for your camera with the [In-Camera VFX Camera Calibration](camera-color-calibration-for-in-camera-vfx-in-unreal-engine.md) guide.
- Receive and monitor events from every machine in your network with [Stage Monitor](stage-monitor-with-unreal-engine.md).
- Monitor, calibrate, and view incoming timed data with the [Timed Data Monitor](timed-data-monitor-in-unreal-engine.md).
- Use motion blur effectively in your process shots with [Camera Motion Blur in nDisplay](working-with-media/integrating-media/nDisplay/CameraMotionBlur).
- Color correct for only the displays and inner frustum with [Color Management in nDisplay](working-with-media/integrating-media/nDisplay/ColorManagement).

This guide walked through the basics of in-camera VFX projects. For an example of a real production project, refer to the [In-Camera VFX Production Test](samples-and-tutorials/engine-feature-examples/in-camera-vfx-production-test).
