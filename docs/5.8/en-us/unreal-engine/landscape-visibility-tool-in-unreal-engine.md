# Landscape Visibility Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/landscape-visibility-tool-in-unreal-engine

> Application Version: 5.8

The **Visibility** tool gives you a way to mask out (create holes) parts of your Landscape, for areas such as tunnels or caves. This means you can create three-dimensional level environments while using the landscape system despite its two-dimensional heightmap sculpting limitations. You can create areas like tunnels artificially by adding holes to the landscape that seamlessly transition to non-landscape static mesh sections.

## Using the Visibility Tool

[Video: V_my64kW](https://dev.epicgames.com/community/api/cms/videos/V_my64kW/embed.html)

In this example, we used the Visibility tool with a **Landscape Material** set up to use a [Landscape Visibility Mask node](https://dev.epicgames.com/documentation/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.8#landscape-visibility-mask-node). This means you can paint parts of the Landscape invisible or visible so that you can create caves and other underground areas using additional Static Mesh Actors. This demonstration shows painting the invisibility and then repainting the visibility.

Use the following controls to paint masked or to unmask areas of visibility for your Landscape:

| Controls | Operation |
| --- | --- |
| **Left-Click** | Adds the visibility mask, making the Landscape invisible. |
| **Shift + Left-click** | Removes the visibility mask, making the Landscape components visible again. |

```json
{
  "type": "comparison_slider",
  "image_left_id": 26824272,
  "caption_left": "Before",
  "image_right_id": 26824273,
  "caption_right": "After",
  "image_left": {
    "id": 26824272,
    "file_name": "visibility-masking-before.png",
    "file_size": 3277267,
    "content_type": "image/png",
    "created_at": "2026-04-01T23:15:52.793+00:00",
    "height": 1850,
    "width": 2300,
    "storage_key": "eaa0d477-8024-4aba-bdf9-40ed0f35e25f",
    "context": "documentation"
  },
  "image_right": {
    "id": 26824273,
    "file_name": "visibility-masking-after.png",
    "file_size": 3344996,
    "content_type": "image/png",
    "created_at": "2026-04-01T23:15:57.330+00:00",
    "height": 1850,
    "width": 2300,
    "storage_key": "9b9b77e2-8804-4db7-bf63-232e8b945c13",
    "context": "documentation"
  },
  "image_left_storage_key": "eaa0d477-8024-4aba-bdf9-40ed0f35e25f",
  "image_right_storage_key": "9b9b77e2-8804-4db7-bf63-232e8b945c13",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In this example, we used the functionality of the Landscape Visibility Masking node to paint invisible (or masked out) areas for the Landscape. When painting masked-out areas, you only get a visible or invisible state, so there is no way to have a transitional gradient from fully masked to unmasked.

### Using a Visibility Mask to Create a Hole

Although you can use the sculpting tools to create vertical holes in your Landscape, you might find that you also want to create horizontal ones, such as ones for tunnels or caves. You can do so by using visibility masking to "paint" away the visibility of a section of your Landscape with the Visibility tool.

Before you can paint away the visibility of a section of your Landscape, you must set up the Landscape Material correctly using a Visibility Mask Node. For information about setting this up properly, see the [Landscape Visibility Mask Node](https://dev.epicgames.com/documentation/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.8#landscape-visibility-mask-node) section in the Landscape Material documentation.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can also use a Landscape Hole Material assigned to your Landscape Material to paint away visibility, but this is a legacy feature and is more costly to render, and so is not the preferred method. If you are using this method, we recommend switching to using the Landscape Visibility Mask node instead.",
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

### Create a Landscape Hole

1. Make sure you have a **Landscape Hole Material** assigned to your Landscape. ![Landscape Visibility Mask node](https://dev.epicgames.com/community/api/documentation/image/396ea06d-c539-4441-812b-84d061067966)
2. In the Landscape toolbar, in **Sculpt** mode, select the **Visibility** tool. ![Visibility Tool](https://dev.epicgames.com/community/api/documentation/image/0444d123-f59d-45a8-8660-76be74e636b6)
3. Find the location on your Landscape where you want to create a hole. ![Landscape No Tunnel](https://dev.epicgames.com/community/api/documentation/image/5ed255b4-9cc7-4c14-aa99-911ea0bdd1d9)
4. Adjust the brush size to the size you want to use, then **Left-click** to paint a hole and S**hift + Left-click** to erase an existing hole. ![Landscape Mountain Cave Mask](https://dev.epicgames.com/community/api/documentation/image/ccb24a91-50b7-4eca-988f-e1d045bede4c)
5. You can now fit Static Mesh Actors in the hole in the Landscape to create a tunnel. ![Landscape Mountain Hole](https://dev.epicgames.com/community/api/documentation/image/bc1f7b2c-22c5-4857-bcb3-0e573e47dd3e)

## Tool Settings

![Visibility Tool](https://dev.epicgames.com/community/api/documentation/image/f573e37c-dffc-40b3-a6c7-cb47f4033edc)

There are no tool settings specific to Visibility that can be adjusted in this section. Follow the steps to set up your Landscape Material with a [Visibility Mask node](https://dev.epicgames.com/documentation/unreal-engine/landscape-materials-in-unreal-engine?application_version=5.8#landscape-visibility-mask-node), and use the paint controls to draw in your masked areas.

If you do not have a Landscape Visibility Mask node in the Landscape Material assigned to your Landscape, you will see the following warning in the Visibility tool panel under **Target Layers**:

![Visibility Tool Warning](https://dev.epicgames.com/community/api/documentation/image/7718a20d-94be-4589-bbcc-02dc4175517c)
