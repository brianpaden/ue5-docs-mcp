# Setting up a ShotGrid Project to Work with Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-a-shotgrid-project-to-work-with-unreal-engine

> Application Version: 5.8

Describes how to set up an existing Autodesk ShotGrid project with a configuration that enables the Unreal Engine toolkit.

![ShotGrid Project in Unreal Editor](https://dev.epicgames.com/community/api/documentation/image/f945878e-4a72-47ba-9af0-6b217b6dd228)

The process for setting up a ShotGrid project to work with Unreal Engine is similar to the process for other applications in your content pipeline, such as Autodesk Maya or 3ds Max, or the Foundry's Nuke. You will configure your ShotGrid project to use a *Toolkit engine:* a collection of tools and scripts designed to make your ShotGrid project aware of Unreal Engine, and that integrate ShotGrid tools and workflows into the Unreal Editor interface.

The configuration outlined on this page is only done once for each ShotGrid project that you want to use with Unreal Engine, typically by a ShotGrid administrator. If you have already set up ShotGrid projects and configured them to integrate with other content creation tools, this process should be familiar to you. If not, refer to the following resources:

- The [Integrations User Guide](https://developer.shotgridsoftware.com/d587be80/?title=Integrations+User+Guide) gives a high-level overview of how to get started with ShotGrid integrations.
- The [Integrations Admin Guide](https://developer.shotgridsoftware.com/a944bb05/?title=Administration) describes more about pipeline configurations.

## Before you Start

We recommend using the project configuration set up for you in the [tk-config-unrealbasic](https://github.com/ue4plugins/tk-config-unrealbasic) repository on GitHub. This configuration extends the basic ShotGrid toolkit config with the elements that make up the Unreal Engine integration. We also offer a second example project configuration in the [tk-config-unreal](https://github.com/ue4plugins/tk-config-unreal) repository that is equivalent to ShotGrid's default2 config.

- To use this configuration from GitHub, you must have Git installed on your computer. If you don't already have Git installed, [download it here](https://git-scm.com/downloads).
- Download and install the **ShotGrid Desktop** application from the **Apps** menu of your site. ![Downloading ShotGrid Desktop via the ShotGrid Apps menu](https://dev.epicgames.com/community/api/documentation/image/4e4f93f4-1e04-41b7-879b-fd23dbbe2b43)

## 1 - Adding Unreal Engine Software to ShotGrid

In this step, you'll add the Unreal Engine integration as new Software for your organization.

1. Log in to your organization's ShotGrid URL in a web browser. Then, from the user menu in the top right, select **Software**. ![The ShotGrid user menu](https://dev.epicgames.com/community/api/documentation/image/1259fd29-6335-4698-8e81-244084cd56ff)
2. On the **Software** page, click **Add Software**. ![Add Software](https://dev.epicgames.com/community/api/documentation/image/6430790b-5e7d-4333-8dff-52f65583c874)
3. Set the **Software Name** to **Unreal Engine**, and set the **Engine** to **tk-unreal**. ![Create A New Software window](https://dev.epicgames.com/community/api/documentation/image/f3f7d831-7307-4fee-b02e-3b6bf7586bf4)
4. Click **Create Software**. When you return to the **Software** page, you should see a new entry in the list for Unreal Engine. ![Unreal Engine shows up in Software list](https://dev.epicgames.com/community/api/documentation/image/59876314-9789-46ce-880d-6d73db2568a8)

### End Result

ShotGrid is now aware of the Unreal Engine integration. Follow the steps in the next section to make any of your organization's ShotGrid projects work with the Unreal Editor.

## 2 - Set up the ShotGrid Project

In this step, you will add a **Pipeline Configuration** to your ShotGrid project and deploy it using a [distributed configuration](https://developer.shotgridsoftware.com/tk-core/initializing.html#distributed-configurations). This shares the configuration to everyone on the project with access to the ShotGrid website. You can also set up a [centralized configuration](https://developer.shotgridsoftware.com/tk-core/initializing.html#centralized-configurations) on disk, if desired, by following the instructions in ShotGrid's documentation.

To add a Pipeline Configuration to your ShotGrid Project:

1. Download the [latest release of tk-config-unrealbasic](https://github.com/ue4plugins/tk-config-unrealbasic/releases) as a .zip file from GitHub. ![Download the latest tk-config-unrealbasic from GitHub](https://dev.epicgames.com/community/api/documentation/image/60afa123-069b-4de3-8470-10c557a1e762)
2. On your ShotGrid Site, open your project and navigate to **Other** > **Pipeline Configurations**. ![Selecting Pipeline Configuration from the Other list in ShotGrid Desktop](https://dev.epicgames.com/community/api/documentation/image/a24c55c1-8a2a-4e24-8f83-7eac83782856)
3. On the **Pipeline Configurations** page, click **Add Pipeline Configuration**. ![Add pipeline configuration](https://dev.epicgames.com/community/api/documentation/image/86883f18-15da-4873-af78-07589bf5164c)
4. Set the **Config Name** to Primary, and set the **\*Plugin Ids** to **basic.\***. ![Create a new pipeline configuration](https://dev.epicgames.com/community/api/documentation/image/357c1d5e-ea1d-4456-b495-c6f3b44e02dc)
5. Click **Create Pipeline Configuration**. When you return to the **Pipeline Configurations** page, you should see a new entry in the list for **Primary**. ![Displaying a new entry for Primary](https://dev.epicgames.com/community/api/documentation/image/4a13f2c2-004c-43bd-825f-a2fa47b44326)
6. Click in the **Uploaded Config** field, and select **Upload File**. Provide the .zip file that you downloaded from GitHub here. ![Providing the .zip file from GitHub](https://dev.epicgames.com/community/api/documentation/image/f50fd2c4-b400-48d3-a8d5-cfb69d4a1ea1)

### End Result

Your ShotGrid project is now ready to use the Unreal Engine integration. The uploaded Pipeline Configuration will be automatically downloaded by each user from the site and installed by the ShotGrid Desktop. Subsequent updates to the configuration files inside of the .zip file will be detected and updated for each user if and when an administrator modifies the uploaded configuration.

## 3 - Set up the ShotGrid Project Configurations

In this step, you will install your Pipeline Configuration in ShotGrid Desktop and launch a ShotGrid-aware instance of Unreal Engine.

To install the Pipeline Configuration:

1. Open ShotGrid Desktop and click on the project you just uploaded a Pipeline Configuration for on the ShotGrid website. ![Projects in ShotGrid](https://dev.epicgames.com/community/api/documentation/image/85adfd5a-fdd4-4c3c-9cca-5cad9a3f31f1)
2. When you click on the project, it detects the uploaded Pipeline Configuration and downloads it, along with all of the necessary ShotGrid components (engines, apps, and frameworks) from GitHub. ![Downloading the project and its relevant components](https://dev.epicgames.com/community/api/documentation/image/dfcf509a-e43a-4d15-ac95-c8b4fd049ede)

### End Result

When the project setup is complete, ShotGrid Desktop scans your computer for installations of Unreal Engine and lists them on the Apps page for your project. Click on the icon to launch the latest available version or the dropdown to choose a specific one.

![Launch the latest version of Unreal Engine](https://dev.epicgames.com/community/api/documentation/image/c25c162b-edb7-495b-a746-c787c4cd0942)

If you launch Unreal Engine from ShotGrid Desktop and open an Unreal Engine project that has the ShotGrid plugin enabled, you'll be able to use the ShotGrid integration as described on the [Using Unreal Engine with Autodesk ShotGrid](#using-unreal-engine-with-autodesk-shortgrid page.

## Next steps

- For more about how you can extend the toolkit configuration for your project, refer to Autodesk's [Beyond Your First Project](https://developer.shotgridsoftware.com/c3b662a6/?title=Beyond+Your+First+Project) documentation.
- For more about how to manage project configurations in ShotGrid, refer to Autodesk's [Configuration staging and rollout](https://developer.shotgridsoftware.com/60762324/?title=Configuration+Staging+and+Rollout) documentation.
- To see how the Unreal Engine project configuration is set up, refer to the [tk-config-unreal-basic](https://github.com/ue4plugins/tk-config-unrealbasic) repository.
- To explore the implementation of the Unreal Engine toolkit, including the Python hooks it uses and exposes, refer to the [tk-unreal](https://github.com/ue4plugins/tk-unreal) repository.
