# Waveform Editor Quick Start

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/waveform-editor-quick-start-in-unreal-engine

> Application Version: 5.8

The Waveform Editor is an Unreal Engine plugin that lets you view, preview, and edit Sound Wave assets directly inside the editor. You can also export .wav files for use outside of the editor without losing transformation metadata.

## Enable Waveform Editor

To enable Waveform Editor, follow these steps:

- In the Unreal Editor’s main menu, select **Edit > Plugins**.
- In the **Plugins** window, search for **Waveform Editor** and check the checkbox next to it. ![Image](https://dev.epicgames.com/community/api/documentation/image/1983467d-0f34-4065-b483-e616c5ed8890)

- Restart the editor when prompted.

To open Waveform Editor, you must have a Sound Wave asset in your project. In the **Content Browser**, double click on the asset and the Waveform Editor will open.

![Image](https://dev.epicgames.com/community/api/documentation/image/eacb37e5-1a83-4111-9b0e-24f8739db92c)

You can learn more about importing Sound Waves in [Importing Audio Files](https://dev.epicgames.com/documentation/unreal-engine/importing-audio-files?application_version=5.8).

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If you encounter issues locating the plugin through the editor, you can find the Waveform Editor in your engine’s root folder at the following path:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "<code class=\"inline-code\">\\Engine\\Plugins\\Editor\\WaveformEditor</code>",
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

## Waveform Editor UI

With the Waveform Editor open, take a moment to get familiar with the user interface.

![Image](https://dev.epicgames.com/community/api/documentation/image/6f5501cd-8a1b-4ae5-af6c-d6c656324133)

| Number | UI Element | Description |
| --- | --- | --- |
| 1 | File Controls | Save the current Sound Wave or locate it in the Content Browser. |
| 2 | Playback Controls | Play, pause, and stop the active Sound Wave. |
| 3 | Zoom Controls | Zoom the waveform timeline in or out. |
| 4 | Export/Reimport Options | Export or Reimport the current Sound Wave. |
| 5 | Fade In/Fade Out Options | Toggle fade in/fade out for current Sound Wave, and curve options. |
| 6 | Marker/Loop Region Options | Create or delete markers and loop regions. |
| 7 | Details Panel | View or modify the Sound Wave asset details (including transformations). |
| 8 | Processing Panel | View or apply waveform transformations. |
| 9 | Timeline | Display the timing of the current Sound Wave. Track and change playback by moving the playhead. |

You can change colors, line thickness, and other display settings for the Waveform Editor in **Edit > Editor Preferences > Waveform Editor Display**.

## Transformations

**Transformations** are effects that you can stack on a Sound Wave. Sound Waves can have up to one instance of each of the following transformations, in this order:

1. [Trim Fade](https://dev.epicgames.com/documentation/unreal-engine/waveform-editor-quick-start-in-unreal-engine?application_version=5.8#trim-fade)
2. [Markers and Loop Regions](https://dev.epicgames.com/documentation/unreal-engine/waveform-editor-quick-start-in-unreal-engine?application_version=5.8#marker-and-loop-regions)
3. [Normalize](https://dev.epicgames.com/documentation/unreal-engine/waveform-editor-quick-start-in-unreal-engine?application_version=5.8#normalize)
4. [Fade](https://dev.epicgames.com/documentation/unreal-engine/waveform-editor-quick-start-in-unreal-engine?application_version=5.8#fade)

You can choose which transformations are added automatically the first time you open a Sound Wave by selecting them in **Launch Transformations**. To open this menu, follow these steps:

1. In the Waveform Editor, select **Edit > Editor Preferences**.
2. Under **Plugins**, select **Waveform Editor Transformations**.
3. Under **Launch Options**, click the **Add (+)** button to add transformations. ![Image](https://dev.epicgames.com/community/api/documentation/image/172f43d6-d4ac-452a-b9c5-5c7d455be883)

### Trim Fade

**Trim Fade** combines two audio editing operations into one:

- **Trim** cuts the Sound Wave down to a specific range by setting a start time and end time.
- **Fade** applies a fade-in at the beginning and/or a fade-out at the end of that trimmed audio. ![Image](https://dev.epicgames.com/community/api/documentation/image/ca9e0002-ddce-4e73-96d5-4372e6923677)

To apply Trim Fade transformation, follow these steps:

1. In the **Details** panel or the **Processing** panel, under **Transformations**, click the **Add (+)** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/56469ff6-c6b2-404d-9e29-0612602faa4f)
2. Select **Waveform Transformation Trim Fade** from the dropdown menu. ![Image](https://dev.epicgames.com/community/api/documentation/image/d84f6eb9-5d5c-48f3-9b70-547e15d49bcd)

In either panel, Trim Fade appears as one transformation with both a Trim group and a Fade group of properties that you can expand and adjust.

![Image](https://dev.epicgames.com/community/api/documentation/image/2500d28d-e0dd-4401-b160-a0d309adc369)

For more information on editing fades and an explanation of curve control options, see [Fade](https://dev.epicgames.com/documentation/unreal-engine/waveform-editor-quick-start-in-unreal-engine?application_version=5.8#fade).

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Trim Fade is applied by default and is automatically removed if unused. Because of this, it does not appear in the Launch Transformations menu.",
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

### Marker and Loop Regions

**Markers** are timestamped points placed at specific positions within a Sound Wave. For example, you can use markers to indicate where a gunshot sound should sync with something in-game. Markers don't have duration; they're a labeled point in time that other systems (like Blueprint or Metasounds) can reference to trigger events at that exact moment during playback.

A **loop region** is a segment within a Sound Wave with a start time and end time that indicates a section of the audio meant to repeat during playback. This is useful for audio like ambient background noise or a sustained engine hum, where you want the sound to play indefinitely without an audible seam.

#### Adding, Editing, and Removing Markers and Loop Regions

You can add, edit, or remove markers and loop regions in a four places:

- In the **Processing** panel, under the **Transformations** dropdown.
- In the **Details** panel, under the **Transformations** dropdown.
- In the **Waveform Editor toolbar**, using the create and delete marker/loop buttons. ![Image](https://dev.epicgames.com/community/api/documentation/image/094c8f1a-cbd8-4c35-8ee4-5380865aa949)
- In the **Timeline**.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If a loop region is selected, playback in the Waveform Editor will loop infinitely within that region. Clearing the selection allows playback to run through all active wave data, ignoring loop regions.",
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

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Marker and loop region display parameters can be adjusted under <b>Edit &gt; Editor Preferences &gt; Waveform Transformations Display</b>.",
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

#### Converting Between Markers and Loop Regions

Markers are functionally the same object as loop regions. This means a marker can be converted into a loop region, and vice versa, rather than needing to be recreated from scratch.

To convert a loop region into a marker (and vice versa), follow theses steps:

1. In the Timeline, right-click the loop region and select **Toggle Between Marker - Loop Region**.
2. To toggle it back, right-click the marker’s grab handle and select **Toggle Between Marker - Loop Region** again. [Video: V_mesLvK](https://dev.epicgames.com/community/api/cms/videos/V_mesLvK/embed.html)

#### Interaction with Trim Fade

Markers and loop regions can be trimmed by a Trim Fade transformation. Playback is limited to within the trim range, meaning markers and loop regions outside of it will not play. However, these markers and loop regions aren't deleted; they remain inactive and are still loaded and saved during import and export.

#### Cue Point Origin

In a Sound Wave asset, there are two sources of marker data — from the original .wav file's data, and from the Waveform Editor's Marker Transformation.

Markers and loop regions are stored as a separate transformation layered on top of the original Sound Wave, rather than overwriting the Sound Wave's original data. This means that if the original .wav file already had marker data embedded in it, that data isn't destroyed by anything you add in the editor.

You can switch between which one is active using the **Cue Point Origin** dropdown in the Sound Wave's Details panel. If no marker data is present in the original .wav file, Cue Point Origin defaults to **Marker Transformation** and **Wave File** if there is data. If it's set to Wave File and you add a marker in the Waveform Editor, you'll be prompted to change Cue Point Origin to Marker Transformation.

![Image](https://dev.epicgames.com/community/api/documentation/image/c2b96bc8-9893-46d5-9146-fd3b363e15ed)

#### Marker and Loop Region Properties

Markers and loop regions are defined by the **FSoundWaveCuePoint** struct. The following properties are readable by Blueprint:

| Property | Description |
| --- | --- |
| CuePointID (int32) | Unique identifier; read-only, automatically assigned. |
| Label (FString) | User-defined string data. |
| Frame Position (int64) | Frame offset in uncompressed wave data. |
| Frame Length (int64) | 0 for markers; forced to be ≥10 frames for loop regions. |
| IsLoopRegion (bool) | Loops this transformation when selected during playback in the editor. |

### Normalize

**Normalize** applies a constant amount of gain to target a maximum volume level.

![Image](https://dev.epicgames.com/community/api/documentation/image/56a30d3d-9d3b-4bf9-bfd7-2acc542cdf59)

To apply a Normalize transformation, follow these steps:

1. In the **Details** panel or the **Processing** panel, under **Transformations**, click the **Add (+)** button.
2. Select **Waveform Transformation Normalize**. ![Image](https://dev.epicgames.com/community/api/documentation/image/6ae7bed5-0317-4e1a-8f83-ec4d483199cb)

Under Normalization you’ll find three options to control the transformation:

| Setting | Description |
| --- | --- |
| **Target** | The maximum target volume in decibels. |
| **Max Gain** | The maximum target gain. |
| **Mode** | The type of analysis used to find the peak volume: **Peak**: Finds the single loudest sample in the file and normalizes based on that. **RMS**: Measures average signal power over time rather than just the single highest peak. **DWeighted Loudness**: Applies a frequency-dependent filter that approximates how the human ear perceives loudness. |

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When applied after a Trim Fade transformation, Normalization will apply only to the trimmed section of the waveform.",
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

### Fade

**Fade** gradually raises or lowers volume at points you choose within the Sound Wave. Each fade region includes a fade-in and a fade-out, and can be placed anywhere on the waveform, with or without a Trim Fade transformation.

You can apply a Fade transformation in three places:

- From the **Processing** panel ![Image](https://dev.epicgames.com/community/api/documentation/image/bae97625-1b8a-40f3-bd7c-219c66ce3640)
- From the **Details** panel
- From the Waveform Editor Toolbar ![Image](https://dev.epicgames.com/community/api/documentation/image/b02f7444-b0b3-4d5f-9db7-9b5039528dc6)

**Curve shapes** control the rate at which volume changes over the course of a fade:

| Curve Shape | Description |
| --- | --- |
| **Linear** | Volume changes at a constant, steady rate from start to end. |
| **Exponential** | Volume starts slow and accelerates toward the end. |
| **Logarithmic** | Volume starts fast and decelerates toward the end. |
| **Sigmoid** | Volume starts slow, accelerates through the middle, and decelerates toward the end. |

You can adjust curve shapes in four places:

- From the Waveform Editor's toolbar. ![Image](https://dev.epicgames.com/community/api/documentation/image/ef314739-e2ab-4aaa-8ff1-1af279b0e39d)
- From the **Processing** panel ![Image](https://dev.epicgames.com/community/api/documentation/image/9518e665-2a44-4c80-a45a-73288a41e8e8)
- From the **Details** panel
- By right-clicking the triangle handles of a fade in or fade out in the Timeline. ![Image](https://dev.epicgames.com/community/api/documentation/image/ecd7c825-725a-4df7-b35a-4600f11e0d37)

You can adjust the duration and shape of curves in the Details or Processing panels, or by dragging the curve handles in the Timeline. The triangle handles adjust duration, and the square handles adjust the fade's start and end time.

[Video: V_Zo9G3H](https://dev.epicgames.com/community/api/cms/videos/V_Zo9G3H/embed.html)

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Selecting a triangle handle and scrolling changes the Fade Curve.",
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

## Export and Reimport

**Export** and **Reimport** let you share edited audio with other tools or teammates, or bring in marker and loop data that was created outside the editor, without redoing your edits from scratch.

To export audio files, follow these steps:

1. In the Waveform Editor’s toolbar, click the three-dot button to choose **Mono** or **Stereo**. ![Image](https://dev.epicgames.com/community/api/documentation/image/a1e48c38-3838-4d8e-9c90-f5dd843f2f6e)
2. Click the export button. ![Image](https://dev.epicgames.com/community/api/documentation/image/f2d6b676-b8fe-4b35-b472-97225f6090df)

You can import files from the Waveform Editor's toolbar in three different ways:

| Reimport Options | Description |
| --- | --- |
| **Reimports asset via referenced .wav file** | Import the most recent .wav files without cue and smpl chunks. This keeps existing transformations in the editor. |
| **Reimport asset via referenced .wav file and overwrite transformations** | Import the .wav file along with cue and smpl chunks. |
| **Reimport from a selected .wav file** | Import any .wav files without cue and smpl chunks. This keeps existing transformations in the editor. |

To locate the reimport options, navigate to the editor toolbar and click the three-dot menu next to the reimport button.

![Image](https://dev.epicgames.com/community/api/documentation/image/604ee94c-2efe-435b-bd4f-2b85f2608eab)

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Markers and loop regions can also be exported back out to .wav files as cue and smpl chunk data.",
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

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The number of times to play the loop from the smpl chunk is ignored. Looped playback is instead controlled by the Waveform Editor.",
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

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If the Start Time is set past a Cue Marker and you export it, that Cue Marker will default to a Frame Position of 0.",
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

## Audio Analysis

Waveform Editor gives you access to audio analysis tools for calculating LUFS and SamplePeakDB. LUFS measures perceived loudness, and SamplePeakDB measures the highest sample amplitude in the audio. These are USoundWave members that display as metadata when hovering over a USoundWave asset in the Content Browser.

These values update automatically whenever you apply a transformation, so you can confirm your edits (such as a Normalize or Fade) have the loudness or peak level you expect without needing to check in an external tool.

Audio analysis is triggered in three cases:

- On asset import or reimport (per asset)
- When opening an asset in the Waveform Editor (per asset)
- Using the [ResaveSoundWaveLoudness](https://dev.epicgames.com/documentation/unreal-engine/waveform-editor-quick-start-in-unreal-engine?application_version=5.8#resave-sound-wave-loudness) commandlet (bulk analysis)

## Commandlets

### FixSoundWaveTimecodeInfoCommandlet

This commandlet fixes LogSlate warnings from USoundWave::TimecodeInfo caused by incorrect symbols.

To use the commandlet, run the following command from your OS command line:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor-Cmd.exe &quot;Path\\To\\YourProject.uproject&quot; -run=FixSoundWaveTimecodeInfoCommandlet",
  "lines_of_code": 1,
  "id": 187981,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODc5ODEsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MToyOSswMDowMCJ9--5f97a880514dd484f4842a76c5647dba943b2baed450efd3a06db305fff9c19f",
  "settings": {
    "is_hidden": false
  }
}
```

To confirm the commandlet was successful, check the log output for the category LogFixSoundWaveTimecodeInfoCommandlet — that's where this commandlet writes its output. When the commandlet starts, you'll see this line first:

`Fixing soundwave timecodeInfo. Note: Params are ignored.`

After that, the log will list every Sound Wave the commandlet fixed. If a particular Sound Wave couldn't be saved after being fixed, an error will be logged for that asset so you know it needs attention.

### ResaveSoundWaveLoudness

This commandlet analyzes legacy USoundWaves and updates their metadata to include LUFS and SamplePeakDB.

To use the commandlet, run the following command from your OS command line:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor-Cmd.exe &quot;Path\\To\\YourProject.uproject&quot; -run=ResaveSoundWaveLoudness",
  "lines_of_code": 1,
  "id": 187982,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODc5ODIsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MToyOSswMDowMCJ9--5420a1f6d1291c5cb90b5ebc36a1b6f5f91c9cc9861e5963b495a4eb7e57ad23",
  "settings": {
    "is_hidden": false
  }
}
```

If your project uses source control (like Perforce), this commandlet needs to check out any Sound Wave files it modifies before it can save changes to them. Add the -AutoCheckOut flag to the command above to have it do this automatically, for example:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "command_line",
  "title": "",
  "code_preview": "UnrealEditor-Cmd.exe &quot;Path\\To\\YourProject.uproject&quot; -run=ResaveSoundWaveLoudness -AutoCheckOut",
  "lines_of_code": 1,
  "id": 187983,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODc5ODMsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjo0MToyOSswMDowMCJ9--47644d79c94a36d8b92b9703d24c395ee4632ad18783d48e3c0305a05c5db2c3",
  "settings": {
    "is_hidden": false
  }
}
```

Without this flag, the commandlet may fail to save changes to files that are still checked in.

## Keyboard Shortcuts

You can customize the following default shortcuts under **Edit > Editor Preferences > General > Keyboard Shortcuts > Waveform Editor**.

| Shortcut | Action |
| --- | --- |
| , | Move loop region start earlier. |
| . | Move loop region start later. |
| ] | Move loop region end earlier. |
| [ | Move loop region end later. |
| Shift + , | Move start to next earlier zero crossing. |
| Shift + . | Move start to next later zero crossing. |
| Shift + ] | Move end to next earlier zero crossing. |
| Shift + [ | Move end to next later zero crossing. |
| = | Increase move amount (1, 10, 50, or 100 ms; default 50 ms). |
| - | Decrease move amount. |
| F | Select next loop marker. |
| B | Select previous loop marker. |
| G | Skip playhead to next marker. |
| H | Snap playhead to next zero crossing. |
| Enter | Stop playback and rewind to start. |
| Space | Toggle play/pause. |
| Shift + Space | Reset playhead to start. |
| Delete | Delete selected marker or loop region. |
| Right-click + drag | Pan. |

```json
{
  "type": "callout",
  "callout_type": "info",
  "blocks": [
    {
      "type": "paragraph",
      "content": "A <b>zero crossing</b> is a point where the waveform's amplitude passes through zero — snapping edits to these points helps avoid audible clicks or pops at cut points.",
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
