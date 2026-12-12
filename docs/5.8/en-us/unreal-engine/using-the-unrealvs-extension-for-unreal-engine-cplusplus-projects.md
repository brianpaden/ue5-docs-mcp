# UnrealVS Extension

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-the-unrealvs-extension-for-unreal-engine-cplusplus-projects

> Application Version: 5.8

The **UnrealVS** extension for **Visual Studio (VS)** can be used for easy access to common actions when developing with **Unreal Engine (UE)**. This document will explain how to install the extension and how to use it with your project.

Content Covered:

- Extension installation and setup
- Setting the Startup Project
- Bindable command for building the Startup Project
- Setting the command line arguments
- Batch building projects
- Quick Build project menu

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The UnrealVS extension does not work with Visual Studio Express. It is only compatible with Visual Studio Community and Professional editions.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

## Installation and Setup

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The following installation and setup steps were drafted while using VS Community 2022 Version 17.4.1. Depending on which version of VS you are using, these steps might vary.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Install UnrealVS Visual Studio Extension

1. Find the extension for your version of Visual Studio located at `<UNREAL_ENGINE_ROOT>\Engine\Extras\UnrealVS\UnrealVS.vsix` For example, `C:\Program Files\Epic Games\UE5\Engine\Extras\UnrealVS\VS_VERSION\UnrealVS.vsix`.
2. Run the `UnrealVS.vsix` file by double-clicking it to begin the installation.
3. The UnrealVS extension should detect and target your version of VS. Check that the installer is targeting the correct version of VS and that the box is ticked. If everything looks good, click **Install** to proceed. ![Image](https://dev.epicgames.com/community/api/documentation/image/3cb15454-a053-46bd-b61b-1d0d0422523e)
4. Click the **Close** button once the installation is complete.
5. Run VS and in **Extensions** > **Manage Extensions** > **Installed** you should see the extension. ![Extension Manager](https://dev.epicgames.com/community/api/documentation/image/424dbb06-792b-4d03-84bf-1ff8b9dbb5d9)
6. Go to **View > Toolbars** (or **Right-click** the Visual Studio toolbar area) and select **UnrealVS** to display the extension's toolbar. ![UnrealVS Toolbar](https://dev.epicgames.com/community/api/documentation/image/cdddd02d-7f98-4e4a-a16b-cc535b0da318)
7. By default the toolbar appears as above. However, its contents can be customized by going to **Tools** > **Customize...** > **Commands tab** > **Toolbar radio button** > **UnrealVS.** ![UnrealVS Customize Toolbar](https://dev.epicgames.com/community/api/documentation/image/1249c9cb-ea4b-4f6f-b939-5042c32c0e79)
8. In the **Customize** box, choose **Add Command...** and select **Extensions** from the **Categories** list to see a list of UnrealVS commands that can be added to the toolbar. When you have finished adding commands, click **OK**. ![Customize Extensions](https://dev.epicgames.com/community/api/documentation/image/eed5b778-37b8-46f2-8baa-37ae7ca4d383)

Now you can add various commands, such as the Startup Project, various command line arguments, Refresh Projects, Batch Builder, and the Quick Build Menu.

## Setting the Startup Project

The **Startup Project** dropdown is a means of quickly setting or switching between startup projects. It automatically lists all available projects that build executables in the solution. Selecting a project from the list sets that as the current startup project.

You can change which projects are listed in the UnrealVS options. To show only Game projects, go to **Tools > Options...** and select **UnrealVS**. Click the dropdown next to **Hide Non-Game Startup Projects** and select **True**. Then click **OK**.

![Set Startup Project](https://dev.epicgames.com/community/api/documentation/image/9b162a27-368c-4bd4-a71b-f3e085223b8b)

## Building the Startup Project

The extension also contains a command for building the current startup project which can be bound to a hotkey or other means of running custom commands.

### Binding the Command to a Hotkey

1. Go to **Tools > Options...** and select **Keyboard** under the **Environment** tree. Under **Apply the following additional keyboard mapping scheme** click the dropdown and select **Visual C++ 6**. ![Filtered Keyboard Mapping List](https://dev.epicgames.com/community/api/documentation/image/9f00e2dc-7066-42d9-9fe7-957382b8177f)
2. Select the **UnrealVS.BuildStartupProject** command in the commands list. ![Filtered Command List](https://dev.epicgames.com/community/api/documentation/image/46f2acde-52fa-423b-93fb-cf3245db0d1c)
3. With the command selected, click in the **Press Shortcut Keys** box and then press the combination of keys you want to use to perform the command (for example, **Ctrl + Shift + Alt + B** is shown in the example below). ![Shortcut Keys](https://dev.epicgames.com/community/api/documentation/image/67807d83-68b9-4f14-a0a7-f6371d9dbb75)
4. Press the **Assign** button to bind the keys to the command. The key combination is displayed under **Shortcuts for selected command**. ![Assigned Keys](https://dev.epicgames.com/community/api/documentation/image/13149012-c42e-43d7-b4df-c46e535fa645)
5. Press the **OK** button to save the changes. Now, when you use the shortcut, the project set as the startup project will automatically build.

## Iterating on a Single Source File

If you are used to iterating on updates to a single source (`.cpp`) file using [Ctrl+F7](https://docs.microsoft.com/en-us/visualstudio/ide/default-keyboard-shortcuts-for-frequently-used-commands-in-visual-studio) in Visual Studio, you can bind **Ctrl+F7** to the **UnrealVS.CompileSingleFile** command. This will build your active project with the current solution configuration, platform, and the `-singlefile=PATH/TO/OPEN/FILE` argument.

## Command Line Arguments

The **Command-Line** control is used to set the **Command Arguments** for the current project when running a debugging session. You can use this shortcut rather than setting them through the project **Properties**. In fact, changes made here will be reflected automatically in the **Properties**.

Enter the arguments in the text box or choose from a list of recent arguments using the dropdown list. These arguments will be passed to the executable when a debugging session is started.

![Command Arguments](https://dev.epicgames.com/community/api/documentation/image/348bd431-1a79-4718-9ae8-41db2baa17ea)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Project configurations for game projects that build Unreal Editor add the project name to the command line automatically, to tell the editor executable which project you are using.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "For example, if you build QAGame using the build config 'Debug Editor', the command line will have QAGame.uproject added to the command arguments without the need to type it in the box. To launch the editor for QAGame, you can leave the command-line control empty and the editor will still know which project you are running.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

See [Command-Line Arguments](https://dev.epicgames.com/documentation/unreal-engine/commandline-arguments-in-unreal-engine?application_version=5.8) for a listing of all available arguments.

## Refresh Projects

Project files can be generated inside of Visual Studio using the [Automatic Project File Generation](setting-up-your-production-pipeline\unreal-build-system\unreal-build-tool\project-files-for-ides). This makes it much quicker to sync and update all the project files, since you do not have to navigate to the `.bat` file and run it manually.

**To refresh project files:**

1. Press the **Refresh Projects** button on the **UnrealVS** toolbar. ![Image](https://dev.epicgames.com/community/api/documentation/image/7a46a98b-8ce0-48ee-a595-9a0748c45bea)
2. The project generation process will be displayed in the **Output** window as it occurs.
3. Reload any projects that require it, as you are prompted.

## Batch Builder

Create and run custom sets of build jobs with **UnrealVS Batch Builder**. It is more versatile than the **Build > Batch Build...** option in Visual Studio.

**To open the Batch Builder window:**

1. Press the Batch Builder button on the **UnrealVS** toolbar or use a keyboard shortcut that you have assigned to the command UnrealVS.BatchBuilder (see **Build Startup Project** above for instructions on setting up keyboard shortcuts with **UnrealVS** commands). ![Batch Builder](https://dev.epicgames.com/community/api/documentation/image/ecfb4d6b-c52f-43cf-bbe7-b146378eeeed)
2. The **UnrealVS Batch Builder** window appears. ![Batch Builder Window](https://dev.epicgames.com/community/api/documentation/image/3eb5dfa4-f98f-49e1-9380-e0abb7e070cb) Create a **Build Job** by selecting from the **Project**, **Config**, **Platform**, and then clicking the radio button for the job type. Add/remove jobs with the **>** and **<** buttons. In the **Build Jobs** list, move selected jobs up or down the list with the arrow buttons on the right. Select the **Job Set** you want to edit in the dropdown under the **Build Jobs** list. To create a new **Job Set,** type a new name into the field. The **Delete** button deletes the selected **Job Set** from the list. **Start or Stop** the batch build task on the current Job Set with the **Start** button. Job Sets are stored for next time in the .suo file for the loaded solution.
3. When you click **Start**, the **Output** tab displays, showing the progress of the batch build. ![Batch Builder Window running](https://dev.epicgames.com/community/api/documentation/image/3d6092f7-5740-4477-9f2b-811cfac4640e) The **Build Jobs** in the running set are shown in the output list. The current executing build job is shown in bold. = Queued job = Job complete, succeeded = Failed job = Cancelled job A busy animation, and the **Stop** button, are shown when a batch build is running.
4. You can view the output from individual **Build Jobs** by double-clicking an item in the **Output tab**, or by right-clicking and selecting **Show Output** from the context menu. ![BatchBuild Output Pane](https://dev.epicgames.com/community/api/documentation/image/3c3343ec-8cc6-4c43-817e-52806aeb5e31)

## Quick Build Menu

Use the **Quick Build** menu to build a project using any config and platform combination, without having to change the main solution build config.

1. Right-click a Project node in the **Solution Explorer**.
2. The **UnrealVS Quick Build** menu contains sub-menus for the available platforms, and build configs, in the Unreal Engine solution.
3. Select an item to build the selected project, platform, and config. This method is much quicker than changing the Solution Configuration and Solution Platform in the IDE, starting a build, then switching the config and platform back again.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This method is much quicker than changing the Solution Configuration and Solution Platform in the IDE, starting a build, then switching the config and platform back again.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```
