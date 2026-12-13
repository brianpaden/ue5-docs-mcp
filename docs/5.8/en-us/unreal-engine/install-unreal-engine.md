# Install Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/install-unreal-engine

> Application Version: 5.8

Download and update Unreal Engine from the Epic Games Launcher.

This tutorial describes how to download and install **Unreal Engine** (UE). To uninstall or make changes to Unreal Engine after you install, see [Make Changes to an Unreal Engine Installation](install-unreal-engine.md#make-changes-to-an-unreal-engine-installation).

## Hardware and Software Requirements

To determine if your hardware and software are compatible with Unreal Engine and the **Epic Games Launcher**, see [Hardware and Software Specifications](hardware-and-software-specifications-for-unreal-engine.md).

### Additional Software

To install Unreal Engine, you only need the Epic Games Launcher. However, developing with Unreal Engine can require additional software depending on your development role and criteria. Additional software can include:

- Microsoft Visual Studio
- Mobile platform Software Development Kits (SDKs) for iOS and Android
- Console platform SDKs
- Third-Party Debugging Tools

> [!NOTE]
> Developing and packaging for consoles requires a source code build of the Unreal Engine and cannot use the pre-compiled version obtained through the Epic Games Launcher. You can download a source code build from [GitHub](https://www.unrealengine.com/en-US/ue-on-github), but this guide does not cover this method.

## Download and Install the Epic Games Launcher

The Epic Games Launcher is where you download and manage your Unreal Engine versions. The launcher also gives you access to the [Epic Games Store](https://store.epicgames.com/en-US/), sample projects, and professional development tools such as [Fab](https://www.fab.com/), [Twinmotion](https://www.twinmotion.com/en-US), and [RealityCapture](https://www.capturingreality.com/).

To download and install the Epic Games Launcher, follow these steps:

1. Access the [Download Unreal Engine](https://www.unrealengine.com/en-US/download) page.
2. Click the **Download Launcher** button to download the installer file. Alternatively, you can click the **Download** button in the top-right corner of the page. ![Epic Games Launcher Download Page](https://dev.epicgames.com/community/api/documentation/image/8ebe4e86-a5d8-4771-a8af-214278d453f5) > [!NOTE] > Depending on your browser presets, a pop-up window may ask where you’d like to save the installer file. Alternatively, it may automatically save to the Downloads folder on your computer.
3. After the download is complete, execute the **installer file** to run the Setup Wizard. > [!NOTE] > Depending on your system settings, you may be asked to approve security prompts before the Setup Wizard can start.
4. Once the Setup Wizard is complete, open the **Epic Games Launcher**.

### Sign In to the Epic Games Launcher

Once the Epic Games Launcher is open, you’ll be prompted to sign in using an Epic Games account. You can [sign in with an existing Epic Games account](install-unreal-engine.md#sign-in-with-an-existing-epic-games-account) or [create an Epic Games account](install-unreal-engine.md#create-an-epic-games-account).

> [!NOTE]
> You must be signed in to download Unreal Engine. If you click **sign in later**, you cannot download the engine.
>
> ![Epic Games Launcher Sign In Later](https://dev.epicgames.com/community/api/documentation/image/cb8a3f9f-a8a5-454c-bdbe-1ecde9ac8fad)

#### Sign In with an Existing Epic Games Account

If you already have an Epic Games account, sign in using one of the following methods:

- Enter your email address and password into the text fields. Then, click **Sign In**. ![Epic Games Launcher Sign In With Existing Account](https://dev.epicgames.com/community/api/documentation/image/efb33e57-28b9-4e63-a8ba-fdc23c06a100)
- Select a supported third-party social media or gaming platform account. ![Epic Games Launcher Sign In With Third-Party Platform](https://dev.epicgames.com/community/api/documentation/image/658f8b51-9bdf-4fc2-92f5-5cb2e6a12164) > [!NOTE] > If there is no Epic Games account associated with the third-party account you select, the Epic Games Launcher will prompt you to associate them. > > ![Epic Games Launcher Link Third-Party Account](https://dev.epicgames.com/community/api/documentation/image/5c394361-5b4d-4696-b944-bec448cf2f1e)

#### Create an Epic Games Account

If you don’t have an Epic Games account, follow these steps to create one:

1. Click **Create account**. Follow the on-screen prompts to fill in your date of birth, email, name, and other relevant information. ![Epic Games Launcher Create Account](https://dev.epicgames.com/community/api/documentation/image/3cd20c1d-2575-45bb-b569-939b74494410)
2. Once you’ve entered your information, check the box next to **Terms of Service** and the **Epic Games Store End User License Agreement** to accept these policies. Click **Continue**. ![Epic Games Launcher TOS And EULA](https://dev.epicgames.com/community/api/documentation/image/8dd4f790-456f-44ef-87bf-c9ebe91ebe82) > [!NOTE] > Accepting the Terms of Service and Epic Games Store EULA is required to create an Epic Games account. To review these terms and policies, click on either of the links next to the check box.
3. Verify your email by entering the numeric code sent to your email address. Then click **Verify email**. ![Epic Games Launcher Verify Email](https://dev.epicgames.com/community/api/documentation/image/8b8f11e6-1f1b-4957-a1b6-41f8cbef6245)
4. Review the **Epic Games Privacy Policy** and click **Continue**. ![Epic Games Launcher Privacy Policy](https://dev.epicgames.com/community/api/documentation/image/58a032f1-9423-4a6f-bc1f-da0a45b86f58) Once logged in, by default, the Epic Games Launcher lands on the **Unreal Engine** option in the left-hand navigation panel and displays the **News** tab. ![Image](https://dev.epicgames.com/community/api/documentation/image/2b1b16f5-366a-49d4-9366-50ba8ced286a)

### Install and Run Unreal Engine

To install the latest version of Unreal Engine, follow these steps:

1. In the Epic Games Launcher, click **Unreal Engine** in the left-hand navigation panel. This displays tabs relevant to Unreal Engine. ![Epic Games Launcher Unreal Engine Tabs](https://dev.epicgames.com/community/api/documentation/image/0ebeca21-3b20-4b57-a381-238697d705c6)
2. Click the **Library** tab. This is where you install and manage versions of Unreal Engine. ![Epic Games Launcher Library Tab](https://dev.epicgames.com/community/api/documentation/image/623375b1-de3c-4497-98ee-7c174e5a9066)
3. Click the **Add (+)** button next to **ENGINE VERSIONS** to add a new engine tile. This tile indicates which version of the engine will be installed. ![Epic Games Launcher Add Engine Tile](https://dev.epicgames.com/community/api/documentation/image/08db1d6d-3179-4ddd-b45a-83d591085701) > [!TIP] > If you have no versions of Unreal Engine installed, the quick launch button in the top-right corner of the Epic Games Launcher displays **Install Engine**. Clicking this opens the Library, adds an engine tile for the latest Unreal Engine version, and begins the installation process. > > ![Epic Games Launcher Quick Launch Button](https://dev.epicgames.com/community/api/documentation/image/92048a7b-4286-47bf-adf4-42db79e4e961)
4. By default, the latest version of Unreal Engine is displayed on an engine tile. If you want to use an older version of the engine, click the version number dropdown menu and select the version you want to install from the list. ![Epic Games Launcher Engine Version Number](https://dev.epicgames.com/community/api/documentation/image/0ea5eefe-70ae-47a8-b2dd-aa34e5c2a1c8)
5. On the engine tile, click **Install**. In the new dialog, review the terms and licensing options: Read through the **Unreal Engine Pricing options**. Click **Accept** to proceed. Read through the **Unreal Engine End User License Agreement**. Check the checkbox to indicate that you’ve read and agree with the terms. Click **Accept** to proceed. > [!NOTE] > You must accept both agreements in order to download Unreal Engine. If you click **Dismiss** you cannot download the engine.
6. To choose where to install Unreal Engine on your hard drive, click **Browse** in the **Choose install location** dialog. By default, Unreal Engine uses the default installation location for your operating system. ![Epic Games Launcher Browse](https://dev.epicgames.com/community/api/documentation/image/e556c9fc-b497-4b7f-ae25-a688840adf88)
7. You can customize which Unreal Engine components to install by clicking **Options**. This opens the **Unreal Engine Installation Options** dialog. ![Epic Games Launcher Installation Options](https://dev.epicgames.com/community/api/documentation/image/fa07676d-754e-40e1-8c59-a1f8f2390ab4) Here you can choose which components suit your development needs. See the table below for descriptions of each component: | Component | Description | | --- | --- | | **Core Components** (Required) | Required Unreal Engine files. | | **Starter Content** | Default assets; maps, meshes, textures, and more. | | **Templates and Feature Packs** | Create projects from default templates and feature packs. | | **Engine Source** | View the engine source code. The source code cannot be modified or rebuilt. | | **Editor symbols for debugging** | Adds source code used to provide more detailed information on Unreal Engine crashes. | | **Target Platform** | Adds required source code to develop for target platforms such as Android, iOS, Linux, and TVOS. Developing for these platforms requires additional SDKs. | > [!NOTE] > Before you install a version of Unreal Engine, make sure your drive has enough storage space. The Unreal Engine Installation Options dialog displays the storage space required for the components you select. > > ![Epic Games Launcher Download Size](https://dev.epicgames.com/community/api/documentation/image/aee9a1c5-f76d-4d60-9bde-45027a6a8e92) After making your selection, click **Apply** to confirm.
8. In the **Choose install location** dialog, click **Install**. ![Epic Games Launcher Install](https://dev.epicgames.com/community/api/documentation/image/3dd6d23e-13d5-473a-b69c-03add938cc93) > [!NOTE] > Depending on your operating system settings, you might be asked to approve security prompts before the installation can start. > [!TIP] > - To pause an installation, click the **Pause installation** icon on the engine tile. > - To cancel an installation, click the **Cancel installation (X)** icon. > - To resume a paused installation, click the **Resume installation** icon. > > | ![Engine Tile Pause And Cancel](https://dev.epicgames.com/community/api/documentation/image/82398c13-6d8b-4489-9915-568f3a2cd2a5) | ![Resume Installation Icon](https://dev.epicgames.com/community/api/documentation/image/3128629a-22c3-4396-a17c-31e3fb6baabd) | > | --- | --- |
9. After the installation is complete, run Unreal Engine by clicking **Launch** on the engine tile. Alternatively, you can use the quick launch button in the top-right corner of the Epic Games Launcher. ![Epic Games Launcher Launch Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/44f12004-90fe-4bb9-8cdf-d9a8758168ff) > [!TIP] > If you have more than one version of Unreal Engine installed, you can use the dropdown arrow on the quick launch button to select any of the installed engine versions.

#### Install Multiple Engine Versions

The Epic Games Launcher gives you access to each version of Unreal Engine dating back to Unreal Engine 4.0. This is useful because some projects or content may require specific versions of the engine.

Installing multiple versions of the engine follows the same steps as [Install and Run Unreal Engine](install-unreal-engine.md#install-and-run-unreal-engine):

1. Add a new engine tile by clicking the **Add (+)** button.
2. On the engine tile, click the version number dropdown menu and select the version you want to install from the list.
3. Click **Install** to begin the installation process.

> [!NOTE]
> You can only have one of each engine version installed at a time.

#### Install Unreal Engine Preview Builds

Prior to every major release of an Unreal Engine version, Epic Games issues a **Preview build**. Preview builds let you try out new features before they become available in major engine releases.

Because Preview builds are actively being developed, you may experience bugs or crashes while using them. For this reason, Preview builds are not intended for project development. However, they can be useful for determining if it’s worth moving development to an upcoming engine release, in order to take advantage of new features or avoid issues.

When a Preview build becomes available, it appears in the version number dropdown menu on an engine tile. Installing a Preview build follows the same steps as [Install and Run Unreal Engine](install-unreal-engine.md#install-and-run-unreal-engine).

![Epic Games Launcher Preview Builds](https://dev.epicgames.com/community/api/documentation/image/16adacad-bdb6-4708-b840-6bbfc5fa6804)

## Make Changes to an Unreal Engine Installation

The following sections describe how to verify, customize, update, and remove Unreal Engine after installation:

- [Verify an Unreal Engine Installation](install-unreal-engine.md#verify-an-unreal-engine-installation)
- [Change the Components of an Unreal Engine Installation](install-unreal-engine.md#change-the-components-of-an-unreal-engine-installation)
- [Apply HotFix Updates](install-unreal-engine.md#apply-hot-fix-updates)
- [Install and Remove Plugins](install-unreal-engine.md#install-and-remove-plugins)
- [Uninstall Unreal Engine](install-unreal-engine.md#uninstall-unreal-engine)

### Verify an Unreal Engine Installation

The Epic Games Launcher can “verify,” or evaluate existing engine files and plugins for corrupted or missing content.

In the Library tab of the Epic Games Launcher, the Verify option is located in the dropdown menu of each engine tile.

![Epic Games Launcher Verify](https://dev.epicgames.com/community/api/documentation/image/3f951ca6-1def-4687-be04-46a4fa86ddef)

After clicking Verify, you can see the progress of the verification by clicking **Downloads**, in the left-hand navigation panel.

![Epic Games Launcher Downloads](https://dev.epicgames.com/community/api/documentation/image/851cbc41-e4aa-402f-9a29-88ef5baaeb5b)

If any files are found to be missing or corrupted, only these files will be downloaded and installed.

> [!NOTE]
> The option to verify an Unreal Engine installation will not appear if a HotFix update is available but has not been downloaded and installed.

### Change the Components of an Unreal Engine Installation

You can modify the components for each Unreal Engine version at any time, without redownloading the engine. This is useful if your development needs change after installation, such as requiring a different target platform or symbols for debugging.

To add or remove components from an existing version of Unreal Engine, follow these steps:

1. In the **Epic Games Launcher**, click the **Unreal Engine** tab. Then click the **Library** tab to view your installed Unreal Engine versions.
2. On the **engine tile** you want to make changes to, open the **dropdown menu**, and select **Options** to open the **Unreal Engine Installation Options** dialog. ![Epic Games Launcher Options](https://dev.epicgames.com/community/api/documentation/image/25064f12-4897-4b4e-807b-d16f474d689d)
3. In the **Unreal Engine Installation Options** dialog, check the components you want to add or remove.
4. Click **Apply** to confirm your choices.

### Apply HotFix Updates

An update for an engine version is called a **HotFix** update or release. A HotFix update is a targeted update consisting of bug and crash fixes to address critical issues. HotFix updates do not include new features for the engine.

You can identify a release that has had a HotFix update by looking at its third decimal value. In this example, 5.5.0 is the first release of this engine version, increasing by one for each new HotFix:

- 5.5.**0**
- 5.5.**1**
- 5.5.**2**

The release cadence for each HotFix update is determined by the amount of post-release issues to address and the severity of the issues.

When HotFix updates become available, the Epic Games Launcher notifies you in two ways:

- An info notification badge appears on the top-right corner of the engine tile with a HotFix.
- The engine tile’s **Launch** button is replaced with an **Update** button.

The Update button downloads the latest available updates and installs them.

![Epic Games Launcher Update](https://dev.epicgames.com/community/api/documentation/image/61752863-adb3-4744-9893-b8dc3d8b945e)

> [!TIP]
> We advise you to update your engine versions each time a HotFix becomes available. If you need to use your engine version without updating immediately, use the **Launch** button in the top-right corner of the Epic Games Launcher.
>
> ![Epic Games Launcher Quick Launch Button](https://dev.epicgames.com/community/api/documentation/image/c4f577c1-03dd-4fd2-bc65-2d9378c82644)

### Install and Remove Plugins

You can find and download plugins for Unreal Engine from the [Fab](http://www.fab.com/) marketplace. Plugins that are currently installed, or available to install can be found in the Epic Games Launcher by clicking **Unreal Engine > Library**, under the **Fab Library** section.

To install a plugin, follow these steps:

1. Locate the plugin you want to install in your **Fab Library**.
2. Click the **Install to Engine** button. ![Epic Games Launcher Plugins](https://dev.epicgames.com/community/api/documentation/image/932c4561-9fdc-493a-bd1e-0553f25182e5)
3. Select the Unreal Engine version to install the plugin for, if one exists. ![Epic Games Launcher Install Plugins](https://dev.epicgames.com/community/api/documentation/image/2199122e-d0c1-40bc-a0f9-e90d6a606d3f) > [!NOTE] > The dropdown menu only displays engine versions that are both installed and supported by the plugin.
4. Click **Install** to queue the download.

You can check the download’s progress in the Epic Games Launcher under the Downloads category in the left-hand navigation panel.

![Epic Games Launcher Downloads](https://dev.epicgames.com/community/api/documentation/image/c02970e9-b506-4a81-b1d0-829201f8e9a0)

If there are no compatible versions of the engine installed, or if the plugin is already installed to all compatible versions, you will see the following warning dialogs:

![Epic Games Launcher Plugin Error 1](https://dev.epicgames.com/community/api/documentation/image/a268f260-be2c-4929-ac25-1e842b6addd4)

![Epic Games Launcher Plugin Error 2](https://dev.epicgames.com/community/api/documentation/image/c0c55414-022d-4b24-ba20-fdf1f9b9d1d3)

To inspect which plugins are currently installed on an engine version, click the **Installed Plugins** link under its engine tile.

![Epic Games Launcher Installed Plugins](https://dev.epicgames.com/community/api/documentation/image/d8141b38-a93c-4718-9e06-4dcc5f22dab2)

When you click Installed Plugins, the **Unreal Engine Plugins** dialog displays a list of installed plugins. To remove plugins for the selected engine version, click **Remove**.

![Epic Games Launcher Remove Plugins](https://dev.epicgames.com/community/api/documentation/image/395d377c-0c56-4bd1-b90e-18c7d9b3e89e)

### Uninstall Unreal Engine

To uninstall an existing version Unreal Engine, follow these steps:

1. In the **Epic Games Launcher**, click the **Unreal Engine** tab. Then click the **Library** tab to view your installed Unreal Engine versions.
2. On the **engine tile** you want to uninstall, open the dropdown menu, and select **Remove** to open the **Uninstall** dialog. ![Epic Games Launcher Remove Engine](https://dev.epicgames.com/community/api/documentation/image/69352b11-0162-4b3d-8c2c-25519a9771d7)
3. In the Uninstall dialog, click **Uninstall**. ![Epic Games Launcher Uninstall](https://dev.epicgames.com/community/api/documentation/image/88355f85-368c-4876-8544-8ad02a7aedf7)

## Next Up

- [Hardware and Software Specifications](hardware-and-software-specifications-for-unreal-engine.md) — Minimum and recommended hardware specifications and necessary software for developing with Unreal Engine.
- [Multiple Launcher Installs](multiple-launcher-unreal-engine-installs.md) — Overview of how to enable the Launcher's PCB Mode, and if needed, how to add a Windows Registry Install Path Override.
- [Academic Installation](academic-installation-of-unreal-engine.md) — An overview of how to install the Launcher and Unreal Engine in academic environments.
- [Offline Installer](offline-installer-of-unreal-engine.md) — Learn how to use the Unreal Engine offline installer.
- [Downloading Unreal Engine Source Code from GitHub](downloading-source-code-in-unreal-engine.md) — Steps for connecting to the source code repository and downloading the latest build of Unreal Engine.
