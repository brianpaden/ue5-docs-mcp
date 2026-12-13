# Getting Started with Audio Insights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/getting-started-with-audio-insights-in-unreal-engine

> Application Version: 5.8

Learn to open Audio Insights and start monitoring a live PIE session.

Audio Insights is enabled by default in UE. To disable or re-enable it, go to **Edit > Plugins** in the main menu, and search for the **Audio Insights**, **Audio Insights Runtime**, and **Audio Modulation Insights** plugins.

![Image](https://dev.epicgames.com/community/api/documentation/image/e10b02c2-237c-4cc6-bff4-39b8eeccf459)

Audio Insights Runtime and Audio Modulation Insights plugins add additional functionality to Audio Insights, including Blueprint event nodes and an additional tab for modulation parameters.

![Image](https://dev.epicgames.com/community/api/documentation/image/de87b466-8642-491b-a86e-5fa62c5d5bd2)

![Image](https://dev.epicgames.com/community/api/documentation/image/6a4f142b-e636-4455-844e-fb93444b0cb9)

To start monitoring audio with Audio Insights from within Unreal Editor, follow these steps:

1. In Unreal Editor's main menu, select **Tools > Audio Insights**.
2. Confirm **Monitoring** is active (shows a green icon). If necessary, click **Start Monitoring**.
3. Enter **PIE mode** in your project.

## Saving a Trace

By default, monitoring data does not save data. Click **Start Recording** to begin saving a trace.

![Image](https://dev.epicgames.com/community/api/documentation/image/c9f66f35-2905-4493-b9cd-3ffb9bd2ece1)

Both of these states (monitoring and recording) show a trace stream generated in Unreal Editor. Use the Recording button's state to validate whether Audio Insights is saving the data to disk.

![Image](https://dev.epicgames.com/community/api/documentation/image/dbbf50ad-dc91-4b53-b4fb-478552af5a98)

## Audio Insights Tabs and Panels

You can configure the visible tabs using the **View** menu in the Audio Insights tab:

![Image](https://dev.epicgames.com/community/api/documentation/image/ef760c95-13c8-481d-ad9a-018dde6bcb93)

You can reposition detailed tabs anywhere within the Audio Insights tab or pull them out as free-floating windows. Selecting **Reset Layout** reverts the tabs to their default positions if your layout gets too scrambled.

## Logs

The **Logs** tab is available in the editor only. This tab is another way to filter and observe Unreal Editor logs next to any pertinent audio information you might be looking at. This data defaults to displaying all audio-specific log categories, but you can change the filters to include or exclude any other log categories and verbosities.

![Image](https://dev.epicgames.com/community/api/documentation/image/142fd56d-4fa5-4f59-9227-33bb687be824)

## Details Panel

The **Details** panel is available in the editor only. This tab is a properties inspector built into Audio Insights that displays the editable attributes of any asset you select across the dashboards. It provides a quick way to inspect and edit assets without leaving Audio Insights.

![Image](https://dev.epicgames.com/community/api/documentation/image/30d63c5e-add8-44c4-aad5-5d5fac93cb60)

This panel is similar to the Details panels found in other editor windows, but also includes controls for opening or saving the asset. 
**Save All** saves all dirtied assets if you have edited more than one.
