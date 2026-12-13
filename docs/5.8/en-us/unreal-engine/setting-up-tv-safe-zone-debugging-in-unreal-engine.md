# Setting Up TV Safe Zone Debugging

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setting-up-tv-safe-zone-debugging-in-unreal-engine

> Application Version: 5.8

How to use TV Safe Zone Debugging tool for working on UI

During working on UI for **Unreal Engine** (UE) projects, it's important to avoid placing UI elements (text or widgets) too close to the edges of the screen.
If you place UI elements near edge of the screen, it can cause them to be distorted depends on device.
Use **TV Safe Zone Debugging** tool for ensure that UI items are located as you need.
Get familiar with this document for understanding how to use TV Safe Zone Debugging tool in UE projects.

## What are TV Safe Zones

A TV Safe Zone or Safe Area is the term used in television production to describe the area of the television picture that ensures the content can be cleanly viewed by a majority of TV viewers.
Generally speaking, the most important content for a TV show will be placed in this area to ensure that it will not be distorted when viewed on a wide range of TV sets.

> [!NOTE]
> You can read more about TV Safe Zones and Safe Areas on the following Wikipedia page: [TV Safe area](http://tinyurl.com/zq55mzl).

## Difference between Title Safe Zones & Action Safe Zones

UE has two different types of TV Safe Zones: the Title Safe Zone and the Action Safe Zone.

- **Title Safe Zone -** The Title Safe Zone is for UI or Text elements, to make sure they are not cut off or distorted when viewed.
- **Action Safe Zone -** The Action Safe Zone is used to allow characters or enemies to wander partially offscreen.

> [!NOTE]
> The area outside of the Action Safe zone will probably be clipped on displays with overscan, while areas between the Action Safe zone and Title Safe zone may be partially clipped.
> It's OK to have some action (such as other characters or enemies) occur in that region. The Action Safe zone is the same size as the Title Safe zone on many platforms.

## TV Safe Zone Commands

Following section provides commands you can use with the TV Safe Zone. Also section describes two different ways you can enable and use the TV Safe Zone Debugging tool in your UE project.

Use following TV Safe Zone commands via the UE console.

| Command Name | Value | Description |
| --- | --- | --- |
| `r.DebugSafeZone.Mode` | 0 | Disables all overlays. |
| `r.DebugSafeZone.Mode` | 1 | Enables Title safe zone. |
| `r.DebugSafeZone.Mode` | 2 | Enables Action safe zone. |
| `r.DebugSafeZone.OverlayAlpha` | 0 to 1 | Controls how opaque the debug visualization overlay is (Default is 0.3) |
| `r.DebugSafeZone.TitleRatio` | 0 to 1 | Controls the action safe zone margins returned in FDisplayMetrics (Default is 0.9). |
| `r.DebugActionZone.ActionRatio` | 0 to 1 | Controls the action safe zone margins returned in FDisplayMetrics (Default is 0.9). |

You can also place the TV Safe Zone commands in your projects `DefaultEngine.ini` file under the `[SystemSettings]` section.

```cpp
[SystemSettings]
	r.DebugSafeZone.Mode 1
	r.DebugSafeZone.TitleRatio 0.9
	r.DebugSafeZone.ActionRatio 0.9
```

## Activating the Title Safe Zone Debug Preview

> [!WARNING]
> To correctly display the ratio of the safe areas, you **must** run the project in either **Windowed Fullscreen** or **Fullscreen** mode.
> If you don't, the safe zone will not display correctly, or will display a smaller size than expected.

Following section shows how to activate the Safe Zones in the Debug preview.

1. From the **Main Toolbar**, go to the **Play** buttons panel and click to open drop-down menu. In the **Play Modes** menu, select **New Editor Window (PIE)**. This launches the game in a new window. ![Launch project in New Editor Window](https://dev.epicgames.com/community/api/documentation/image/11e4620b-06ab-4a0c-8677-2df56409ef79)
2. Enlarge window with launched project for fullscreen view. ![Enlarge window to fullscreen](https://dev.epicgames.com/community/api/documentation/image/c00694ea-537f-46bd-8f62-b4a90ebef89c)
3. Press the **TILDE ( ~ )** key to open the **Unreal Console**. Do the following: Type `r.DebugSafeZone.TitleRatio 0.9`, and press the **ENTER** key to apply it. Type `r.DebugSafeZone.OverlayAlpha 0.4`, and press the **ENTER** key to apply it. Type `r.DebugSafeZone.Mode 1`, and press the **ENTER** key to apply it. ![Example entering command](https://dev.epicgames.com/community/api/documentation/image/0110751c-99f6-45dc-b68a-c2153d20d11a)
4. You should now see a slightly transparent red border placed around the entire play window, as seen in the image below. ![Example of demonstration of the Safe Zone](https://dev.epicgames.com/community/api/documentation/image/cc9c6adc-0417-475a-b568-27b3d90f3042) *Click image for full view.*

## Adjusting the Size of the Safe & Action Zones

You can adjust the size of either the Safe or Action Zones by entering the following commands into the Unreal Console.

| Command Name | Value | Description |
| --- | --- | --- |
| `r.DebugSafeZone.TitleRatio` | 0 to 1 Range | Controls the Safe Zone margins returned in FDisplayMetrics (Default is 0.9). |
| `r.DebugActionZone.ActionRatio` | 0 to 1 Range | Controls the Action Safe Zone margins returned in FDisplayMetrics (Default is 0.9). |

> [!TIP]
> It is not possible to have both the Safe and Action Zone active at the same time. To view another zone, you will have to disable the one you are currently viewing and then enable the one you want to view.

In the images below, the command `r.DebugActionZone.ActionRatio` was used to decrease to size of the Action Zone from **0.99** all the way down to **0.1**.

_Dragging the slider will show what happens when adjusting the size of the Safe Zone._

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/ac656278-c904-4484-8570-3255fddd6f0d)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/d541d2ea-4c91-4743-be17-52d4631c6ffb)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/e78b882e-70d2-4277-a124-8d99040768c8)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/a70a9cbf-160d-4600-a598-5def6f3d0d0c)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/a62c0925-0488-4e6d-9cd6-8cdfa635e5cc)
6. ![Step 6](https://dev.epicgames.com/community/api/documentation/image/03936595-5b7f-4a4f-923e-81635e5f54bd)
7. ![Step 7](https://dev.epicgames.com/community/api/documentation/image/13e3c6c4-2bd1-4d33-8aac-2550ed62ca05)
8. ![Step 8](https://dev.epicgames.com/community/api/documentation/image/c2eb7732-1512-4eb4-9d4d-62c8aef7acce)
9. ![Step 9](https://dev.epicgames.com/community/api/documentation/image/6ee8f55e-ab23-406d-9b77-021e55b3b96a)
10. ![Step 10](https://dev.epicgames.com/community/api/documentation/image/e04a08ab-0042-4745-be8f-366196e8002d)

## Adjusting the Alpha of the Safe & Action Zone Overlay

You can increase or decrease the opacity of the Safe & Action Zones by entering the following command into the Unreal Engine console.

| Command Name | Value | Description |
| --- | --- | --- |
| `r.DebugSafeZone.OverlayAlpha` | 0 to 1 | Controls the opacity of the Safe & Action Zones overlays(Default is 0.3). |

In the images below you can see what happens to the opacity of the Safe & Action Zone overlays when the value of `r.DebugSafeZone.OverlayAlpha` was set from a value of 1.0 to a value of 0.1.

_Dragging the slider will show what happens when adjusting the opacity of the Overlay Alpha._

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/2954ea04-920a-4783-888e-def6a0b11319)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/683502ac-31fb-40aa-97f4-a8a8171d8c70)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/6a6405c0-2533-4c46-928e-535c770a47d3)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/8bffebcd-6345-48ba-b097-179291169dee)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/d7e755d8-4b9e-440a-b0c9-ac61d7b9529d)

## TV Safe Zone Troubleshooting

In the following section we will go over some pieces of information you need to be aware of to ensure that you are using the TV Safe Zone tool correctly.

- Right now the safe areas are defined in terms of the full screen size (the API wasn't really designed for non-consoles) rather than returning the ratios directly to let them be used in windowed mode. This could be changed in the future, but for now you need to be running in **windowed fullscreen** or **fullscreen** for the ratio to be correct.
- The UI isn't currently expected to be able to handle this changing at runtime, so if you change the TitleRatio / ActionRatio via the console while running you'll probably need to switch game modes to see the changes (e.g., go from front-end to in-game or vis-versa, or 'open FrontEndScene' again).
- When using this tool on the PS4, you only need the first command, **r.DebugSafeZone.Mode 1** as the Safe Zone values are driven by the system setting you can pick in the PS4 OS menus.
