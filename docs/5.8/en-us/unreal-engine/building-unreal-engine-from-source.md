# Building Unreal Engine from Source

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/building-unreal-engine-from-source

> Application Version: 5.8

Compiling Unreal Engine from source code.

## Building Unreal Engine from Source

### Windows

Read about [Hardware and Software Specifications](hardware-and-software-specifications-for-unreal-engine.md), and make sure that **Microsoft Visual Studio** is installed prior to building **Unreal Engine (UE)** from source. Also, depending on your system's specifications, it may take between 10 and 40 minutes to compile the Engine.

1. Inside the root directory, where you [downloaded and adjusted the UE Source Code](downloading-source-code-in-unreal-engine.md#downloading-the-source-code) run `GenerateProjectFiles.bat` to set-up your project files. ![Generate project files](https://dev.epicgames.com/community/api/documentation/image/5811d4a1-3f26-416b-8dba-b09fd5392af6) > [!WARNING] > All project files are intermediate (`[UERoot]\Engine\Intermediate\ProjectFiles`). You must generate project files each time you sync a new build to ensure they are up to date. If you delete your `Intermediate` folder, you must regenerate project files using the `GenerateProjectFiles` batch file.
2. Load the project into Visual Studio by double-clicking `UE5.sln`. ![Load the project](https://dev.epicgames.com/community/api/documentation/image/ec3836b4-dd49-46d3-99ea-4f16335ca57d)
3. Set your solution configuration to **Development Editor**. ![Set solution configuration to Development Editor](https://dev.epicgames.com/community/api/documentation/image/41110de2-2463-4416-b584-a3dd94b23e5a)
4. Set your solution platform to **Win64**. ![Set solution platform to Win64](https://dev.epicgames.com/community/api/documentation/image/dc34475c-5847-48ce-94e5-6458e3f01504)
5. Right-click the **UE5** target and select **Build**. ![Build the UE target](https://dev.epicgames.com/community/api/documentation/image/f58079aa-393a-4c4a-b3f3-c36957549ebd)

### Macos

Read about [Hardware and Software Specifications](hardware-and-software-specifications-for-unreal-engine.md),
 and make sure that **XCode** is installed prior to building **Unreal Engine (UE)** from source. Also, depending on your system's specifications, it may take between 10 and 40 minutes to compile the Engine.

1. Inside the root directory, run `GenerateProjectFiles.command` to set up your project files.
2. Load the project into XCode by double-clicking `UE5.xcodeproj`.
3. To set your build target, select **UnrealEditor - Mac** for **My Mac** in the title bar. ![Set your Mac build target](https://dev.epicgames.com/community/api/documentation/image/af909bf0-0b7f-4dc8-a5da-4272135ea618)
4. To build the project, select **Product > Build**. ![Build project](https://dev.epicgames.com/community/api/documentation/image/65879e2d-d685-4b88-8a16-6243ab7ac806)

### Linux

**Unreal Engine (UE)** development and support teams currently use the latest version of **Ubuntu**;
as a result, we may not be able to provide support for other Linux
distributions (including other versions of Ubuntu). Additionally, read
about , and make sure your system has at least one hundred (100) gigabytes of disk space before performing
the following steps.

1. Inside the root directory, run `Setup.sh` from the terminal to setup the files needed to generate the project files. ![Set up project files](https://dev.epicgames.com/community/api/documentation/image/d0f6e69d-394d-45c6-9cba-0d819b00efdc)
2. Now, run `GenerateProjectFiles.sh` from the terminal to generate your project files. ![Run GenerateProjectFiles](https://dev.epicgames.com/community/api/documentation/image/7fcbb564-531b-4227-b1b4-ede74d3150f7)
3. To build the project, run **make** from the terminal. ![Build the project using the make command](https://dev.epicgames.com/community/api/documentation/image/b290a7d7-7e83-45e6-84c9-886886f63b12)

Depending on your system's specifications, it may take anywhere from ten minutes to over an hour to compile the engine. If you want to shorten the time it takes to compile the engine from source, we recommend compiling the source code on a machine that has at least eight (8) gigabytes of RAM, with a multi-core processor having at least eight (8) cores (including hyperthreading).

## Running the Editor

### Windows

1. Set your startup project by right-clicking the **UE5** target and selecting **Set as StartUp Project**. ![Set as Startup Project](https://dev.epicgames.com/community/api/documentation/image/17b98744-84b8-4a22-8cf0-8e30851abcc9)
2. Right-click the **UE5** project, then select **Debug > Start New Instance** to launch the Editor. ![Start New Instance](https://dev.epicgames.com/community/api/documentation/image/3faf0f64-cfa3-47ca-977c-1714fbe7aa26) > [!TIP] > Alternatively, you can **press the F5 key** on your keyboard to start a new instance of the Editor.
3. Congratulations! You've compiled and launched the Engine from source.

### Macos

1. Select **Product > Run** to launch the Editor. ![Launch the Editor using Run](https://dev.epicgames.com/community/api/documentation/image/fef8e792-f64b-41da-9c14-71a2bb9966e2)
2. Congratulations! You've compiled and launched the Engine from source.

### Linux

1. Navigate to the Editor's binary path by entering `cd Engine/Binaries/Linux/` into the terminal.
2. Run **UnrealEditor** to launch the editor. ![Launch the Editor](https://dev.epicgames.com/community/api/documentation/image/9cc50530-1d2c-4d89-b8f9-915397d22de8)
3. Congratulations! You've compiled and launched the Engine from source.

## Getting Started with Unreal Engine

Learn how to use Unreal Engine by referring to the [Understanding the Basics](understanding-the-basics-of-unreal-engine.md) documentation!

If you're looking to quickly get started with UE, refer to the following tutorials:

- [Programming Quick Start](unreal-engine-cpp-quick-start.md)
- [Level Designer Quick Start](level-designer-quick-start-in-unreal-engine.md)

> [!NOTE]
> UE's in-editor help features are a great way to get your questions answered.
