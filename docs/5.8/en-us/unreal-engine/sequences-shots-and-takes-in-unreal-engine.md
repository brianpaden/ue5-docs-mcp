# Sequences, Shots, and Takes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sequences-shots-and-takes-in-unreal-engine

> Application Version: 5.8

When creating cinematic content in **Unreal Engine**, you can craft more complex **Sequences** using multiple **Sub-Sequences**. By adding Sequences as Sub-Sequences to larger level Sequences you can organize larger cinematic content into more performant sections that team members can work on independently. Within a Sequence or Sub-Sequence you can create **Shots**, or individual camera cuts within your cinematic, similar to other non-linear editors.

Content and game objects can be added to shots, such as Cameras, Characters, and other Actors. They can be trimmed and moved anywhere within its Sequence, enabling a full non-linear editing experience. You can also differentiate shots from one another using the Take System, in order to experiment with different Shots and content without modifying the original shot.

You can use the following document to learn more about using Sequences, Shots, and Takes, to craft cinematic content in Unreal Engine.

#### Prerequisites

- You have an understanding of [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/how-to-make-movies-in-unreal-engine?application_version=5.8) and its [Interface](animating-characters-and-objects\Sequencer\Overview\ReferenceEditor).

## Level Sequences

A **Level Sequence Actor** is the foundational asset used to create cinematic content for games and traditional animation in Unreal Engine. Level Sequences can contain Cameras, Characters and other game objects that you can animate and will be played back during a game or rendered. You can add Sub-Sequences and Shots to a Level Sequence, for more dynamic and complex cinematics.

You can create a new Level Sequence by navigating in the **Content Browser** to (**+**) **Add** > **Cinematics** > **Level Sequence**.

