# Live Link Hub Settings

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/live-link-hub-settings

> Application Version: 5.8

Configuring Capture Manager in Live Link Hub.

## General Settings

The **Capture Manager** settings in **Live Link Hub** can be accessed through the **Settings** menu.

| ![Live Link Hub Settings](https://dev.epicgames.com/community/api/documentation/image/f1d4d6cc-1522-4b75-bcb1-1ae8d2783695) | ![Plugins Capture Manager](https://dev.epicgames.com/community/api/documentation/image/82dd7e48-9884-4ab6-a6f9-b75159f73aa0) |
| --- | --- |

- **Default Working Directory**: Specify the (potentially temporary) location where converted data will be stored during the ingest process.
- **Should Clean Working Directory**: Whether the downloaded and converted files should be deleted from the **Working Directory** after ingest is complete (successfully or otherwise).
- **Download Directory**: Location where data downloaded from a remote device (such as Live Link Face device) will be stored.
- **Enable Third Party Encoder**: If enabled, use a third party encoder/decoder ([FFmpeg](https://ffmpeg.org/)) for data conversion, with additional settings as provided.
- **Parallel Jobs**: The number of jobs to process in parallel when ingesting.

Naming tokens can be used to automatically populate parts of the **Working Directory** and **Download Directory** locations.

## Third Party Encoder Support

It is possible to use an external third party media encoder or decoder ([FFmpeg](https://ffmpeg.org/)) for data conversion during ingest. This may be desirable if the default workflow using Windows Media Foundation does not support the data format you wish to work with.

To configure a third party encoder or decoder:

1. Download and install FFmpeg from [ffmpeg.org](http://ffmpeg.org/).
2. Ensure E**nable Third Party Encoder** is enabled in the settings. This will cause some additional options to be available. ![Image](https://dev.epicgames.com/community/api/documentation/image/ceda2a92-6dd0-4c59-aa8a-f6e81a336ae6)
3. Provide the additional settings as needed: **Third Party Encoder**: The full path to the ffmpeg executable. **Custom Video Command Arguments**: To be used when executing the third party encoder with video data. **Custom Audio Command Arguments**: To be used when executing the third party encoder with audio data.
