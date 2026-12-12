# Color Material Expressions

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/color-material-expressions-in-unreal-engine

> Application Version: 5.8

## Desaturation

The **Desaturation** expression desaturates its input, or converts the colors of its input into shades of gray, based a certain percentage.

| Item | Description |
| --- | --- |
| Properties |   |
| **Luminance Factors** | Specifies the amount that each channel contributes to the desaturated color. This is what controls that green is brighter than red which is brighter than blue when desaturated. |
| Inputs |   |
| **Fraction** | Specifies the amount of desaturation to apply to the input. Percent can range from 0.0(full original color, no desaturation) to 1.0 (fully desaturated). |

![Desaturation Material Expression](https://dev.epicgames.com/community/api/documentation/image/3b9919a3-1446-4572-b62d-157256fa00f6)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "<strong>Programmers:</strong> Define desaturated color <code>D</code>, input color <code>I</code> and luminance factor <code>L</code>.  The output will be <code>O = (1 - Percent)*( D.dot( I )) + Percent * I</code>",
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