![create new level sequence using add cinematics level sequence](https://dev.epicgames.com/community/api/documentation/image/3f048867-9935-4253-884c-3477c628834f)

You can also create a new Sequence asset pre-configured with shots, by navigating in the menu bar to the **Cinematics** button, and selecting **Add Level Sequence with Shots**.

![create new level sequence with shots using cinematics toolbar button](https://dev.epicgames.com/community/api/documentation/image/a830fee3-d436-4ee1-8417-298430b6b51a)

In the new **Level Sequence with Shots Settings** window, you can set the assets **Name**, saving location, and the **Number of Shots** to be added.

![new level sequence with shots settings menu](https://dev.epicgames.com/community/api/documentation/image/dc43ec89-1e5b-404e-a71b-249dc3f2c376)

Here you can reference a list of the Level Sequence with Shots Settings properties, and a description of their functionality

| Property | Description |
| --- | --- |
| **Name** | Assign a name to the Level Sequence asset you are creating and its containing folder. |
| **Suffix** | Set a suffix name to apply to the Level Sequence name to distinguish the main, or root sequence asset from the Sub-Sequence Shot assets. |
| **Base Path** | Set the base file directory in which to save the Level Sequence asset and its contained Shot assets. The Level Sequence will be stored in a folder relative to this. The Seqencce's Shots will then be stored in nested shot-named folders relative to the Level Sequence's folder. |
| **Number of Shots** | Set the number of Sub-Sequence assets to create, and add to the Level Sequence as Shots. Each Shot will be automatically added to the Level Sequence, named, lengthened, and incremented based on the Shots settings you have set. |
| **Sequence to Duplicate** | If you already have a Level Sequence with cinematic content, you wish to duplicate, you can assign it here using the asset drop-down menu. When assigning an existing Level Sequence its contents will be copied and duplicated over the number of shots you have specified. If no sequence is specified, then all shots will be created, and preconfigured with a [Camera](https://dev.epicgames.com/documentation/unreal-engine/cinematic-cameras-in-unreal-engine?application_version=5.8) and a [Camera Cut Track](https://dev.epicgames.com/documentation/unreal-engine/cinematic-camera-cut-track-in-unreal-engine?application_version=5.8). This is useful if you want to automatically populate your Shots with Actors and Cameras. |
| **Sub-Sequence Names** | Here you can add and name [Sub Sequences](https://dev.epicgames.com/documentation/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.8) that will be created within each shot. To add a Sub Sequence to each of your Level Seqence's Shots, select (**+**) **Add** and set a **Name** using the array instance. |
| **Instance Sub Sequences** | When enabled, Sub Sequence assets will only be generated for the first Shot. Any other Shots will reference that Sub-Sequence, instead of creating a unique Sub Sequence per shot. |
| **Default Start Time** | Set the Default start time for the new Level Sequence, in seconds. |
| **Default Duration** | Set the default duration for the new Level Sequences, in seconds. |
| **Shot Directory** | Here you can set the folders name, that will contain your Level Sequene's Shot assets. This folder will be created within the Level Seqence's parent folder, adjacent to your Level Sequence asset. |
| **Shot Prefix** | Set a prefix name that will be applied to each of the generated Shot assets, to distinguish you Level Sequence's Shots from other Sequence assets. |
| **First Shot Number** | Set the value that is added to the end of the first generated Shot's name. This value will be added to the end of the Shot assest's name, for example `{ShotName}{0000}`. |
| **Shot Increment** | Set the value that will be used to increase the **First Shot Number** property's value for every generated asset. |
| **Shot Num Digits** | Set the total number of digits added to the end of the generated Shot assets' name. |
| **First Take Number** | Set the total number of digits added to the end of a new Take asset's name. |
| **Take Separator** | Set the character that will be used to separate a new Take asset's name and number. |
| **Sub Sequence Separator** | Set a character that will be used to separate a new Sub-Sequence asset's name and number. |
| **FBX Settings** | Here you can set FBX property readers used to map properties and their keyframes to relevant tracks when [Importing FBXs in Sequencer](https://dev.epicgames.com/documentation/unreal-engine/import-and-export-cinematic-fbx-animations-in-unreal-engine?application_version=5.8). You can add a new FBX setting to your Level Sequence using (**+**) **Add**. By default this array includes property mappings for common FBX camera properties such as **FieldOfView**, **FocalLength**, and **FocusDistance**. After adding a new FBX Settings array, you can set the following properties within each array: **Fbx Property Name**: Set the name of the FBX property you wish to generate a track for in the Level Sequence. **Component Name**: Set the ActorComponent tag of the FBX actor contained within your Level Sequence, you want to reference with the property track. **Property Name**: Set the Actor's or Component's property you wish to create an associated Sequence Track in your Level Sequence **Property Type**: Set the property track's data type. You can select either **Float Track** or **Double Track**. |

After setting the new Level Sequence with Shot's settings, the asset will be saved in the assigned location using a folder structure containing the Sub-Sequence Shot assets.

![new level sequence file structure location](https://dev.epicgames.com/community/api/documentation/image/057efed5-7391-4db0-8895-5e2b92c7f200)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can save alternate versions of Shots, called Takes, within these folders to organize your Sequence.",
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

### User Interface

When viewing a Level Sequence with Shots, there are two main areas for navigation and interaction.

![sequencer user interface](https://dev.epicgames.com/community/api/documentation/image/457a6bf3-de18-40b1-9428-db3a7dc7d120)

1. [Breadcrumbs](https://dev.epicgames.com/documentation/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5#breadcrumbs)
2. [Shot Sections](https://dev.epicgames.com/documentation/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5#shot-sections)

#### Breadcrumbs

The breadcrumbs area of the toolbar expands when editing a Level Sequence with Shots, it can be used to navigate between your main Level Sequence and its Shots.

Clicking the folder dropdown will display a tree view list containing the Level Sequence and the Shots contained within. Selecting any of these items will open that sequence.

![sequencer breadcrumb menu](https://dev.epicgames.com/community/api/documentation/image/d44c2117-ea7f-4ec5-b6ba-c62c88315d20)

When viewing a Shot or Sub-Sequence, the Sequence's name area will also display the main Level Sequence it is a part of. You can navigate back to the main Level Sequence by selecting it. Within a Sub-Sequence or Shot you can also observe the Viewing Context, or the content from the main Level Sequence that is influencing the Sub-Sequence or Shot content you are viewing.

![sequencer breadcrumb trail menu](https://dev.epicgames.com/community/api/documentation/image/e966c63d-5878-488d-a0cd-c0fa9dd7ac6d)

You can use the **Forward** and **Backward** to step through your sequence view history.

[Video: V_tawsKo](https://dev.epicgames.com/community/api/cms/videos/V_tawsKo/embed.html)

#### Shot Sections

Your **Shots** are displayed in Sequencer's timeline as **Sections**. Each Shot Section operates similar to most [Sections](https://dev.epicgames.com/documentation/unreal-engine/creating-animation-keyframes-in-unreal-engine?application_version=5.8#sections), and can be moved, trimmed or edited. Double-clicking a shot will open it.

[Video: V_4mNRrX](https://dev.epicgames.com/community/api/cms/videos/V_4mNRrX/embed.html)

When multiple Shot tracks are being used, Shot Sections placed in the top tracks will be prioritized. This means that if their sections overlap with other sections below, the section range on the top-most tracks will evaluate instead of the bottom tracks.

![sequencer overlapping shots](https://dev.epicgames.com/community/api/documentation/image/cabd15bc-d7d2-464c-a0b4-635a0dab864f)

Shots can also be blended together by clicking and dragging the shots in the timeline to overlap with one another in the same track.

[Video: V_54iRoT](https://dev.epicgames.com/community/api/cms/videos/V_54iRoT/embed.html)

You can adjust the blending between shots by clicking and dragging the handles that are rendered over the shot's thumbnail.

![sequencer blended shot handles](https://dev.epicgames.com/community/api/documentation/image/d47f4878-6564-4e36-8808-d156df747076)

Blending can also be controlled using the **Set Weight** node in the level sequence's blueprint.

![sequencer blended weight shots set weight property](https://dev.epicgames.com/community/api/documentation/image/174191d6-f40a-4a3f-afa3-3c7bb4795e5c)

## Shots

Shots are individual sequences within a Level Sequence that you can use to create more complex cinematics in Unreal Engine. Each Shot corresponds to its own Sequence asset. It is recommended when setting up cinematic content to add Actors, cameras, and other cinematic components within Shots, that can then be edited as whole sequences in the main Level Sequence.

![sequencer shot organization file structure](https://dev.epicgames.com/community/api/documentation/image/afc53074-dd11-47c0-a036-93aa4a0dccf0)

### Creation

You can add Shots to an existing Level Sequence, by navigating in the Sequence Editor to the **Tracks** (**+**) button > **Shots Track**. Then within the Shots Track you can select (**+**) **Shot** > **Insert Shot**, to create a new Level Sequence asset that will be added to your main Level Sequence as a Sub-Sequence Shot.

![sequencer insert shot using add in the shots track](https://dev.epicgames.com/community/api/documentation/image/a449e729-d50e-4e62-861e-9f3d5e98f249)

When selecting **Insert Shot**, an asset creation dialog window will appear, asking you to save the shot sequence asset to a location in your project. By default, the directory will be relative to the main Level Sequence, and placed in a shot subdirectory if one is defined in your [Editor Project Settings](https://dev.epicgames.com/documentation/unreal-engine/cinematic-editor-and-project-settings-in-unreal-engine?application_version=5.8).

![save asset as settings menu data correlation to level sequences project settings](https://dev.epicgames.com/community/api/documentation/image/eeddc4d0-194a-4670-901c-179fb32e8114)

Alternatively you can add an existing Level Sequence asset as a Shot using (**+**) **Shot**, and selecting the Sequence asset you wish to add as a Sub-Sequence Shot.

![add existing level sequence asset as a shot by selecting add shot in the shot track and selecting asset in drop down](https://dev.epicgames.com/community/api/documentation/image/89fe4adc-87f4-48eb-9b1c-33745676611b)

Shots can also be added by dragging a Level Sequencer asset from the [Content Browser](https://dev.epicgames.com/documentation/unreal-engine/content-browser-in-unreal-engine?application_version=5.5) to the Shots track in the main Level Sequence's timeline.

[Video: V_lbQ8lC](https://dev.epicgames.com/community/api/cms/videos/V_lbQ8lC/embed.html)

### Details and Interaction

You can right-click a Shot in the timeline and navigate in the context menu to **Properties** to see its details.

![right click a shot in the shot track and navigate to properties to set and observe the shots properties](https://dev.epicgames.com/community/api/documentation/image/a444f7e1-94ff-4b43-80a8-3d4d44e56c67)

Here you can reference a list of a Shot's Properties and a description of their functionality:

| Name | Description |
| --- | --- |
| **Start Frame Offset** | Set the number of frames to offset the start time of this Shot. This value provides a similar effect to [Slip Editing](https://support.apple.com/en-ca/guide/final-cut-pro/ver1632d8e4/mac), as it adjusts the playable region of a clip without affecting the duration. Alternatively, you can hold **\*\*Shift** **and drag along the clip in the** Sequencer Timeline\*\* to edit this property. |
| **Can Loop** | When enabled, the selected Shot will loop when extending its section length beyond its default playable region. |
| **End Frame Offset** | When the **Can Loop** property is enabled, this property can be used to offset the loop region end time. |
| **First Loop Start Frame** | When **Can Loop** is enabled, this property can be used to offset the first loops start time. |
| **Time Scale** | Controls the playback rate of the shot. A value of `1` is normal speed, larger numbers are faster, and smaller numbers are slower. |
| **Hierarchical Bias** | Controls the [Hierarchical Bias](https://dev.epicgames.com/documentation/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5#hierarchical-bias) of the shot. Larger numbers will cause this shot to take priority over other sources when referencing the same Actors. |
| **Sub Sequence** | The assigned Sequence asset the selected Shot is playing. |

Right-clicking a shot and navigating to the bottom of the context menu will reveal shot-specific actions.

![shot specific right click menu items and actions](https://dev.epicgames.com/community/api/documentation/image/e32326ee-1949-4b61-89e2-d177a01704a8)

Here you can reference a list of Shot Actions and their functionality, that you can use when editing Shots in a Level Sequence:

| Name | Description |
| --- | --- |
| **Thumbnails** | Opens the [Thumbnails](https://dev.epicgames.com/documentation/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5#thumbnails) menu for controlling the image preview on the shot section. |
| **Takes** | Opens the [Takes](https://dev.epicgames.com/documentation/unreal-engine/sequences-shots-and-takes-in-unreal-engine?application_version=5.5#takes) list for switching your current take for the shot. |
| **New Take** | Creates a new Take based on this current shot. |
| **Insert Shot** | Creates a new Shot at the playhead's location. |
| **Duplicate Shot** | Creates a new Sequence asset by duplicating the currently selected Shot's data. |
| **Render Shot** | Opens the dialog window. If is enabled, then a **Movie Render Queue** window will open instead and will assign the selected Shot as **to be rendered**. |
| **Rename Shot** | Renames the Shot. |

#### Edit Shot Metadata

You can edit each Take or Shot's Metadata to keep track of changes and leave useful comments. This can be specially useful when multiple users are working on the same scene.

To edit a Shot's Metadata, Right-click on the **Shot** in the timeline and select **Edit Meta Data**.

![Right-click on the Shot in the timeline and select Edit Meta Data](https://dev.epicgames.com/community/api/documentation/image/a62a7de3-1cd3-4d58-a64d-1b39ca8b2a21)

Enter your **name**, **date and time**, and your **Notes**. Close the window.

![Enter your name, data and time, and your Notes](https://dev.epicgames.com/community/api/documentation/image/23ca42f3-405a-457c-baa7-c646cca592c1)

This information will be displayed as a tooltip when you hover your mouse over the Shot in the Timeline.

![This information will be displayed as a tooltip](https://dev.epicgames.com/community/api/documentation/image/10f0e3ce-0fd3-487e-9230-beeeece45295)

#### Origin Overrides

Shots and subsequences have an additional track row for setting origin overrides. These override the transform origin of the instanced sequence in the selected shot or subsequence.

To set origin overrides in Sequencer, right-click the shot or subsequence, then enable **Translation** and **Rotation**.

![Enabling the Translation and Rotation channels](https://dev.epicgames.com/community/api/documentation/image/25cb094f-e823-4e41-9437-5c1295355dea)

You can now offset the transform origin of the instance sequence by inputting values in the **Origin Override Location** and **Origin Override Rotation** channels. You can set a static offset or animate the offset over time.

![The Origin Override Location and Origin Override Rotation channels](https://dev.epicgames.com/community/api/documentation/image/baeb6224-1e58-43b0-90c3-4aafd5f26fd0)

When a subsequence or shot section is selected in Sequencer, a gizmo appears in the **Level Editor Viewport** that can be manipulated to control the **Origin Override** channels that are available. The gizmo controls all objects in the subsequence.

If an actor in the level is selected as well as the subsection, the gizmo behaves as if no transform section is selected. If multiple subsections are selected, the gizmo appears only on the last selected subsection, but it affects all the selected sections relatively.

#### Time Warp

You can add a [Time Warp](https://dev.epicgames.com/documentation/unreal-engine/time-warp-track-in-unreal-engine?application_version=5.8) curve to a shot or subsequence to adjust the playback rate of the instanced sequence. You can choose either a Play Rate Curve, which sets a fixed play rate that can't be keyframed, or a Time Warp Curve, which has a variable play rate that can be animated using keyframes.

To add Time Warp to a shot or subsequence, follow these steps:

1. In **Sequencer**, click the **Add (+)** button on a shot or subsequence.
2. Click **Add Time Warp**, then click either **Play Rate Curve** or **Time Warp Curve**.

Time Warp and Play Rate curves appear as a channel on the shot or subsequence. Each channel can be muted by clicking the mute button (1). Each channel also has an icon (2) that indicates there is an operation where the curve is affecting this section.

![The mute button and operation icon](https://dev.epicgames.com/community/api/documentation/image/59d519cc-290c-4bd7-be9e-a2121825958d)

### Shot Colors

You can color code shots within a root Level Sequence to organize complex cinematics.

![shot color coding in a root level sequence](https://dev.epicgames.com/community/api/documentation/image/618d12a0-efa9-41f5-b557-140a0e8f5eb0)

To color code a shot, right click the shot and navigate in the context menu to **Properties** > **Color Tint**, and set your desired color using the **color wheel**, **RGBA** color values, or the **eyedropper** tool.

[Video: V_aTjEJ0](https://dev.epicgames.com/community/api/cms/videos/V_aTjEJ0/embed.html)

### Thumbnails

Thumbnails are images that are displayed on the Shot Sections in the Sequencer Timeline to provide a preview image of the shot. Thumbnail images update when zooming in on the timeline in order to show an accurate preview of any specific area of a shot.

(convert:false)

You can customize the thumbnail display of a Shot by right-clicking any Shot in the timeline and navigating to the **Thumbnails** menu.

![thumbnail settings in the right click menu under thumbnails](https://dev.epicgames.com/community/api/documentation/image/3ae1d525-069f-4982-af3f-7529e33d0f42)

Here you can reference a list of the Thumbnail properties and a description of their function:

| Name | Description |
| --- | --- |
| **Refresh** | Regenerates the thumbnails for this shot. This is useful if the thumbnail images are out of date or are displaying incorrectly. |
| **Set Thumbnail Time to…** | If the **Draw Single Thumbnail** property is enabled, you can set a time value to display a specific frame of the current shot to use as the single thumbnail image. |
| **Refresh All** | Regenerates the thumbnails for all shots. This is useful if the thumbnail images are out of date or are showing incorrectly. |
| **Draw Thumbnails** | Controls the display of thumbnails for all shots. If disabled, then no thumbnails will display, and the track size will reduce. |
| **Draw Single Thumbnail** | Enabling this will cause only a single thumbnail image to display, which is anchored to the start region of the shot. This mimics the thumbnail display found in other editors like Adobe Premiere. |
| **Thumbnail Size** | Controls the width and height of thumbnails. Adjusting the height of your thumbnail will increase or decrease the shot track size. |
| **Quality** | The quality used to render the thumbnail images. |

### Sequence Context

When a shot is opened from within a Level Sequence, it will be displayed within the context of the Root Level Sequence. This will include elements from that sequence and other neighboring shots in order to provide the full scene context.

When viewing shots from the Level Sequence context, start and end times will be displayed for both the base shot sequence, and the actual trimmed shot. In this example, you can see a shot with both the **Start** and **End** times being trimmed in the Root Level Sequence, and how that information is displayed in the shot view.

![contextual markers to indicate the shot relative to the root level sequence](https://dev.epicgames.com/community/api/documentation/image/12d46e0c-f549-484f-b181-2c54a099c2a9)

1. The trimmed area. This is the region that will be played from the Root Level Sequence.
2. The full sequence playable area. This area is being edited out, and will not play.

Conversely, you can also trim the **Start** and **End** times within a shot and observe the trimmed region on your shot from the Root Level Sequence.

![contextual shot trim lines to indicate shot context in root level sequence](https://dev.epicgames.com/community/api/documentation/image/7784d172-6cf8-42a0-aa3f-3f8202858c5f)

If **Keep Cursor in Playback Range While Scrubbing** is disabled from the [Playback Menu](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8), then you can further utilize the Root Level Sequence context by scrubbing outside of the bounds of the trimmed area and see the previous or next shots. This is useful when aligning your current shot with the edits of your adjacent shots.

[Video: V_52NzHi](https://dev.epicgames.com/community/api/cms/videos/V_52NzHi/embed.html)

You can disable this context view by enabling **Evaluate Sub Sequences In Isolation** from Sequencer's [Playback Menu](https://dev.epicgames.com/documentation/unreal-engine/sequencer-cinematic-toolbar-in-unreal-engine?application_version=5.8). This option is useful if you want to isolate a specific shot sequence from its Root Level Sequence, as any tracks not in this sequence will no longer evaluate alongside the sequence you are currently viewing.

![evaluate sub sequences in isolation property](https://dev.epicgames.com/community/api/documentation/image/29fb4a73-4c63-465c-b3f7-c190ca80f3e4)

### Hierarchical Bias

```json
{
  "type": "include",
  "excerpt_id": 2901,
  "excerpt_assignment_id": 3361,
  "blocks": [
    {
      "type": "paragraph",
      "content": "Due to the nature of the Root Level Sequence, Shot, and Subsequence systems, there may be cases where the same Actor is being referenced by both the shot and the Root Level Seqeunce, which can cause conflicts. <strong>Hierarchical Bias</strong> can be used to arbitrate which reference of that Actor should be prioritized to evaluate over other sources. This property is found when right-clicking <strong>Shots </strong>or <a data-document-id=\"3231591\" href=\"https://dev.epicgames.com/documentation/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.8\">Sub Sequence</a>, navigating to the <strong>Properties </strong>menu, and locating <strong>Hierarchical Bias</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26959600,
      "caption": "",
      "alt_text": "set hierarchy bias value in shots properties menu",
      "image": {
        "id": 26959600,
        "file_name": "HierarchicalBias.png",
        "file_size": 80431,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:35.389+00:00",
        "height": 386,
        "width": 1169,
        "storage_key": "292404bf-8119-455c-917f-c1a0372c2267",
        "context": "documentation"
      },
      "storage_key": "292404bf-8119-455c-917f-c1a0372c2267",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Increasing the bias number on a source will cause that source to \"win\", decreasing the number will cause it to \"lose\", and having equal bias between sources will cause all sources to evaluate together and blend when possible.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The default value for Hierarchical Bias on the top-level (root) sequence is <strong>0</strong>, while for subsequences it is <strong>100</strong>. This causes shot sources to take precedence over Root Level Seqeunce sources. Bias also compounds for each subseqeunce layer added, so if a shot sequence contained a child Sub Sequence, then it would have a total bias of <strong>200 </strong>(100 + 100), causing the deepest level of influence to \"win'' by default.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "This effect is demonstrated in the image below, where:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "ordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "The root sequence, which has a default bias of 0, and cumulative bias of <strong>0</strong>.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "The first child sequence, which has a default bias of 100, and cumulative bias of <strong>100</strong>.",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "The second child sequence, which has a default bias of 100, and cumulative bias of <strong>200</strong>.",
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
      "type": "header",
      "content": "Bias Example",
      "level": 4,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "The following example demonstrates how to utilize Hierarchical Bias values in your sequences.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "A <strong>Light Actor</strong> is placed in a Level, and is referenced by three different sequences:",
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
            "content": "The <strong>Root Level Sequence</strong> references this light, and its color is keyframed to <strong>red</strong>.",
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
      "image_id": 26959601,
      "caption": "",
      "alt_text": "root level sequence bias 0 red light",
      "image": {
        "id": 26959601,
        "file_name": "Red.png",
        "file_size": 341755,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:35.674+00:00",
        "height": 717,
        "width": 694,
        "storage_key": "76b57dcd-c6d1-468b-8dcf-bfbf49340779",
        "context": "documentation"
      },
      "storage_key": "76b57dcd-c6d1-468b-8dcf-bfbf49340779",
      "context": "documentation",
      "width": null,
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
            "content": "Within the Root Level Sequence is a <strong>Shot</strong>, and its color is keyframed to <strong>green</strong>.",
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
      "image_id": 26959602,
      "caption": "",
      "alt_text": "shot sequence bias 100 green light",
      "image": {
        "id": 26959602,
        "file_name": "Green.png",
        "file_size": 305010,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:35.865+00:00",
        "height": 739,
        "width": 690,
        "storage_key": "56156c5c-6351-43f8-ba14-29e59cb4bc06",
        "context": "documentation"
      },
      "storage_key": "56156c5c-6351-43f8-ba14-29e59cb4bc06",
      "context": "documentation",
      "width": null,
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
            "content": "Within the Shot, is a <a data-document-id=\"3231591\" href=\"https://dev.epicgames.com/documentation/unreal-engine/cinematic-subscequences-track-in-unreal-engine?application_version=5.8\">Sub Sequence</a>, and its color is keyframed to <strong>blue</strong>.",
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
      "image_id": 26959603,
      "caption": "",
      "alt_text": "sub sequence bias 100 cumulative bias 200 blue light",
      "image": {
        "id": 26959603,
        "file_name": "Blue.png",
        "file_size": 402341,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:36.072+00:00",
        "height": 738,
        "width": 690,
        "storage_key": "52315e9f-171b-486a-9887-05244b5c1c06",
        "context": "documentation"
      },
      "storage_key": "52315e9f-171b-486a-9887-05244b5c1c06",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "By default, the <strong>Sub Sequnce</strong>, and <strong>blue </strong>light take priority, because it has the largest cumulative bias. For reference, each sequence's bias value is listed below:",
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
            "content": "Root Level Sequence = <strong>0</strong>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "First child sequence = <strong>100</strong>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Second child sequence = <strong>200</strong> (<strong>100</strong> + <strong>100</strong>)",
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
      "image_id": 26959604,
      "caption": "",
      "alt_text": "root level sequence is keyed red but displays blue due to bias",
      "image": {
        "id": 26959604,
        "file_name": "RootSequenceBlue.png",
        "file_size": 347909,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:36.221+00:00",
        "height": 738,
        "width": 728,
        "storage_key": "cbf5068d-d5fb-4656-867d-4074961c81c9",
        "context": "documentation"
      },
      "storage_key": "cbf5068d-d5fb-4656-867d-4074961c81c9",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you right-click the Sub Sequence section and lower its hierarchical bias to <strong>-50</strong>, then that will cause the <strong>Shot</strong>, and <strong>green </strong>light to take priority. This is because the Sub Sequence's cumulative bias is now smaller than its parent, causing the green light to have the largest bias.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "At this point, each sequence's bias value would be:",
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
            "content": "Root Sequence = <strong>0</strong>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "First child sequence = <strong>100</strong>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Second child sequence = <strong>50</strong> (<strong>100</strong> - <strong>50</strong>)",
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
      "image_id": 26959605,
      "caption": "",
      "alt_text": "negative bias reduces an assets influence",
      "image": {
        "id": 26959605,
        "file_name": "NegativeBias.png",
        "file_size": 209095,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:36.418+00:00",
        "height": 564,
        "width": 1172,
        "storage_key": "104ac6d8-fbe4-4e4c-989b-5ee38f2be166",
        "context": "documentation"
      },
      "storage_key": "104ac6d8-fbe4-4e4c-989b-5ee38f2be166",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "Setting all the bias values to <strong>0</strong> will cause all sequences to evaluate together and the results will be blended. In this example, the red, green, and blue light color values are combined, becoming <strong>white</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "At this point, each sequence's bias value would be:",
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
            "content": "Root Sequence = <strong>0</strong>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "First child sequence = <strong>0</strong>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Second child sequence = <strong>0</strong> (<strong>0</strong> + <strong>0</strong>)",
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
      "image_id": 26959606,
      "caption": "",
      "alt_text": "setting all bias to zero will blend shots evenly",
      "image": {
        "id": 26959606,
        "file_name": "ZeroBias.png",
        "file_size": 203140,
        "content_type": "image/png",
        "created_at": "2026-06-19T03:35:36.667+00:00",
        "height": 669,
        "width": 1032,
        "storage_key": "ca76a11a-33bf-40b1-b574-3c462d683106",
        "context": "documentation"
      },
      "storage_key": "ca76a11a-33bf-40b1-b574-3c462d683106",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "bqyL",
  "settings": {
    "is_hidden": false
  }
}
```

## Takes

When creating cinematic content, there may be cases where you want to experiment with your shots without modifying the original shot. **Takes** can be used to create separate copies of shots, allowing you to edit those copies without disturbing the original.

To create a Take, right-click a shot and select **New Take**. A new asset window will appear, with the directory pointing to the same folder as the original shot. Click **Save** to save the new Take.

![new take](https://dev.epicgames.com/community/api/documentation/image/159ccae7-d06f-41af-ad22-5ab4d3371993)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "By default, new takes will be named after a shot, with a numerical postfix. You can customize this postfix in the <strong><a data-document-id=\"3231690\" href=\"https://dev.epicgames.com/documentation/unreal-engine/cinematic-editor-and-project-settings-in-unreal-engine?application_version=5.8\">Editor Project Settings Page</a></strong>.",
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

When a new take is created, the shot will switch to using it instead of the original shot. You can change between the original (**Take 1**), and other Takes by right-clicking and navigating to the **Takes** menu. The active take is denoted by a **star icon** next to the entry.

![select a take by navigating to takes menu](https://dev.epicgames.com/community/api/documentation/image/f269516f-4919-4f06-890a-d605738eddf2)
