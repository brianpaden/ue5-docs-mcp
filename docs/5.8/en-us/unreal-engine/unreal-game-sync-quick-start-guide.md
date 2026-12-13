# UGS Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-game-sync-quick-start-guide

> Application Version: 5.8

Learn how to get started using UnrealGameSync.

![Image](https://dev.epicgames.com/community/api/documentation/image/184213e5-cce8-4cf2-a456-70cc73d526a6)

The goal of this guide is to show you the primary workflow of syncing your **Unreal Project** (`.uproject`) using **UnrealGameSync (UGS)**. After working through this tutorial, you will know how to open an Unreal Project with UGS, and how to sync from the **Project Overview** and **Changelist Areas** of the application's main menu.

> [!NOTE]
> **Required Setup:** The following steps assume that your team has distributed and set up UGS on your machine or machines.

## 1 - Opening a Local File

The following steps show you how to open a local Unreal Project file with UGS.

1. To open a `.uproject` on your local drive, click the **Open project...** link. ![Unreal Game Sync start page](https://dev.epicgames.com/community/api/documentation/image/933abc4f-9474-4bd9-9988-a0b1e547a6f7)
2. When the **Open Project** window opens, UGS enables the **Local File** radio button by default. To select a local file, click the **Browse...** button. ![Open Project window](https://dev.epicgames.com/community/api/documentation/image/5dace18f-ce2a-4179-bfcc-1d98c473981d)
3. Navigate to and select the `.uproject` file before clicking **Open**. ![Open File Browser](https://dev.epicgames.com/community/api/documentation/image/7a351540-60ba-4c04-b067-32640d48cf7f) > [!NOTE] > We are using the [Lyra Sample Game](samples-and-tutorials\sample-games\lyra-game-sample) as an example Unreal Project.
4. To open the Unreal Project with UGS, click the **Ok** button. ![Open Project window with local file selected](https://dev.epicgames.com/community/api/documentation/image/fbf8428e-e2da-41f5-bbf7-e4029979218d)

## 2 - Opening a Workspace File

The following steps show you how to open a workspace Unreal Project file with UGS.

1. To open a `.uproject` file on your local drive, click the **Open project...** link. ![Unreal Game Sync start page](https://dev.epicgames.com/community/api/documentation/image/77984ea3-357e-4acc-9afa-deb022f6ce0c)
2. When the **Open Project** window opens, UGS selects the **Local File** radio button by default. Select the **Workspace** radio button to get started. ![Open Project window](https://dev.epicgames.com/community/api/documentation/image/57979e8c-3aa1-4ff5-b1f6-e2fabad925c5)
3. The first field that needs to be populated is the Workspace's name. If you already have a Workspace to point UGS to, click the **Browse...** button next to the **Name:** field. ![Open Project window with Workspace selected](https://dev.epicgames.com/community/api/documentation/image/59297f54-768a-409d-b1ed-77414ee4e7de) > [!NOTE] > If you need to create a new Workspace, click the **New...** button to set up a New Workspace. > > ![New Workspace Setup](https://dev.epicgames.com/community/api/documentation/image/3281a580-279e-4e3f-9b4a-c3ec36e0aa23)
4. When the **Select Workspace** menu opens, it will show you a list of Workspaces that you can choose from. Go ahead and select a **Workspace (1)** and click the **Ok** button **(2)**. ![Select Workspace](https://dev.epicgames.com/community/api/documentation/image/7ba75859-c6b9-489b-b818-ccc0a4b7e5b8)
5. Now, click the **Browse...** button next to the **Path:** field. ![Open Project window with Workspace field populated](https://dev.epicgames.com/community/api/documentation/image/aa66bd97-28b5-463a-aa36-2a1e94be71a4)
6. With the **Select Project** menu open, expand the Workspace tree, select the `.uproject` file **(1)**, and click the **Ok** button **(2)**. ![Select Project menu](https://dev.epicgames.com/community/api/documentation/image/d952a6fd-ebbf-47f9-bf44-7c2ed8a95dff) > [!NOTE] > We are using the [Lyra Sample Game](samples-and-tutorials\sample-games\lyra-game-sample) as an example Unreal Project.
7. Now that you have specified the **Workspace Name** and **Path**, you are ready to open the Unreal Project with UGS by clicking the **Ok** button. ![Open Project window with both Workspace Name and Path selected](https://dev.epicgames.com/community/api/documentation/image/2df715c4-4890-4972-829e-269ffd54b10f)

## 3 - Syncing from the Changelist Area

Now that you have opened a project with UGS, you will want to perform a common task with UGS, syncing from the **Changelist Area**.

> [!NOTE]
> Make sure that you have logged into **Perforce** before proceeding with the following steps.

1. Now that you have opened your project with UGS, locate the **Changelist Area** in the **Main Menu**. ![Unreal Game Sync project tab](https://dev.epicgames.com/community/api/documentation/image/89e19bdb-abcf-4c28-9f54-451a408e5491)
2. Locate the change that you are using, it will have an **arrow icon** next to it. ![Project tab with current change indicated by arrow icon](https://dev.epicgames.com/community/api/documentation/image/32da4ec3-526d-4b86-9cac-db1f227c051e)
3. To update to another change that was committed to the project's stream, double click on the other change while inside of the **Changelist Area**. ![Project tab with another change selected](https://dev.epicgames.com/community/api/documentation/image/5c851358-2204-4dff-94ef-6c99711db5cd)

When the sync finishes, UGS updates the **Output Log (3)**, the **Changelist Area (2)**, and the **Project Overview Area (1)**, which is where you will sync your project from in the next step.

![Project tab with new sync finished](https://dev.epicgames.com/community/api/documentation/image/f4ce5e2d-6a2c-440d-95f2-9614be4d4c0e)

## 4 - Syncing from the Project Overview Area

Now that you have performed a sync from the **Changelist Area**, having already opened the project with UGS, you will want to perform another common task with UGS, syncing from the **Project Overview Area**.

1. First, locate the **Project Overview Area** in the **Main Menu**. ![Project tab with Project Overview Area highlighted](https://dev.epicgames.com/community/api/documentation/image/c1c176ee-53a2-4b4d-b595-76f37279eb30)
2. Click the **down arrow** button next to the **Sync Now - To...** button link to open the shortcut menu. ![Project tab with Sync Now - To... button highlighted](https://dev.epicgames.com/community/api/documentation/image/880b7b42-ab33-4b85-99ef-83a6f1772490)
3. Now, select the **Latest Change** option. ![Project tab with Latest Change selected](https://dev.epicgames.com/community/api/documentation/image/490c1af6-8e78-40ce-bf93-95771ddcb536) > [!NOTE] > To learn more about navigating the interface, options, and menus built into UGS, check out the [UGS Reference](unreal-game-sync-reference-guide-for-unreal-engine.md) Guide.

At the end of the sync, UGS will notify you that you have successfully updated to the latest **Change**.

![Image](https://dev.epicgames.com/community/api/documentation/image/1cf185b3-ff96-44e4-a948-b1abc5ac3c3d)

You have now reached the end of this guide, where you learned how to open a project and how to sync it from the **Changelist** and **Project Overview Areas** of the user interface. If you want to continue learning more about UGS on your own, including how to deploy a binary version of your project or how to navigate the interface with all of its menus and options, check out the next section of this guide.

## 5 - On Your Own!

Now that you have opened your project, having performed a couple of common sync methods with UGS, try the following:

- Enable the **Build** and **Run** check boxes, which are found at the bottom of the UGS main menu to sync, build, and run your Unreal Engine project. ![Unreal Editor opened after selecting Build and Run](https://dev.epicgames.com/community/api/documentation/image/768f09e9-2bf7-495c-8dfd-35a62dc9265f)
- If you are a developer looking to make use of the precompiled binaries feature for Creators who do not need to compile from source, read through the [UGS Reference](unreal-game-sync-reference-guide-for-unreal-engine.md) guide for more information on how to set up your build system to periodically submit a zip file containing Editor binaries to Perforce, enabling UGS to extract it to your creative's workspace.
