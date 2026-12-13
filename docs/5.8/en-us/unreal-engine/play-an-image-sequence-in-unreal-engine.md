# Play an Image Sequence

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/play-an-image-sequence-in-unreal-engine

> Application Version: 5.8

Example of how you can use playback an Image Sequence with the Image Media Source asset.

The **Image Media Source** asset provides a way for you play back Image Sequences inside Unreal Engine 5 (UE5) as part of the Media Framework tools.
Image Media Source assets are similar to the [File Media Source](play-a-video-file-in-unreal-engine.md) in that you specify a path to your Image Sequence files so it can play them back instead of linking to a video.
Naming conventions are important and it's recommended that you follow a sequentially based system for your images; for example, *Image\_01*, *Image\_02*, *Image\_03,* ensuring that they play back correctly in order.

In this how-to, we apply and use the Image Media Source to play an Image Sequence on a Static Mesh inside the Level.

![Image](https://dev.epicgames.com/community/api/documentation/image/d4b30921-67b5-4e3b-8a1c-8b6e491d5f75)

> [!NOTE]
> The **Electra Media Player** does not currently support Image Sequence playback.

> [!TIP]
> This tutorial covers manual workflows for image sequences. As of 5.1, you can also use the [Media Plate Actor](working-with-media/integrating-media/media-plate\), which offers drag'n'drop addition of media sources and optimized streaming for pre-built meshes.

## Steps

> [!NOTE]
> For this how-to we are using the **Blueprint Third Person Template** project with **Starter Content** enabled.
> You will also need an Image Sequence or if you do not have one, you can right-click and download the [Sample Image Sequence](https://d1iv7db44yhgxn.cloudfront.net/documentation/attachments/f4bfc412-9184-4118-82ef-a2c632eb6b95/ue5_images.zip) used with this tutorial.

1. In the **Content Browser** expand the **Sources Panel**, then under **Content**, create a new folder called **Movies**. ![New Folder Movies](https://dev.epicgames.com/community/api/documentation/image/687b16da-134c-45ed-af73-6cbea2ee1a8c)
2. Right-click on the **Movies** folder, then select **Show in Explorer**. ![Show in Explorer](https://dev.epicgames.com/community/api/documentation/image/4e8ae90c-db86-4e02-bc73-8a0027a83d6e) > [!NOTE] > While not required, in order to package and deploy your media with your project correctly it is recommended you place it inside **Content/Movies** folder.
3. Place the images from your Image Sequence inside the **Content/Movies** folder. ![Images inside Movies Folder](https://dev.epicgames.com/community/api/documentation/image/8cdff268-de45-424e-8a3a-9b8b2e9dccc2) In the image above, we have created a new folder within **Content/Movies** called **UE5\_Images** and within it, placed our JPG images. We also created another folder called **lowres** that contains lower resolution versions of the images in our sequence. The Media Framework tools provide a way for you to work with (typically) lower resolution versions of your images through media source proxies during development. This is more efficient and will help minimize any performance issues when working with larger image sequences and file sizes.
4. Return to the **Editor** and click the **Don't Import** button on the **Auto-Import** dialog window inside your Unreal Engine 5 project. ![Click Don't Import Button](https://dev.epicgames.com/community/api/documentation/image/55bbe558-ac69-42c4-87d2-50ef49d33550) There is no need to import the images into the project as we can point to where they are located within our project's directory.
5. Right-click in your **Content/Movies** folder and under **Media**, select **Img Media Source** and call it **MyImageSequence**. ![Img Media Source](https://dev.epicgames.com/community/api/documentation/image/8606953c-c6ac-449b-8288-54675fa28766)
6. Inside the new **MyImageSequence** asset, click the **...** button next to **Sequence Path** and point it to the first image in your image sequence. ![Sequence Path Button](https://dev.epicgames.com/community/api/documentation/image/f06f418d-cdac-443a-af82-b3d13e178161)
7. Click the **Advanced Options** rollout button to expand the **Sequence** options and under **Proxy Override**, enter **lowres**. ![Proxy Override](https://dev.epicgames.com/community/api/documentation/image/9cd62db6-db42-4674-9bd5-f81b0f55afab) Here we are pointing to a folder called **lowres** containing our lower resolution images that we will use for development. Working with the lower resolution image files will reduce the memory requirements and provide a more optimized experience than working with the full resolution files. > [!WARNING] > The Proxy Override path must point to a folder of the same name, in the same directory structure as your full resolution images in order to locate it.
8. Right-click in the **Content/Movies** folder and under **Media**, select **Media Player**. ![Media Player](https://dev.epicgames.com/community/api/documentation/image/f193b6cb-b533-4418-a29a-a8a617040282) The Media Player asset is what we will use to play back our image sequence we have created.
9. In the **Create Media Player** window, enable the **Video output Media Texture asset** option, then click the **OK** button. ![Video Output Media Texture Asset](https://dev.epicgames.com/community/api/documentation/image/36287df4-10ab-4b84-904b-e1451011ba6e) This will create and automatically assign a **Media Texture** asset that is associated with this Media Player that will be used for playing our image sequence.
10. Name the **Media Player** asset **MyPlayer** (which will automatically name the Media Texture) and double-click to open it. ![My Player Asset](https://dev.epicgames.com/community/api/documentation/image/24b486a2-5fb2-4fe6-85e5-f9d0965beb27)
11. Inside the **Media Editor**, in the **Details** panel, enable the **Loop** option. ![Enable Loop Option](https://dev.epicgames.com/community/api/documentation/image/7c667fd8-1a82-4f24-a4e8-2cb91068672e) Enabling this option will cause the Media Player to continually loop (playback) our image sequence.
12. Double-click on the **MyImageSequence** asset to start playing the image sequence. ![Start Playing the Image Sequence](https://dev.epicgames.com/community/api/documentation/image/944bf49f-f603-403b-95b3-efa5d1ace1e4) Your image sequence will start to play inside the Media Editor and if you click on the **Info** tab, you will see information about the image sequence that is playing. In our example, we can see that the **Dimension** for our image sequence is **640 x 360** as we are currently set to use our **lowres** images.
13. In the **Content Browser**, open the **MyImageSequence** asset and clear out the **Proxy Override** section. ![Clear Out the Proxy Override Section](https://dev.epicgames.com/community/api/documentation/image/ba78ccdf-0d92-4d3c-9bdc-c3fdc7b3fee6) This enables us to switch to our full resolution images, where if we open the Media Player asset and play our image sequence again, the **Dimension** values are different. ![Full Resolution Images](https://dev.epicgames.com/community/api/documentation/image/8fe9573f-1dfb-4d79-bf03-74b728b2b9c4) > [!NOTE] > The **Image Cache** progress bar at the bottom of the Player window reflects the amount of content cached in memory (green means fully ready and loaded, yellow is currently being loaded, gray means it's being scheduled for loading). > Based on your system hardware, the amount of caching and colors displayed may vary. See the Image Media section of the [Media Framework Overview](media-framework-overview-for-unreal-engine.md) for more information.
14. From the Main Editor, in the **Place Actors** panel in the **Shapes** tab, drag a **Plane** into the Level and resize and position as desired. ![Plane Actor](https://dev.epicgames.com/community/api/documentation/image/55b472b6-5b79-47fc-a2e2-90018cf6d120) You can use the [Transform Tools](understanding-the-basics/actors/transforming-actors) to move, rotate or scale the plane as you would like.
15. From the **Content Browser**, drag the **MyPlayer\_Video** Media Texture asset on top of the **Plane** in the Level. ![Add My Player Video Media Texture Asset](https://dev.epicgames.com/community/api/documentation/image/1e0eb6a4-ac9e-4c30-afe7-624efb1cce64) This will automatically create and apply a **Material** using the Media Texture to the Plane in the Level, which our image sequence will play back on.
16. From the Main Toolbar, click the **Blueprints** button then select **Open Level Blueprint**. ![Open Level Blueprint](https://dev.epicgames.com/community/api/documentation/image/619ad6b5-c818-47dd-8874-91fbf0482c20) Before we can start testing, we will use [Blueprint](blueprints-visual-scripting-in-unreal-engine.md) to tell our Media Player to open our Image Media Source asset at the start of gameplay so it can start playing.
17. In the **MyBlueprint** panel, create a variable called **MediaPlayer** of the **Media Player Reference** type and assign **MyPlayer** as the **Media Player**. ![Variable Media Player](https://dev.epicgames.com/community/api/documentation/image/50a36baf-7097-4efc-983a-308d9e332812) > [!NOTE] > You may need to click **Compile** after creating your variable in order to assign the **Default Value** for the **Media Player**.
18. Hold **Ctrl** and drag the **MediaPlayer** variable into the graph, then right-click and create an **Event Begin Play** node. ![Drag the Media Player](https://dev.epicgames.com/community/api/documentation/image/d75640cc-287d-4691-9c46-4fa1bfbb11bb)
19. Drag off the **Media Player** variable and use the **Open Source** node and set **Media Source** to **MyImageSequence** and connect as shown. ![Set Media Source](https://dev.epicgames.com/community/api/documentation/image/af358136-377b-4d66-b837-2bb4c99df2b1)
20. **Compile** and **Save**, then from the Main Editor click the **Play** button to play inside the editor.

## End Result

After playing in the editor, the image sequence will start to play on the Static Mesh in the Level and loop thereafter.

[Video: 1_17bbk6iz](https://dev.epicgames.com/community/api/cms/videos/1_17bbk6iz/embed.html)

This example used JPG files, however, you can use any image files that are of the [supported file type](working-with-media/integrating-media/MediaFramework/TechReference) within an Image Media Source.
