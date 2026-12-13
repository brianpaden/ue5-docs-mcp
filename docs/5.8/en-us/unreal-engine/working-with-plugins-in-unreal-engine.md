# Working with Plugins

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/working-with-plugins-in-unreal-engine

> Application Version: 5.8

Installing, enabling, and disabling plugins in Unreal Engine

A **plugin** is an optional software component that adds specific functionality to **Unreal Engine**. Plugins can add entirely new features and modify built-in functionality without modifying the Unreal Engine code directly. For example, a plugin might add new menu items and toolbar commands to the editor, or even add entirely new features and editor sub-modes.

You can enable or disable plugins independently for each project, depending on your needs.

There are two types of plugins available in Unreal Engine:

- Unreal Engine plugins.
- Third-party plugins.

## Accessing Plugins in Unreal Engine

Before you can use content from plugins in Unreal Engine, you must first make plugin content visible in the Content Drawer. Click the **gear icon** in the upper right corner of the Content Drawer to access the settings menu, and enable **Plugin Content**.

![Enable Plugin Content](https://dev.epicgames.com/community/api/documentation/image/9c5a99f0-c739-466b-8b5a-622362c22725)

## Enabling a Plugin

To enable an Unreal Engine plugin, follow these steps:

1. From the main menu, go to **Edit > Plugins**. This opens the **Plugins** window. ![Plugins window in Unreal Engine 5](https://dev.epicgames.com/community/api/documentation/image/882e9640-220b-442a-ac82-03c81c399a94)
2. Find the plugin you want to enable using the list on the left of the screen. Alternatively, enter a term in the **Search** box to search for all plugin names and descriptions that contain this term. ![Searching for a plugin by name](https://dev.epicgames.com/community/api/documentation/image/9f0ffa8a-a3af-48f1-9fb7-aa5f50877b32)
3. To enable a plugin, click the checkbox next to it. ![Enabling a plugin.](https://dev.epicgames.com/community/api/documentation/image/af47ac8e-ba21-44e9-ab24-5b083025454d) > [!NOTE] > For plugins that are not production-ready, such as beta plugins, you might see a warning asking you to confirm that you want to enable that plugin.
4. Save your work, then restart Unreal Engine.

Third-party plugins might require additional steps before you can enable them. For more information, refer to the documentation for the third-party plugin you want to install. Note that Epic Games is not responsible for the contents of third-party plugins.

## Disabling a Plugin

To disable a plugin, follow these steps:

1. From the main menu, go to **Edit > Plugins**. This opens the **Plugins** window. ![Plugins window in Unreal Engine 5](https://dev.epicgames.com/community/api/documentation/image/0a2f6481-871e-4e5e-84d0-a4eb95777582)
2. Find the plugin you want to disable using the list on the left of the screen. Alternatively, enter a term in the **Search** box to search for all plugin names and descriptions that contain this term. ![Searching for a plugin by name](https://dev.epicgames.com/community/api/documentation/image/1414ef69-8efc-40e7-9d3c-6febd0763130)
3. To disable a plugin, clear the checkbox next to it. ![Disabling a plugin](https://dev.epicgames.com/community/api/documentation/image/50473405-7148-46b2-b2bb-27288ce47a86) > [!WARNING] > If the plugin you want to disable is a *dependency* for other plugins (that is, other plugins require it to function), you will see a notification asking you if you want to disable those plugins as well. Note that this might break existing functionality in your project if you used any of those plugins to implement it.
4. Save your work, then restart Unreal Engine.

## Installing Plugins from Fab

While Unreal Engine contains plugins that offer many different kinds of functionality, you can also install additional plugins from [Fab](https://www.fab.com), using the methods described below. The examples shown here use the free glTF Exporter plugin by Epic Games.

### Downloading Plugins from Fab

You can browse and download plugins for Unreal Engine directly from the Fab site, or from the Fab tab in the Epic Games Launcher.

To download plugins from the site, follow these steps:

1. Do either of the following: In the **Epic Games Launcher**, navigate to the **Fab** tab. ![Fab in Launcher](https://dev.epicgames.com/community/api/documentation/image/4d82f4a9-b470-48b0-a521-6bdaca208a62) Go to the [Fab website](https://www.fab.com/). ![Fab website](https://dev.epicgames.com/community/api/documentation/image/3aa079be-2fbb-417a-a9f2-0ae46bd9d1f0)
2. Search for the plugin you want to install and click the thumbnail to open the listing. ![Searching for a plugin on Fab](https://dev.epicgames.com/community/api/documentation/image/13500c13-8b08-4714-8852-81670be79031)

The next step depends on whether you selected a [free plugin](working-with-plugins-in-unreal-engine.md) or a [paid plugin](working-with-plugins-in-unreal-engine.md).

> [!NOTE]
> The following information is adapted from the [Acquiring Products section of the Purchasing and Downloading Products](https://dev.epicgames.com/documentation/en-us/fab/purchasing-and-downloading-assets-in-fab#acquire-products) page in the Fab documentation. Refer to that page for more information.

#### Free Plugin

To download a free plugin, follow these steps:

1. On the plugin's listing click **Add to My Library**. ![Adding a plugin to your library](https://dev.epicgames.com/community/api/documentation/image/00d87321-43b6-46a0-9d33-bcb78bf7708f)
2. Accept the Fab EULA. ![Accept the Fab EULA](https://dev.epicgames.com/community/api/documentation/image/9331babd-0e27-45c3-a912-e43a3384dbb1)
3. Your free plugin is now available in your Fab library on the Fab site and in the Epic Games launcher. ![Plugin saved in my library notification](https://dev.epicgames.com/community/api/documentation/image/d8e754fc-a35f-4c08-a7d8-dd9aa8fddad6)

#### Paid Plugin

To download a plugin for sale, follow these steps:

1. Click the **Select a License** dropdown to view the available licenses. Select a license type if applicable. This can vary depending on the size of your organization. ![Select a license](https://dev.epicgames.com/community/api/documentation/image/585ef8ca-92fe-4403-9acf-d6101c5d5022)
2. Select either **Buy now** or **Add to cart**. If you select Buy now, you are shown the checkout screen where you can pay for your selected plugin directly. Go to step 4. If you select Add to cart, your plugin is added to your cart. Continue to step 3.
3. Click **View in cart**, then click the **Checkout** button to pay for your selections once you have all the plugins (and any other Fab products) you want to buy. ![Checking out](https://dev.epicgames.com/community/api/documentation/image/8fe2bcc3-dfba-4244-a915-81d086a2c3f8)
4. Complete the checkout process, and you will see the same notification as for free plugins. ![Plugin saved in my library notification](https://dev.epicgames.com/community/api/documentation/image/f5c58daf-a0d5-4999-b389-13dcdc01d07e)

#### Install your Plugin

After you have added your new plugin to your Fab library, you need to install it to Unreal Engine.

1. Go to the Library tab in the launcher, then scroll down to the Fab Library section. Search for your new plugin, then click **Install to Engine**. ![Install to Engine button for a plugin](https://dev.epicgames.com/community/api/documentation/image/84f9e3b7-e444-4670-99fe-fb8607f08615) > [!NOTE] > If you can't find your new plugin, refresh the Fab Library. > > ![Refresh the Fab Library](https://dev.epicgames.com/community/api/documentation/image/6d98932b-9fe1-4f47-9bbf-c07e8a7fbc3f)
2. Select the engine version for the plugin installation, then click **Install**. ![Selecting an Unreal Engine version](https://dev.epicgames.com/community/api/documentation/image/a18e3951-9f1a-4b6e-8ee4-5a2eb99c45c2) > [!NOTE] > When installing a plugin or other asset, only supported versions of Unreal Engine are available, even if you have other Unreal Engine versions installed.
3. After the installation completes, open the version of Unreal Engine you installed the plugin for, and **enable** the plugin following the instructions in the [Enabling a Plugin](working-with-plugins-in-unreal-engine.md) section on this page.

### Downloading Plugins From Fab Inside Unreal Engine

You can download plugins (and other content) using the Fab plugin while you are working inside Unreal Engine. Before you can install additional plugins from Fab, you must first [enable the Fab plugin](working-with-plugins-in-unreal-engine.md).

![Fab plugin in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/b07e5af9-ecae-4dab-b175-2032e7a2ec03)

After you install the plugin, you can access it from the following options in Unreal Engine:

- In the **Windows** menu, scroll down to the **Get Content** section and click **Fab**. ![Fab in the Unreal Engine Windows menu](https://dev.epicgames.com/community/api/documentation/image/a052d5fd-64cb-424e-86a6-28d78f4ee54a)
- In the **Content Drawer**, click the **Fab** button right next to the **+Add** button. ![Fab in the Content Drawer](https://dev.epicgames.com/community/api/documentation/image/a8c237e5-01dd-460b-853c-62830c2f402f)

In the Fab window, you can search for and acquire plugins (both free or paid) in the same way as on the Fab site.

![Fab window in Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/962b81f8-a587-48b8-aa8e-f945cd948431)

> [!NOTE]
> Only plugins usable with Unreal Engine appear in the Fab window inside Unreal Engine. Content for other platforms is not available.

After you add a plugin to your library, you must download and install it to use it. To install your new plugin, quit out of Unreal Engine, and find the plugin in your Fab Library. Click **Install to Engine**, and proceed as previously described above.

![Install to Engine button for a plugin](https://dev.epicgames.com/community/api/documentation/image/315c0983-af73-4ad3-9f1e-e67a2864e34a)

![Selecting an Unreal Engine version](https://dev.epicgames.com/community/api/documentation/image/8cfae3df-366b-450b-967b-37e5126489ae)

## Plugin Installation Locations

Unreal Engine stores all plugins at the following locations:

- `C:\Program Files\Epic Games\UE_[version]\Engine\Plugins` on Windows
- `/Users/Shared/Epic Games/UE_[version]/Engine/Plugins` on macOS
