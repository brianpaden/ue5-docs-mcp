# Set Up a Standing Camera for SteamVR

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/set-up-a-standing-camera-for-steamvr-in-unreal-engine

> Application Version: 5.8

Setting up the camera to work with a standing SteamVR experience.

![](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/03443176-b234-41de-98d4-55d1793153a0/vr_standing_experience.png)

One of the first things you will need to think about when starting to develop any Unreal Engine powered VR experience to be used with SteamVR is deciding whether the experience will be a seated one or a standing one. In the following How - To we will take a look at how to setup your UE projects VR camera for a standing SteamVR experience.

## Steps

Below you will find instructions setting up a Pawn to work with a standing SteamVR experience.

1. First, open up or create a new Pawn Blueprint and then go to the **Component** section of the **Viewport** tab. From there add the following two components with the following names, making sure that the VRCamera is a child of VRCameraRoot:

   | Component Name | Value |
   | --- | --- |
   | **Scene** | VRCameraRoot |
   | **Camera** | VRCamera |

   ![](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/322ac808-5b0e-4423-9c67-acb10a124477/ht_steamvr_camera_setup_00.png)
   > [!NOTE]
   >
   > No matter what VR HMD you are using, this is the Epic recommended way to set up a VR camera as it allows you to offset the position of the camera without having to move the actual camera.
2. Next, open up the Pawn Blueprint if not already open and in the **Event Graph** drag off the **Event Begin Play** node to show the Executable Actions list. In the list search for the **Set Tracking Origin** node and click on it to add it to the Event Graph.

   ![Image](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/83e2b374-beae-42c9-8202-41ec66f138be/ht_rift_camera_setup_09.png)

   Click for full image.
3. The Set Tracking Origin node has two options, **Floor Level** and **Eye Level**. For a standing experience, you will need to leave the **Origin** of the Set Tracking Origin node to the default of **Floor Level**.

   ![Image](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/e8605eeb-9063-4f5b-9093-7c592f21827e/ht_rift_camera_setup_10.png)

   Click for full image.
4. Drag the Pawn Blueprint from the Content Browser to a level, making sure that it is placed at 0,0,0 in the level.

   ![Image](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/67a61026-26bc-4f5d-9cf9-5e4b99c720ce/ht_rift_camera_setup_06.png)

   Click for full image.
5. Select the Pawn Blueprint that was placed in the level and in the **Details** panel under the **Pawn** setting, set the **Auto Possess Player** from **Disabled** to **Player 0**.

   ![Image](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/4ff71158-79f5-48e9-b946-b8d5c67228eb/ht_rift_camera_setup_07.png)

   Click for full image.

## End Result

Finally, go to the **Main Toolbar** and change the **Play Mode** to **VR Preview** and then press the **Play** button. When you put your HTC Vive HMD on and view the level while sitting down, you should see something similar to the following video:

[Video: 0\_y8j97lzh](https://dev.epicgames.com/community/api/cms/videos/0_y8j97lzh/embed.html)

## Project Downloads

Below you will find a link to where you can download the project that was used to create this example.

* [**SteamVR Standing VR Camera Example Project**](https://epicgames.box.com/s/8n6rtur0q01jrmgbdacog986tuzfx7js)
