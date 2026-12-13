# Connecting Unreal Engine to MotionBuilder with Live Link

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/live-link-stream-motionbuilder-to-unreal-engine

> Application Version: 5.8

Connect Unreal Engine to Autodesk Motionbuilder with the Live Link Plugin.

Using Live Link, you can stream content from MotionBuilder into Unreal Engine in real time, in order to preview your content in Unreal Engine without needing to export and import. There are also a variety of settings for controlling the session's IP address and casting.

[Video: V_E6Q9QJ](https://dev.epicgames.com/community/api/cms/videos/V_E6Q9QJ/embed.html)

This document provides an overview of how to set up a Live Link session between MotionBuilder and Unreal Engine, as well as the settings available to you.

#### Prerequisites

- You have read **[Live Link](live-link-in-unreal-engine.md)** and have enabled the **Live Link** plugin. ![live Link plugin](https://dev.epicgames.com/community/api/documentation/image/d3c994cf-ba7d-47ee-b8fa-37e7636975a3)
- You have a Skeletal Mesh Actor for use in Unreal Engine and MotionBuilder. If you do not have one, then you can create a project using the [Third Person Template](understanding-the-basics\projects-templates\templates-reference\third-person-template), and [Export the SK\_Mannequin](working-with-assets-in-unreal-engine.md) Skeletal Mesh to FBX in order to **[Import to MotionBuilder](https://help.autodesk.com/view/MOBPRO/2022/ENU/?guid=GUID-EE540CA9-C320-44C1-B1A5-528A1CB52726)**
- You can optionally **[Characterize](https://knowledge.autodesk.com/guidref/MOBPRO/2022/learn-explore/GUID-84A1329D-FBB5-483A-86BA-2F54248D0309)** your character in MotionBuilder in order to use the Control Rig.

## MotionBuilder Setup

Follow these steps to set up Unreal Live Link in MotionBuilder and begin broadcasting a Live Link signal.

### Install Plugin

You will need to download and install the MotionBuilder Live Link plugin. To do this, first using this link: [GitHub - ue4plugins/MobuLiveLink: Plugin for MotionBuilder that send data to Unreal Engine](https://github.com/ue4plugins/MobuLiveLink).

On that page, click \*Releases\*\*.

![MotionBuilder Live Link plugin GitHub page Releases link](https://dev.epicgames.com/community/api/documentation/image/93cd026a-998a-4800-9dfc-e980ee4a46e3)

You can now choose the plugin version appropriate for whatever version of Motionbuilder you are currently using. Download the file, and extract it at a convenient location.

![MotionBuilder Live Link plugin release versions list](https://dev.epicgames.com/community/api/documentation/image/97eaeaa2-8878-4879-8a4b-2cffcb6a75a4)

Now you will assign the plugin path to MotionBuilder. In MotionBuilder, click **Settings > Preferences** in the main menu bar to open the **Preferences** window, and navigate to the **SDK** category. Click **Add** then browse to the location of the extracted folder containing your MotionBuilder plugin. Restart MotionBuilder afterward.

![install motionbuilder plugin](https://dev.epicgames.com/community/api/documentation/image/dbc79859-f599-43aa-b63a-c599bb0e0188)

After restarting MotionBuilder, you should now see the **UE - LiveLink** entry in the **Devices** category of the **Asset Browser** tab.

![UE LiveLink devices](https://dev.epicgames.com/community/api/documentation/image/e13a8264-430c-4f12-9650-fff56460a516)

### Broadcast Live Link

Ensure your MotionBuilder scene contains the characters you want to use, then drag the **UE - LiveLink** plugin into the viewport.

![drag drop plugin](https://dev.epicgames.com/community/api/documentation/image/358f8625-0aa9-4705-96e9-a94fef3706c6)

This will open up the **Live Link Connection** window, which you can find under the **Devices** section of the **Navigator**.

![motionbuilder live link window](https://dev.epicgames.com/community/api/documentation/image/031a16b8-b82c-43f3-b1ca-5879fae1e1ca)

Click the **Subject Selector (...)** button, expand and select your character's **Root Bone**, then click **Add**. You must ensure the selected root bone also matches the root (top-most) bone from the imported **[Skeleton](animating-characters-and-objects/SkeletalMeshAnimation/AssetsFeatures/Skeleton)** in your project.

![add live link subject](https://dev.epicgames.com/community/api/documentation/image/97a9ee10-90db-4b94-80cb-ee174c767412)

This will add your character as a **Subject** to stream over to Unreal Engine. You can optionally enable **Stream Viewport Camera**. This will make MotionBuilder's camera streamed as a Live Link subject to Unreal Engine, from which you can select it as a source to drive the editor camera.

![stream viewport camera](https://dev.epicgames.com/community/api/documentation/image/99a0904e-d580-4336-b1d5-ea49fe8b0542)

> [!NOTE]
> You can optionally rename your Subject by editing the **Subject Name** field. This will help distinguish it in the Live Link broadcast.
>
> ![live link subject name](https://dev.epicgames.com/community/api/documentation/image/ea898573-61ea-4ece-9e30-950e9aa73a2c)

Click the button next to **Online** to enable content streaming. The Online status button will change from **red (Offline)** to **green (Online)**. At this point, MotionBuilder is now broadcasting a Live Link signal.

![live link online](https://dev.epicgames.com/community/api/documentation/image/25323e59-2a36-4349-ad86-2238b0e90803)

When MotionBuilder loses focus and becomes a background application, its performance will be throttled, which could lead to stuttering during the streaming process. To prevent this from occurring, enable the **Always refresh viewer** option, located in the Navigator's **System** menu.

![always refresh viewer](https://dev.epicgames.com/community/api/documentation/image/2f531e39-8ea9-4539-a37d-238c04889737)

## Unreal Engine Setup

Follow these steps to connect Unreal Engine to your MotionBuilder Live Link broadcast, in order to preview the connection on a character.

### Setup Connection

With MotionBuilder running in the background, open Unreal Engine and select **Window > Live Link** from the main menu bar. This will open the **Live Link Connection Window**, which will enable you to connect to the running instance of MotionBuilder.

![live link connection window](https://dev.epicgames.com/community/api/documentation/image/849f26ef-1570-4f0a-8e78-fa1b18da927d)

Click the **+ Source** button, then select your MotionBuilder broadcast signal from **Message Bus Source**.

![live link](https://dev.epicgames.com/community/api/documentation/image/87278e0e-aa55-4928-bb98-32bfe7c0e256)

The Connection Window will update to show the connected Source Type, Subjects, and Status.

![live link connected](https://dev.epicgames.com/community/api/documentation/image/37eadc85-9afd-4ff9-b99c-d1d73c94c16b)

> [!NOTE]
> Refer to the **[Live Link Overview](live-link-in-unreal-engine.md)** page for more information on Live Link **Options**, **Roles** and **Status Indicators**.

### Preview Live Link

You can now preview the Live Link connection on your character. Open your character's **Skeletal Mesh** asset from the **Content Browser**.

![skeletal mesh](https://dev.epicgames.com/community/api/documentation/image/0bcbcc0e-2193-435d-ab7a-09a32072c008)

In the **Preview Scene Settings** tab, set the following properties:

- Preview Controller: **Live Link Preview Controller**
- Subject Name: ***Subject name from MotionBuilder***
- Enable Camera Sync: **Enabled**

![skeletal mesh live link preview](https://dev.epicgames.com/community/api/documentation/image/136e2c83-4a58-4662-9cf9-e78847b5c4ae)

Your MotionBuilder Subject is now connected to this window and will stream data. The MotionBuilder viewport will also stream to this view if **Enable Camera Sync** and **Stream Viewport Camera** are enabled from MotionBuilder.

[Video: V_6vca0J](https://dev.epicgames.com/community/api/cms/videos/V_6vca0J/embed.html)

> [!NOTE]
> You can alternatively use **[Blueprint functions](animating-characters-and-objects/SkeletalMeshAnimation/LiveLinkPlugin/LiveLinkBlueprintComponent)** to establish a connection instead of manually connecting through the Live Link window. Instead of using a Preview Controller, you can also use a **[Live Link Component](live-link-in-unreal-engine.md)** attached to an Actor, or the **Live Link Pose** node in an Animation Blueprint.

## MotionBuilder Settings

The MotionBuilder Live Link Plugin contains various advanced settings for controlling your Live Link casting behavior. To access these settings, click the **Settings** tab in the **Live Link Connection** window.

![motionbuilder settings](https://dev.epicgames.com/community/api/documentation/image/b5a0f0a8-c9dc-4aa4-a648-5945115e7410)

### Linking to Other Machines

By default, using Live Link to connect MotionBuilder to Unreal Engine works as long as the session is running on the same device. If you are on a local area network where multiple devices are being used, and you want to broadcast to a different device, then you will need to use **Unicast** and **Static Endpoints** with explicit Local **IPv4 Addresses** set on them.

The **Unicast Endpoint** can be considered as one end of the Live Link bridge, whereas **Static Endpoints** are the other end of the bridge. Together they form an active Live Link connection.

To set up a Unicast Endpoint, copy your **IPv4 Address** into the **Unicast Endpoint** property. To get your IPv4 Address, you can type "ipconfig" into a **Windows Command Prompt** window to view and copy it. You must also specify a **port number** at the end of the address.

![unicast endpoint](https://dev.epicgames.com/community/api/documentation/image/3ddd2497-a201-400c-aa60-41cae9d7b6d3)

> [!NOTE]
> Port **6666** is reserved and cannot be used for Motion Builder Unicast Endpoints.

In Unreal Engine, on the other receiving PC, open the **[Project Settings](project-settings-in-unreal-engine.md)** window by clicking **Edit > Project Settings** and navigate to the **UDP Messaging** panel. In the **Transport** category, expand the advanced details and input the same address and port from the host machine's **Unicast Endpoint** in the **Static Endpoints** property.

![static endpoint](https://dev.epicgames.com/community/api/documentation/image/bce4568a-838a-4223-a42e-51357840ac00)

You should now be able to receive the remote Live Link source when adding sources to the Live Link Connection Window.

![remote live link source](https://dev.epicgames.com/community/api/documentation/image/f0d959e7-edb8-4671-a025-71b6f094e880)

> [!NOTE]
> The inverse of this process will work as well. You can instead set a **Unicast Endpoint** in the **UDP Messaging Project Setting** and set the **Static Endpoint in MotionBuilder**.
>
> ![static unicast endpoint](https://dev.epicgames.com/community/api/documentation/image/68ef91f6-3037-42dd-951d-6d7eb5f53cf1)

### Broadcast Satellites

Rather than a single MotionBuilder live link instance broadcasting to multiple Unreal Engine destinations at the same time, you can set up a single Unreal Engine receiver to re-broadcast the live link source to other machines. This can be useful if the live link source is located far away from all receivers, or has limited bandwidth.

![Unreal Engine rebroadcast live link signal](https://dev.epicgames.com/community/api/documentation/image/9f4546a9-4e27-439d-a08a-4e754bf178d7)

To enable this behavior, first select your live link **source** and **subject** in the **Live Link Connection Window** and enable **Rebroadcast Subject**.

![rebroadcast subject](https://dev.epicgames.com/community/api/documentation/image/7064f8a8-74b7-4417-ad2e-88ff0886de94)

> [!NOTE]
> The second checkbox associated with Rebroadcast Subject is used with Live Link Hub. You must select both checkboxes to enable Rebroadcast Subject.

Next, you will need to set a **Unicast Endpoint** in the **UDP Messaging Project Setting** on the machine that is performing the rebroadcast**.**

![rebroadcast unicast endpoint](https://dev.epicgames.com/community/api/documentation/image/af8741dd-23a7-4c51-95de-19cd5cfced4c)

Now when selecting Live Link sources from other machines, you can choose the re-broadcasted source from an Unreal Engine instance.

![rebroadcast live link](https://dev.epicgames.com/community/api/documentation/image/266506ec-94a9-493e-8027-591434e09161)

### Multicast

Multicast is an internet specification through which clients can participate in network communication. Multicast is represented using **Class D** addresses which are different from the standard class address space that you usually see in endpoint to endpoint communication. Multicast addresses range from 224.0.0.0 and to 239.255.255.255.

Clients can subscribe to the multicast group that tells the router, switch, or operating system that it is interested in multicast messages on that given IP. Unreal Engine uses multicast group **230.0.0.1** at port **6666**. On startup, Unreal Engine will transmit a signal to the network that it would like to join the 230.0.0.1:6666 multicast group. Any multicast message received with that specified IP and port will then be assigned to that Unreal Engine instance inbound socket for processing by the engine.

The purpose of the multicast address is to notify other Unreal Engine instances about the presence of other Unreal Engine instances on the network. This is done using a discovery message that is sent on the multicast socket. The discovery message will be received by the other instances and contained within that message is the specific IP or port that can be used to directly communicate with the Unreal Engine instance. Direct communication will then occur using this known endpoint (IP and port) and no further communication will occur over the multicast group. This is equivalent to manually adding the static endpoint. The multicast mechanism enables this automatically.

> [!NOTE]
> Typically most routers will not propagate multicast messages beyond the local area network (LAN) unless they are configured to do so. In most cases, you can only discover Unreal Engine instances on the same local area network.

Live Link is generally not aware of multicast communication when it is happening. All of this network communication occurs through the message bus and using UDP messaging. Live Link is made aware of the available endpoints through its interaction with the message bus and when sending its own discovery message over the message bus framework. All of the endpoints that have been discovered will be made available to Live Link as receivers and Live Link will send its discovery message to those receivers.

#### Change Multicast Range

If you want to change the multicast range group, it will need to be changed in both the **UDP Messaging Project Settings** and the **Live Link plugin Engine.ini** file.

You can locate **Multicast Endpoint** in the UDP Messaging Project Setting.

![multicast](https://dev.epicgames.com/community/api/documentation/image/12fe2659-53df-4c8c-9dfa-7014922c8138)
