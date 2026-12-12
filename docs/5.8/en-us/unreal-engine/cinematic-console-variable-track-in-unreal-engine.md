# Console Variable Track

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/cinematic-console-variable-track-in-unreal-engine

> Application Version: 5.8

In some cinematic sequences, you may find it necessary to adjust render settings (or other settings) through console variables. You can do this using the **Console Variable Track**. Editing console variables in track form can be helpful for projects that are real-time, or require changes mid-way through a sequence. For cases where you are rendering your sequence, you may want to instead use [Movie Render Queue's](https://dev.epicgames.com/documentation/404) global or per-shot [console variable render settings](https://dev.epicgames.com/documentation/unreal-engine/cinematic-rendering-image-quality-settings-in-unreal-engine?application_version=5.8#consolevariables).

#### Prerequisites

* You have an understanding of [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/how-to-make-movies-in-unreal-engine?application_version=5.8), and its [Interface](https://dev.epicgames.com/documentation/404).

## Creation

To add a Console Variable Track to your sequence, click the **Track (+)** dropdown and select **Console Variable Track**.

![create console variable track](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/2cddfc77-0048-4f4d-b9ca-0bbb4cdaf504/create1.png)

The Console Variable Track works by applying console variables over a range of time using [Sections](https://dev.epicgames.com/documentation/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.8#sections). To create a console variable section, click **Section (+)** located on the track. Similar to most Sections, console variable Sections can be trimmed, edited, and moved within the timeline region.

![add console variable section](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/cad30a56-f4a4-433c-8fdd-cbc7e97999f0/create2.png)

## Usage

To make console variables execute during the section's duration, right-click on the section and locate the **Properties > Console Variables** property.

![console variable properties](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/cbfead58-61ad-42ad-845f-3405d2f01bff/usage1.png)

You can add console variables to the Console Variables property by typing in the field next to it. To add multiple variables to a single section, separate each variable with a **comma (,)** in the text field.

![console variable example](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/5974a699-f86b-428c-af6b-53e9e499b6cd/usage2.png)

Once your variables are added to the section, you can scrub or play the sequence to preview the effects. As with normal default section behavior, the previous console variable values are restored when the section ends.

![console variable results](https://d1iv7db44yhgxn.cloudfront.net/documentation/images/d5e229b4-8701-454e-be85-1cf930c423f6/usage3.gif)
