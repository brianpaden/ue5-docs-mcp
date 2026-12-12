# Microsoft GDK Plugins for Unreal Engine

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/microsoft-gdk-plugins-for-unreal-engine

> Application Version: 5.8

### Overview

In earlier versions of Unreal Engine, PC games targeting the Microsoft Store / Xbox PC App would typically use a separate platform: WinGDK. This platform was designed to provide close parity with Xbox including package generation, Xbox Online Services, and the other GDK runtime libraries. Nevertheless, this approach presented several drawbacks. Many plugins did not list 'WinGDK' as a supported platform which could lead to a suboptimal user experience. Furthermore, for games targeting multiple PC stores, the cooking process had to be performed twice: once for the standard Win64 version and again for WinGDK.

Unreal 5.8 now includes a set of plugins for Win64 titles that can provide access to the Microsoft Store / Xbox PC App, and the Microsoft Game Development Kit (GDK) runtime libraries.

Please note that this guide assumes some knowledge of the Microsoft GDK. Please familiarize yourself with [Microsoft’s Game Development Kit documentation](http://aka.ms/gamedevdocs) first.

### About the Plugins

There are two key PC GDK plugins available. A title can choose to use one or both depending on the need.

- The Microsoft GDK Store Plug-in (MSGameStore) provides automatic generation of `.msixvc` packages for submission to the Xbox PC App.
- The Microsoft GDK Runtime Plugin-in (MSGamingRuntime) provides access to the GDK runtime functionality, such as Xbox-compatible save games and Xbox user selection.

There are additional runtime plugins available depending on the needs of your project:

- The GDK Package Chunk Installer plugin implements support for Intelligent Delivery in your .msixvc package.
- The Online Subsystem GDK plugin implements support for Xbox Live Services (XSAPI).
- The Online Subsystem Selector for PC GDK to automatically switch to Online System GDK when the game is installed using the Xbox PC App.
- The GDK Virtual Keyboard plugin for on-screen text input, although we recommend the newer Windows Virtual Keyboard plugin instead.

Your setup depends on which PC store(s) you are shipping on, and whether you want to use the GDK runtime (for Xbox services, on-demand chunk installation, etc). Depending on the complexity of the situation, it may be necessary to create a dedicated build target for the PC GDK build.

| Store | MSGameStore | MSGamingRuntime | Dedicated Build Target |
| --- | --- | --- | --- |
| Xbox PC Store | ✅ ✅ | ❌ ✅ | no no |
| Other PC Stores | ❌ ❌ | ❌ ✅ | no no |
| All PC Stores | ✅ ✅ ✅ ✅ | ❌ ✅ (All stores) ✅ (Only Xbox PC app) ✅ (MSGameOSSSelector) § | no † no † **yes ‡** no † |

† See Patching Considerations below.

‡ While Microsoft policies do not prohibit GDK binaries from being shipped in other PC storefronts, a dedicated PC GDK build target means the executable for other PC stores can exclude GDK runtime behavior. See [Custom Build Target](https://dev.epicgames.com/documentation/unreal-engine/microsoft-gdk-plugins-for-unreal-engine?application_version=5.8#custom-build-target) below.

§ The Online Subsystem Selector for the PC GDK (MSGameOSSSelector) plugin removes the need for a dedicated build target if your game can handle switching automatically, which means you can use a single build with all PC stores.

### Getting Started

A comprehensive migration script is provided to assist existing WinGDK games in transferring your settings across to use these new plugins; further details can be found later in this document.

We recommend that you register for ID@Xbox, create a Partner Center account and that you add a project definition for your game. See the [Steps For All Games](https://aka.ms/gdk_game_steps) in Microsoft’s Game Development Kit documentation for details.

The Microsoft GDK Store and Microsoft GDK Runtime plugins are both configurable through the Editor's Project Settings in the **MS Gaming (PC GDK)** section:

![GDK Associate Your Project](https://dev.epicgames.com/community/api/documentation/image/e304a972-107d-4129-9d09-88c12c8ca430)

_Associate your game project with the project definition in Partner Center_

The first step is to associate the game with the project definition created in [Partner Center](https://partner.microsoft.com/dashboard/windows/overview) - either via the button or by manually copying items from Partner Center. (Due to limitations with the Partner Center API, it is necessary to manually copy the publisher details in either case.)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you have an existing WinGDK title, it is recommended to use the more comprehensive migration script described later, rather than the “Import from WinGDK” button on this screen.",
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

![PC GDK Plugin Options](https://dev.epicgames.com/community/api/documentation/image/aaffb930-7aee-4014-82ab-185f21e29069)

_PC GDK Plugin Options_

Once that is done, you can  configure the localizable images and text used for the build in the Content section.

![GDK Content Options](https://dev.epicgames.com/community/api/documentation/image/5c95a6ef-c520-4adf-b2a8-0d5b5a7d3f48)

_GDK Content Options_

If you enabled the Microsoft GDK Store plugin, you also see these additional sections:

![Packaging Options](https://dev.epicgames.com/community/api/documentation/image/ae8cda5c-bb51-490c-8c37-a97cce1f8c05)

_Packaging Options_

![Chunk Install Options](https://dev.epicgames.com/community/api/documentation/image/4e9ef65f-3050-46ee-a81f-5b46e1570c54)

_Chunk Install Options_

Note that when defining the Chunk Install details here, any on-demand chunks require using the GDK Package Chunk Installer plugin to manage them.

### Custom Build Target

Supporting a single build executable for multiple PC storefronts is possible but usually requires modifying code to support runtime switching beyond what the plugins provide in. To avoid having any GDK runtime functionality in the executable for other PC game stores, it is currently necessary to have a separate build target. This is also the recommended approach if you have an existing Win64 build and are migrating your WinGDK build to PC GDK.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "A separate build target differs from the separate WinGDK platform in that the cooked data is identical between the two, and only the Build, Stage and Pak steps need to be performed separately.",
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

Start by creating a new `.target.cs` file in your game’s Source folder. The convention is to add an ‘MSG’ suffix to indicate it is for the MS Game store. In most cases it can inherit from your normal game’s build target. It should list the additional plugins you require. It can also specify a custom config (the convention is MSGameStore).

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "target.cs",
  "code_preview": "using UnrealBuildTool;\n[SupportedPlatforms(&quot;Win64&quot;)] // PC-GDK is Win64 only\npublic class LyraGameMSGTarget : LyraGameTarget\n{\npublic LyraGameMSGTarget(TargetInfo Target) : base(Target)\n{\nEnablePlugins.AddRange([\n&quot;MSGameStore&quot;,\n&quot;MSGamingRuntime&quot;,\n&quot;OnlineSubsystemGDK&quot;,\n",
  "lines_of_code": 16,
  "id": 183287,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyODcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--073884feeacb26de175a3d2dcb068b89ac53adeb850c7635b7783b5bd8ecce74",
  "settings": {
    "is_hidden": false
  }
}
```

You can then create the custom config files for your build in a `Config/Windows/Custom/MSGameStore` folder. This can contain any supported config files, but the most important is a `WindowsEngine.ini`.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "WindowsEngine.ini",
  "code_preview": "; add this if you are expecting to do intelligent delivery and use on-demand\nchunks etc\n[StreamingInstall]\nDefaultProviderName=GDKPackageChunkInstall\n; add this if you are planning on using Xbox cross-platform save games\n[PlatformFeatures]\nSaveGameSystemModule=GDKSaveGameSystem\n; add this if you are planning on using the GDK online subsystem (XSAPI)\n[OnlineSubsystem]\nDefaultPlatformService=GDK\n",
  "lines_of_code": 11,
  "id": 183288,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyODgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--5d52949894bfeb22313a37a51cfb57aec19a56b966557fd3781f18427b6c430c",
  "settings": {
    "is_hidden": false
  }
}
```

Finally, make sure your project no longer has the PC GDK plugins enabled — these can be deselected in the editor. This means your main game executable will not have GDK runtime behavior in it.

You can now create two separate builds. First, cook the main game in the usual way, for example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "Command Line",
  "code_preview": "RunUAT BuildCookRun -project=Lyra -platform=Win64 -build -cook -stage\n-pak -archive -archivedirectory=D:\\LyraGame\\",
  "lines_of_code": 2,
  "id": 183289,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyODksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--ceb58b74ad1fb99ed79fc9af03c2a2e01b23a084935f5e52da26ea9a2e9ce0c0",
  "settings": {
    "is_hidden": false
  }
}
```

Now you can generate the custom build and package, re-using the previously cooked data:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "Command Line",
  "code_preview": "RunUAT BuildCookRun -project=Lyra -Platform=Win64 -build -skipcook\n-stage -pak -archive -archivedirectory=D:\\LyraGameMSG\\ -package\n-target=LyraGameMSG",
  "lines_of_code": 3,
  "id": 183290,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--1e04bcb1346b5cb9a96b58e54632a12f2b77baf707e463a726bbf1c6a66eead0",
  "settings": {
    "is_hidden": false
  }
}
```

This gives you a folder with the `LyraGameMSG` staged build, and the `.msixvc` package in an `MSGameStore` folder underneath.

### Patching Considerations

The `.msixvc` CUv3 package patching system uses 4k-aligned chunks, and Unreal Engine `.pak` files are aligned in 2k chunks by default. It is possible to re-use the same `.pak` files for both stores, however the PC GDK patch download size might be suboptimal. It depends on the size and frequency of your game’s likely updates as to whether you should be concerned about this or not.

If 4k `.pak` alignment is required on the PC GDK package, the recommended way in is to use a Custom Build Target as described above, then add the following to your custom MSGameStore `WindowsEngine.ini`:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "WindowsEngine.ini",
  "code_preview": "[/Script/WindowsTargetPlatform.WindowsTargetSettings]\nCustomDeployment=MSGameStore",
  "lines_of_code": 2,
  "id": 183291,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--0cde36da2c0213f706246ca7064c4e59b5a0defe3c5fb09e4b3ae275bb2e3766",
  "settings": {
    "is_hidden": false
  }
}
```

When you use the BuildCookRun command provided in the previous section, the archive directory only contains the `.msixvc` package and not the staged build.

### Migrating WinGDK Games

If you have an existing title that is using WinGDK, you might want to migrate to the PC GDK plugins by running the following script which will guide you through the choices.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "Command Line",
  "code_preview": "RunUAT MigrateWinGDK -project=Path/To/Project.uproject -p4",
  "lines_of_code": 1,
  "id": 183292,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--c197ae60162fac819906c0cedc43aac2924bc7e1bd55f90f98cdd3374d3251cd",
  "settings": {
    "is_hidden": false
  }
}
```

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "  You can also run with <code class=\"inline-code\">-nop4</code> if you are not using Perforce  ",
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

There are three ways you can migrate your WinGDK settings. Which you choose will depend on your project's packaging and publishing requirements.

The first option is to upgrade your Win64 project with the MSGameOSSSelector plugin.

- We recommend this when you are releasing on other PC stores in addition to the Windows Store and want to re-use the same executable.
- Adds MSGameStore, MSGamingRuntime and MSGameOSSSelector to your project.
- GDK online services are configured using `.ini` files in Config/Windows/MSGameOSS/.
- These settings only take effect when running as a packaged MSIXVC process (or with `-ForceOSSGDK` on the command line), otherwise the build behaves as it did before.
- We recommend that you ensure the rest of your game code can handle changing PC stores and OSS at runtime.

The second option is to create a PC-GDK specific build target.

- We recommend this when releasing on other PC stores in addition to the Windows Store and you need to write custom code for PC GDK.
- This results in a different `.exe` file, just like WinGDK. Unlike WinGDK, this uses the same cooked data as the default game target.
- Default subsystems are set to GDK, such as save games and online subsystems.
- A custom `.ini` file is created that can override options in the default game (this is what sets the default subsystems).

The third option is to upgrade your Win64 project with all PC GDK plugins.

- We recommend this when you are only ever releasing on the Windows Store.
- This adds your chosen PC GDK plugins to your project and they will be present in your normal Win64 `.exe` file.
- Default subsystems are unchanged and not set to GDK, such as save games and online subsystems.
- You can set them to GDK as default by modifying your `WindowsEngine.ini`, `target.cs` and `.uproject` files later as needed.

In all cases, your project's `DefaultEngine.ini` is modified to add the configuration options for GDK such as TitleId, Publisher name, and so on, but these do not alter the behavior of the normal Win64 build.

### Module Usage

This list is not exhaustive but serves to highlight some of the key functions that might be useful when getting started.

#### MSGameStore Module

This module becomes available when the Microsoft GDK Store Plug-In is enabled.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "IMSGameStoreModule::Get().IsPackaged()",
  "lines_of_code": 1,
  "id": 183293,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--58fc3f58b0223a9512485431c69564deec80f34b13fb9480b24565a35740e335",
  "settings": {
    "is_hidden": false
  }
}
```

This function can be used to determine if the game is running as an installed package, without relying on the GDK runtime libraries.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "IMSGameStoreModule::Get().GetChunkInstaller()",
  "lines_of_code": 1,
  "id": 183294,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--bff89a76de49dbe6156ac62ca240239d7ffc849c8a49d658ebe4866517ebc311",
  "settings": {
    "is_hidden": false
  }
}
```

This helper function will return the GDK Chunk Installer module if it is available - you need to have enabled both the MSGamingRuntime and GDKPackageChunkInstall plugins too.

#### MSGamingRuntime module

This module becomes available when the Microsoft GDK Runtime Plug-in is enabled.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "IMSGamingRuntimeModule::Get().IsAvailable()",
  "lines_of_code": 1,
  "id": 183295,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--444fe6e1c3d12775133f5d29a2e609617afab2b8c6bbc491f217610ee83775b3",
  "settings": {
    "is_hidden": false
  }
}
```

This function returns whether the GDK is available. This means that the GDK was successfully initialized and the current executable was compiled with the GDK as well.

If this returns true, it is safe to access the main GDK runtime module via `IGDKRuntimeModule::Get()` which contains many functions for working with the GDK APIs.

#### MSGameOSSSelector Module

This module becomes available when you enable the Online Subsystem Selector for PC GDK Plug-In is enabled.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "IMSGameOSSSelectorModule::Get().HasModifiedConfiguration()",
  "lines_of_code": 1,
  "id": 183302,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMzMDIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--86a93b5d3b9f82effb13fcc994b3906b2c458cb3d54622023d88f24b3a4dce70",
  "settings": {
    "is_hidden": false
  }
}
```

You can use this function can be used to determine if the game should run in “GDK mode” — that is, the game is an installed MSIXVC package or was run with `-ForceOSSGDK`.

### Testing for PC GDK

It might be necessary to detect whether a valid PC GDK is available from a plugin or game module’s `build.cs` file.

You can accomplish this by calling a helper function on the GRDK module:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "bool bHasValidGDK = GRDK.IsGDKEditionValid();",
  "lines_of_code": 1,
  "id": 183296,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--c009995743b6a152edb3b54552fa4a037d4e73e40baa9be19a4408e6e3e3600c",
  "settings": {
    "is_hidden": false
  }
}
```

In 5.6 and 5.7, this module is still part of the NDA GDK code. Everyone may not have access to this so it is necessary to call the function via C# reflection instead.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "MethodInfo IsValidFn = System.Type.GetType(&quot;GRDK, UE5Rules&quot;, false)?\n.GetMethod(&quot;IsGDKEditionValid&quot;, BindingFlags.Public|BindingFlags.Static);\nbool bHasValidGDK = (IsValidFn != null) &amp;&amp; (bool)IsValidFn.Invoke(null,null);",
  "lines_of_code": 3,
  "id": 183297,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--6c8c09cb87f294dcfb96b4f584e03e87b0faea2842caa5c7db6277a078187e59",
  "settings": {
    "is_hidden": false
  }
}
```

There is no functionality in engine releases prior to 5.6. If the reflection check above can’t find the function the best fallback would be to query the WinGDK platform SDK status, as follows:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "UEBuildPlatformSDK SDK = UEBuildPlatformSDK.GetSDKForPlatform(&quot;WinGDK&quot;);\nbool bHasValidGDK = SDK.IsVersionValid(SDK?.GetInstalledVersion(), &quot;Sdk&quot;);",
  "lines_of_code": 2,
  "id": 183298,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--364f628c2215a9c8058162628793f3d5ccca7c644fa74e95a6f7028db4e2da05",
  "settings": {
    "is_hidden": false
  }
}
```

Putting it together, the following code snippet should work on all recent engine releases:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "c_sharp",
  "title": "",
  "code_preview": "bool bHasValidGDK = false;\n// for 5.6 onwards\nMethodInfo IsValidFn = System.Type.GetType(&quot;GRDK, UE5Rules&quot;, false)?\n.GetMethod(&quot;IsGDKEditionValid&quot;, BindingFlags.Public|BindingFlags.Static);\nif (IsValidFn != null)\n{\nbHasValidGDK = (bool)IsValidFn.Invoke(null,null);\n}\nelse\n{\n",
  "lines_of_code": 13,
  "id": 183299,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODMyOTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NSswMDowMCJ9--05912895ba7ef4f28124a5d245f6254f949e93b3ad0718238bfdb00b5ef23fbc",
  "settings": {
    "is_hidden": false
  }
}
```

### ARM64

ARM64 support with PC GDK requires the April 2026 GDK or higher.
