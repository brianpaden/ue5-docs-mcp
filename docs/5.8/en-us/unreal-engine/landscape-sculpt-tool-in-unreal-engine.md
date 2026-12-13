# Landscape Sculpt and Erase Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-sculpt-tool-in-unreal-engine

> Application Version: 5.8

This is an overview of the Landscape Sculpt and Landscape Erase painting tools.

The **Sculpt** tool gives you a way to raise and lower the height of the landscape heightmap in the shape of the currently selected brush and falloff.

## Using the Sculpt Tool

[Video: 1_pw9jt70a](https://dev.epicgames.com/community/api/cms/videos/1_pw9jt70a/embed.html)

In this example, the Sculpt tool applies height values to raise or lower the height data for the landscape. Clicking and applying movement over the region you want to paint adjusts the values based on the tool settings used.

Use the following controls to sculpt your landscape heightmap:

| Controls | Operation |
| --- | --- |
| **Left Mouse Button** | Heightens or increases the heightmap data for the selected edit layer. |
| **Shift + Left Mouse Button** | Lowers or decreases the heightmap for the selected edit layer. |

### Tool Settings

| ![Sculpt Tool](https://dev.epicgames.com/community/api/documentation/image/c44352e9-0c5c-4527-bd9c-2c14898bf6b6) | ![Sculpt Tool Properties](https://dev.epicgames.com/community/api/documentation/image/7d64b561-d6e6-4751-9a9e-d39e610710e5) |
| --- | --- |

| Property | Description |
| --- | --- |
| **Tool Strength** | Controls how much effect each brush stroke has. If you're using a pen or tablet with pressure-sensing enabled, this affects the strength of the tool. |
| **Use Target Value** | Enables a target value that the tools blend toward with each brush stroke. |

The brush strength determines how much raising or lowering happens when you use the Sculpting tool.

## Using the Erase Tool

The **Erase** tool removes height data from the active landscape edit layer, restoring the heightmap data. It’s used to selectively clear sculpting changes, making it easy to refine terrain.

| Controls | Operation |
| --- | --- |
| **Left Mouse Button** | Removes height data from the selected edit layer’s heightmap. |

| ![Image](https://dev.epicgames.com/community/api/documentation/image/6c753dc4-01b3-4153-9a27-a1a78b161a0e) | ![Image](https://dev.epicgames.com/community/api/documentation/image/a0257d2f-b4c7-4b2f-a8af-cbd012c91032) |
| --- | --- |

| Property | Description |
| --- | --- |
| **Tool Strength** | Controls how much effect each erase stroke has. If you're using a pen or tablet with pressure-sensing enabled, this affects the strength of the tool. |
