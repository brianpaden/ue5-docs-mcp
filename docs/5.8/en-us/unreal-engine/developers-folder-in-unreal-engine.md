# Developers Folder

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/developers-folder-in-unreal-engine

> Application Version: 5.8

Iterate and collaborate with other developers using the Developers folder.

The **Developers** folder in the **Content Browser** is where you can duplicate and work on Assets without worrying about breaking things in your project. Use the Developers folder to experiment with different things, from small-scale Asset modification to project-wide refactors.

If you work in a shared project with other developers, each developer has their own folder.

The Developers folder uses the same name as your Windows username, but without characters that aren't allowed in Unreal Engine folder names, like periods or spaces.

> [!WARNING]
>
> Because the Developers folder is meant to act as a sandbox environment, you should never reference Assets from this folder anywhere outside this folder. Doing so can cause errors when cooking the project or cause cooking to fail.

## Enabling the Developers Folder

If you don't see the Developers folder in your Content Browser, follow these steps to enable it:

1. In the **Content Browser**, click **Settings**.
2. From the Settings menu, enable the **Show Developer Content** option.

![Enabling the Developers folder](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/577cd545-0075-439f-bf99-c284596ef399/ue5_1-enable-developers-folder.png)

Click the image for full size.

## Collaborating with Other Developers

If you use [source control](source-control-in-unreal-engine.md), you can configure Unreal Engine to see Assets in other developers' folders. To do this, follow these steps:

![Viewing other Developers folders](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/20c98a07-b00e-4602-8dee-ae3db9588ca3/ue5_1-other-developers-filter.png)

Click the image for full size.

1. In the **Content Browser**, click the **Filters** button.
2. From the Filters menu, select **Other Filters > Other Developers**.

## Excluding the Developers Folder from Cooked Builds

If you want to make sure that you don't accidentally package broken or in-progress Assets, you can exclude the Developers folder from cooked builds.To do this, follow these steps:

![Steps to exclude a directory from cooked builds](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/11e12369-81c0-4e91-ab31-ddb32ad318ed/ue5_1-directories-to-never-cook.png)

Click the image for full size.

1. From the main menu, go to **Edit > Project Settings** and search for the **Directories to never cook** array.

   > [!TIP]
   >
   > You can find this array by using the **Search** box at the top of the section.
2. Click the **Add (+)** button to add a new item to the array.
3. Click **…** to open a list of folders in your project.
4. Click the **Developers** folder to select it.
