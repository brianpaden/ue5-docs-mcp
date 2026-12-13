# Using Editor Viewports

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-editor-viewports-in-unreal-engine

> Application Version: 5.8

Basic concepts and features of the Viewports in Unreal Editor.

The **Viewports** are your window into the worlds you create in Unreal Engine. They can be navigated just as you would in a game or can be used in a more schematic design sense as you would for an architectural Blueprint. The Unreal Editor viewports contain a variety of tools and visualizers to help you see exactly the data you need.

![Viewports Topic](https://dev.epicgames.com/community/api/documentation/image/5859feba-5c6e-4d4b-a12d-a09681a56c12)

_Click image for full size._

## Viewport Types

There are two main types of Viewports in Unreal Editor: Perspective and Orthographic. The perspective view is a
3D window into the game world. The Orthographic views - Front, Side, and Top - are 2D Viewports that each look
down one of the main axes (X, Y, or Z).

|   |   |   |   |
| --- | --- | --- | --- |
| ![View Perspective](https://dev.epicgames.com/community/api/documentation/image/72f4a04a-27c0-417a-9208-3dd817b8915f) | ![View Front](https://dev.epicgames.com/community/api/documentation/image/122afc15-e39a-43d2-bb34-8952ffb2133a) | ![View Side](https://dev.epicgames.com/community/api/documentation/image/88924040-3127-424c-85e0-5d0474adde18) | ![View Top](https://dev.epicgames.com/community/api/documentation/image/dd1f5ccb-a0e0-4010-8287-8b38f7c33a0b) |
| Perspective (3D) | Front (X-Axis) | Side (Y-Axis) | Top (Z-Axis) |

You can cycle through the types of Viewports by pressing **Alt** and **G**, **H**, **J**, or **K**. These set the
Viewport to be Perspective, Front, Side, or Top, respectively.

## Viewport Layout

By default, you see a single Perspective Viewport when you open Unreal Editor.

![Viewport](https://dev.epicgames.com/community/api/documentation/image/737eb23d-5fc4-49d6-9de2-1d594d0aad4a)

_Click image for full size._

The **Viewport** panel actually contains multiple Viewports, which are laid out in a grid and any of which can be shown
maximized. The default layout is a 4x4 that consists of one of each type of Viewport - Perspective, Top, Front, and Side.

![Viewport](https://dev.epicgames.com/community/api/documentation/image/fa4d9951-fbc6-4645-9fb7-bd3f73e3b0c0)

_Click image for full size._

The Viewports can be minimized and maximized using the and
buttons located in the top right corner of each Viewport.

## View Modes

The Unreal Editor viewports have a large number of visualization modes to help you see the type of data being processed in your scene, as well as to diagnose any errors or unexpected results. The more common view modes have their own hotkeys, but all can be accessed from the viewport within the **View Mode** menu.

![Viewmode Menu](https://dev.epicgames.com/community/api/documentation/image/f0b875c4-9e6f-4dde-828c-3a66f34d7cfe)

_Click image for full size._

![Viewmodes Submenu Button](https://dev.epicgames.com/community/api/documentation/image/eb151b7a-b4f4-463f-84d2-ecd8caadad7b)

_Click image for full size._

The most commonly used view modes are shown here:

|   |   |   |
| --- | --- | --- |
| ![Viewmode Lit](https://dev.epicgames.com/community/api/documentation/image/380e1dfe-8ed4-4549-bb9f-9a09193f7de3) | ![Viewmode Unlit](https://dev.epicgames.com/community/api/documentation/image/fa6e7a42-11d4-4691-a80e-4b88a83e5708) | ![Viewmode Wireframe](https://dev.epicgames.com/community/api/documentation/image/e615255d-1cba-4c29-ae5b-d18f1b0e8cae) |
| Lit | Unlit | Wireframe |

See [Viewport Modes](viewport-modes-in-unreal-engine.md) for a listing and description of all available modes.

## Game View

**Game View** causes the Viewport to display the scene as it would appear in the game. This means that none of the
editor-specific elements - such as the Actor icons - are shown. It gives you an easy way to see just how your level
will look when you run it in the game.

_Drag the slider to toggle Game View._

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/91e1c351-f29b-4489-8a10-f150923979af)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/1ba4846a-489b-40b7-bc0f-6ffda3dd79ef)

To enable Game View, simply press the **G** key (by default) with the Viewport focused or choose the **Game View** option from the
Viewport Options menu:

![Gamemode Viewport](https://dev.epicgames.com/community/api/documentation/image/8dcd245f-14a7-4617-a95a-1772f3edf0e2)

_Click image for full size._

## Immersive Mode

Viewports have another state in addition to maximized and minimized that they can be in called **Immersive Mode**. This refers to
Viewport being maximized out to the full extents of the window containing the **Viewport** panel. When you have the Level editor
maximized, this enables you to have your Viewport run in full-screen for a truly *immersive* editing experience!

To enable Immersive Mode, simply press the **F11** key (by default) with the Viewport focused or choose the **Immersive Mode** option
from the Viewport Options menu:

![Immersive Mode Options](https://dev.epicgames.com/community/api/documentation/image/e45f1811-c3c5-4485-b2db-a2abdb61068c)

_Click image for full size._

You can restore the Viewport to normal using the same procedure above or by pressing the
button located at the top right of the Viewport when in Immersive Mode.

### Windows

_Drag the slider to see Immersive Mode in action!_

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/0f866a97-a898-4a89-8aab-bad6d3503179)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/ae09bfc2-2cf7-4936-84bb-22dc1311d7b3)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/981a8c9a-ea2b-4e85-92c6-884dbb171c49)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/53fb4965-2a8f-49c9-8ae0-8a40468750b8)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/e1728f6f-9a0c-47c3-8d78-04e3e17768d8)
6. ![Step 6](https://dev.epicgames.com/community/api/documentation/image/46b64e83-a444-4aa0-8f69-89976d14f8e7)

### Macos

_Drag the slider to see Immersive Mode in action!_

1. ![Step 1](https://dev.epicgames.com/community/api/documentation/image/34cdb2b0-5296-4ac3-aec6-9557a6c548f3)
2. ![Step 2](https://dev.epicgames.com/community/api/documentation/image/566bb586-1979-47d9-a19f-0d3ad99a3a0f)
3. ![Step 3](https://dev.epicgames.com/community/api/documentation/image/8697eef4-1091-4d3c-b5a2-1397c32bd8f6)
4. ![Step 4](https://dev.epicgames.com/community/api/documentation/image/04e23e46-0008-45cb-8bee-aa8bddecca4b)
5. ![Step 5](https://dev.epicgames.com/community/api/documentation/image/a718eb8b-65bc-4d4a-9e3e-faaf2b17a9e2)
