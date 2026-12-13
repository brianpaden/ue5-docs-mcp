# Keyframing

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-animation-keyframes-in-unreal-engine

> Application Version: 5.8

Animate objects, actors, and properties in Sequencer by keyframing them and utilizing sections.

Tracks and content in Sequencer are animated by creating **Keyframes** (also referred to as **Keys**) with defined properties at specific points along the timeline. When the playhead reaches a key in the timeline, the properties are updated to the values defined at those points. Properties can either gradually change (interpolate) between keyframes, or change immediately to the specified value upon reaching the keyframe (no interpolation).

Keyframes and track states reside within grouped containers, called **Sections**. Sections are time ranges in which the track is being evaluated by Sequencer. They can either have an infinite or finite length, and also can be moved, trimmed, or blended.

This guide provides an overview of animation keyframing in Sequencer, and how sections enhance the animation feature set.

#### Prerequisites

- You have an understanding of [Sequencer](how-to-make-movies-in-unreal-engine.md) and its [Interface](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor).

## Keyframes

Similar to most animation software, objects are animated in Sequencer by creating keyframes within the timeline. Keyframes enable the animation of an object's position, color and other attributes. Most Actor properties can be animated in Sequencer, and therefore also be keyframed.

![keyframe example](https://dev.epicgames.com/community/api/documentation/image/8ee1d13c-7e93-4cad-928b-86acb6f75fe6)

### Creation

There are a variety of ways to create keyframes in Sequencer. In most cases when a keyframe is created, it will be created at the location of the [Playhead](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor#Playhead). If the playhead is at the same location as an existing keyframe when placing a new keyframe, it will be overwritten with the new keyframe.

| Keyframe Creation Method | Image |
| --- | --- |
| Clicking the **Add Key** button on a track. | ![add key](https://dev.epicgames.com/community/api/documentation/image/3311ce65-165e-4bdb-b38d-e7313e24b32d) |
| Clicking the **Add Key** button next to a property in the selected Actor's Details panel. > [!NOTE] > The Actor or track does not need to be added to Sequencer for this to work. If it isn't added, it will automatically be added to Sequencer and keyframed. | ![add key details](https://dev.epicgames.com/community/api/documentation/image/bf46e083-8709-48a0-8c95-59410499eef8) |
| Pressing **Enter** on your keyboard will place keys on the selected tracks. > [!NOTE] > If you have an Actor track selected, pressing **Enter** will create keyframes on all keyable child tracks. | ![add key enter](https://dev.epicgames.com/community/api/documentation/image/75e7d790-3ca7-42b2-9b37-19287e65ebaa) |
| Adjusting the property value displayed along the property track will add a new keyframe if the track already contains keyframes. You can either drag the property left and right to scrub its value, or click it and manually type a new value. | ![add key value change](https://dev.epicgames.com/community/api/documentation/image/a876ed2f-589c-497d-b213-81ee8a8afa84) |
| Clicking the **middle mouse button** along the track's timeline will create a keyframe at the playhead's position. The keyframe value will match the value at the playhead's position. | ![add key mmb middle mouse](https://dev.epicgames.com/community/api/documentation/image/61aee011-7741-4dcf-b22a-8b40c7b4ac22) |
| Pressing **S** with an Actor selected creates a **[Transform Track](cinematic-transform-and-property-tracks-in-unreal-engine.md)** (if one does not already exist) and creates a keyframe with its current **Location**, **Rotation** and **Scale** properties. > [!NOTE] > This command also works if your window focus is on the viewport, mirroring Maya's keyframing hotkeys. It also will automatically add any Actor to Sequencer, if they currently are not being referenced inside your sequence. | ![add key s](https://dev.epicgames.com/community/api/documentation/image/27125e00-281c-4864-b277-71c945a68f19) |
| Pressing **Shift + W** with an Actor selected creates a Transform track (if one does not already exist) and keyframes the **Location** property only. | ![keyframe location only](https://dev.epicgames.com/community/api/documentation/image/c7ae19c9-3368-4427-bffb-42ccb12b826c) |
| Pressing **Shift + E** with an Actor selected creates a Transform track (if one does not already exist) and keyframes the **Rotation** property only. | ![keyframe rotation only](https://dev.epicgames.com/community/api/documentation/image/c17cb7d2-ba09-46af-bedd-739601f31762) |
| Pressing **Shift + R** with an Actor selected creates a Transform track (if one does not already exist) and keyframes the **Scale** property only. | ![keyframe rotation only](https://dev.epicgames.com/community/api/documentation/image/85e94f66-4359-496c-84ee-f7632c813c44) |

#### Auto Key

Keyframes can also be set up to create automatically whenever you change an Actor's properties, which is known as **Auto Keying**. To use Auto Key, you must enable the [Auto Key](sequencer-cinematic-toolbar-in-unreal-engine.md) button in the [Sequencer Toolbar](sequencer-cinematic-toolbar-in-unreal-engine.md).

Once enabled, modifying Actor properties will cause new keyframes to be created.

[Video: V_m6J44w](https://dev.epicgames.com/community/api/cms/videos/V_m6J44w/embed.html)

> [!NOTE]
> The track you are auto keying must already have keyframes present in order to automatically create new keyframes. An empty track will not be auto keyed.

You can also open the [Keyframe Options Menu](sequencer-cinematic-toolbar-in-unreal-engine.md) to change the number of keyframes that are automatically created when channel keyframes are being auto keyed. Channel keyframes are property types made up of several properties, such as [Vectors](cinematic-transform-and-property-tracks-in-unreal-engine.md) or [Transform](cinematic-transform-and-property-tracks-in-unreal-engine.md).

![auto key settings](https://dev.epicgames.com/community/api/documentation/image/7154c41d-f850-46c7-8f63-895da91a6cfc)

| Auto Key Option | Description |
| --- | --- |
| **Key All** | All channels and groups will be keyframed when a value is changed. For example, in transform, if you only edit the X-Location property of an Actor, then keyframes will be set on the full XYZ **Location** channels as well as all channels in **Scale** and **Rotation**. |
| **Key Group** | All axes within a channel will be keyframed when a value is changed. For example, in transform, if you only edit just the X-Location property of an Actor, then keyframes will be set on the full XYZ **Location** channels. |
| **Key Changed** | Only the axis that changes will be keyed. For example, in transform, if you only edit the X-Location property of an Actor, then only the X-Location channel will be keyframed. |

#### Duplication and Copy Paste

Keyframes can be created by duplication and copy / paste methods. You can duplicate a keyframe by right-clicking it and selecting **Duplicate** or by pressing **Ctrl+D**. Doing this will create a duplicate keyframe at the same location as the original.

You can also duplicate a keyframe by holding **Alt** and dragging a key, or group of selected keys along the timeline.

![keyframe alt copy duplicate](https://dev.epicgames.com/community/api/documentation/image/b9314ba1-2053-4ec1-9130-4d5124fad766)

Keyframes can be copied and pasted using standard **Cut** / **Copy** / **Paste** commands. You can either right-click a keyframe and select one of these commands, or use the **Ctrl + X**, **Ctrl + C,** **Ctrl + V** hotkeys on a selected keyframe or group of keyframes. When keyframes are pasted, the left-most keyframe will paste at the same location as the playhead, and the keyframe group (if multiple keys were copied) will be placed relative to that location.

![keyframe copy paste](https://dev.epicgames.com/community/api/documentation/image/7dc4fc8b-4a44-4664-a4ea-5de4ecf1e505)

### Selection and Movement

Keyframes are selected by clicking them individually or by dragging a marquee selection around a group of keyframes. Keyframes from other tracks can be included in your selection when using marquee selection, and are highlighted when included within the marquee selection box.

![keyframe selection](https://dev.epicgames.com/community/api/documentation/image/7298d752-8d9a-4124-8ea9-03ea4ca2ab64)

You can change the time of a keyframe by dragging it left and right. Multiple selected keys can also be moved relative to each other.

![move keyframe](https://dev.epicgames.com/community/api/documentation/image/07bf0639-20b7-4aa1-9c23-453e8c970d3b)

> [!NOTE]
> By default, the timeline [Playhead](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor#Playhead) will automatically snap to a selected keyframe, and will continuously snap to the keyframe while dragging it along the timeline. You can change this behavior by disabling both the **Snap to the Pressed Key** and **Snap to the Dragged Key** settings in the [Snapping](sequencer-cinematic-toolbar-in-unreal-engine.md) toolbar menu.

Use **Ctrl + ]** and **Ctrl + [** to select all keyframes to the left or right of the playhead's location.

![select keyframe forward backward](https://dev.epicgames.com/community/api/documentation/image/8e2d13b4-5daf-4ebd-8079-eb2bf434516d)

### Layer Bars

To assist with movement and scaling of multiple keyframes at the same time, you can utilize **Layer Bars** to manipulate your keyframes. When multiple keyframes or sections exist on your Actor or Component, this bar will appear along the header track of the object which you can move and trim.

![sequencer layer bars](https://dev.epicgames.com/community/api/documentation/image/320d83f3-dd25-4a19-86b0-7a9ba3ad6979)

Dragging the center portion of the bar moves all child keyframes and sections in a grouped manner. Dragging the edges will scale the keyframes and sections relative to that edge.

![manipulate layer bar](https://dev.epicgames.com/community/api/documentation/image/d7b80aec-c328-4889-8381-32e6fbf5e838)

> [!NOTE]
> Layer Bars are hierarchical and will appear on lower Component Tracks, and also [Folder Tracks](organize-cinematic-tracks-in-unreal-engine.md). Manipulating them at any of these points will appropriately manipulate keys, sections, and other Layer Bars of all Actors within. This makes it easier to manipulate keyframes on your Actors without needing to expand to the tracks to do so.
>
> [Video: V_ZLtgxP](https://dev.epicgames.com/community/api/cms/videos/V_ZLtgxP/embed.html)

You can enable or disable this feature by navigating to the **View Options** menu in Sequencer and selecting **Layer Bars**.

![enable or disable layer bars](https://dev.epicgames.com/community/api/documentation/image/8005f3e7-b044-4cd2-9232-762bb53fe6d5)

### Key Bars

If you want to retime neighboring pairs of keyframes, you can select and drag the line drawn between two keyframes. This will move both keyframes relative to each other. This method of manipulating keyframes can be useful to save time from multi-selecting each key individually, and preserving custom curves between these keys.

[Video: V_sxQBkM](https://dev.epicgames.com/community/api/cms/videos/V_sxQBkM/embed.html)

You can enable or disable this feature by navigating to the **View Options** menu in Sequencer and selecting **Key Bars**.

![enable or disable key bars](https://dev.epicgames.com/community/api/documentation/image/28d50bf9-dcac-47eb-a4f2-9211025d4088)

### Interpolation

Keyframes can either **Interpolate** or **not Interpolate**. Keys that interpolate will gradually change the values of the property they are animating over time, while keyframes that don't interpolate will retain their value until the next keyframe is reached. An example of non-interpolating keyframes would be when keyframes created on an [Event Track](cinematic-event-track-in-unreal-engine.md), [Boolean Track](cinematic-transform-and-property-tracks-in-unreal-engine.md), or [Enum Track](cinematic-transform-and-property-tracks-in-unreal-engine.md)

![keyframe interpolation](https://dev.epicgames.com/community/api/documentation/image/d1947b52-ad4e-4f4c-b659-fef859abb613)

1. **Non-Interpolating Keyframes**: These keyframes are displayed using a **white diamond** shape.
2. **Interpolating Keyframes**: These keyframes are displayed using a **red circle**, or other colored shape if using different tangents.

Keyframes that interpolate can have their **tangents** adjusted. Tangents are properties on the keyframe that control the speed and easing angle of the interpolation between keyframes. Depending on the tangent type chosen, the keyframe icon will display differently to denote its tangent property

![keyframe tangent type display](https://dev.epicgames.com/community/api/documentation/image/aee4c18e-54bf-4ea8-ac3c-0454e37807a3)

There are five main types of tangents you can select:

| Tangent Name | Keyframe Icon | Description |
| --- | --- | --- |
| **Cubic (Auto)** | ![cubic auto](https://dev.epicgames.com/community/api/documentation/image/5dbe60dc-8099-46fb-9e8a-65e30e29e2bf) | The Cubic (Auto) tangent type is the default tangent type. It attempts to maintain a smooth curve between keyframes and eases both the start and end keyframes. It will automatically adjust whenever keyframes are added or moved. |
| **Cubic (User)** | ![cubic user](https://dev.epicgames.com/community/api/documentation/image/9dd82d8c-b843-4029-a450-c825c1eda4b3) | Cubic (User) is similar to Cubic (Auto), but it will lock the tangent from any further automatic edits when keyframes are added or moved. Cubic (Auto) keyframes will convert to Cubic (User) when manual tangent edits occur within the [Curve Editor](animation-curve-editor-in-unreal-engine.md). |
| **Cubic (Break)** | ![cubic break](https://dev.epicgames.com/community/api/documentation/image/0904eed7-3065-4273-8795-484550e7659a) | Cubic (User) is similar to Cubic (Auto), but its tangents are **broken**, allowing for different incoming and outgoing angles to be specified from the Curve Editor. |
| **Linear** | ![linear](https://dev.epicgames.com/community/api/documentation/image/ca752b69-19a6-40a3-9b96-26f070d49c91) | Linear tangents cause keyframes to have no smoothing or easing between them, causing abrupt starts and stops when reaching each keyframe. |
| **Constant** | ![constant](https://dev.epicgames.com/community/api/documentation/image/b880542e-af80-4235-828d-0e99002eed30) | Constant tangents function similarly to non-interpolating keyframes by maintaining their current value until the next keyframe is reached. |

You can convert an existing keyframe's tangent type by right-clicking it and selecting a tangent type from the **Key Interpolation** menu category.

![change tangent menu](https://dev.epicgames.com/community/api/documentation/image/c18a1990-95e9-4f52-a29e-7c9481637aa9)

> [!NOTE]
> Hotkeys can also be used to change a selected keyframe's tangent. Pressing **1**, **2**, **3**, **4**, or **5** on your keyboard will change the tangent to **Cubic (Auto)**, **Cubic (User)**, **Cubic (Break)**, **Linear**, or **Constant**, respectively.

The default tangent for newly created keyframes can be changed by clicking the [Keyframe Options](sequencer-cinematic-toolbar-in-unreal-engine.md) button in the Sequencer toolbar and selecting a tangent type from the **Default Key Interpolation** menu category.

![default tangent](https://dev.epicgames.com/community/api/documentation/image/d1493176-383e-40e1-9408-5a44143b4281)

### Properties

Right-clicking a keyframe and navigating to the **Properties** menu will display the keyframe's current **Property Values** and **Time**. Depending on the [Property Track](cinematic-transform-and-property-tracks-in-unreal-engine.md) being animated, the **Properties** menu display will vary according to the property.

![keyframe properties](https://dev.epicgames.com/community/api/documentation/image/abf148e3-1c2b-4955-a141-2716c2e89a60)

There are also keyframe-specific commands you can use to edit your keyframe time.

| Name | Description |
| --- | --- |
| **Set Key Time** | Selecting this will cause a new window to appear from which you can specify a new time for the keyframe. ![set key time](https://dev.epicgames.com/community/api/documentation/image/b92bbf16-7425-480c-a38d-8e224added8e) |
| **Rekey** | Snaps the keyframe to the [Playhead](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor#Playhead). ![rekey](https://dev.epicgames.com/community/api/documentation/image/cae88e4e-cbda-4471-9372-716829008440) |
| **Snap to Frame** | Snaps all selected keyframes to their nearest frame, as defined in the [Frames Per Second](sequencer-cinematic-toolbar-in-unreal-engine.md) toolbar menu. ![snap to frame](https://dev.epicgames.com/community/api/documentation/image/7bbb210b-64b6-4e7a-bcd2-9d9666170f42) |
| **Delete** | Deletes the selected keyframe. |

## Sections

In the context of keyframes and keyframing actor properties, Sections are the groups that contain keyframes. They function similar to animation layers found in other animation tools, but with some differences. While layers usually do not consider time ranges for their keyframes, Sections do, which enable features such as offsetting whole chunks of keyframe data easily, without needing to select and move every keyframe individually. All keyframes reside within sections, either infinite or finite in length.

![sections example](https://dev.epicgames.com/community/api/documentation/image/3b71c173-0aca-4c74-81bb-273268b8a46d)

Additionally, while keyframes occupy only single frames within the timeline, sections occupy a range of time. As such, any animatable track that produces its content from ranges of time is using Sections. This includes tracks such as the [Animation Track](cinematic-animation-track-in-unreal-engine.md), [Subsequence Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.8), or [Audio Track](cinematic-audio-track-in-unreal-engine.md).

![sections example](https://dev.epicgames.com/community/api/documentation/image/23118abb-4c49-47ba-83d0-67a21bd2ce1e)

### Creation

A section with infinite length is created automatically whenever a keyframable track is created. You can more clearly see this section by right-clicking an empty space of the section, navigating to the **Properties** menu and unlocking the **Section Range Start** and **Section Range End** properties. This will convert the section to a finite length, in order to view and manipulate it.

[Video: V_11g44b](https://dev.epicgames.com/community/api/cms/videos/V_11g44b/embed.html)

Additional sections can be added by clicking the **Section (+)** button on the track. You can choose which [Blend Type](creating-animation-keyframes-in-unreal-engine.md#blend-types) to use for this new section. Additional sections created after the initial one will be created with finite range.

![add new section](https://dev.epicgames.com/community/api/documentation/image/97ce0665-3099-4110-bf35-38f727da173a)

### Interaction and Display

Finite sections can be moved and resized by dragging them or their edges. You can move them between tracks as well by dragging them up and down in the timeline.

![edit section](https://dev.epicgames.com/community/api/documentation/image/1defb493-47d4-4920-8d2b-f0bf031fa897)

Use **Alt + ]** and **Alt +[** to trim or loop sections to the current playhead time. If you select the main header track beforehand, then all child sections will trim or loop to the playhead.

[Video: V_P8bkaR](https://dev.epicgames.com/community/api/cms/videos/V_P8bkaR/embed.html)

You can also time scale sections, which will scale the keyframes proportionally to the scale amount. Hold **Ctrl** and drag the edge of a section to timescale a section. Time scaling is denoted by a **clock icon** beside your cursor when holding **Ctrl** and hovering over the left or right edge of a section.

![time scale section](https://dev.epicgames.com/community/api/documentation/image/de4ef2ba-24ef-47d6-80d6-7f31afb5f972)

When multiple sections exist on a property, only one of them can receive keyframes (when keyframing by pressing **S** or **Enter**). This section is displayed with a **green outline** around its border to denote that it is the section designated to receive new keyframes. Typically, the most recently created section will be the one receiving keyframes.

![section green outline](https://dev.epicgames.com/community/api/documentation/image/05a518a1-aa10-4165-8157-0c116e81c2e0)

You can change which section will receive keyframes by right-clicking a section and selecting **Key This Section**.

![key this section](https://dev.epicgames.com/community/api/documentation/image/2b8ef064-53ff-477d-b4ed-f28ed5457bb7)

Custom colors can be applied to sections if you want to differentiate them from their default color scheme. To change the color of a section, select the vertical color bar on the track header edge adjacent to the specific section you want to color code. This will open the **Color Picker** where you can select a different color. Click **OK** to apply the new color to the section.

![change section color](https://dev.epicgames.com/community/api/documentation/image/2d87f958-1a07-4997-9de6-c68b8262fc8f)

### Show Curves

To assist with visualizing your animation data, you can also enable your curves to be displayed in-line on the section. To do this, right-click on a section and select **Curve Channels > Display**, then enable **Show Curve**.

![show curves](https://dev.epicgames.com/community/api/documentation/image/b352f463-3ac2-4df1-8da6-c930f96045fe)

You can modify the curve display using the following options in the **Display** menu:

| Name | Description |
| --- | --- |
| **Show Curve** | Enables or disables showing curves in this section. |
| **Key Area Curve Normalized** | If enabled, this adjusts the curves range to display normalized, relative to the height of the track defined by **Key Area Height**. If disabled, curves will show in absolute terms. |
| **Key Area Curve Range** | The range of the curve if **Key Area Curve Normalized** is disabled. |
| **Key Area Height** | The height of the track if **Show Curve** is enabled. You must restart Sequencer for this to update. |

### Data and Evaluation Range

Even without keyframes, Sequencer sections provide a static evaluation of an Actor's properties. This can be useful if you want to set properties on Actors and have Sequencer store them, without needing to set keyframes. This can be done by ensuring your playhead is on the section range for that property (if it is finite), then change the property. You should see the property change between its default level value and the sequencer section when playing or scrubbing over the section boundaries.

[Video: V_krfp1b](https://dev.epicgames.com/community/api/cms/videos/V_krfp1b/embed.html)

You can also blend sections by dragging the top corner edge of a section, which enables the ability to blend any property from its current value to that section's value.

[Video: V_H0qJGi](https://dev.epicgames.com/community/api/cms/videos/V_H0qJGi/embed.html)

### Blending

You can adjust the **start** and **end** blend curves of a section by selecting and moving the blend curve handle located on the upper portion of a section's edge. A curve symbol will appear above the cursor to aid your selection accuracy.

![section blend icon](https://dev.epicgames.com/community/api/documentation/image/547d6147-024f-4c7f-8328-a31360f5938f)

Right-clicking a blend curve will reveal the additional context menu commands.

![easing curve blend curve menu](https://dev.epicgames.com/community/api/documentation/image/54eb5c39-fef6-4908-94ab-be8928715bba)

| Name | Description |
| --- | --- |
| **Easing Length** | The length of the blend curve. Enabling **Auto** causes the blend curve to return to the default behavior and support automatic length calculation when sections are intersecting. ![blend curve length](https://dev.epicgames.com/community/api/documentation/image/aeb90375-85ee-48ea-8003-0fc5babafe4b) |
| **Method** | **Method** controls the type of curves to apply to the blend, and enables custom external blends based on functions. |
| **Options** | The Options menu will display a list of curve shapes that you can apply to your blend curve. Selecting one of these will replace your current curve shape with the selected curve. ![blend curve shape](https://dev.epicgames.com/community/api/documentation/image/3a86c8c8-f7b3-4af4-a05f-e2f62045be8d) |

Sections can also blend between other sections by dragging them on top of each other. Doing this will blend the resulting keyframe values for the duration of the overlapping region.

![blend sections together](https://dev.epicgames.com/community/api/documentation/image/bf0ba9ba-44a4-4f2d-82b8-73229600b937)

Sections that overlap show keyframes from only a single section. You can adjust which section's keys are showing by using the **Order** context menu commands to re-order section displays forward or backward.

![section order display](https://dev.epicgames.com/community/api/documentation/image/47a2c006-5737-4d16-8015-47744b275dbe)

### Blend Types

When creating sections or viewing the **Blend Type** menu, there are different blending modes to apply to your sections. These modes affect how your sections interact with each other, or the value that results from animating a property.

![section blend type](https://dev.epicgames.com/community/api/documentation/image/a3a34122-3fa3-4a80-8a91-7b9bdbe7960d)

The following blend types can be chosen:

| Name | Description |
| --- | --- |
| **Absolute** | Sets the property to the absolute value defined by the section or keyframe. If multiple absolute sections are set up to animate the same value, then the value will blend equally between them. |
| **Additive** | Adds the amount defined by the section or keyframe to the current properties. These values stack additively with other sections. |
| **Relative** | Applies this value as a sum total of all other additives and the initial value before animation. |
| **Additive from Base** | The first keyframe of this section will be equal to the current value of the property it is animating at that time. Subsequent keyframes will animate the property relative to that initial point. |

> [!NOTE]
> When hovering your cursor over a section with a blend type other than **Absolute**, it will display the blend type name on the section bar.
>
> ![section blend type name display](https://dev.epicgames.com/community/api/documentation/image/e5ec298d-56db-4a6e-a14f-388c57f7304a)

### Time Warp

You can add a [Time Warp](time-warp-track-in-unreal-engine.md) curve to a section to adjust the playback rate of the section. You can choose either a Play Rate Curve, which sets a fixed play rate that can't be keyframed, or a Time Warp Curve, which has a variable play rate that can be animated using keyframes.

To add Time Warp to a section, follow these steps:

1. In Sequencer, click the **Add (+)** button on a section.
2. Click **Add Time Warp**, then click either **Play Rate Curve** or **Time Warp Curve**.

**Time Warp** and **Play Rate** curves appear as a channel on the section. Each channel can be muted by clicking the mute button (1). Each channel also has an icon (2) that indicates there is an operation where the curve is affecting this section.

![The mute button and the operation icon](https://dev.epicgames.com/community/api/documentation/image/273328eb-7f6e-4d6d-b5c0-1e5813531df8)

### Adding Conditions

Adding a condition to a section controls the active state of the section.

To add a condition to a section, follow these steps:

1. Click the section in **Sequencer**.
2. In the **Selection** panel, select a condition from the Condition dropdown.

You can either pick an existing condition class, or create a custom condition class. The existing condition classes include the following:

- **Group Condition**: Set multiple conditions using logic gates.
- **Platform Condition**: Set whether the section is active on different platforms.
- **Scalability Condition**: Set whether the section is active on different scalability levels, based on the engine scalability settings.

Every condition has the following options:

- **Editor Force True**: A checkbox that forces the condition to always be true while playing in the editor. In play outside of the editor, the checkbox status is ignored.
- **Invert**: A checkbox that will invert the condition result behavior. For example, if the condition returns false, then the active state is set to true.

You can also create a custom condition class, either in the level sequence Director Blueprint or a custom Blueprint. Both options can be found in the Condition dropdown:

- To create a custom condition in the Director Blueprint, click **Director Blueprint Condition** > **Create New Condition Endpoint**.
- To create a custom condition Blueprint class, click **Condition Class** > **Create new Condition Blueprint Class**.

Sections that have conditions have a condition icon on the left side of the section row.

![The condition icon on the left side of the section row](https://dev.epicgames.com/community/api/documentation/image/951e7bd2-1d34-4595-8393-636d6a348b09)

By default, conditions work for sections that have been converted to ECS.

#### Creating a Custom Condition

When the user creates a custom condition in the Director Blueprint, it creates a new function named **Evaluate Condition**. For Blueprint asset conditionals, it will create a function override for **On Evaluate Condition**.

![The On Evaluate Condition node and the Return Node in the Blueprint editor](https://dev.epicgames.com/community/api/documentation/image/ca4668dd-c690-4423-b732-fa0d00652a7d)

On the **On Evaluate Condition** node, the **Condition Context** pin has a struct that breaks out into the following pins:

- **World Context**: The world context object instance where the condition is being evaluated.
- **Binding**: The binding where this condition exists.
- **Bound Objects**: An array of the objects bound by the binding.

![The World Context, Binding, and Bound Object pins under Condition Context](https://dev.epicgames.com/community/api/documentation/image/87507ebb-2fe8-4182-8ec9-0329ae8bb240)

To pass the result, pass the **Return Value** bool to the **Return Node**. Here are some examples:

![The example condition described in the caption](https://dev.epicgames.com/community/api/documentation/image/6a07ce8d-9a2b-43e4-a08a-17e8637d44ea)

_This condition checks whether the binding is a static mesh actor and whether the static mesh is a cube._

![The example condition described in the caption](https://dev.epicgames.com/community/api/documentation/image/9521ff71-285e-4b63-9d9b-9e9968fa9c2c)

_This condition checks the current game instance to see whether the player is hurt._

Custom Director Blueprint conditions have the following settings:

- **Scope**: Sets where the condition should get its result based on the world, on the binding, or on the owner object. ![The options under Scope (Global, Binding, Owner Object)](https://dev.epicgames.com/community/api/documentation/image/5da3609b-0ce8-4836-abd5-89fbc7ccec4c)

- Check Frequency: Sets whether the condition should be checked once, or on every tick. ![The options under Check Frequency (Once, On Tick)](https://dev.epicgames.com/community/api/documentation/image/45bef6b6-5df3-4904-8b2e-c732649d3260)

Blueprint conditions don't have these settings by default, but they can access these settings using function overrides.

![The function overrides for Get Check Frequency and Get Scope](https://dev.epicgames.com/community/api/documentation/image/f2abb6a3-bd1b-4d23-9fcd-d37e3b26c7ba)

### Properties

Right-clicking a section and navigating to the **Properties** menu will show the section properties.

![section properties](https://dev.epicgames.com/community/api/documentation/image/6f66be84-6ede-417c-ab9f-6e39d800f740)

| Name | Description |
| --- | --- |
| **Section Range Start** | The start time of the section. If this region is Locked, then the start time is infinite, and no value is shown. |
| **Section Range End** | The end time of the section. If this region is Locked, then the end time is infinite, and no value is shown. |
| **When Finished** | Determines what the property should do when the section finishes. **Keep State** will keep the property in the last animated value, and it will not snap back to its previous value. **Restore State** will return the property back to its state before the section animated it. **Project Default** is the default behavior, and will use the settings defined in your **DefaultEngine.ini** project file. Adding the following lines to the .ini file will set the project default. By default, it is set to Restore State. `[/Script/LevelSequence.LevelSequence]` `DefaultCompletionMode=KeepState` |
| **Timecode Source** | The timecode information for the section, if timecode is being used. You can also specify delta frames here to control offset information. |
| **Is Active** | Activates the selected section. This is similar to [Muting Tracks](animating-characters-and-objects/Sequencer/Overview/Tracks#Mute), but is used for sections instead of tracks. |
| **Is Locked** | Locks the selected section. This is similar to [Locking Tracks](animating-characters-and-objects/Sequencer/Overview/Tracks#Mute), but for sections instead of tracks. |

Right-clicking a section and navigating to the **Sections** category reveals section-specific properties and commands.

![sections context menu](https://dev.epicgames.com/community/api/documentation/image/1875f1fe-8b1b-45de-a8f9-e6ef2e75b8a6)

| Name | Description |
| --- | --- |
| **Pre/Post-Infinity** | If the section contains keyframes, this menu will display options for selecting what the animation should be doing before the first keyframe (Pre-Infinity), or after the last keyframe (Post-Infinity). These settings affect the animation for the entirety of the section. **Cycle** will repeat the keyframe animation. **Cycle with Offset** will repeat the keyframe animation, but will make each repeating starting keyframe be relative to the starting or ending keyframe value. **Oscillate** will repeat the keyframe animation by mirroring the animation backward and forward with each loop. **Linear** will cause the initial or final keyframe to determine a continuous motion. This may require setting the keyframe tangent type to **Linear**, or setting a custom tangent angle in the [Curve Editor](animation-curve-editor-in-unreal-engine.md). **Constant** is the default behavior and causes the section to maintain the initial or final keyframe value. |
| **Order** | When sections with keyframes overlap, keyframes from only one section will display on the timeline. The **Order** menu contains the following controls for sorting which sections are in front or behind. |
| **Blend Type** | Sets the [Blend Type](creating-animation-keyframes-in-unreal-engine.md#blend-types) for the selected section. |
| **Active** | Activates the selected section. This is similar to [Muting Tracks](animating-characters-and-objects/Sequencer/Overview/Tracks#Mute), but is used for sections instead of tracks. |
| **Locked** | Locks the selected section. This is similar to [Locking Tracks](animating-characters-and-objects/Sequencer/Overview/Tracks#Mute), but for sections instead of tracks. |
| **Group** | Links two or more sections together so that when one of the sections moves, they all move together. ![group section](https://dev.epicgames.com/community/api/documentation/image/bad2ce99-fcfa-4e40-98d4-32dc65d00a6a) |
| **Ungroup** | Ungroups the selected section. |
| **Delete** | Deletes the selected section. |
| **Key This Section** | Specifies this section to receive keyframes when keyframing. |
| **Trim Section Left/Right** | Trims the selected section's start or end time to the playhead position. You can also use the **Ctrl + ,** and **Ctrl + .** hotkeys. This command only trims sections and does not add section time like the **Alt + ]** and **[** commands. |
| **Split Section** | Divides the selected section into two parts at the playhead position. If the section contains keyframes, then bracketing keyframes will be created at the split point in order to maintain continuous animation up to the split. You can also use the **Ctrl + /** hotkey. ![split section](https://dev.epicgames.com/community/api/documentation/image/ac28938b-9e4d-4fa5-bb58-59931aa7d4c6) |
| **Delete Keys** | Deletes keyframes when they fall outside the section range when using the **Trim Section Left/Right** commands. |
| **Auto Size** | Sets the section's start and end times to match to the starting and ending keyframes. This command is not clickable if the section range is infinite, or if there are no keyframes in the section. |
| **Synchronize using Source Timecode** | Synchronizes multiple selected sections using the source timecode. The **first selected section** will be used as the source timecode, and subsequent selected sections will be adjusted according to their source timecode as relative to the first section. |
| **Key Interpolation** | Sets all keyframes in this section to use a specific [Tangent Type](creating-animation-keyframes-in-unreal-engine.md#interpolation). |
| **Reduce Keys** | Automatically reduces keyframes in the selected section based on the **Tolerance** value. |
| **Tolerance** | Sets how aggressive the automatic removal of keyframes should be when reducing keyframes. Higher values will cause more keyframes to be removed. |
