# Tools Folder Structure

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/tools-folder-structure-in-unreal-engine

> Application Version: 5.8

![The recommended Tools folder structure in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/84f3d997-949a-4fea-ae5e-d302ac35a546)

The **Tools** folder contains custom [Blueprints](https://dev.epicgames.com/documentation/unreal-engine/blueprints-visual-scripting-in-unreal-engine?application_version=5.8) and widgets, [Level Snapshot](https://dev.epicgames.com/documentation/unreal-engine/level-snapshots-in-unreal-engine?application_version=5.8) Filters and Presets, and [Remote Control](https://dev.epicgames.com/documentation/unreal-engine/remote-control-for-unreal-engine?application_version=5.8) Presets. The following list describes each tool.

- Blueprint Tool A: Separate folder per-Stage blueprint used, containing it's source: BP\_Tool *or* WBP\_WidgetTool — The principle Blueprint. Enums - Related enumerations used in the Blueprint. E\_(Description) Structs - Related structures used in the Blueprint. F\_(Description) SubBlueprints - Only present if any sub-blueprints are used. BP\_(Description) SubWidgets - Only present if any sub-widget blueprints are used. WBP\_(Description)
- Remote Control: Remote control presets used RCP\_(Description)
- Common

![A diagram of the recommended Tools folder structure](https://dev.epicgames.com/community/api/documentation/image/22990c37-5729-4e73-bc03-8150862a26b9)

_A diagram showing the recommended tools folder structure for your project in the Content Browser._
