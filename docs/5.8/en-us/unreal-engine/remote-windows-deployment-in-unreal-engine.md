# Remote Windows Deployment

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/remote-windows-deployment-in-unreal-engine

> Application Version: 5.8

Remote Windows Deployment supports building, cooking, deploying, and launching game builds on a separate Windows PC (including Windows on ARM64 hardware) directly from the Unreal Editor or from the command line using `RunUAT`. The feature is backed by Microsoft's **[Xbox PC Remote Tools](https://learn.microsoft.com/en-us/gaming/gdk/docs/gdk-dev/pc-dev/overviews/remote-gamedev-tools?view=gdk-2604)** which is currently still in preview.

## Prerequisites

Install the **[Xbox PC Toolbox](https://aka.ms/ToolboxInstaller)** app on both devices. This will install the latest version of the Remote Iteration tools which should be at least version **0.0.10-preview**.

On your development PC(s), choose “**Set as development device**” in the Xbox PC Toolbox app, and follow the instructions.

On your remote PC(s), choose “**Set as a target device**”. Lightweight mode is sufficient for UE remote deployment.

Once both development and remote PCs are set up, use the Xbox PC Toolbox app to pair the devices.

Please refer to Microsoft’s **[Xbox PC Remote Tools](https://aka.ms/GameRemoteDevtools)** documentation for more detailed instructions.

## Configure Remote Devices in Unreal Engine

Once devices are paired, register them in Unreal Engine by adding their machine names to your user engine configuration file:

File: `%LOCALAPPDATA%\Unreal Engine\Engine\Config\UserEngine.ini`

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "[RemoteWin]\n+DeviceNames=MyARM64Laptop\n+DeviceNames=MyOtherTestPC\n",
  "lines_of_code": 3,
  "id": 186067,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwNjcsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--38e591ea0b00f3caedc9623edf7c66e7c26da7fab5f7408c32ad50bfbdc2a0e0",
  "settings": {
    "is_hidden": false
  }
}
```

Add one `+DeviceNames=` entry per remote device. After saving the file, registered devices appear in **Project Launcher** and the editor's **Launch On** menu (the device icon in the main toolbar).

## Deploy From the Editor

With a remote device configured, select it from the **Launch On** menu in the editor toolbar. The editor cooks, stages, and deploys the current project to the remote device and launches the game.

For ARM64 hardware, make sure your project is configured for the correct target architecture before using Launch On. You can set the default architecture in **Project Settings** > **Platforms** > **Windows**.

## Deploy Via RunUAT BuildCookRun

To deploy and run on a remote device from the command line, add `-deploy -run -device=DeviceName` to your `BuildCookRun` invocation. The device name must match the entry in `UserEngine.ini`.

### Example: Deploy an x64 build to a remote x64 PC

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "Engine\\Build\\BatchFiles\\RunUAT.bat BuildCookRun\n  -project=MyGame\\MyGame.uproject\n  -platform=Win64\n  -build -cook -stage -pak\n  -deploy -run\n  -device=MyOtherTestPC\n",
  "lines_of_code": 6,
  "id": 186068,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwNjgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--1a1c6fa17d74cf429aff56c2b48db3f7b128ad143eae73448bcfb688cf0ad4c5",
  "settings": {
    "is_hidden": false
  }
}
```

### Example: Deploy an arm64+x64 build to a remote ARM64 PC

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "Engine\\Build\\BatchFiles\\RunUAT.bat BuildCookRun\n  -project=MyGame\\MyGame.uproject\n  -platform=Win64\n  -clientarchitecture=arm64+x64\n  -build -cook -stage -pak\n  -deploy -run\n  -device=MyARM64Laptop",
  "lines_of_code": 7,
  "id": 186069,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwNjksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--61c8f9c47b677fcf8d6b15f84b85a8cefbcd851e7239526362f12782449131b7",
  "settings": {
    "is_hidden": false
  }
}
```

## Visual Studio Remote Debugging

In order to use remote debugging, you must first install and launch the [**Visual Studio Remote Debugging** tools](https://learn.microsoft.com/en-us/visualstudio/debugger/remote-debugging?view=visualstudio) on the remote device.

Xbox PC Remote Tools are installed, GenerateProjectFiles automatically configures the Windows Remote Debugger for each game target.

You can specify the default remote device to deploy & attach to for each processor architecture using BuildConfiguration.xml.

For example: `%APPDATA%\Unreal Engine\UnrealBuildTool\BuildConfiguration.xml:`

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "&lt;Configuration&gt;\n   &lt;WindowsPlatform&gt;\n     &lt;RemoteDebugMachineArm64&gt;MyARM64Laptop&lt;/RemoteDebugMachineArm64&gt;\n     &lt;RemoteDebugMachineX64&gt;MyOtherTestPC&lt;/RemoteDebugMachineX64&gt;\n  &lt;/WindowsPlatform&gt;\n&lt;/Configuration&gt;",
  "lines_of_code": 6,
  "id": 186070,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwNzAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--7822e650e8c4fe5c0d0339f10d43313328d2da9cc9510e7b3d2c56a3e4de0636",
  "settings": {
    "is_hidden": false
  }
}
```

Once configured, you can then choose the Remote Windows Debugger in Visual Studio and press F5 to deploy and launch on the remote device.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This only deploys the updated executable and dependencies. It will not deploy the game content. The staged build must first be deployed via the editor or <code class=\"inline-code\">RunUAT</code>.",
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

By default, the remote debugger is configured with no authentication. If you prefer to have authentication, add the following to BuildConfiguration.xml - it may depend on your IT policies whether this works:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "config",
  "title": "",
  "code_preview": "&lt;Configuration&gt;\n   &lt;WindowsPlatform&gt;\n     &lt;bRemoteDebuggerAuthentication&gt;true&lt;/bRemoteDebuggerAuthentication&gt;\n  &lt;/WindowsPlatform&gt;\n&lt;/Configuration&gt;",
  "lines_of_code": 5,
  "id": 186071,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODYwNzEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0NCswMDowMCJ9--18e3ffd87ffcac13f4444aa9b95a42dea807bc42a31ca52bbc3427e2cbbe93c4",
  "settings": {
    "is_hidden": false
  }
}
```

## Known Limitations

- Devices must be pre-paired using the Xbox PC Toolbox. UE does not handle device discovery or pairing.
- The device list in `UserEngine.ini` is read on editor startup. Restart the editor after adding new devices.
- Visual Studio remote debugging on ARM64 requires MSVC; Clang builds are not supported on ARM64 targets.
