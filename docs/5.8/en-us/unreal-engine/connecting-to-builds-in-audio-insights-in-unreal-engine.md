# Connecting Audio Insights to Builds

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/connecting-to-builds-in-audio-insights-in-unreal-engine

> Application Version: 5.8

Set up Audio Insights to trace standalone Windows builds or networked console builds using Unreal Insights.

Audio Insights works out of the box with Play in Editor sessions, but you can also connect it to a running standalone build to profile audio closer to what players will actually experience. This requires Unreal Insights as the bridge between your build and Audio Insights. This page covers setting up that connection, whether you want a live view with nothing saved to disk, or a recorded trace file you can review later.

## Using Audio Insights with Standalone Builds

You can use Audio Insights with standalone builds, either on the same device in the case of Windows builds, or connected over the network for console builds. Using Audio Insights with a standalone build requires you to also use Unreal Insights.

1. In Unreal Editor's bottom toolbar, in the **Trace** menu, click **Unreal Insights (Session Browser)**, then exit the editor after Unreal Insights starts. ![Image](https://dev.epicgames.com/community/api/documentation/image/ddbd0cb1-0922-4b68-9d0e-10324d5ac31d) > [!NOTE] > Alternatively, you can run Unreal Insights from the command line using: > > `/Engine/Binaries/Win64/UnrealInsights.exe -DisableFramerateThrottle` > > The DisableFramerateThrottle flag enables Unreal Insights to run at 60fps even when not in focus.
2. This connects to the currently-running game on the localhost. In the **Trace Store**, find the trace with LIVE (in red) in the **Status** column, then double-click it to bring up the trace session window. ![Image](https://dev.epicgames.com/community/api/documentation/image/b01c84d1-9af6-4a42-99cd-cac405b4acf1)
3. Go to **Menu** and select **Audio Insights**. ![Image](https://dev.epicgames.com/community/api/documentation/image/29e76278-6cda-41ff-92ff-e15a2c566f9c)
4. This opens an Audio Insights window that functions similar to Unreal Editor's Audio Insights window that connects to a PIE session. > [!NOTE] > If you do not specify `audio,audiomixer` trace channels when you are connecting, Audio Insights asks you to enable them as the window opens.
5. Start your standalone game with the `-Messaging` flag and connect to it from Unreal Insights by using the **Connection** tab. Enter `audio,audiomixer` (with no space after the comma) in the **Initial Channels** field, then click **Connect**. ![Image](https://dev.epicgames.com/community/api/documentation/image/da0bc350-45ad-40b2-90d4-dd99f53d7211)

A standalone instance of Audio Insights does not have the same messaging as when you use it with PIE. The differences are documented below for each tab.

Standalone trace recording summary:

1. Run `/Engine/Binaries/Win64/UnrealInsights.exe -DisableFramerateThrottle`
2. Enter `audio,audiomixer` in the **Initial Channels** field of the **Connection** tab.
3. Start your game using the command `MyGame.exe -messaging`.
4. In Unreal Insights, click **Connect**.
5. Go to the **Trace Store** tab and double-click on the **LIVE session**.
6. In the new window's menu, select **Audio Insights**.

### Controlling Trace Recordings in Standalone Mode

When running Audio Insights in standalone mode from Unreal Insights, you need to use the Session Frontend tab to control the recording of your trace file.

To stop or restart the recording, select the current session for your application and click the start/stop tracing button.

![Image](https://dev.epicgames.com/community/api/documentation/image/33d7a5ab-b726-4210-a145-ff2e421ab1cb)

### Using Audio Insights with a Console Build

You can use Audio Insights with a console build on another networked machine.

- Set the following additional command-line arguments for the game executable: `-messaging -tracehost=192.168.1.100 -trace=audio,audiomixer`
- Replace the **Tracehost IP address** with the address of the computer running Unreal Insights and the Unreal Trace Server. The image below uses an Xbox dev system as an example: ![Image](https://dev.epicgames.com/community/api/documentation/image/b625b1bc-8621-4204-8ef4-e8096ddfafc0)

### Monitor a Standalone Build Without a Trace File

You can monitor a standalone build on the local host without recording a trace file using Unreal Insights.

1. In the **Connection** tab, click **Start Unreal Insights**: ![Image](https://dev.epicgames.com/community/api/documentation/image/b29e87e6-25aa-4522-a926-69977e373fc0)
2. When the timing window appears, open the Audio Insights window from the menu as before, then start your `game.exe` with the `-messaging` option. This displays audio information in Audio Insights without saving a file.
3. You can verify this by returning to the Trace Store tab on Unreal Insights and confirming there are no current traces indicated with the red LIVE text.

> [!NOTE]
> Monitoring a standalone game is not an option with networked console builds; you must record a trace for networked console builds.
