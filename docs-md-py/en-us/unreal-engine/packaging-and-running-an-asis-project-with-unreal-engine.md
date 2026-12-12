# Packaging and Running an ASIS Project

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-and-running-an-asis-project-with-unreal-engine

> Application Version: 5.8

Once you’ve got your Android Single Instance Service (ASIS) project setup, you’ll want to package its contents.

## Package the Project

To package your project and run it on device, use the main menu to select **Platforms > Package Project > Android** and select your target.

For more information on the packaging process for Android, see [Packaging Android Projects](https://dev.epicgames.com/documentation/unreal-engine/packaging-android-projects-in-unreal-engine?application_version=5.8).

## Package Contents

Once the project packages successfully, it produces the following items:

- **Unreal APK**
- **ASIS helper AARs**

The Unreal APK hosts UnrealSharedInstanceService, and the ASIS helper AARs — when **Enable asis libs generation** is checked in the project settings — are generated in the `Binaries/Android/aars` folder.

The following files are generated:

- asisclientlib-1.0.1-debug.aar
- asisclientlib-1.0.1-debug.jar
- asiscommon-1.0.1-debug.aar
- asiscommon-1.0.1-debug.jar

The example client app — when **Compile ASISProject** is checked in the project settings — is located under your `{Project}\Binaries\Android\ExampleUseCase_{Project}\` folder.

## Build and Install the Example Client

You can open the Example Client in Android Studio, or build it from the command line using the following command:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "cd {Project}\\Binaries\\Android\\ExampleUseCase_{Project}\\\ngradlew assembleDebug\n",
  "lines_of_code": 2,
  "id": 223558,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM1NTgsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--29f9246804e4a4604f34938a51020e797b3115af51cd579d15622872ccadd7ec",
  "settings": {
    "is_hidden": false
  }
}
```

Output APK:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "console_output",
  "title": "",
  "code_preview": "{Project}\\Binaries\\Android\\ExampleUseCase_{Project}\\app\\build\\outputs\\apk\\debug\\app-debug.apk\n",
  "lines_of_code": 1,
  "id": 223559,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM1NTksInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--c530f48c7813f1fddff2e2b113b34e1c7d78d2ac8f6665a841cbecb8bb1a1549",
  "settings": {
    "is_hidden": false
  }
}
```

Install both APKs on the device:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "adb install {Project}.apk\nadb install app-debug.apk",
  "lines_of_code": 2,
  "id": 223560,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMjM1NjAsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMTo1Mjo0MiswMDowMCJ9--acbc5d2bed17b4539edc083f19455c888202ce235125a1945d28efa50b6f67d5",
  "settings": {
    "is_hidden": false
  }
}
```

Now, you can launch the client. Use its controls (such as Activate View1, Activate View2, and so on) to bind surfaces to the running Unreal service. It’ll allow you to see multiple views rendered by the single engine instance that is running.

![Image](https://dev.epicgames.com/community/api/documentation/image/634e6787-bb42-48d0-8634-1b21c96907ed)
