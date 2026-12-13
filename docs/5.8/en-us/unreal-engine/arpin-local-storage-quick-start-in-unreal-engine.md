# ARPin Local Storage Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/arpin-local-storage-quick-start-in-unreal-engine

> Application Version: 5.8

Learn how to set a fixed real-world location in AR to which you can attach virtual content within Unreal Engine

> [!NOTE]
> This page was written for an earlier version of Unreal Engine and may contain discrepancies with the current version of UE.

This Quick Start guide will walk you through how to set a fixed real-world location in AR to which you can attach virtual content in Unreal Engine. In this example, we will use the HoloLens as our platform.

By following this guide, you will know how to:

- Save ARPins locally on device.
- Delete local ARPins.
- Load local ARPins.

> [!TIP]
> Before getting started, make sure your project is set up for AR. See [Setting Up a New AR Project](sharing-and-releasing-projects/xr-development/getting-started-with-xr-development/creating-a-new-ar-project) before continuing.

> [!NOTE]
> ARPin Local Storage only works with certain platforms. As of 5.1, the Windows Mixed Reality plugin and some OpenXR extension plugins, such as the Microsoft OpenXR plugin, are supported. See [ARPin](sharing-and-releasing-projects/xr-development/sharing-xr-experiences/arpins) documentation for more information on platform support.

## Step 1 - Adding and Saving ARPins

Follow these steps to spawn a virtual object in 3D space and save its data with ARPin. First, you need to set up the **SpawnActor Function** and then connect it to a **Pin Component** to pin the object to a specific location.

This guide uses the location of the user's hand provided by the HoloLens platform as the spawn locationTo be able to access the Motion Controller information on HoloLens, follow these steps:

