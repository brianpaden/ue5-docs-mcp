# Enabling Multiview for an ASIS Project

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/enabling-multiview-for-an-asis-project-in-unreal-engine

> Application Version: 5.8

Learn how to enable and set up multiview in your ASIS project.

The ASIS template project includes multi-view functionality without any additional setup.

The project includes two extra cameras that are used as extra views. It also includes Blueprint calls for registering the cameras, which can be found in the Level Blueprint.

![Image](https://dev.epicgames.com/community/api/documentation/image/00459f30-3a97-4c41-bc37-cfb9910fdade)

_Camera registration calls found in the Level Blueprint._

## Enable Multiview

Open the example client Android application project located in the `{Project}\Binaries\Android\` folder of your Unreal Engine project.

The location of the course code for the client app is `{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\.`

> [!NOTE]
> This application is **not** the packaged project.

You need to switch from standard ASIS to Multiview. To do this, follow these steps:

1. Locate the **AndroidManifest.xml** located in the `{Project_Name}\Binaries\Android\ExampleUseCase_{Project_Name}\app\src\main\` folder.
2. Open the file.
3. Change **Line 22** to the game activity `ActivityForMultiview`.
4. Save and close the file.

Once you’ve made this change, install the updated APK. The expected result will look like the example running below:

![Image](https://dev.epicgames.com/community/api/documentation/image/e9c89a6e-f220-4c56-989e-b2534fd0e95b)
