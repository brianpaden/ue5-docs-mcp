# Screenshot Comparison Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/screenshot-comparison-tool-in-unreal-engine

> Application Version: 5.8

An overview of creating and comparing screenshots using the Automation System in Unreal Engine.

The **Screenshot Comparison** browser enables you or your quality assurance (QA) teams to quickly compare screenshots that are captured in the **Unreal Engine Editor**. The screenshots generated via an automation test can be viewed using the **Unreal Session Frontend** tool where a history of screenshots is maintained enabling obvious rendering errors to be identified between builds.

![Image](https://dev.epicgames.com/community/api/documentation/image/dcf969ff-2197-4155-8608-e5b6aaf592e4)

*Populated screenshot tests from Epic's own automation testing project.*

## Screenshot Capture Methods

There are a couple of ways you can construct a screenshot test; the easiest way is to start using the Screenshot Functional Actor or to take a screenshot during an existing Functional Test.

#### Functional Test Actor Settings

The **Functional Screenshot Test** Actor uses a camera to capture the screenshot and because of this shares a lot of settings with the existing Post Process and Camera settings that are available.
The settings listed below, are specific to the Functional Screenshot Test that are used to capture the screenshots you want.

![Image](https://dev.epicgames.com/community/api/documentation/image/499db132-70ed-404e-a962-acf21da42ad0)

| Setting | Description |
| --- | --- |
| **Resolution** | The desired resolution of the screenshot. If none is provided, the default resolution of the platform setup in the Automation Settings will be used. |
| **Delay** | The delay before the screenshot will be taken. |
| **Disable Noisy Rendering Features** | Disables Anti-aliasing, Motion Blur, Screen Space Reflections, Eye Adaptation (Auto-Exposure), and Contact Shadows because these features contribute a lot of noise in the final rendered image if you're explicitly looking for changes. |
| **Visualize Buffer** | Allows you to screenshot a buffer other than the default final lit scene image. This is useful if you're trying to build a test for a specific GBuffer that may be harder to tell if errors are introduced. |
| **Tolerance** | These are quick defaults for tolerance. By default, Low is used because there's some constant variability in every pixel's color introduced by Temporal Anti-Aliasing. Zero Low Medium High Custom |
| **Tolerance Amount** | For each channel and brightness levels, you can control a region where the colors are found to be essentially the same. Generally, this is necessary as modern rendering techniques tend to introduce noise constantly to hide aliasing. **RGBA Channels**: Set values for any of the RGBA channels separately. **Min Brightness**: The minimum tolerance brightness value to accept. **Max Brightness**: The maximum tolerance brightness value to accept. |
| **Maximum Local Error** | After you've accounted for color tolerance changes, you now need to control for local acceptable error. Depending on how pixels were colored on triangle edges, there may be a few percent of the pixels that fall outside of the tolerance levels. Unlike the Maximum Global Error, the Maximum Local Error works by focusing on a smaller subset of the image. These chunks will be compared to the local error in an attempt to local to locate hot spots of change that are important that otherwise would be ignored by the global error. |
| **Maximum Global Error** | After you've accounted for color tolerance changes, you now need to control for the total acceptable error. Depending on how pixels were colored on triangle edges, there may be a few percent of the pixels that fall outside of the tolerance levels. |
| **Ignore Anti-Aliasing** | If this is enabled, neighboring pixels will be searched for the expected pixel as what to what may have happened, such as the pixel shifting a little bit. |
| **Ignore Colors** | If this is enabled, the luminance of the scene is all that will be compared for the screenshot test. |

#### Editor Preferences

In the **Editor Preferences**, the default resolution of all captured screenshots for comparison can be set for all placed Functional Screenshot Test Actors. This can be set
by going to **Edit** > **Editor Preferences** > **Automation** > **Screenshots**.

![Image](https://dev.epicgames.com/community/api/documentation/image/590ab43f-b9c7-4b69-bb0d-d784d8d4f404)

*Click image for full size.*

> [!NOTE]
> The screenshot resolution set on individual Functional Screenshot Test Actors will override this value.

### Functional Screenshot Test Actor

The **Functional Screenshot Test** Actor is a component that can be placed in your level and used to capture a screenshot as part of the automation tests that are run from Unreal Frontend.
There are two varieties of screenshot tests that you can run; a normal screenshot that captures the scene view or one that is used to capture your games user interface (UI).

To access these Functional Screenshot Actors, use the **Place Actors** panel to drag one in your scene. You can find the Functional Screenshot Test and Functional UIScreenshot Test located in
the **All Classes** tab.

![Image](https://dev.epicgames.com/community/api/documentation/image/17553e3b-8552-4e66-8c49-112153c3d132)

|   |   |
| --- | --- |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/d04c5376-f3eb-4ee3-b118-5d5bf837d527) | ![Image](https://dev.epicgames.com/community/api/documentation/image/685436f9-0f1d-4680-8227-c7ba294ce12f) |
| Functional Screenshot Test | Functional UI Screenshot Test |

### Taking a Screenshot as part of another Functional Test

In addition to taking a standalone screenshot, you can also take a screenshot during a [Functional Test](functional-testing-in-unreal-engine.md) enabling you to utilize screenshot comparisons during other scripted actions.

![Image](https://dev.epicgames.com/community/api/documentation/image/2fd0e948-8a8f-4e5f-97c4-94f369b03fe2)

*Blueprint example used to capture a screenshot during another Functional Test.*

One thing to keep in mind is that you can customize the [screenshot settings](screenshot-comparison-tool-in-unreal-engine.md) that are applied when capturing the screenshot. There are two useful Blueprint nodes you can
should consider setting to default tolerances when capturing gameplay or rendering functionality for comparison.

![Image](https://dev.epicgames.com/community/api/documentation/image/dc3756a8-dd46-45fc-858d-3dec5a11c779)

The **Default Screenshot Options** node for gameplay and rendering are useful to set the default **Tolerance** level for the Screenshot Test Actor. When capturing gameplay differences, the **Gameplay** node can be useful to disable noise in the shot and buffers that aren't necessarily needed. If you're explicitly testing rendering functionality, the **Rendering** node should be used instead, otherwise, the default settings of the Functional Screenshot Test Actor will be used for each instance placed in the level.

## Screenshot Browser

The Screenshot Comparison browser is where all your screenshot comparisons will populate, and as you introduce new ones or if a screenshot comparison fails, this view is where you will take care of it. From this browser, you can review the failures and make the correct decision, which might be to update the screenshot if a feature change has necessitated the updated screenshot or enter a bug report for your game if you suspect there is an issue.

To access the Screenshot Comparison browser, you'll first need to open Session Frontend. You can do this from inside the Editor by selecting **Window** > **Developer Tools** > **Session Frontend**.

![Image](https://dev.epicgames.com/community/api/documentation/image/1195205e-731e-4398-9af5-340ea55ad488)

*The Screenshot Comparison Browser from Epic's internal test project for Automation Testing.*

When screenshots are captured they will be saved to the project's folder in the **Saved** > **Automation** > **Comparisons** folder. You can use the text box to enter your save location if necessary.

![Image](https://dev.epicgames.com/community/api/documentation/image/db7850b3-9007-4a54-b331-9c3ec875febc)

When several tests have been run, you'll have your own populated images for comparison. This will give you access to several options for what to do with these images when connected to Source Control.
If you're not connected to any form of source control, these dialog options will be disabled.

|   |   |
| --- | --- |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/527267f6-1b8f-4bbc-9c34-dbb059f2e554) | ![Image](https://dev.epicgames.com/community/api/documentation/image/0cd10303-ae0a-43c2-adf4-195ed13062c6) |
| Add New | Replace/Add As Alternative |

| Action | Description |
| --- | --- |
| **Add** | Adds the screenshot to the ground truth folder and adds it to a pending change list in your Source Control. |
| **Replace** | Deletes all examples of ground truth data and replaces them with the newest screenshot as the new ground truth data. |
| **Add As Alternative** | Occasionally, two images can both be correct. Perhaps due to small differences in hardware or driver or maybe even extensions the hardware supports. Because we only bucket screenshots based on Platform\_RHI\_ShaderModel, it's possible further refinement is needed. That's where **Add As Alternative** comes into play. It adds another ground truth version of the image, and when comparing images, the system will always pick the ground truth screenshot matching closest based on the metadata. This option will be grayed out if the screenshot is from an identical device. |

> [!TIP]
> Always use **Delete All Reports** before running a fresh set of tests. Because the tool accumulates individual reports over time, there's no good place for the tool to automatically clean up reports from a previous run in the applications. This ensures that you start with a clean slate before running the next tests.

### Ground Truth Screenshot

The **Ground Truth** version of your screenshot is the version that you know is correct. For screenshot comparison, the ground truth screenshot will be used as the comparison for any later screenshots that
are taken. Should the latest screenshot not match it will cause a testing failure.

The first time you run a screenshot automation test, a warning in the Message Log and the Screenshot Browser will indicate that you need to add the newly taken screenshot as your Ground Truth image.

|   |   |
| --- | --- |
| [REGION:lightbox] [/REGION] [REGION:caption] Click image for full size. [/REGION] | [REGION:lightbox] [/REGION] [REGION:caption] Click image for full size. [/REGION] |
| Message Log Warning | Screenshot Browser Warning |

In the Screenshot Browser tab, click the **Add New** button to create a change list to submit your Ground Truth image.

![Image](https://dev.epicgames.com/community/api/documentation/image/eeaff2ce-d633-4e95-b6ea-0e924f6ee620)

> [!NOTE]
> If your **Add New** button is grayed out, make sure you're connected to your source control to enable it.

## Screenshot Comparison View

From the Screenshot Comparison browser, if you click on any of the images, a window will open that enables you to blend between the ground truth and the incoming image. This makes it easier to see all the differences in context with one another.

![Image](https://dev.epicgames.com/community/api/documentation/image/6e20190b-9839-411b-8da4-1ac680e7a08b)

The three images here (from left to right) are as follows:

- **Ground Truth** is the image that you know to be correct.
- **Difference** is the difference between the two images used for the comparison slider.
- **Incoming** is the latest captured screenshot after an automation test has been run.

![Image](https://dev.epicgames.com/community/api/documentation/image/417e79c2-e0af-42b1-908c-0e2b00eb2c39)

*Click image for full size.*

Click on any of the three images to open the comparison slider window. This screen enables you to drag the slider between the Ground Truth and the Incoming captured screenshot for comparison.

![Ground Truth](https://dev.epicgames.com/community/api/documentation/image/099a938a-e97a-4db5-8a95-185c88d0a549)

_Ground Truth_

![New Screenshot](https://dev.epicgames.com/community/api/documentation/image/3dbb5213-c738-4203-85cf-ffb3b4747dc7)

_New Screenshot_

In this example, there is a noticeable difference between the set Ground Truth image that is known to be correct and the latest run automation test that capturing the Incoming screenshot.

## Screenshot Workflow

1. You will start by picking a method that you would like to use to take the screenshot: [Screenshot Functional Test Actor](screenshot-comparison-tool-in-unreal-engine.md) [Taking a screenshot as part of another Functional Test](screenshot-comparison-tool-in-unreal-engine.md)
2. When you run the test locally, or on a build farm, you will receive a warning letting you know that you need to approve the first screenshot. ![Image](https://dev.epicgames.com/community/api/documentation/image/fccd78ea-ff0e-408a-a695-f8ad1ea90c14) *Click image for full size.* In the **Screenshot Browser**, you add it as the Ground Truth image by clicking **Add New**. ![Image](https://dev.epicgames.com/community/api/documentation/image/e82c0e79-59dc-4a7f-a5a0-faaae86ff356) *Click image for full size.* > [!NOTE] > For other platforms, the build farm can take care of the initial screenshot and you can remotely approve the screenshots taken on those platforms by providing the network path in the Screenshot Browser, which appears at the top of the automation report.
3. The next time you run a **Screenshot Comparison** test, the screenshots should pass or fail. Use the **Screenshot Browser** to select a screenshot test and compare the differences.

![Image](https://dev.epicgames.com/community/api/documentation/image/ac6ec161-663a-4d29-bccf-f91782320181)

*Click image for full size.*

For ones that fail, they will automatically show up in the Screenshot Browser tab for comparison so that you can choose to **Replace** or **Add as alternative** to the Ground Truth image.

![Image](https://dev.epicgames.com/community/api/documentation/image/59012b89-6557-4444-9151-e10221cfb0d8)

*Click image for full size.*

> [!NOTE]
> If you are using [Source Control](source-control-in-unreal-engine.md), the Screenshot Browser will add them to a pending change list so that you the images can be checked in after the tests complete.
