# Quixel Bridge Plugin for Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/quixel-bridge-plugin-for-unreal-engine

> Application Version: 5.8

Quixel Bridge lets you access the Megascans library to bring environments, materials, and MetaHumans into Unreal Engine.

## Overview

**Quixel Bridge** plugin for **Unreal Engine** gives you full featured access to the **Megascans** library within the Level Editor. You can browse collections, search for specific assets, and add assets to your Unreal Engine projects.

> [!WARNING]
> All of the content accessible through Quixel Bridge is now available from [Fab](https://www.fab.com/), including the Fab tab in the Epic Games Launcher, and through the [Fab window in UE](fab-window-in-unreal-engine.md).
>
> All of the functionality of the Quixel Bridge plugin will remain until the application is taken offline, and you retain the rights to any content you have acquired through Quixel. For more information,
> see the Quixel section of the [Purchasing and Downloading Assets in Fab](https://dev.epicgames.com/documentation/fab/purchasing-and-downloading-assets-in-fab) page.

## Get Bridge for Unreal Engine

Bridge for Unreal Engine is a plugin included with your installation of Unreal Engine 5. To ensure that your Quixel Bridge plugin is enabled, select **Edit > Plugins**. Type **bridge** into the search bar and click the checkbox to enable the plugin.

![Enable the Quixel Bridge Plugin](https://dev.epicgames.com/community/api/documentation/image/a1661aa7-1d1a-47c8-829a-adb8f1fbc81f)

_Click image for full size._

If you don't see the Quixel Bridge plugin here, then you may need to install it from the **Epic Games Launcher**. Open the Epic Games Launcher, click **Library**, then scroll down to the section called **Vault**. Type **Bridge** into the search bar. Select **Install to Engine**. When you relaunch the engine, you should be able to enable the plugin as described above.

![Install the Quixel Bridge Plugin from the Epic Games Launcher](https://dev.epicgames.com/community/api/documentation/image/a60b096e-546b-4edc-98e3-6f1c71e22ff6)

_Click image for full size._

## Launching Bridge in Unreal Engine

Quixel Bridge can be accessed from a number places inside the editor:

1. Click the **Content** dropdown in the toolbar and select **Quixel Bridge**. ![Access Quixel Bridge from the Content Menu](https://dev.epicgames.com/community/api/documentation/image/2676c2e7-2040-4e07-88ff-84ca51511b5c)
2. From the top menu, select **Window > Quixel Bridge**. ![Access Quixel Bridge from the Window menu](https://dev.epicgames.com/community/api/documentation/image/c9dbdfaf-5990-45d0-899f-bc8814e67762)
3. From the **Content Drawer**, right-click and select **Add Quixel Content**.

![Access Quixel Bridge from the Content Drawer](https://dev.epicgames.com/community/api/documentation/image/29463b56-2363-4ad1-855d-9935369870da)

_Click image for full size._

If you can't find Quixel Bridge as directed above, select **Edit > Plugins**. Type **Bridge** in the search bar, and click the checkbox to enable the plugin.

> [!NOTE]
> You may be prompted to restart Unreal Engine for the changes to take effect.

![Enable the Quixel Bridge Plugin](https://dev.epicgames.com/community/api/documentation/image/4831a957-5418-44d9-b52c-75fb1f855ee5)

_Click image for full size._

## Updating Bridge

When you launch Unreal Engine, and open the Bridge tab, you may see a message indicating that Bridge is out of date.

![Notification that Quixel Bridge is Out of Date](https://dev.epicgames.com/community/api/documentation/image/3ab413d2-83bf-473c-95cc-5c4fac6e493d)

_Click image for full size._

To update Bridge, close Unreal Engine and return to the Epic Games Launcher. In the **Unreal Engine > Library** tab, locate the version of Unreal Engine that you have installed. Underneath it, you will see **Installed Plugins**. If a new version of an installed plugin is available, you will see an exclamation mark.

![Engine Version Installed Plugins](https://dev.epicgames.com/community/api/documentation/image/834ab387-7e42-4c13-963d-4492e1dbc8d3)

Click **Installed Plugins**. From the pop-up window, next to **Quixel Bridge** click **Update**.

![Update the Quixel Bridge Plugin](https://dev.epicgames.com/community/api/documentation/image/73ea02c7-5a02-4ac0-8faa-e93cf4c29130)

You can now relaunch Unreal Engine.

## Sign up or Log in to Bridge for Unreal Engine

Bridge for Unreal Engine works with your Epic Games account and currently supports the **Unreal Unlimited** plan.

To log in, click the user icon in the top right corner of the Quixel Bridge panel and select **Sign In**.

![User Sign In](https://dev.epicgames.com/community/api/documentation/image/428b5488-fcb4-46d4-96c1-13a0c887d33f)

_Click image for full size._

You can log in using your existing Epic Games account, or sign up for a new account. To get free, unlimited access to the Megascans library, make sure you're on the Unreal Unlimited plan.

### What is the Unreal Unlimited plan?

Megascans is completely free for all users of Unreal Engine. If you have an Unreal Engine license, sign in with your Epic Games account and go to [quixel.com/pricing](https://quixel.com/pricing) to get unlimited access to the Megascans library. You will also have unlimited downloads within Bridge and Mixer.

> [!NOTE]
> This unlimited Megascans access is licensed for use with Unreal Engine and Twinmotion only and treats Megascans assets as UE-Only Content under the Unreal Engine End User License Agreement.

You can find more details on [the Quixel Bridge FAQ page](https://help.quixel.com/hc/en-us/sections/360000977797-Unlimited-Access-for-Unreal-Engine).

## Using Bridge for Unreal Engine

### System requirements

Quixel Bridge for Unreal Engine runs on Windows, MacOS, and Linux.

Bridge requires an active internet connection to display and download the content library. When you do not have an internet connection available, you can access local content that is on disk by navigating to the **Local** tab in the left navigation pane.

### Navigation

On the left of the Quixel Bridge panel, there are buttons to navigate to the different tabs:

- Home
- Collections
- MetaHumans
- Favorites
- Local

#### Home

The **Home** tab is split into sections displaying the latest collections, trending assets, and the newest uploads across every category.

![Quixel Bridge Home Screen](https://dev.epicgames.com/community/api/documentation/image/6536e011-4002-443f-8047-70361c92c336)

_Click image for full size._

The left navigation is structured as a category tree with different levels of subcategories.

![Quixel Bridge Left Navigation](https://dev.epicgames.com/community/api/documentation/image/7fa30d33-b988-4848-bf3c-be151e7618c1)

_Click image for full size._

All the available asset types are listed in the **Home** tab. You can filter by category and subcategories.

> [!NOTE]
> Atlases, Displacements, and Brushes are not supported in Bridge for Unreal Engine.

#### Collections

The **Collections** section contains curated content with references and renders across different biomes as well as essentials, architectural selections, tutorial assets and community collections.

![Quixel Bridge Collections](https://dev.epicgames.com/community/api/documentation/image/a0b39b3c-d5e7-4cbe-b255-887496aed66c)

_Click image for full size._

#### MetaHumans

If you're using the MetaHuman Creator app to create characters, you can access them in Quixel Bridge for Unreal Engine from the My Metahumans tab in the left navigation panel.

![Quixel Bridge MetaHumans](https://dev.epicgames.com/community/api/documentation/image/e36deb84-6dfe-4fc1-a289-db1e83990c35)

_Click image for full size._

#### Favorites

Any asset in Quixel Bridge can be marked as a **Favorite** for quick access in the future.

![Quixel Bridge Favorites](https://dev.epicgames.com/community/api/documentation/image/3d1d33fe-a67b-475c-b835-63e70b00261b)

_Click image for full size._

To mark an asset as a favorite, hover over the asset and click the **heart** icon.

#### Local

The **Local** section shows all the assets that you have already downloaded and are available on your machine.

![Quixel Bridge Local Files](https://dev.epicgames.com/community/api/documentation/image/5bdf124b-e8f6-4d7d-b21c-4ab1e93dca4a)

_Click image for full size._

### Search & Filter

The Megascans content library contains thousands of assets and is continuously growing.

To search for an asset or a collection, click in the search bar. As you begin typing, suggested results will appear below the search bar.

![Quixel Bridge Search](https://dev.epicgames.com/community/api/documentation/image/3a414744-2acb-43cc-9ab7-7b17aa3bf752)

_Click image for full size._

If one of the suggested results is the item you need, select it to be taken to that asset. To see all the results for your search query, press **Enter/Return**. The search results will list all of the matching content, including suggestions of popular assets, related collections, and matching asset categories.

Additionally, you can use the filter bar to refine any search result with specific filters such as: asset type, color, biome, state, size, and more. To hide or show the filter bar, click the **Filter** icon in top right.

![Quixel Bridge Search Filters](https://dev.epicgames.com/community/api/documentation/image/3f984e7a-1f05-4fab-9245-5925f86d88ac)

_Click image for full size._

### Asset Information

To view more information for an asset, select the asset to open its information panel.

![Asset Information Panel](https://dev.epicgames.com/community/api/documentation/image/a6e64061-0a5b-4b25-b72a-867717c0dea0)

_Click image for full size._

Icons display information about the asset, for example asset size or whether a surface is tileable or not. You also see related assets that are similar to the current asset.

At the bottom of the asset right panel, choose the download resolution before downloading or adding an asset to your project.

Click the **Export Settings** button to adjust how to import the assets into your scene.

## Download Settings

### Preferences

By default, all the assets you download from Bridge for Unreal Engine are placed at the following location on disk:

- **Win:** `C:\Users\user\Documents\Megascans Library`
- **Mac:** `~\Documents\Megascans Library`
- **Linux:** `~\Documents\Megascans Library`

To change this path, click the user icon in the top right corner of the Bridge window and select **Preferences**.

![Bridge User Preferences](https://dev.epicgames.com/community/api/documentation/image/880b4523-ccf1-4d93-b24c-c01c78402098)

_Click image for full size._

In the **Preferences** dialog enter the **Library Path** that you want to save your assets to and click **Save**.

![Quixel Bridge Library Path](https://dev.epicgames.com/community/api/documentation/image/8cfcbc70-6198-4e12-a3bb-52ff88de694c)

_Click image for full size._

### Format & Resolution

Download Settings of assets are available in the asset's information panel.

All 3D assets in Bridge for Unreal Engine are downloaded in UAsset format and are available in the following resolutions:

- Nanite
- High
- Medium
- Low

All other asset types, such as Surfaces, 3D plants, Decals and Imperfections are available in the following resolutions:

- Highest
- High
- Medium
- Low

### Nanite

Bridge for Unreal Engine 5 now serves in a fully Nanite-ready tier for 3D assets. These assets are downloaded as pre-converted Nanite meshes which are loaded into the project upon import.

The assets work right out of the box and do not require any project settings to be configured beforehand.

### Export Settings

Export Settings of assets are available in the asset's information panel. Click the **Export Settings** button to open them.

![Export Settings Button](https://dev.epicgames.com/community/api/documentation/image/ee450c8c-c9a1-4cc6-9e83-0953cfb6c9c2)

_Click image for full size._

The Export Settings dialog allows you to specify parameters to control how the assets will be exported or added into your project. They must be configured before adding an asset into the scene.

![Export Settings Dialog](https://dev.epicgames.com/community/api/documentation/image/2f40984f-6b36-4d3a-bf4d-6606849ef6f6)

_Click image for full size._

- **Auto-Populate Foliage Painter**: enabling this will automatically populate foliage editor's asset list in the project with the latest imported assets. This setting must be checked before exporting assets and is only applicable to scatter and plant assets.
- **Apply to Selection**: enabling this will apply the exported material to the selected objects in the scene.
- **Master Material Overrides**: This section lets you choose your own custom master materials instead of the default master materials provided by the plugin.
- **Material Blend Settings**: This section allows you to blend materials using already imported materials in the content browser. The plugin comes with a Vertex Blend Shader which is used for material blending.

## Adding Assets to Your Project

There are a couple of ways to download and add assets to your UE project.

1. Drag and Drop.
2. Download and Add to Scene.

These two methods are described further in the following sections.

### Drag & Drop

You can drag and drop a single asset or multiple assets together into your scene.

To add an asset to your scene, select the asset in the Bridge panel. Drag it into the viewport.

![Drag Asset Into Viewport](https://dev.epicgames.com/community/api/documentation/image/65848189-e824-442d-a1f9-501eb4031dfd)

_Click image for full size._

If the asset has not previously been downloaded, this will automatically initiate download. It will download the resolution specified in the asset's information panel.

While the asset is downloading, a preview of the asset will appear in your scene. This preview is a placeholder until the full asset finishes downloading.

If this is the first time you are downloading something in Bridge for Unreal Engine, the following new folders are created in your Content browser.

- **Megascans**: this is where the assets are saved inside your UE project.
- **MSPresets**: this contains all the template master materials that are used to render the downloaded assets in your scene.

Once the final asset has been downloaded, it will replace the preview in the scene.

All surfaces, imperfections, and decals appear on a spherical mesh when dragged and dropped into the viewport.

### Download and Add to Scene

You can also download then add assets to your scene in two separate steps.

#### Download to Project

One way to download an asset is to hover over the asset in the grid, then click the green **Quick Download** button.

![Hover and Download an Asset](https://dev.epicgames.com/community/api/documentation/image/d753518e-008d-401d-8a06-a3ddfb8bee30)

_Click image for full size._

Alternatively, select the asset to open the **Asset Information** panel and click **Download**. You can choose at which resolution to download the asset.

![Download Asset from Information Panel](https://dev.epicgames.com/community/api/documentation/image/5d5107cb-ba1e-4c90-94b8-920049453722)

_Click image for full size._

Once downloaded, all assets are accessible from the **Local** tab.

![Bridge Local Assets](https://dev.epicgames.com/community/api/documentation/image/3c4a2a4e-e1b8-4d5a-97e1-800692b70d03)

_Click image for full size._

To navigate to the asset's location on disk, right-click the downloaded asset and select **Go to Files**.

![Right-click and select Go to Files](https://dev.epicgames.com/community/api/documentation/image/34c2701b-3c7e-44fb-9055-75994063149e)

_Click image for full size._

Inside the Editor, the downloaded assets appear in the **Content > Megascans** folder in the **Content Drawer**.

![Megascans folder in the Content Drawer](https://dev.epicgames.com/community/api/documentation/image/35a97c96-098f-43b7-aa95-c8575a3587be)

_Click image for full size._

#### Add to Scene

After downloading, there are two ways to add to scene. The first way is to hover over the downloaded asset. Click the blue **Quick Add** button.

![Hover and click the Quick Add button](https://dev.epicgames.com/community/api/documentation/image/4598496f-d34a-4bf2-a1c1-4553bc02cbf1)

_Click image for full size._

Alternatively, select the asset to open the asset information panel. Then, click the Add button at the bottom of the panel. You can choose at which resolution to export the asset.

![Add from the Asset Information panel](https://dev.epicgames.com/community/api/documentation/image/309b4604-98c2-4374-9a19-f81b7e4acac0)

_Click image for full size._

> [!TIP]
> Make sure you have set up your Export Settings before adding assets to your scene. This will ensure that the assets are downloaded and added at the proper resolution for your project.

## Updating to the latest version

New version updates are available often for Quixel Bridge. These include feature improvements and bug fixes.

To check what version you're using or if an update is available, click the **User** button, then **About Bridge**.

![Click the User Button and select About Bridge](https://dev.epicgames.com/community/api/documentation/image/1e43fc99-57d0-4829-a2c2-519be6e8159d)

_Click image for full size._

A dialog displays information about the current version, and whether an update is available.

![About Bridge dialog](https://dev.epicgames.com/community/api/documentation/image/3edb8402-089c-475a-962d-e8723a885899)

_Click image for full size._

If you've installed Unreal Engine using the **Epic Games Launcher**, you can also make sure you have the latest version installed there. From the **Library** tab, locate the installed engine version you are using. Under it, click **Installed Plugins** to see a list of all plugins you have installed to that engine version. If an update is available, click **Update** to install it.

Live changes to source code are available through GitHub. You can access C++ source code [via GitHub](https://www.unrealengine.com/ue4-on-github).
