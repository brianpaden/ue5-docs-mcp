# Landscape Region Selection Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-region-selection-tool-in-unreal-engine

> Application Version: 5.8

The **Region Selection** tool selects specific areas of a Landscape. The tool uses the standard landscape brush settings to help select portions of the landscape actor. This selection can be used to fit a Landscape gizmo to a particular area, or to act as a mask when copying data to/pasting data from a gizmo.

## Using the Region Selection Tool

[Video: V_Uqb6j2](https://dev.epicgames.com/community/api/cms/videos/V_Uqb6j2/embed.html)

The example above demonstrates features of the Region Selection tool.

- The example shows the functioning of the default selection method, where you can paint a mask on the landscape by clicking and dragging the brush over it.
- Shift-click and drag removes landscape area from an existing selection.
- Disabling **Use Region As Mask** removes the mask effect, but does not clear the selected area.
- Disabling **Negative Mask** inverts the selection, so that the area painted by the brush is now the unmasked area.
- Clicking **Clear Region Selection** reverts all the landscape selection.
- With no selected landscape, disabling Negative Mask means the entire landscape is the mask.

Use the following controls to paint areas that can be used for selection by doing the following:

| Controls | Operation |
| --- | --- |
| **Left Mouse Button** | Adds to the selected region. |
| **Shift + Left Mouse Button** | Removes from the selected region. |

```json
{
  "type": "comparison_slider",
  "image_left_id": 26368794,
  "caption_left": "Without Selection",
  "image_right_id": 26368795,
  "caption_right": "With Selection",
  "image_left": {
    "id": 26368794,
    "file_name": "01-without-selection.png",
    "file_size": 1000189,
    "content_type": "image/png",
    "created_at": "2026-01-08T18:11:30.312+00:00",
    "height": 752,
    "width": 904,
    "storage_key": "d494ff73-4251-4c02-8a5f-29447df8d976",
    "context": "documentation"
  },
  "image_right": {
    "id": 26368795,
    "file_name": "02-with-selection.png",
    "file_size": 968600,
    "content_type": "image/png",
    "created_at": "2026-01-08T18:11:30.537+00:00",
    "height": 752,
    "width": 904,
    "storage_key": "182f9d5d-cbae-45a4-9383-b9d5e84e1462",
    "context": "documentation"
  },
  "image_left_storage_key": "d494ff73-4251-4c02-8a5f-29447df8d976",
  "image_right_storage_key": "182f9d5d-cbae-45a4-9383-b9d5e84e1462",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In this example, an area has been painted for selection that can then be used for masking layers, or with the Copy/Paste tool.

## Select Mask Settings

![Select-mask-tool](https://dev.epicgames.com/community/api/documentation/image/2c05e951-d9c8-422a-a28c-7a9a947c663e)

![Select-mask-options](https://dev.epicgames.com/community/api/documentation/image/acfa5d63-15fe-4502-91f6-b48c81b0658b)

| Property | Description |
| --- | --- |
| **Clear Region Selection** | Clears the current selected region(s). |
| **Use Region as Mask** | When enabled, the region selection acts as a mask, where the active area is the selected region. When disabled, the region selection does not show as a mask, but is not cleared. Enabled by default. |
|   | ![Region Selection](https://dev.epicgames.com/community/api/documentation/image/6275b0b9-286f-4231-b290-4e1d11a907e5) |
| **Negative Mask** | When enabled, and when **Use Region as Mask** is also enabled, the region selection acts as the mask's area. When disabled, the mask's area is the unselected region. Enabled by default. |
|   | ![Region Mask Negative Selection](https://dev.epicgames.com/community/api/documentation/image/de4cc06a-4a03-4e74-b3d1-cff94d35b974) |
