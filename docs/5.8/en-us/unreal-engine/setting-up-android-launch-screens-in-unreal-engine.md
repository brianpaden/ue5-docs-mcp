# Setting up Android Launch Screens

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-android-launch-screens-in-unreal-engine

> Application Version: 5.8

Support for custom launch screens in **Android** projects is available inside the **Project Settings** under the **Platforms > Android > Launch Images** section.
You can set the background, portrait, or landscape images used as well as whether or not the feature is enabled/disabled (refer to the table below for more information).

*Launch Images Options*

| Option | Description |
| --- | --- |
| **Show Launch Image** | Shows the launch image as a startup splash screen. If enabled, either or both launch images selected for the project will be included depending on the orientation setting in the project. |
| **Download Background Vertical Image** | Used as the background for OBB downloading when a device is in a vertical orientation. |
| **Download Background Horizontal Image** | Used as the background for OBB downloading when a device is in a horizontal orientation. |
| **Launch Portrait** | Used as a splash screen for applications with Portrait, Reverse Portrait, Sensor Portrait, Sensor or Full Sensor orientation. |
| **Launch Landscape** | Used as a splash screen for applications with Landscape, Sensor Landscape, Reverse Landscape, Sensor or Full Sensor orientation. |

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can change your application's orientation settings in Project Settings. Navigate to <strong>Platforms &gt; Android &gt; APK Packaging</strong> and click the <strong>Orientation</strong> dropdown to select what orientations you want to be valid for your application.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 26945282,
      "caption": "",
      "alt_text": "Orientation Settings Dropdown menu",
      "image": {
        "id": 26945282,
        "file_name": "ue5_1-01-orientation-menu.png",
        "file_size": 49764,
        "content_type": "image/png",
        "created_at": "2026-06-12T19:17:02.830+00:00",
        "height": 429,
        "width": 872,
        "storage_key": "4fa43065-1814-411b-9654-2e786f4c1081",
        "context": "documentation"
      },
      "storage_key": "4fa43065-1814-411b-9654-2e786f4c1081",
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

## Configuring Launch Images

To configure your project to use the Launch Images:

1. Inside your project from the **Main** menu, select **Edit > Project Settings**. ![Open the Project Settings](https://dev.epicgames.com/community/api/documentation/image/8789aa77-d9fb-449a-ae96-fbc2e24798bd)
2. In the **Project Settings**, on the left under **Platforms** select **Android** to display the project settings for Android apps. ![Navigate to the Android section](https://dev.epicgames.com/community/api/documentation/image/05e44366-13f1-4b1b-9474-a8c325830c5c)
3. Scroll down to the **Launch Images** section and make sure the **Show launch image** check box is enabled. ![Set the Show launch image option](https://dev.epicgames.com/community/api/documentation/image/74828981-46c4-42c5-9b91-55ce40e5704b)
4. Click the **...** icon next to each image to open a browser where you can select your image from your computer. ![Open browser for selecting the image](https://dev.epicgames.com/community/api/documentation/image/c8be595a-320f-4216-ae40-36f4a314f9b1)
5. Once you have selected the images you want to use they will be added to the project and included during the startup splash screen. ![Example of the final setup](https://dev.epicgames.com/community/api/documentation/image/146a2afb-7fab-4560-886f-82420bd65526)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Examples for portrait and landscape images may be found in the Engine/Build/Android/Java/res/drawable folder as PNG files.",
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
