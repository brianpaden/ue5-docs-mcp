# Setting Up an ASIS Project

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-an-asis-project-in-unreal-engine

> Application Version: 5.8

When setting up your project to use Android Single Instance Service (ASIS) in your project, there are a couple of ways you can do this by:

- Creating a new project from the **ASIS Template**.
- Adding ASIS to an existing project.

Below you’ll find examples of both of these setups.

## Project Prerequisites and Toolchain

ASIS-enabled projects require the following:

- A source build of Unreal Engine 5.8 or later. ASIS cannot be used with a launcher (binary) install of the engine. The plugin modifies the engine’s Android platform code base (engine Android runtime and Java GameActivity-level integration. For licensees, you can access the source code through Perforce with your credentials, or for non-licensees, you can access source code through the Epic Games GitHub repository. Additionally, the plugin itself is located here, which is only present in a source build: `Engine\Restricted\LimitedAccess\Plugins\HMI`. For information on this procedure, see [Building Unreal Engine from Source](https://dev.epicgames.com/documentation/unreal-engine/building-unreal-engine-from-source?application_version=5.8).
- Android SDK / NDK / JDK Setup the Android toolchain using these guides: [Automated Android SDK, NDK, and JDK Setup](https://dev.epicgames.com/documentation/unreal-engine/automated-android-sdk-ndk-and-jdk-setup-in-unreal-engine?application_version=5.8) (recommended) [Manual Android SDK Setup with Android Studio](https://dev.epicgames.com/documentation/unreal-engine/manual-android-sdk-setup-with-android-studio-for-unreal-engine?application_version=5.8)

## Create a New Project from the ASIS Template

The ASIS plugin includes an Automotive Human-Machine Interface (or HMI for short) project template. This template is named **TP\_HMI\_ASIS** (“HMI Automotive Blank”) and comes pre-configured with the ASIS plugin enabled, remap directories set, and the AsisGameEngine selected.

Using this as a starting point is the quickest way to get set up and running with an ASIS-enabled project. The plugin exposed this template directly from its own Templates folder, so it is discovered automatically, meaning there’s no need to copy the project manually into `Engine/Templates`.

To get started, follow these steps:

1. Launch the editor (run **UnrealEditor** from your source build with no project or use the **Epic Games Project Browser**).
2. In the Project Browser, open the **HMI** category on the left-hand side named **Automotive HMI & Vehicle Cockpit using Android Single Instance Service** from the options. ![Image](https://dev.epicgames.com/community/api/documentation/image/25d1c80a-a5c0-48d4-bcfb-f66fc940d643)
3. Select the **HMI Automotive Blank** template. ![Image](https://dev.epicgames.com/community/api/documentation/image/e250f09c-9ce3-48de-b597-f903f8952a80)
4. Click **Create**. ![Image](https://dev.epicgames.com/community/api/documentation/image/41907aeb-1322-41ea-bee3-9c3fec8d0279)

The generated project will include these settings and plugins already set up for the project:

- Plugins: AndroidSingleInstanceService MultiWindow ModularViewports
- Staging Remap settings so the plugin is staged into a packaged build. (See below for more details)
- ASIS game engine set up for render-interval control.
- ASIS plugin project settings pre-configured.

For more specifics about each of these, see the sections below.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If the HMI category does not appear in the Epic Games Project Browser, confirm you are running a source build that contains the ASIS plugin by checking if it’s there in the <code class=\"inline-code\">Engine/Restricted/LimitedAccess/Plugins/HMI/AndroidSingleInstanceService/</code> folder. ",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The template only becomes available when the plugin is present in this folder.",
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

## Add ASIS to an Existing Project

If you already have a project you want to use, you can set up the ASIS plugin manually. This requires the following:

- Enabling Plugins
- Configuring Staging Remap Settings
- Setting ASIS Game Engine
- Configuring ASIS Project Settings

### Enabling ASIS Plugins

Follow these steps to enable ASIS plugins for your project:

1. Go to the main menu and select **Edit > Plugins**. Search for **AndroidSingleInstanceService** and enable it.
2. Restart the editor when prompted.

### Configuring Staging Remap Settings

Because restricted plugins live under `Engine/Restricted/LimitedAccess/`, and these are stripped at the time of staging, you’ll need to add remapping to the configuration file so that the plugin is staged into the packaged build.

Locate your DefaultGame.ini configuration file in your `{Project}/Config/` folder and add the following under `[Staging]`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "[Staging]\n+RemapDirectories=(From=&quot;Engine/Restricted/LimitedAccess/Plugins/HMI/AndroidSingleInstanceService&quot;, To=&quot;Engine/Plugins/HMI/AndroidSingleInstanceService&quot;)\n+RemapDirectories=(From=&quot;Engine/Restricted/LimitedAccess/Plugins/HMI/MultiWindow&quot;, To=&quot;Engine/Plugins/HMI/MultiWindow&quot;)",
  "lines_of_code": 3,
  "id": 225266,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjUyNjYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--b94535c548db642ce8d8abec766f2b0bb47ab04d88a624f6a33dd9837d6f95ea",
  "settings": {
    "is_hidden": false
  }
}
```

### Selecting the ASIS Game Engine

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This is required for Render-Interval Control. ",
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

In order to use the extra-view frame skipping that is implemented by `UGameEngine` subclass, you’ll need to edit the **DefaultEngine.ini** configuration file.

Locate the DefaultEngine.ini configuration file in your `{Project}/Config/` folder, and add the following to `[/Script/Engine.Engine]`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "[/Script/Engine.Engine]\nGameEngine=/Script/AndroidSingleInstanceService.AsisGameEngine",
  "lines_of_code": 2,
  "id": 225267,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjUyNjcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--0bb3655242216c30fabcd734e85fa3300bb72fe4383da782de020095372dc21f",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If your project already ships a custom GameEngine, derive it from <code class=\"inline-code\">UAsisGameEngine</code> instead of <code class=\"inline-code\">UGameEngine</code>. This will ensure that per-view render intervals are still honored. ",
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

### Configuring the Plugin Setting

In the main menu under **Edit > Project Settings** in the Plugins category, locate the **AndroidSingleInstanceService** section and enable the following packaging settings:

![Image](https://dev.epicgames.com/community/api/documentation/image/a3b1f28f-9c00-442e-81e8-84fbf1a78189)

| Setting | Purpose |
| --- | --- |
| **Use AndroidSingleInstanceService** | Master switch. Turns on the service, manifest patching, and permissions in packaged builds and quick launch. |
| **Compile ASISProject** | Also builds the standalone example client (`ExampleUseCase_{Project}`) during packaging. |
| **Enable asis libs generation** | Emits the `asiscommon` / `asisclientlib` AARs (and source JARs) that clients link against. |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "These settings also map to the <code class=\"inline-code\">UAndroidSingleInstanceServiceRuntimeSettings</code> section and are written to the <b>DefaultEngine.ini</b> configuration file. ",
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

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "[/Script/AndroidSingleInstanceServiceEditor.AndroidSingleInstanceServiceRuntimeSettings]\nbEnableASISPlugin=True\nbCompileASISProject=True\nbEnableAsisLibGeneration=True",
  "lines_of_code": 4,
  "id": 225268,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjUyNjgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--8de8420a62901a112ccfe15e38a9f3df8466e8588a1c81c4cec14139a82d3f73",
  "settings": {
    "is_hidden": false
  }
}
```
