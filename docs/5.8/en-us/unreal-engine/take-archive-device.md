# Take Archive Device

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/take-archive-device

> Application Version: 5.8

The **Take Archive** device enables the ingest of arbitrary video, audio, depth, and calibration data identified using a take metadata file (`.cptake`). You can use the device for more control over how the data is represented and handle incompatible take content that does not with the other **Capture Manager** devices.

This device is backwards compatible with takes created for use with Capture Manager and **MetaHuman Animator** in **Unreal Engine** 5.5 and earlier.

![Device Manager Take Archive Ingest](https://dev.epicgames.com/community/api/documentation/image/9c355b98-9a17-4094-9f25-00e6df90a9f2)

- **Display Name**: The name of the device as it will appear in the **Devices** list.
- **Take Directory**: the path to the root folder containing the `.cptake` metadata file. This folder can contain subfolders.

### Directory Structure

The Take Archive device expects the **Take Directory** to contain one or more `.cptake` metadata files alongside their referenced media files. Media file paths inside the `.cptake` can be absolute or relative to the directory containing the `.cptake` file itself.

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "console_output",
  "title": "",
  "code_preview": "+-- take_1\n|   +-- top.mov\n|   |-- bot.mov\n|   \\-- metadata.cptake\n|\n|-- metadata.cptake\n\\-- take_2.mov",
  "lines_of_code": 7,
  "id": 187895,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODc4OTUsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozODo1NSswMDowMCJ9--5c268b71a9988eb7070fbad74fda65474ce4f5ee8c587570379b851101363ed8",
  "settings": {
    "is_hidden": false
  }
}
```

## Take Metadata Files (.cptake)

Take metadata files (.cptake) are JSON files that describe the contents of a take. They provide a way for the Capture Manager to work with data that does not meet the expectations of other devices, or to give you more control over how data is represented.The 
format adheres to a JSON schema located in:

- `\Engine\Plugins\VirtualProduction\CaptureManager\CaptureManagerCore\Content\TakeMetadata\Schema`

The current schema version is **4.2**. Earlier versions are supported for backwards compatibility.

Below is a minimal example `.cptake` file for a mono video take:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "console_output",
  "title": "",
  "code_preview": "{\n  &quot;Version&quot;: {\n    &quot;Major&quot;: 4,\n    &quot;Minor&quot;: 2\n  },\n  &quot;UniqueId&quot;: &quot;2b42db4d-11e5-49ab-8a4d-a78212345597&quot;,\n  &quot;TakeNumber&quot;: 1,\n  &quot;Slate&quot;: &quot;MySlateName&quot;,\n  &quot;Device&quot;: {\n    &quot;Name&quot;: &quot;MyDeviceName&quot;,\n",
  "lines_of_code": 21,
  "id": 187896,
  "url_signature": "eyJzbmlwcGV0X2lkIjoxODc4OTYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjozODo1NSswMDowMCJ9--7eb5679d613630306b371cd328202015a521b7111278262561762d9f0b95670b",
  "settings": {
    "is_hidden": false
  }
}
```

### Supported Device types

The supported device types compatible with MetaHuman Animator are:

- StereoHMC
- iPhone

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "If converting a <b>Live Link Face</b> take into the <code class=\"inline-code\">.cptake</code> format, set the <code class=\"inline-code\">Model </code>to the numerical component of the <code class=\"inline-code\">deviceModel</code>found in the original <code class=\"inline-code\">take.json</code> file. For example, if the <code class=\"inline-code\">deviceModel</code>in the <code class=\"inline-code\">take.json</code> file is <code class=\"inline-code\">iPhone14</code>,<code class=\"inline-code\">3</code>, set <code class=\"inline-code\">Model</code>in the new <code class=\"inline-code\">.cptake</code> metadata file to <code class=\"inline-code\">14</code>,<code class=\"inline-code\">3</code>.",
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

### Supported Formats

The supported `Format` values for a `Video` section are:

- mov
- mp4
- png
- jpg
- jpeg

The supported `Format` values for a `Depth` section are:

- mha\_depth
- exr

The supported `Format` values for an `Audio` section are:

- wav
- mov
- mp4

The supported `Format` values for a `Calibration` section are:

- opencv
- mhaical

## Top-Level Structure

| Property | Type | Required | Description |
| --- | --- | --- | --- |
| `Version` | object | **Yes** | Schema version. See Version. |
| `UniqueID` | string | **Yes** | A GUID that uniquely identifies this take. |
| `TakeNumber` | integer | **Yes** | The take number. Must be ≥ 1. |
| `Slate` | string | **Yes** | The slate name for this take. |
| `Device` | object | **Yes** | Information about the capture device. See Device. |
| `DateTime` | string | No | ISO 8601 date-time with timezone (for example, `"2023-02-27T08:57:17.796000Z"`). |
| `Thumbnail` | string | No | Relative path to a thumbnail image file for this take. |
| `Video` | array | No | Array of video content entries. See Video / Depth. |
| `Depth` | array | No | Array of depth content entries. Same structure as Video. |
| `Audio` | array | No | Array of audio content entries. See Audio. |
| `Calibration` | array | No | Array of calibration data entries. See Calibration. |

## References

- [Related Document](en-us/unreal-engine/cptake-reference-in-unreal-engine.md)
