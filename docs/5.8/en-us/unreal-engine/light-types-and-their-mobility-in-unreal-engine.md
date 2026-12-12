# Light Types and Their Mobility

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/light-types-and-their-mobility-in-unreal-engine

> Application Version: 5.8

Unreal Engine provides several types of light to create nearly any type of lighting scenario and to work with small to large scale worlds. Each of these types of lights also has its own mobility option to define how it interacts with the other Actors in the scene and how the lighting system will utilize the light.

## Types of Lights

The types of lights available in the Editor make it possible to light your world in various styles and configurations to achieve the look you want for your project. With these light types, you can light any size scenes from large sprawling worlds to small localized interiors.

Unreal Engine provides the following types of lights:

- **Directional Lights** are the primary outdoor light, or any light that needs to appear as if it's casting light from extreme, or near infinite, distances.
- **Sky Light** captures the background of the scene and applies it to the Level's geometry.
- **Point Lights** act as a light bulb, casting light in all directions from a single point.
- **Spot Lights** emit light from a single point in a direction limited by a set of cones.
- **Rect Lights** emit light from a rectangular surface in a direction.

**Directional** and **Sky Lights** are useful for large exteriors or to provide lighting and shadowing through interior openings. For large exteriors, Directional Lights are most effective for lighting dense foliage and other geometry more efficiently.

| ![directional light](https://dev.epicgames.com/community/api/documentation/image/64ca6200-670a-446a-b451-a60de54f9056) | ![sky light](https://dev.epicgames.com/community/api/documentation/image/28c6f93a-aa13-4744-bf69-2aefffb899aa) |
| --- | --- |

**Point**, **Spot**, and **Rect Lights** are useful for lighting smaller localized areas. Their type and properties can help define their shape and look within a given scene. These types of lights also share a lot of the same properties.

| ![point light](https://dev.epicgames.com/community/api/documentation/image/6f8937a4-5c76-4325-acc5-2a9cb6f1c73a) | ![spot light](https://dev.epicgames.com/community/api/documentation/image/dfeb1ce3-bd95-4de0-b715-548c0624e3a1) | ![rectangular area light](https://dev.epicgames.com/community/api/documentation/image/1a91ac0c-4413-4a47-8266-138fc24c95c1) |
| --- | --- | --- |

### Overview of Light Types

- [Related Document](en-us/unreal-engine/directional-lights-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/sky-lights-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/point-lights-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/spot-lights-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/rectangular-area-lights-in-unreal-engine.md)

## Light Mobility

Each type of Actor in a scene has its own **Mobility** setting that controls whether it is allowed to move or change in some way during gameplay. For Light Actors, the mobility selection defines how the light will be treated in the scene when a light build is taking place.

It's important to choose the type of light mobility that makes the most sense for your project as they will impact performance, look, and design choice. Some features of lights are limited in their functionality or not entirely supported for some platforms or machines. For example, dynamic shadowing is not supported for all types of lights on mobile platforms.

Each Light Actor has three mobility states:

![light mobility selection](https://dev.epicgames.com/community/api/documentation/image/e26979e6-4e5d-4202-9de6-928621d8cca2)

| Mobility State | Description |
| --- | --- |
| **Static** | This mobility is reserved for Light Actors that are not intended to move or update in any way during gameplay. Static lights will contribute to pre-calculated lightmaps using [Lightmass](https://dev.epicgames.com/documentation/unreal-engine/lightmass-basics-in-unreal-engine?application_version=5.8). These lights will illuminate the scene and generate lighting data for any Actors set to Static and Stationary, but for Movable ones, they will be lit by lighting data stored in the [Indirect Lighting Cache](https://dev.epicgames.com/documentation/unreal-engine/indirect-lighting-cache-in-unreal-engine?application_version=5.8) or [Volumetric Lightmaps](https://dev.epicgames.com/documentation/unreal-engine/volumetric-lightmaps-in-unreal-engine?application_version=5.8) to light them. |
| **Stationary** | This mobility is reserved for Actors that can change during gameplay, but not move. These lights can change in some way during gameplay, such as having their color or intensity changed, or turned completely off. Stationary Lights contribute to pre-calculated lightmaps using [Lightmass](https://dev.epicgames.com/documentation/unreal-engine/lightmass-basics-in-unreal-engine?application_version=5.8), but they can also cast dynamic shadows for movable objects. Stationary lights come with added cost and are limited by the number of lights that can affect a single object at any given time. For example, a single object can only be affected by up to four shadow-casting Stationary Lights at any time. |
| **Movable** | This mobility is reserved for Light Actors that need to be added, removed, or moved during gameplay. These lights only cast dynamic shadows. In addition to being able to move them during gameplay, they can also change their color, intensity, and other light properties as needed. Care must be taken when using lights with this mobility since their shadowing cost is the most costly. However, non-shadowing Movable lights are very inexpensive to calculate, and carry a lower cost than lights that are set to Static since there is no lighting data that needs to be saved to disk. |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "New projects use Lumen Global Illumination by default. When Lumen is enabled, it replaces the indirect lighting baked into lightmaps. Static lights then don't contribute any lighting, since all of their lighting is baked, while Stationary and Movable lights get their bounce lighting from Lumen instead.",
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

### Overview of Light Mobility

- [Related Document](en-us/unreal-engine/movable-light-mobility-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/stationary-light-mobility-in-unreal-engine.md)

- [Related Document](en-us/unreal-engine/static-light-mobility-in-unreal-engine.md)
