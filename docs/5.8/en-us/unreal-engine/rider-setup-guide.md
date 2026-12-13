# Rider Setup Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/rider-setup-guide

> Application Version: 5.8

Step through some of the basic steps when you first launch Rider.

Rider is a fast and fully-featured IDE for Unreal Engine. It delivers insights on code and Blueprints, assists with reflection specifiers, provides safe refactorings, and offers advanced code completion. Try [Rider for Unreal](https://www.jetbrains.com/lp/rider-unreal/) Engine! Compared to Visual Studio, Rider has:

- Better code navigation and auto-completion
- Better performance (less freezing)
- Better debugging and console support

## Step-by-step guide

1. Install Rider Get the latest version from the [Jetbrains website](https://www.jetbrains.com/lp/rider-unreal/) .
2. Visit the Jetbrains Marketplace Install the [EzArgs plugin](https://plugins.jetbrains.com/plugin/16411-ezargs).
3. Apply these setting for your RAM setup Set your RAM to 64 gb (Rider will not function with its default RAM settings). **Help > Edit Custom VM Options** Then enter `-Xmx64g` **Save** your modifications as a file ![Edit-custom-vm-options-command-line](https://dev.epicgames.com/community/api/documentation/image/38550597-67ea-49f9-b1ff-e2861b829d07)
4. Configure your **dotnet.exe** and **MSBuild** version paths (these settings are not the default settings). Go to **Settings > Build, Execution, Deployment > Toolset and Build** Adjust your file paths (see step e for an example MSBuild file path) Under **Build**, set parallel process to **1** Under **Design Time Build**, set parallel processes to **64** ![Toolset-and-Build-options](https://dev.epicgames.com/community/api/documentation/image/5e7aba55-248a-49fe-86f9-278b1f465bc3) Select the **path** for the MSBuild version ![Selecting-the-MSbuild-path-file](https://dev.epicgames.com/community/api/documentation/image/29860a16-d794-4a65-8e37-c3536bbde89e) Unlike with some tools, you need to explicitly save your settings changes. **Save to This computer** so that your settings carry over to all your work streams. ![Save-to-this-computer](https://dev.epicgames.com/community/api/documentation/image/64e3f2a5-c916-4175-9ab8-bfe0acd75126) Enable indexing on plugins so that you get full code support (syntax, refactoring, completion, finding definitions, dependency analysis etc.) in the Harmonic and other plugins. From **Settings > Languages & Frameworks > C++ > Unreal Engine**, under **Code Indexing**, select the checkbox for **Index plugins**. ![Enable-indexing-plugins](https://dev.epicgames.com/community/api/documentation/image/ac3bcde2-0c70-4c09-9606-209c73aa4e8c)

## Remove Warning when Editing Files in a Changelist

By default Rider will warn you about editing files that are not in the **default** changelist. You can disable it by:

- Unchecking **Highlight files with changelist conflict**. (**Settings > Version Control > Changelists**) ![highlight-files-with-changelists](https://dev.epicgames.com/community/api/documentation/image/357e63a7-c63f-4f08-b971-5075d8205e05)
- Alternately, use the Active/Inactive changelist system in Rider. Go to the Perforce icon in the lower left panel to see all your open changelists. Set one of them to be the “active” one, and only work within those files.

## Open Code in Rider from the Unreal Editor

When you click on a BP node in the editor or a C++ class from the Content Browser, you want it to open Rider, rather than MSVC (Microsoft Visual C+ compiler).

In the Unreal Editor, go to **Edit > Editor Preferences… > search for: source code editor**, and set the dropdown to **Rider**.

![General-source-code-editor-in-search-bar](https://dev.epicgames.com/community/api/documentation/image/59213ffc-fe27-4a1f-9c41-f497be32a19a)

## Additional Options

### Show Whitespace and Set the Color

In **Rider’**s opening dialog box, go to **Configure > Settings > Editor** to access whitespace and text settings:

- Show/hide whitespace (and other text settings): **Color Scheme > General > Text > Whitespaces** ![Text-options-in-rider-menu](https://dev.epicgames.com/community/api/documentation/image/2ddf38a4-7c22-4f8c-98d2-473b3ee00076)
- Go to **Color Scheme > Color Scheme Font** to select from a menu of color options ![Color-scheme-fonts](https://dev.epicgames.com/community/api/documentation/image/c5dae384-5c0e-4c32-8927-f307e2920659)

### Show Selected in Explorer

In **Rider**, view where your currently open file is in the directory structure.

1. Select the **Folder icon** in the left side-menu for Explorer View.
2. (Usually) You can find your file in the left panel, two folders down in the file tree. ![Viewing-a-file-in-the-directory](https://dev.epicgames.com/community/api/documentation/image/095e7541-1917-4916-8542-d48892deef89)
3. When an editor tab is selected, you can use this setting to have the corresponding file in Project view be selected. From **Project View Options > Behavior > Always Select Opened File**, toggle the setting to **ON**. ![Always-select-open-file-option-toggled-on](https://dev.epicgames.com/community/api/documentation/image/c014650c-0fdc-4bdf-92ed-b0afa034314f)

### Highlighting

By default this is turned off, and files have minimal syntax highlighting.

In Rider’s opening dialog box, go to **Settings > Editor > Inspection Settings > Enable Code Analysis**

### Does Unreal Game Sync run into problems with Unreal Build Tool already running (while Rider is open)?

By default, Rider regenerates the project when it detects a change to the project files or configuration. This will invoke UBT at some point, and UBT will usually still be running when UGS gets to building post-sync.

**Settings > Languages & Frameworks > C/C++ > Unreal Engine**, under Project model, select/deselect (as needed) **Regenerate project properties on project files change**.

![Regenerate-project-properties-checkbox](https://dev.epicgames.com/community/api/documentation/image/8800529d-6a4b-4f5a-825a-474bf480db41)
