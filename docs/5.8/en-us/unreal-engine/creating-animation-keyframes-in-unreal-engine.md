# Keyframing

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/creating-animation-keyframes-in-unreal-engine

> Application Version: 5.8

Tracks and content in Sequencer are animated by creating **Keyframes** (also referred to as **Keys**) with defined properties at specific points along the timeline. When the playhead reaches a key in the timeline, the properties are updated to the values defined at those points. Properties can either gradually change (interpolate) between keyframes, or change immediately to the specified value upon reaching the keyframe (no interpolation).

Keyframes and track states reside within grouped containers, called **Sections**. Sections are time ranges in which the track is being evaluated by Sequencer. They can either have an infinite or finite length, and also can be moved, trimmed, or blended.

This guide provides an overview of animation keyframing in Sequencer, and how sections enhance the animation feature set.

#### Prerequisites

- You have an understanding of [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/how-to-make-movies-in-unreal-engine?application_version=5.8) and its [Interface](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor).

## Keyframes

Similar to most animation software, objects are animated in Sequencer by creating keyframes within the timeline. Keyframes enable the animation of an object's position, color and other attributes. Most Actor properties can be animated in Sequencer, and therefore also be keyframed.

![keyframe example](https://dev.epicgames.com/community/api/documentation/image/8ee1d13c-7e93-4cad-928b-86acb6f75fe6)

### Creation

There are a variety of ways to create keyframes in Sequencer. In most cases when a keyframe is created, it will be created at the location of the [Playhead](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor#Playhead). If the playhead is at the same location as an existing keyframe when placing a new keyframe, it will be overwritten with the new keyframe.

| Keyframe Creation Method | Image |
| --- | --- |
| Clicking the **Add Key** button on a track. | ![add key](https://dev.epicgames.com/community/api/documentation/image/3311ce65-165e-4bdb-b38d-e7313e24b32d) |
| Clicking the **Add Key** button next to a property in the selected Actor's Details panel. | ![add key details](https://dev.epicgames.com/community/api/documentation/image/bf46e083-8709-48a0-8c95-59410499eef8) |
| Pressing **Enter** on your keyboard will place keys on the selected tracks. | ![add key enter](https://dev.epicgames.com/community/api/documentation/image/75e7d790-3ca7-42b2-9b37-19287e65ebaa) |
| Adjusting the property value displayed along the property track will add a new keyframe if the track already contains keyframes. You can either drag the property left and right to scrub its value, or click it and manually type a new value. | ![add key value change](https://dev.epicgames.com/community/api/documentation/image/a876ed2f-589c-497d-b213-81ee8a8afa84) |
| Clicking the **middle mouse button** along the track's timeline will create a keyframe at the playhead's position. The keyframe value will match the value at the playhead's position. | ![add key mmb middle mouse](https://dev.epicgames.com/community/api/documentation/image/61aee011-7741-4dcf-b22a-8b40c7b4ac22) |
| Pressing **S** with an Actor selected creates a **[Transform Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-transform-and-property-tracks-in-unreal-engine?application_version=5.8)** (if one does not already exist) and creates a keyframe with its current **Location**, **Rotation** and **Scale** properties. | ![add key s](https://dev.epicgames.com/community/api/documentation/image/27125e00-281c-4864-b277-71c945a68f19) |
| Pressing **Shift + W** with an Actor selected creates a Transform track (if one does not already exist) and keyframes the **Location** property only. | ![keyframe location only](https://dev.epicgames.com/community/api/documentation/image/c7ae19c9-3368-4427-bffb-42ccb12b826c) |
| Pressing **Shift + E** with an Actor selected creates a Transform track (if one does not already exist) and keyframes the **Rotation** property only. | ![keyframe rotation only](https://dev.epicgames.com/community/api/documentation/image/c17cb7d2-ba09-46af-bedd-739601f31762) |
| Pressing **Shift + R** with an Actor selected creates a Transform track (if one does not already exist) and keyframes the **Scale** property only. | ![keyframe rotation only](https://dev.epicgames.com/community/api/documentation/image/85e94f66-4359-496c-84ee-f7632c813c44) |

#### Auto Key

Keyframes can also be set up to create automatically whenever you change an Actor's properties, which is known as **Auto Keying**. To use Auto Key, you must enable the [Auto Key](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8) button in the [Sequencer Toolbar](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8).

Once enabled, modifying Actor properties will cause new keyframes to be created.

[Video: V_m6J44w](https://dev.epicgames.com/community/api/cms/videos/V_m6J44w/embed.html)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The track you are auto keying must already have keyframes present in order to automatically create new keyframes. An empty track will not be auto keyed.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

You can also open the [Keyframe Options Menu](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8) to change the number of keyframes that are automatically created when channel keyframes are being auto keyed. Channel keyframes are property types made up of several properties, such as [Vectors](https://dev.epicgames.com/documentation/unreal-engine/cinematic-transform-and-property-tracks-in-unreal-engine?application_version=5.8) or [Transform](https://dev.epicgames.com/documentation/unreal-engine/cinematic-transform-and-property-tracks-in-unreal-engine?application_version=5.8).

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

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "By default, the timeline <a href=\"animating-characters-and-objects/Sequencer/Overview/ReferenceEditor#Playhead\">Playhead</a> will automatically snap to a selected keyframe, and will continuously snap to the keyframe while dragging it along the timeline. You can change this behavior by disabling both the <strong>Snap to the Pressed Key</strong> and <strong>Snap to the Dragged Key</strong> settings in the <a data-document-id=\"3231539\" href=\"https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8\">Snapping</a> toolbar menu.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

Use **Ctrl + ]** and **Ctrl + [** to select all keyframes to the left or right of the playhead's location.

![select keyframe forward backward](https://dev.epicgames.com/community/api/documentation/image/8e2d13b4-5daf-4ebd-8079-eb2bf434516d)

### Layer Bars

To assist with movement and scaling of multiple keyframes at the same time, you can utilize **Layer Bars** to manipulate your keyframes. When multiple keyframes or sections exist on your Actor or Component, this bar will appear along the header track of the object which you can move and trim.

![sequencer layer bars](https://dev.epicgames.com/community/api/documentation/image/320d83f3-dd25-4a19-86b0-7a9ba3ad6979)

Dragging the center portion of the bar moves all child keyframes and sections in a grouped manner. Dragging the edges will scale the keyframes and sections relative to that edge.

![manipulate layer bar](https://dev.epicgames.com/community/api/documentation/image/d7b80aec-c328-4889-8381-32e6fbf5e838)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Layer Bars are hierarchical and will appear on lower Component Tracks, and also <a data-document-id=\"3231638\" href=\"https://dev.epicgames.com/documentation/unreal-engine/organize-cinematic-tracks-in-unreal-engine?application_version=5.8\">Folder Tracks</a>. Manipulating them at any of these points will appropriately manipulate keys, sections, and other Layer Bars of all Actors within. This makes it easier to manipulate keyframes on your Actors without needing to expand to the tracks to do so.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "video",
      "video_id": "V_ZLtgxP",
      "provider": "kaltura",
      "caption": "",
      "autoplay": false,
      "loop": false,
      "width": null,
      "video": {
        "height": 350,
        "width": 750,
        "identifier": "V_ZLtgxP"
      },
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

You can enable or disable this feature by navigating to the **View Options** menu in Sequencer and selecting **Layer Bars**.

![enable or disable layer bars](https://dev.epicgames.com/community/api/documentation/image/8005f3e7-b044-4cd2-9232-762bb53fe6d5)

### Key Bars

If you want to retime neighboring pairs of keyframes, you can select and drag the line drawn between two keyframes. This will move both keyframes relative to each other. This method of manipulating keyframes can be useful to save time from multi-selecting each key individually, and preserving custom curves between these keys.

[Video: V_sxQBkM](https://dev.epicgames.com/community/api/cms/videos/V_sxQBkM/embed.html)

You can enable or disable this feature by navigating to the **View Options** menu in Sequencer and selecting **Key Bars**.

![enable or disable key bars](https://dev.epicgames.com/community/api/documentation/image/28d50bf9-dcac-47eb-a4f2-9211025d4088)

### Interpolation

Keyframes can either **Interpolate** or **not Interpolate**. Keys that interpolate will gradually change the values of the property they are animating over time, while keyframes that don't interpolate will retain their value until the next keyframe is reached. An example of non-interpolating keyframes would be when keyframes created on an [Event Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-event-track-in-unreal-engine?application_version=5.8), [Boolean Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-transform-and-property-tracks-in-unreal-engine?application_version=5.8), or [Enum Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-transform-and-property-tracks-in-unreal-engine?application_version=5.8)

![keyframe interpolation](https://dev.epicgames.com/community/api/documentation/image/d1947b52-ad4e-4f4c-b659-fef859abb613)

1. **Non-Interpolating Keyframes**: These keyframes are displayed using a **white diamond** shape.
2. **Interpolating Keyframes**: These keyframes are displayed using a **red circle**, or other colored shape if using different tangents.

Keyframes that interpolate can have their **tangents** adjusted. Tangents are properties on the keyframe that control the speed and easing angle of the interpolation between keyframes. Depending on the tangent type chosen, the keyframe icon will display differently to denote its tangent property

![keyframe tangent type display](https://dev.epicgames.com/community/api/documentation/image/aee4c18e-54bf-4ea8-ac3c-0454e37807a3)

There are five main types of tangents you can select:

| Tangent Name | Keyframe Icon | Description |
| --- | --- | --- |
| **Cubic (Auto)** | ![cubic auto](https://dev.epicgames.com/community/api/documentation/image/5dbe60dc-8099-46fb-9e8a-65e30e29e2bf) | The Cubic (Auto) tangent type is the default tangent type. It attempts to maintain a smooth curve between keyframes and eases both the start and end keyframes. It will automatically adjust whenever keyframes are added or moved. |
| **Cubic (User)** | ![cubic user](https://dev.epicgames.com/community/api/documentation/image/9dd82d8c-b843-4029-a450-c825c1eda4b3) | Cubic (User) is similar to Cubic (Auto), but it will lock the tangent from any further automatic edits when keyframes are added or moved. Cubic (Auto) keyframes will convert to Cubic (User) when manual tangent edits occur within the [Curve Editor](https://dev.epicgames.com/documentation/unreal-engine/animation-curve-editor-in-unreal-engine?application_version=5.8). |
| **Cubic (Break)** | ![cubic break](https://dev.epicgames.com/community/api/documentation/image/0904eed7-3065-4273-8795-484550e7659a) | Cubic (User) is similar to Cubic (Auto), but its tangents are **broken**, allowing for different incoming and outgoing angles to be specified from the Curve Editor. |
| **Linear** | ![linear](https://dev.epicgames.com/community/api/documentation/image/ca752b69-19a6-40a3-9b96-26f070d49c91) | Linear tangents cause keyframes to have no smoothing or easing between them, causing abrupt starts and stops when reaching each keyframe. |
| **Constant** | ![constant](https://dev.epicgames.com/community/api/documentation/image/b880542e-af80-4235-828d-0e99002eed30) | Constant tangents function similarly to non-interpolating keyframes by maintaining their current value until the next keyframe is reached. |

You can convert an existing keyframe's tangent type by right-clicking it and selecting a tangent type from the **Key Interpolation** menu category.

![change tangent menu](https://dev.epicgames.com/community/api/documentation/image/c18a1990-95e9-4f52-a29e-7c9481637aa9)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Hotkeys can also be used to change a selected keyframe's tangent. Pressing <strong>1</strong>, <strong>2</strong>, <strong>3</strong>, <strong>4</strong>, or <strong>5</strong> on your keyboard will change the tangent to <strong>Cubic (Auto)</strong>, <strong>Cubic (User)</strong>, <strong>Cubic (Break)</strong>, <strong>Linear</strong>, or <strong>Constant</strong>, respectively.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

The default tangent for newly created keyframes can be changed by clicking the [Keyframe Options](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8) button in the Sequencer toolbar and selecting a tangent type from the **Default Key Interpolation** menu category.

![default tangent](https://dev.epicgames.com/community/api/documentation/image/d1493176-383e-40e1-9408-5a44143b4281)

### Properties

Right-clicking a keyframe and navigating to the **Properties** menu will display the keyframe's current **Property Values** and **Time**. Depending on the [Property Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-transform-and-property-tracks-in-unreal-engine?application_version=5.8) being animated, the **Properties** menu display will vary according to the property.

![keyframe properties](https://dev.epicgames.com/community/api/documentation/image/abf148e3-1c2b-4955-a141-2716c2e89a60)

There are also keyframe-specific commands you can use to edit your keyframe time.

| Name | Description |
| --- | --- |
| **Set Key Time** | Selecting this will cause a new window to appear from which you can specify a new time for the keyframe. ![set key time](https://dev.epicgames.com/community/api/documentation/image/b92bbf16-7425-480c-a38d-8e224added8e) |
| **Rekey** | Snaps the keyframe to the [Playhead](animating-characters-and-objects/Sequencer/Overview/ReferenceEditor#Playhead). ![rekey](https://dev.epicgames.com/community/api/documentation/image/cae88e4e-cbda-4471-9372-716829008440) |
| **Snap to Frame** | Snaps all selected keyframes to their nearest frame, as defined in the [Frames Per Second](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8) toolbar menu. ![snap to frame](https://dev.epicgames.com/community/api/documentation/image/7bbb210b-64b6-4e7a-bcd2-9d9666170f42) |
| **Delete** | Deletes the selected keyframe. |

## Sections

In the context of keyframes and keyframing actor properties, Sections are the groups that contain keyframes. They function similar to animation layers found in other animation tools, but with some differences. While layers usually do not consider time ranges for their keyframes, Sections do, which enable features such as offsetting whole chunks of keyframe data easily, without needing to select and move every keyframe individually. All keyframes reside within sections, either infinite or finite in length.

![sections example](https://dev.epicgames.com/community/api/documentation/image/3b71c173-0aca-4c74-81bb-273268b8a46d)

Additionally, while keyframes occupy only single frames within the timeline, sections occupy a range of time. As such, any animatable track that produces its content from ranges of time is using Sections. This includes tracks such as the [Animation Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-animation-track-in-unreal-engine?application_version=5.8), [Subsequence Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.8), or [Audio Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-audio-track-in-unreal-engine?application_version=5.8).

![sections example](https://dev.epicgames.com/community/api/documentation/image/23118abb-4c49-47ba-83d0-67a21bd2ce1e)

### Creation

A section with infinite length is created automatically whenever a keyframable track is created. You can more clearly see this section by right-clicking an empty space of the section, navigating to the **Properties** menu and unlocking the **Section Range Start** and **Section Range End** properties. This will convert the section to a finite length, in order to view and manipulate it.

[Video: V_11g44b](https://dev.epicgames.com/community/api/cms/videos/V_11g44b/embed.html)

Additional sections can be added by clicking the **Section (+)** button on the track. You can choose which [Blend Type](https://dev.epicgames.com/documentation/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.8#blend-types) to use for this new section. Additional sections created after the initial one will be created with finite range.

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

```json
{
  "type": "include",
  "excerpt_id": 2902,
  "excerpt_assignment_id": 3355,
  "blocks": [
    {
      "type": "enhanced_table",
      "widths": null,
      "rows": [
        [
          [
            {
              "type": "enhanced_table_header",
              "content": "Name",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "enhanced_table_header",
              "content": "Description",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "<strong>Easing Length</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "The length of the blend curve. Enabling <strong>Auto</strong> causes the blend curve to return to the default behavior and support automatic length calculation when sections are intersecting.",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26959650,
              "caption": "",
              "alt_text": "blend curve length",
              "image": {
                "id": 26959650,
                "file_name": "EasingLength.gif",
                "file_size": 124959,
                "content_type": "image/gif",
                "created_at": "2026-06-19T03:37:13.670+00:00",
                "height": 170,
                "width": 637,
                "storage_key": "aeb90375-85ee-48ea-8003-0fc5babafe4b",
                "context": "documentation"
              },
              "storage_key": "aeb90375-85ee-48ea-8003-0fc5babafe4b",
              "context": "documentation",
              "width": null,
              "autoplay": true,
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "<strong>Method</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "<strong>Method</strong> controls the type of curves to apply to the blend, and enables custom external blends based on functions.",
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ],
        [
          [
            {
              "type": "paragraph",
              "content": "<strong>Options</strong>",
              "settings": {
                "is_hidden": false
              }
            }
          ],
          [
            {
              "type": "paragraph",
              "content": "The Options menu will display a list of curve shapes that you can apply to your blend curve. Selecting one of these will replace your current curve shape with the selected curve.",
              "settings": {
                "is_hidden": false
              }
            },
            {
              "type": "image",
              "image_id": 26959651,
              "caption": "",
              "alt_text": "blend curve shape",
              "image": {
                "id": 26959651,
                "file_name": "CurveShapes.png",
                "file_size": 25009,
                "content_type": "image/png",
                "created_at": "2026-06-19T03:37:13.989+00:00",
                "height": 555,
                "width": 342,
                "storage_key": "3a86c8c8-f7b3-4af4-a05f-e2f62045be8d",
                "context": "documentation"
              },
              "storage_key": "3a86c8c8-f7b3-4af4-a05f-e2f62045be8d",
              "context": "documentation",
              "width": null,
              "settings": {
                "is_hidden": false
              }
            }
          ]
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "zyPL",
  "settings": {
    "is_hidden": false
  }
}
```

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

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When hovering your cursor over a section with a blend type other than <strong>Absolute</strong>, it will display the blend type name on the section bar.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970826,
      "caption": "",
      "alt_text": "section blend type name display",
      "image": {
        "id": 26970826,
        "file_name": "BlendType2.png",
        "file_size": 7626,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:08:41.926+00:00",
        "height": 83,
        "width": 493,
        "storage_key": "e5ec298d-56db-4a6e-a14f-388c57f7304a",
        "context": "documentation"
      },
      "storage_key": "e5ec298d-56db-4a6e-a14f-388c57f7304a",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "settings": {
    "is_hidden": false
  }
}
```

### Time Warp

You can add a [Time Warp](https://dev.epicgames.com/documentation/unreal-engine/time-warp-track-in-unreal-engine?application_version=5.8) curve to a section to adjust the playback rate of the section. You can choose either a Play Rate Curve, which sets a fixed play rate that can't be keyframed, or a Time Warp Curve, which has a variable play rate that can be animated using keyframes.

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

```json
{
  "type": "include",
  "excerpt_id": 2903,
  "excerpt_assignment_id": 3358,
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can either pick an existing condition class, or create a custom condition class. The existing condition classes include the following:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "<b>Group Condition</b>: Set multiple conditions using logic gates.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Platform Condition</b>: Set whether the section is active on different platforms.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Scalability Condition</b>: Set whether the section is active on different scalability levels, based on the engine scalability settings.",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Every condition has the following options: ",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "<b>Editor Force True</b>: A checkbox that forces the condition to always be true while playing in the editor. In play outside of the editor, the checkbox status is ignored.  ",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Invert</b>: A checkbox that will invert the condition result behavior. For example, if the condition returns false, then the active state is set to true.  ",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You can also create a custom condition class, either in the level sequence Director Blueprint or a custom Blueprint. Both options can be found in the Condition dropdown:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "To create a custom condition in the Director Blueprint, click <b>Director Blueprint Condition</b> &gt; <b>Create New Condition Endpoint</b>.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "To create a custom condition Blueprint class, click <b>Condition Class</b> &gt; <b>Create new Condition Blueprint Class</b>.",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Sections that have conditions have a condition icon on the left side of the section row.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970879,
      "caption": "",
      "alt_text": "The condition icon on the left side of the section row",
      "image": {
        "id": 26970879,
        "file_name": "image.png",
        "file_size": 4752,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:16:50.837+00:00",
        "height": 61,
        "width": 329,
        "storage_key": "951e7bd2-1d34-4595-8393-636d6a348b09",
        "context": "documentation"
      },
      "storage_key": "951e7bd2-1d34-4595-8393-636d6a348b09",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "By default, conditions work for sections that have been converted to ECS.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "header",
      "content": "Creating a Custom Condition",
      "level": 4,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "When the user creates a custom condition in the Director Blueprint, it creates a new function named <b>Evaluate Condition</b>. For Blueprint asset conditionals, it will create a function override for <b>On Evaluate Condition</b>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970872,
      "caption": "",
      "alt_text": "The On Evaluate Condition node and the Return Node in the Blueprint editor",
      "image": {
        "id": 26970872,
        "file_name": "image.png",
        "file_size": 363015,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.628+00:00",
        "height": 948,
        "width": 1481,
        "storage_key": "ca4668dd-c690-4423-b732-fa0d00652a7d",
        "context": "documentation"
      },
      "storage_key": "ca4668dd-c690-4423-b732-fa0d00652a7d",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "On the <b>On Evaluate Condition</b> node, the<b> Condition Context</b> pin has a struct that breaks out into the following pins:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "<b>World Context</b>: The world context object instance where the condition is being evaluated.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Binding</b>: The binding where this condition exists.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "<b>Bound Objects</b>: An array of the objects bound by the binding.",
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970874,
      "caption": "",
      "alt_text": "The World Context, Binding, and Bound Object pins under Condition Context",
      "image": {
        "id": 26970874,
        "file_name": "image.png",
        "file_size": 67005,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.759+00:00",
        "height": 259,
        "width": 364,
        "storage_key": "87507ebb-2fe8-4182-8ec9-0329ae8bb240",
        "context": "documentation"
      },
      "storage_key": "87507ebb-2fe8-4182-8ec9-0329ae8bb240",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "To pass the result, pass the <b>Return Value</b> bool to the <b>Return Node</b>. Here are some examples:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970877,
      "caption": "This condition checks whether the binding is a static mesh actor and whether the static mesh is a cube.",
      "alt_text": "The example condition described in the caption",
      "image": {
        "id": 26970877,
        "file_name": "image.png",
        "file_size": 337693,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.853+00:00",
        "height": 594,
        "width": 1508,
        "storage_key": "6a07ce8d-9a2b-43e4-a08a-17e8637d44ea",
        "context": "documentation"
      },
      "storage_key": "6a07ce8d-9a2b-43e4-a08a-17e8637d44ea",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970876,
      "caption": "This condition checks the current game instance to see whether the player is hurt.",
      "alt_text": "The example condition described in the caption",
      "image": {
        "id": 26970876,
        "file_name": "image.png",
        "file_size": 268574,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.847+00:00",
        "height": 525,
        "width": 1423,
        "storage_key": "9521ff71-285e-4b63-9d9b-9e9968fa9c2c",
        "context": "documentation"
      },
      "storage_key": "9521ff71-285e-4b63-9d9b-9e9968fa9c2c",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Custom Director Blueprint conditions have the following settings:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "<b>Scope</b>: Sets where the condition should get its result based on the world, on the binding, or on the owner object.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26970881,
            "caption": "",
            "alt_text": "The options under Scope (Global, Binding, Owner Object)",
            "image": {
              "id": 26970881,
              "file_name": "image.png",
              "file_size": 14190,
              "content_type": "image/png",
              "created_at": "2026-06-26T12:21:51.268+00:00",
              "height": 136,
              "width": 445,
              "storage_key": "5da3609b-0ce8-4836-abd5-89fbc7ccec4c",
              "context": "documentation"
            },
            "storage_key": "5da3609b-0ce8-4836-abd5-89fbc7ccec4c",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Check Frequency: Sets whether the condition should be checked once, or on every tick.",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 26970880,
            "caption": "",
            "alt_text": "The options under Check Frequency (Once, On Tick)",
            "image": {
              "id": 26970880,
              "file_name": "image.png",
              "file_size": 12490,
              "content_type": "image/png",
              "created_at": "2026-06-26T12:20:50.196+00:00",
              "height": 117,
              "width": 428,
              "storage_key": "45bef6b6-5df3-4904-8b2e-c732649d3260",
              "context": "documentation"
            },
            "storage_key": "45bef6b6-5df3-4904-8b2e-c732649d3260",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Blueprint conditions don't have these settings by default, but they can access these settings using function overrides.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26970878,
      "caption": "",
      "alt_text": "The function overrides for Get Check Frequency and Get Scope",
      "image": {
        "id": 26970878,
        "file_name": "image.png",
        "file_size": 129733,
        "content_type": "image/png",
        "created_at": "2026-06-26T12:14:41.998+00:00",
        "height": 516,
        "width": 554,
        "storage_key": "f2abb6a3-bd1b-4d23-9fcd-d37e3b26c7ba",
        "context": "documentation"
      },
      "storage_key": "f2abb6a3-bd1b-4d23-9fcd-d37e3b26c7ba",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "5db9",
  "settings": {
    "is_hidden": false
  }
}
```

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
| **Pre/Post-Infinity** | If the section contains keyframes, this menu will display options for selecting what the animation should be doing before the first keyframe (Pre-Infinity), or after the last keyframe (Post-Infinity). These settings affect the animation for the entirety of the section. **Cycle** will repeat the keyframe animation. **Cycle with Offset** will repeat the keyframe animation, but will make each repeating starting keyframe be relative to the starting or ending keyframe value. **Oscillate** will repeat the keyframe animation by mirroring the animation backward and forward with each loop. **Linear** will cause the initial or final keyframe to determine a continuous motion. This may require setting the keyframe tangent type to **Linear**, or setting a custom tangent angle in the [Curve Editor](https://dev.epicgames.com/documentation/unreal-engine/animation-curve-editor-in-unreal-engine?application_version=5.8). **Constant** is the default behavior and causes the section to maintain the initial or final keyframe value. |
| **Order** | When sections with keyframes overlap, keyframes from only one section will display on the timeline. The **Order** menu contains the following controls for sorting which sections are in front or behind. |
| **Blend Type** | Sets the [Blend Type](https://dev.epicgames.com/documentation/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.8#blend-types) for the selected section. |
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
| **Key Interpolation** | Sets all keyframes in this section to use a specific [Tangent Type](https://dev.epicgames.com/documentation/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.8#interpolation). |
| **Reduce Keys** | Automatically reduces keyframes in the selected section based on the **Tolerance** value. |
| **Tolerance** | Sets how aggressive the automatic removal of keyframes should be when reducing keyframes. Higher values will cause more keyframes to be removed. |