1. Add the component **Motion Controller** to ARPawn in the Blueprint Editor. ![Add motion controller component](https://dev.epicgames.com/community/api/documentation/image/45bd9638-9bc6-4db7-b438-5d5be15eb6ba)
2. In the Details panel, set the **Motion Source** to the **Right** hand in order to match the hand that's placing the pins. ![Motion controller details](https://dev.epicgames.com/community/api/documentation/image/ec975442-8cb7-4e48-b75a-a1b9f1684b0c)

### Setting Up the Spawn Actor Function

Follow these steps to set up the Spawn Actor function. This section uses a custom [Blueprint Actor](blueprint-class-assets-in-unreal-engine.md) called **Pin Object** for the virtual content.

1. Double-click the project's [Pawn](pawn-in-unreal-engine.md) to open it in the **Blueprint Editor**.
2. Add the following functions by right-clicking in the **Event Graph** tab of the Blueprint Editor and searching for the names: Is ARPin Local Store Supported Is ARPin Local Store Ready ![searching for AR Pin nodes](https://dev.epicgames.com/community/api/documentation/image/7c95725c-7da1-4d4a-b7b3-505f9f6f3883) *Click image to expand.*
3. Use the boolean return values from the two functions as input to an **AND** logic node. Connect the result of the AND node to a **Branch** node. This setup makes sure both scenarios are true before executing any ARPin functions. ![Adding boolean and branch to blueprint](https://dev.epicgames.com/community/api/documentation/image/f08b0f95-d4a0-4d05-a209-3aeb41d77fc3)
4. From the Branch node, add the **SpawnActor from Class** function. Then, set the node's **Class** parameter to **Pin Object**.
5. Add a **Make Transform** function to specify the local transform where the object will be spawned relative to the spawn position. Keep the default values for the local space because the world transform will be specified later. ![Adding make transform function](https://dev.epicgames.com/community/api/documentation/image/d62467f1-8929-45dc-a052-08ef8e054a2a) *Click image to expand.* > [!TIP] > For details on how to add input actions to your project, see [Input](making-interactive-experiences/Input) for general input actions.

### Adding the Pin Component

Follow these steps to pin the object that was spawned in the previous section. The **SpawnActor from Class** function returns an **Object**. However, the **Pin Component** function expects a **Scene Component**. In order to pin the object, grab the object's RootComponent, which is a Scene Component that defines the object's transformation.

1. Add the function **Pin Component**.
2. Drag the **Return Value** pin from the SpawnActor node and select **Get Root Component**. ![Adding get root component](https://dev.epicgames.com/community/api/documentation/image/26876a00-8777-42ac-9dea-23a9690d5f95) *Click image to expand.*
3. Right-click in the Event Graph and search for the variable that holds the location where you want to pin the object. In order to spawn where your hand is on HoloLens, search for **Get Motion Controller**. Add it to the graph.
4. Pass the variable in as a **Target** to the function **GetWorldTransform**. Then, pass the **Return Value** of the function to the **Pin to World Transform** input of the **Pin Component** node. The world transform defines the world space location the component pins to. ![Adding world transform and pin componenets to blueprint](https://dev.epicgames.com/community/api/documentation/image/cbe003ef-5493-4357-8c98-d622eaf10ba8) *Click image to expand.*
5. Add the function **Save ARPin to Local Store** and pass the **ARPin Object Reference**, which is returned by **Pin Component** to the **In Pin** input for the Save ARPin to Local Store node. Make sure each pin has a unique save name. Then, convert the world transform to a **String** to set the save name. ![Adding save AR pin to local store function](https://dev.epicgames.com/community/api/documentation/image/f7193ce9-b2ff-4ede-9655-eaae05ff801f) *Click image to expand.*
6. Run the app on your AR device. When you perform the Select (R) action, the pin object appears and the ARPin Local Store adds an entry for the ARPin. [Video: V_il47By](https://dev.epicgames.com/community/api/cms/videos/V_il47By/embed.html)

> [!TIP]
> For HoloLens, you can view all the pins that are saved locally in the Windows Developer Portal.

## Step 2 - Removing ARPins

Follow the steps below to remove ARPins from the local storage and destroy the virtual content associated with them.

1. Call **Get All Pins** and add a **For Each Loop** node to iterate through the returned array of ARPins. ![Add a for each loop node to blueprint](https://dev.epicgames.com/community/api/documentation/image/27146704-bb29-4b7c-87ef-ee5a8d365b12) *Click image to expand.*
2. Add the function **Remove Pin** to stop updating the pinned component. ![Add remove pin function](https://dev.epicgames.com/community/api/documentation/image/bda623f9-35f2-4c42-a80a-fa94cf9dd193) *Click image to expand.*
3. Add the function **Destroy Actor** to remove the virtual pin object. Call **Get Pinned Component** and **Get Owner** to get the Actor from the ARPin and its pinned Scene Component. ![Adding destroy actor](https://dev.epicgames.com/community/api/documentation/image/e0900c9b-2818-4f98-8055-4f30a31b5c73) *Click image to expand.*
4. Add the function **Remove All ARPins from Local Store** to remove all the saved pins from the local store after iterating through all the ARPins and destroying their pinned components. ![Adding remove all AR pins from local store function](https://dev.epicgames.com/community/api/documentation/image/72458d87-8cfc-4b87-93a0-547acde8e06e) *Click image to expand.*
5. Run the app on your AR device. When you perform the **Select (L)** action, the pin object disappears and the ARPin Local Store removes the entry for the ARPin. [Video: V_BUe2Fh](https://dev.epicgames.com/community/api/cms/videos/V_BUe2Fh/embed.html)

## Step 3 - Loading ARPins

Follow these steps to load all ARPins saved on the device in a previous session of the app and spawn the virtual content again for the ARPins.

1. Call **Load ARPins from Local Store** to access all the ARPins that are saved locally on device. ![Add local AR pins from local store node](https://dev.epicgames.com/community/api/documentation/image/15947455-04f7-4d2f-8431-77961b793646) *Click image to expand.*
2. **Load ARPins from Local Store** returns a map of ARPin names. In order to iterate through the items in the map, convert the map to an array by using the **Values** function. To access every item in the array, add a **For Each Loop** node. ![Adding for each loop node](https://dev.epicgames.com/community/api/documentation/image/5eb5f171-72e7-43b2-921a-a8dd81965605) *Click image to expand.*
3. In the loop body, call **SpawnActor from Class** with a default **Make Transform** function. Use the default values for the transform unless you want to offset the object from where it's going to be spawned. ![Adding spawn actor from class node](https://dev.epicgames.com/community/api/documentation/image/6e69647a-cf76-4bad-a8f5-d54cd8f78d2b) *Click image to expand.*
4. Convert the returned object to a **Scene Component** with **Get Root Component** and pass to **Pin Component to ARPin**. ![Adding pin component to AR pin](https://dev.epicgames.com/community/api/documentation/image/c5af3be4-31d1-4eda-bde8-c4f74702d9f6) *Click image to expand.*
5. Run the app on your AR device and create a few ARPins. Restart the app and see all the pins you created previously appear in the same place when the app starts. *To differentiate the loaded pins from newly created pins, a different material for the object was used.*

## Step 4 - On Your Own

In this guide, you created ARPins that are stored locally on the device. To create pins that are stored using a cloud computing service such as [Azure](https://azure.microsoft.com/en-us/) and can be shared between multiple devices and platforms, see Microsoft's documentation for [Azure Spatial Anchors in Unreal Engine](https://docs.microsoft.com/en-us/windows/mixed-reality/develop/unreal/unreal-azure-spatial-anchors).
