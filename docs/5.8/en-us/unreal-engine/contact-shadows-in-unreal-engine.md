# Contact Shadows

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/contact-shadows-in-unreal-engine

> Application Version: 5.8

When creating scenery and characters for your application, there are times when you'll want to add visual depth to
the rendering. Adding **Contact Shadows** is a great way to improve the visual depth and fidelity of your scene
because they provide a more accurate approximation of shadowing, allowing you to add a contoured shadow that
might not be achieved with other shadowing algorithms.

## Adding Detail to your Characters

One use case for enabling Contact Shadows for a given [Point Light](https://dev.epicgames.com/documentation/unreal-engine/point-lights-in-unreal-engine?application_version=5.8)
is to render an additional Level of Detail (LOD) for your characters. The following images should give you a good idea of
what Contact Shadows can add to a character. As you drag the comparison slider from right to left, you'll notice that the
character located within the radius of a Point Light with enabled Contact Shadows exhibits additional details that aren't
present when Contact Shadows are turned off.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104773,
  "caption_left": "Contact Shadow Off",
  "image_right_id": 27104774,
  "caption_right": "Light's Contact Shadow Length = 0.1",
  "image_left": {
    "id": 27104773,
    "file_name": "ContactShadow_Off.png",
    "file_size": 1992929,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:39:26.622+00:00",
    "height": 792,
    "width": 1201,
    "storage_key": "08805be0-e892-41d4-8605-d0a9c8918d7e",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104774,
    "file_name": "ContactShadow_On.png",
    "file_size": 2008047,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:39:26.716+00:00",
    "height": 792,
    "width": 1201,
    "storage_key": "e5f65d06-84c9-454e-8308-6d4c8f418028",
    "context": "documentation"
  },
  "image_left_storage_key": "08805be0-e892-41d4-8605-d0a9c8918d7e",
  "image_right_storage_key": "e5f65d06-84c9-454e-8308-6d4c8f418028",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

When you turn on Contact Shadows, you're directing the renderer to execute a per-pixel screen space algorithm on a
per-light basis. This means that the Contact Shadow algorithm is executing a light computation pass,
performing scene depth buffer ray marching so as to determine whether the queried pixel is to be occluded from the
Point Light source that has Contact Shadows enabled.

## Scenes with Contact Shadows

Another use case for enabling Contact Shadows is to eliminate the need for computing parallax occlusion mapping shadows
within a material's pixel shader that only supports one light. The following image provides a comparison of parallax
occlusion mapping materials with and without Contact Shadows enabled.

![Image](https://dev.epicgames.com/community/api/documentation/image/6176e4cd-1111-49e6-a1a4-b6492bd891ac)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "It's important to note that your parallax occlusion mapping materials should output the pixel depth offset.",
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

The following is an example of Contact Shadows interacting with a parallax occlusion mapping material.

![image alt text](https://dev.epicgames.com/community/api/documentation/image/27d86f24-f2e9-4653-b940-39c8a7c95395)

*Contact shadow length = 0.1 on both lights.*

## Enabling Contact Shadows

By default, Contact Shadows are disabled on all lights, because **Contact Shadow Length** defaults to 0. The steps below use a Point Light, but the setting works the same way on every light type. To enable Contact Shadows, perform the following steps:

1. First, drag a **Point Light** into your scene. ![Image](https://dev.epicgames.com/community/api/documentation/image/9a7cc9c1-5cc1-4295-9a1b-10942c135c74)
2. Now, expand the **Light** section of the **Details** panel for your newly created Point Light Component by clicking on the expansion arrow, and then expand the category's advanced section. ![Image](https://dev.epicgames.com/community/api/documentation/image/478be065-e18a-4923-9ed0-62b96392df8c) *Click for full image.*
3. To enable contact shadows, set the **Contact Shadow Length** to a value greater than 0. This setting is only editable when **Cast Dynamic Shadows** is enabled on the light. ![Image](https://dev.epicgames.com/community/api/documentation/image/0d5f63e4-8d15-4828-9f72-5c45f59bf6e6) *Click for full image.*

By setting the Contact Shadow's length to a value greater than 0, you're directing the renderer to trace rays from a pixel's position toward the
light source through the scene's depth buffer. Typically, you'll want to set the Contact Shadow's length to a maximum value of 1, where 1 means
that the ray traverses the entire screen. Whereas, setting the Contact Shadow's length to a value of 0.5 means that the ray traverses
only half of the screen. Note that the number of samples taken in the scene depth buffer remain constant, which means that you'll see more noise
(artifacts) as you increase the Contact Shadow's length. Basically, a Contact Shadow length of 0.75 generates more noise than a length of 0.1.

## Contact Shadow Settings

Every light type has these settings in the advanced section of its **Light** category. They control how far contact shadow rays travel and how dark the resulting shadows are.

| Property | Description |
| --- | --- |
| **Contact Shadow Length** | Length of the screen space ray trace for sharp contact shadows. A value of 0 disables contact shadows. The slider goes up to 0.1, but you can type larger values. |
| **Contact Shadow Length In World Space Units** | Whether **Contact Shadow Length** is in world space units instead of screen space units. |
| **Contact Shadow Casting Intensity** | Intensity of the contact shadows cast by primitives with **Contact Shadow** enabled. A value of 0 casts no shadow, and 1 (the default) is fully shadowed. |
| **Contact Shadow Non Casting Intensity** | Intensity of the contact shadows cast by primitives with **Contact Shadow** disabled. A value of 0 (the default) casts no shadow. |

Each primitive component, such as a Static Mesh or Skeletal Mesh Component, also has a **Contact Shadow** setting in the advanced section of its **Lighting** category. It's enabled by default and requires **Cast Shadow**. Disable it to stop an object casting contact shadows, or use **Contact Shadow Non Casting Intensity** to give those objects a lighter shadow.

With Virtual Shadow Maps, the default for new projects, contact shadows usually aren't needed for sharp contact detail. They can still be useful for picking up cheap shadows from objects that don't render into shadow maps.
