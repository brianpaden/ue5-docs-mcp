# Unreal Insights Trace Quick Start Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/trace-quick-start-guide-in-unreal-engine

> Application Version: 5.8

Get started with using Unreal Insights by following the setup steps below.

## Setting Up Unreal Insights

When building **Unreal Insights** you will have multiple options available.

#### Option 1: Launch Unreal Insights from the Explorer

Check if you already have a prebuilt copy of Unreal Insights with your engine by navigating to `Engine\Binaries\Win64\UnrealInsights.exe`

![unreal-insights-executable-in-binaries-folder](https://dev.epicgames.com/community/api/documentation/image/cbe59caf-bc1b-4338-bb53-d74eab0d6281)

#### Option 2: Build from Visual Studio

You can build Unreal Insights from your **Program**'s directory in your **Solution Explorer**.

![build-from-visual-studio](https://dev.epicgames.com/community/api/documentation/image/728c992b-2be7-4524-8aaf-468299caefe8)

#### Option 3: From the Command Prompt

Navigate to **Start** > **Command Prompt**, then build Unreal Insights from your command directory.

```cpp
cd C:\MyEngineInstallLocation\

		Engine\Build\BatchFiles\RunUBT.bat UnrealInsights Win64 Development
```

#### Option 4: From the Editor

Start Unreal Insights from the **Unreal Editor** by navigating to **Tools** > **Unreal Insights** > **Run Unreal Insights**. Insights will attempt to compile automatically.

![running-insights-from-editor](https://dev.epicgames.com/community/api/documentation/image/3048f7d4-af33-4ad1-a897-2f11dde5b34a)

When running a Trace to profile your project data, you have multiple workflow options available depending on your Unreal Engine build and operating system.

## Default Tracing Workflow (Win64, Binary Launcher)

#### 1. Run Unreal Insights:

Navigate to your `Engine\Binaries\Win64` folder and double-click `UnrealInsights.exe`.

![unreal-insights-executable-in-binaries-folder](https://dev.epicgames.com/community/api/documentation/image/dc5ac71a-d24c-432b-b81c-31a1dd5f1a98)

#### 2. Insights Session Browser:

When you launch the **Unreal Insights Session Browser**, you will notice that there are currently no live sessions available.

![Image](https://dev.epicgames.com/community/api/documentation/image/c226832a-acd3-4950-8123-5fee8fca56b4)

#### 3. Run Your Game Project:

Launch the **Command Prompt** from your operating system and run the Lyra Game Sample.

```cpp
cd C:\MyEngineInstallLocation\

	Samples\Games\Lyra\Binaries\Win64\LyraGame.exe
```

> [!NOTE]
> If you have downloaded a sample of Lyra from the Epic Games Launcher, you can run Lyra from the default path `UnrealProjects\Lyra\Lyra.uproject`.

#### 4. Live Insights Session Browser:

Navigate back to the Unreal Insights Session Browser and observe that a new session has appeared with the "LIVE" status, indicating it is currently recording.

![Image](https://dev.epicgames.com/community/api/documentation/image/a1a8506e-a399-45a4-a08b-2b94f917e6b2)

#### 5. Check Your Trace Status:

In Lyra, press the tilde (`) twice to open the console, then type in the command:

```cpp
Trace.Status
```

![checking-the-trace-status](https://dev.epicgames.com/community/api/documentation/image/c8979f03-616a-4621-9122-f5a0d8fd9c2c)

The channels **Gpu**, **Bookmark**, **Frame**, **Cpu**, and **Log** are enabled by default.

> [!NOTE]
> If Unreal Insights is already running before starting your project, then Unreal Insights will connect to the local trace server automatically and the default trace channels will be enabled.

#### 6. Open Your Trace Session:

Navigate back to the Unreal Insights Session Browser, then double-click your `.utrace` file to open it for analysis in a new Unreal Engine **Timing Insights** window.

> [!TIP]
> To open a Trace file, you can drag and drop your `.utrace` file from the explorer onto the Unreal Insights Session Browser. Alternatively, you can open a .utrace file from a specific folder by clicking the **Arrow** button next to **Open Trace**, and selecting **Open File** from the drop-down menu.
>
> ![open-trace](https://dev.epicgames.com/community/api/documentation/image/378a29ba-d398-4f1e-b1a5-5fc4a4c0d9be)

Opening a trace launches a new instance of Unreal Insights. Timing Insights is the default component opened and provides you the capability to interact with a trace session to see how much time your project spends on various tasks.

Refer to the [Timing Insights](testing-and-optimizing-your-content\unreal-insights\timing-insights) documentation for more information on how to view your data for analysis.

### Advanced Controls of Tracing

Unreal Insights provides several Trace commands for you to control how your data is profiled.

- `Trace.SnapshotFile <filename>`: This writes a snapshot of the current in-memory trace buffer to a file. If you are already tracing actively, it does not interrupt the active trace, but instead records a second trace file in parallel just for this snapshot.
- `Trace.Bookmark <name>`: This emits a Bookmark event with the given string name. Bookmarks appear in Timing Insights as a vertical line at the time the Bookmark was recorded. Previously this was available through the API only as `TRACE_BOOKMARK()`.
- `Trace.Screenshot <Name> <bIncludeUI>`: As mentioned above, you can run this console command to generate a vertical line and optionally include the UI by specifying true or false for a screenshot in Timing Insights.

![bookmark-screenshot](https://dev.epicgames.com/community/api/documentation/image/34f36833-7c7b-4a43-b9ff-cee6e1b9796e)

You may want to have visibility on specific trace channels like CPU or GPU profiling data, or to disable tracing a channel. Refer to the [Trace](testing-and-optimizing-your-content\unreal-insights/trace-in-unreal-engine\) and [Reference](testing-and-optimizing-your-content\unreal-insights\reference) documentation for additional information on Trace commands.

## Late Connect

There may be instances where you forget to run the `UnrealInsights.exe` before launching your project, or perhaps you have discovered a situation you want to record without initially tracing from the beginning. You can **Late Connect** to Unreal Insights by following the steps below.

> [!WARNING]
> Before continuing, check the **Unreal Insights Session Browser** to ensure a live session is not already running. You can stop the connection by entering the console command:
>
> ```cpp
> Trace.Stop
> ```

1. **Build**, **Cook**, or **Run** your project as you normally would.
2. Open **Unreal Insights**.
3. Click **Connection** to open the Connection tab. Confirm your desired connection settings, then click **Connect.**

![late-connect](https://dev.epicgames.com/community/api/documentation/image/4f493867-2d5f-4280-8537-15b4ef4f4284)

After a successful connection, click the **Trace Store** tab. A new LIVE session will appear in the Session list.

![live-late-connect](https://dev.epicgames.com/community/api/documentation/image/363d40a3-37e7-4413-9b75-a81347afce1a)
