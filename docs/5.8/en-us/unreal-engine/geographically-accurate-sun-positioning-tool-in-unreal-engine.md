# Geographically Accurate Sun Positioning Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/geographically-accurate-sun-positioning-tool-in-unreal-engine

> Application Version: 5.8

In some contexts, the position of the Sun in the sky is not an aesthetic choice. Instead, it is a critical design factor.

This is often true in large architectural and construction projects, but it may apply any time you need to produce true-to-life renderings that show realistic patterns of sunlight and shadow.

In these cases, you need to be able to place the Sun in your Unreal Engine Level precisely, according to the same mathematical equations that govern the position of the Sun in the real sky of Earth. These complex equations incorporate a number of settings that include the geographical location of the observer on the globe, the date, and the time of day.

The **Sun Position Calculator** Plugin solves these mathematical equations for you in the Unreal Engine. You define the latitude, longitude, cardinal points, date, and time of day. Then, the Sun Position Calculator works in tandem with the default sky sphere in the Unreal Engine to place the Sun disk in the sky sphere and to orient the main Directional Light in the Level.

## Getting Started

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "<strong>Prerequisite</strong>: The Sun Positioner works with the default <strong>BP_Sky_Sphere</strong> that you'll find already set up for you in most new levels you create in the Unreal Editor. You must make sure that your Level contains a <strong>BP_Sky_Sphere</strong> instance.",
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

To get started:

1. From the **main menu**, choose **Edit > Plugins**.
2. Find the **Sun Position Calculator** plugin under the **Misc** category, and check its **Enabled** checkbox. ![Enable the Sun Position Calculator plugin](https://dev.epicgames.com/community/api/documentation/image/f6f3ff58-6eb8-436b-95b4-458d5cf6a81c) *Click for full image.*
3. Click **Restart Now** to apply your changes and re-open the Unreal Editor. ![Restart Unreal Editor Now](https://dev.epicgames.com/community/api/documentation/image/ae1f9521-f7e8-40f7-9e3d-c938ac4199e1) *Click for full image.*
4. Navigate to the **Content Browser**, open the **Settings** and enable both **Show Engine Content** and **Show Plugin Content**. ![Adjusting settings of the Content Browser](https://dev.epicgames.com/community/api/documentation/image/c8259450-80c0-4451-b8e4-d97259c212ff)
5. Find the **BP\_SunPosition** Asset in the **SunPosition Content** folder, and drag it into the **Viewport**. ![Drag and drop the BP_SunPosition](https://dev.epicgames.com/community/api/documentation/image/51c7fb6b-9830-411f-ab8f-90bceb73c8d1) It is represented by a gizmo that looks like the cardinal points of a compass. (This gizmo only appears in the Unreal Editor, not when you run your Project.)
6. Select the gizmo in the **Viewport**, or the **BP\_SunPosition** Actor in the **Outliner**. ![Select the BP_SunPosition](https://dev.epicgames.com/community/api/documentation/image/b05ccbfe-11ea-473f-807b-fe5b075f132b) *Click for full image.*
7. In the **Details** panel, set up the properties of your scene that govern the Sun placement: ![Set the location, date, and time](https://dev.epicgames.com/community/api/documentation/image/ff443e11-a242-4b08-bbe8-8efcdda56f6f) The Details panel also has the following settings:

As you change the values of these properties, you should see the Sun move around in your sky and the shadows change in the Unreal Editor.

[Video: 1_nnhwddit](https://dev.epicgames.com/community/api/cms/videos/1_nnhwddit/embed.html)

## Modifying Settings at Runtime

You can change the settings for the **BP\_SunPosition** Actor at runtime. This allows you to drive the position and light angle of the Sun based on UI widgets or other gameplay events.

1. In order to be able to change the angle of the sunlight at runtime, you need to make the main Directional Light in your Level Movable. Select the Directional Light in the **Outliner** or the **Level Viewport**, find the **Mobility** setting in the **Details** panel, and set it to **Movable**. ![Setting the Light Mobility](https://dev.epicgames.com/community/api/documentation/image/24c93439-b524-4298-8a6e-976b6b80c5a3)
2. When you want to modify a value at runtime in a Blueprint script, you need an Object Reference to the **BP\_SunPosition** Actor contained in your Level. You can retrieve it dynamically using the **Get All Actors of Class** node as shown below: ![Get a reference to the BP_SunPosition Actor](https://dev.epicgames.com/community/api/documentation/image/3b7cc9f6-b1ba-4951-be58-a860f018fe24)
3. Once you have the Object Reference, drag right from its output port and expand the **Variables** category to find the list of **Get** and **Set** nodes that you can use to retrieve and set the same values exposed in the **Details** panel in the Unreal Editor. ![Get and Set API for the BP_SunPosition Actor](https://dev.epicgames.com/community/api/documentation/image/44842ded-9830-4ef6-b535-62548a9b51ea)
4. Set as many values as you need to their new values. When you're done, drag right from the output port of the **BP\_SunPosition** variable and invoke its **Update Sun** node. ![Update Sun function](https://dev.epicgames.com/community/api/documentation/image/90960b8f-132a-48b2-8026-6bebbb810231)

For example, the following snippets from a Widget Blueprint set up a UI slider that changes the hour to any value between 6am and 10pm.

![Example of changing the sun position at runtime](https://dev.epicgames.com/community/api/documentation/image/7f5b5022-1242-4291-801b-66067404a698)

_Example of changing the sun position at runtime_

*Click for full image.*

In action, the slider looks like this:

[Video: 0_bfhjwypf](https://dev.epicgames.com/community/api/cms/videos/0_bfhjwypf/embed.html)
