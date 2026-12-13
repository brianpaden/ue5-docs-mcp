# Setting Up a New AR Project

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-a-new-ar-project-in-unreal-engine

> Application Version: 5.8

Learn how to set up a new AR project from a blank template.

This guide shows how to create a new empty project in Unreal Engine and add the necessary Blueprints and configurations to turn it into an AR experience.

> [!TIP]
> If you want to start with an AR project that is set up already, see the following AR templates:
>
> - [Handheld AR Template for iOS and Android](handheld-ar-template-quickstart-in-unreal-engine.md)

Follow these steps to create a new Unreal Engine project and level with minimal rendering features enabled. Blank projects open with the default level, which includes a Sky Sphere and Atmosphere Fog objects. These objects will persistently overlay everything in AR, so it's useful to start with an empty level when creating an AR experience to control what will be displayed.

1. Launch **Unreal Engine** from the [Epic Games Launcher](https://www.epicgames.com/store/en-US/download).
2. In the **Unreal Project Browser** window, choose **Games**. ![Choose Games in the Unreal Project Browser](https://dev.epicgames.com/community/api/documentation/image/83e807f2-0c19-42a3-a61e-2456bd482265)
3. Select the **Blank Template**. ![Select the Blank Template](https://dev.epicgames.com/community/api/documentation/image/bb52a5fa-52fe-47b4-a7df-109f9f2f5319)
4. For the **Project Defaults**, choose the following: Blueprint Scalable Raytracing Disabled Mobile No Start Content ![Choose Project Defaults](https://dev.epicgames.com/community/api/documentation/image/84a522f4-ef6e-4a71-bac7-81024c1460f2)
5. In the main menu, select **Edit > Plugins**, and in the **Plugins** windows, search for and enable the **AR Utilities** plugin. Click **Restart Now**, and wait for Unreal Engine to restart. ![Enable the AR Utilities plugin](https://dev.epicgames.com/community/api/documentation/image/99c588d5-3578-450c-9b5c-e426afa00495)
6. From the Editor, choose **File > New Level…** and choose **Empty Level**. Make sure to name and save your level. In this example, the level is named **Main**. ![Select Empty Level](https://dev.epicgames.com/community/api/documentation/image/091fde28-c4aa-49c0-acca-527e07961a06)
7. In the main navigation, choose **Edit > Project Settings.**
8. In the Project Settings window, select **Maps & Modes** under the **Project** section. Set the **Editor Startup Map** and the **Game Default Map** to the new level **Main.** ![Project Settings Maps & Modes](https://dev.epicgames.com/community/api/documentation/image/8821a552-61dc-4321-a59f-35de1accf970)

## Adding a Pawn and Game Mode

In Unreal Engine, a [pawn](pawn-in-unreal-engine.md) is the physical representation of the user and defines how the user interacts with the world. The [Game Mode](game-mode-and-game-state-in-unreal-engine.md)
object defines the rules of the experience, such as which pawn object
to use. In order to build a new AR project, you need to set up the pawn
so you can interact with the environment when you run your app.

Follow the steps below to create a Pawn and Game Mode for your AR project.

1. Right-click in the **Content Drawer** and choose **Blueprint Class** from the list. In the **Pick Parent Class** window, select **Pawn**. Name the asset **ARPawn**. ![Select Blueprint Class](https://dev.epicgames.com/community/api/documentation/image/b05a9fc0-4dc7-491f-ac53-f6a3f85f592b) ![Pick Actor as parent class](https://dev.epicgames.com/community/api/documentation/image/fcee4131-246d-49e3-a51d-33b960c9bd34)
2. Double-click the **ARPawn** object in the **Content Drawer** to open it in the **Blueprint Editor**. In the Blueprint Editor, choose **Add Component** and search for **Camera**. ![Add a Camera component](https://dev.epicgames.com/community/api/documentation/image/91a42cac-794f-4bd7-acac-60a778c2c020)
3. Make sure the **Camera** component's parent is **DefaultSceneRoot**. ![Make sure DefaultSceneRoot is the Camera component's parent](https://dev.epicgames.com/community/api/documentation/image/2c5e796a-12d1-4457-9c93-94e7c1ee7dec)
4. Right-click in the **Content Drawer** and choose **Blueprint Class** from the list. In the **Pick Parent Class** window, select **Game Mode Base**. Name the asset **ARGameMode**. ![Select Game Mode Base as the parent class](https://dev.epicgames.com/community/api/documentation/image/dae2f1eb-3148-45e1-b07d-0ea2fcd5625e)
5. Double-click **ARGameMode** to edit the settings. Set **Default Pawn Class** to **ARPawn**. ![Set Default Pawn Class to ARPawn](https://dev.epicgames.com/community/api/documentation/image/317608ef-7b48-42c2-9de5-ddda27f7e3b9)
6. In the main navigation, choose **Edit > Project Settings** to open the **Project Settings** window.
7. In the **Project Settings** window under the **Project** section on the left, select **Maps & Modes**. Set **Default GameMode** to **ARGameMode.** Set **Default Pawn Class** to **ARPawn**. ![Set the Default Game Mode and the Default Pawn Class](https://dev.epicgames.com/community/api/documentation/image/c8ab19d9-1429-4afe-92e2-1df58963bbb9)

## Creating an AR Session

The function **Start AR Session** requires an ARSessionConfig object, which defines all the AR-specific capabilities for the project. See [UARSessionConfig](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/AugmentedReality/UARSessionConfig?application_version=5.6) for more information on what each setting is.

Follow the steps below to add the AR session logic to your project.

1. Right-click in the **Content Drawer**. Choose **Miscellaneous > Data Asset** to open the **Pick Data Asset Class** window. ![Select Data Asset](https://dev.epicgames.com/community/api/documentation/image/913ebc0e-8ee1-412e-ac5d-820e9f3a2a07)
2. In the **Pick Data Asset Class** window, choose **ARSessionConfig**. Name the data asset **ARSessionConfig**. Open the asset and select **Save** to confirm the default AR options. ![Pick ARSessionConfig as the data asset instance](https://dev.epicgames.com/community/api/documentation/image/a6c808a1-11fc-47f6-bfb8-8deb48af2b0e)
3. Double-click the **ARPawn** asset to open it in the **Blueprint Editor**. Add the function **Set Tracking Origin**. Set the **Origin** value to **Floor Level**. ![Set Tracking Origin node value set to Floor Level](https://dev.epicgames.com/community/api/documentation/image/4d9317b5-29ce-412d-b4bf-bfb556b6bc0f)
4. Add the function **Start AR Session**. Set **Session Config** asset to **ARSessionConfig**. ![Start AR Session node value set to ARSessionConfig](https://dev.epicgames.com/community/api/documentation/image/f05c6d99-fb53-4806-9309-9878cb4d9c01)
5. Add the function **Stop AR Session**. ![Add Stop AR Session node](https://dev.epicgames.com/community/api/documentation/image/b44da395-3e0f-449d-a8a8-0957be498fb8)

When you launch your project on your device, you will now be able to
navigate your AR environment. See the documentation for your AR platform
for detailed steps on how to launch your Unreal Engine project on your device.

## On Your Own

In this guide, you learned how to create a new AR project, and add the necessary Blueprints to get started building an AR app.
