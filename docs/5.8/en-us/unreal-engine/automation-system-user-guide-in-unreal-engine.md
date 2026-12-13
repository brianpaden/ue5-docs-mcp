# Automation System User Guide

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/automation-system-user-guide-in-unreal-engine

> Application Version: 5.8

A guide to using the Automation System for Running Tests.

![Banner Image](https://dev.epicgames.com/community/api/documentation/image/79d11351-077f-4dcd-a2bd-293abe6b3783)

*Session Frontend with the Automation tab in focus.*

The **Automation** tab is part of the **Session Frontend** of **Unreal Engine**. It is located here because it enables you to run automation tests on any other devices that are connected to your machine or are on your local network.

There are two ways you can access the frontend suite:

- **Session Frontend** - Opens the local Editor as an automation worker to run automation on external devices. Navigate to **Tools > Session Frontend**
- **Unreal Frontend** - Opens a standalone version of the Frontend that includes the **Session Frontend**, **Device Manager**, and **Project Launcher**. Navigate to your **[Unreal Engine Root Directory]** > **Engine** > **Binaries** > **Win64** > **UnrealFrontend.exe**

## Enabling Plugins

In the latest versions of Unreal Engine, all the **Automation Tests** have been moved from the **Engine Content** folder to their plugins that must be enabled before they will be visible in the **Automation** tab.

|   |   |
| --- | --- |
| ![Open Plugins](https://dev.epicgames.com/community/api/documentation/image/67640c2c-1097-4c58-9bbc-da6774595cee) | ![Enable Plugins](https://dev.epicgames.com/community/api/documentation/image/319cdf79-ae14-472d-8cc0-071639c8e3c9) |
| To enable the plugins, select **Edit > Plugins > Testing**. | Plugins Browser with Automation Tests |

> [!NOTE]
> If you are using the standalone **Unreal Frontend**, all the automation tests will be available without any additional steps to enable it.

## User Interface

When you open the **Session Frontend**, you will have access to a few tabs, such as the **Console**, **Automation**, **Screenshot Comparison**, and **Profiler**. For all your automation testing needs, the **Automation** tab will house all of the functionality you need with some additional functionality falling under the [Screenshot Comparison](screenshot-comparison-tool-in-unreal-engine.md) tab for rendering functionality comparison.

![Automation tab demonstration](https://dev.epicgames.com/community/api/documentation/image/a1f249a7-8323-4b8e-be92-3b1a04855ca8)

_Automation tab demonstration_

*Click image for full view.*

> [!NOTE]
> If you do not see anything listed in the **Automation** tab window, select an active session from the **Session Browse** on the left. For example, under **This Application** the machine named **PC-xxx** is selected.

### Session Browser

The **Sessions Browser** enables you to connect to specific instances of the Editor. You will only see the Automation window populate with the available automation tests once a session has been selected.

![Sessions Browser](https://dev.epicgames.com/community/api/documentation/image/26cb5f72-9938-45ef-a2ca-81e529ba08b3)

### Toolbar

The **toolbar** in the **Automation** tab enables you to control how you start, refresh, and filter errors and warnings for your automation tests.

![Automation Toolbar](https://dev.epicgames.com/community/api/documentation/image/6010b6ec-d239-493e-a38b-70a2a55a913b)

_Automation Toolbar_

*Click image for full view.*

| Icon | Title | Description |
| --- | --- | --- |
| ![Start Test button](https://dev.epicgames.com/community/api/documentation/image/327300c4-2e8c-4216-bcb9-f574c4c0d0ec) | **Start Tests** | Starts and stops the currently selected automation test(s) that are enabled. The number of tests that will be run is also listed under the button for reference. |
| ![Run Level Test button](https://dev.epicgames.com/community/api/documentation/image/e0602fe5-951b-4fc9-b8ed-40169ae04248) | **Run Level Test** | If the currently loaded level is a test map, you can click this button to select the tests and run it immediately. |
| ![Refresh Test button](https://dev.epicgames.com/community/api/documentation/image/4a756016-ebc2-4de7-b724-2a561b2429a2) | **Refresh Tests** | This will refresh the Test Name list for any test that is added to the project. |
| ![Find Workers button](https://dev.epicgames.com/community/api/documentation/image/be44701c-6fec-4d98-8abb-65644ef70354) | **Find Workers** | This will find local workers that can be used to perform the tests. |
| ![Errors button](https://dev.epicgames.com/community/api/documentation/image/7e19bee7-754a-41de-825a-f306c126e063) | **Errors** | Toggles a filter for the Test window that displays any tests that ran into an error while attempting to complete. |
| ![Warnings button](https://dev.epicgames.com/community/api/documentation/image/56907d4a-ced3-4366-9974-0317d0e56c95) | **Warnings** | Toggles a filter for the Test window that displays any tests that ran into a warning while attempting to complete. |
| ![Dev Content button](https://dev.epicgames.com/community/api/documentation/image/4db5db7f-82db-4dc0-a207-69d6fc386e9e) | **Dev Content** | When enabled, developer directories will be included for automation tests. |
| ![Device Group button](https://dev.epicgames.com/community/api/documentation/image/b802a978-b0c8-45e2-a2a4-c86d834a98b4) | **Device Groups** | Enables you to group the tests based on a series of options, such as the machine name, platform, operating system version, and much more. |
| ![Excluded Tests button](https://dev.epicgames.com/community/api/documentation/image/557b5654-91e5-40fc-b6f3-71058c0bae76) | **Excluded Tests** | Toggle Excluded Tests only. |
| ![Presets panel](https://dev.epicgames.com/community/api/documentation/image/e3b14544-fe0b-4a25-8956-38d457d76c5e) | **Preset** | Enables you to add your own presets for automation tests with the selected tests and settings so that you can use them again at a later date. |

### Tests Window and Results

In the **Automation Tests Window** and the **Automation Test Results** panel, you'll find information relevant to the tests that have been run, such as the Machine that it was completed, number of tests that were run, the number of fails, and much more.

![Test and Result panel](https://dev.epicgames.com/community/api/documentation/image/f217d4a6-3a41-49af-aa6d-ea16e66df889)

_Test and Result panel]_

*Click image for full view.*

> [!TIP]
> You can use the **Device Groups** button to determine how information should be grouped in the results panel when starting a new run of automation tests.
>
> ![Device grups drop-down menu](https://dev.epicgames.com/community/api/documentation/image/69191184-0828-4ad1-afb9-4be971b54cee)
>
> _Device grups drop-down menu_
>
> *Click image for full view.*

When looking at the results, use the **Display** selection to show the **Name** of the test or the **Time** the test took to complete.

![Display selection](https://dev.epicgames.com/community/api/documentation/image/10fa2cad-ed0c-49f4-bb08-66897ca6d8a9)

_Display selection_

*Click image for full view.*

### Export

Once the tests have been completed, it is possible to export the results to a **CSV** file via the **Export** drop-down.

![Export drop-down menu](https://dev.epicgames.com/community/api/documentation/image/d25373e1-2f47-4f26-9ae9-24f322300eed)

_Export drop-down menu_

*Click image for full view.*

Choose from the available filters that you'd like to export and then select the **Export Data** button.

![Export Data button](https://dev.epicgames.com/community/api/documentation/image/a8209876-6b6b-4aa6-939c-013a3b0152de)

When your data is exported, a pop-up will indicate if it was successful and the save location of the **CSV** file.

![Export Data success message](https://dev.epicgames.com/community/api/documentation/image/251a469c-8bc4-4537-94b8-5868f469c9de)

> [!NOTE]
> The **Export** drop-down will only be active once reports have been generated, and the **Export Data** button will only become active if there are reports that meet the filter criteria.

### Copy

Once the tests have been completed, you can select any lines that appear in the **Automation Test Results** panel and click the **Copy** button to copy them to your clipboard and paste elsewhere.

![Copy Test result](https://dev.epicgames.com/community/api/documentation/image/da989a4f-6e56-4dbd-9892-466c1e26471f)

_Copy Test result_

*Click image for full view.*
