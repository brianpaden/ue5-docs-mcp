# Sky Atmosphere Component

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-atmosphere-component-in-unreal-engine

> Application Version: 5.8

The **Sky Atmosphere** component in Unreal Engine is a physically-based sky and atmosphere-rendering technique. It's flexible enough to create an Earth-like atmosphere with time-of-day featuring sunrise and sunset, or to create extraterrestrial atmospheres of an exotic nature. It also provides an aerial perspective to which you can simulate transitions from ground to sky to outer space with proper planetary curvature.

![Sky Atmosphere with time-of-day featuring sunrise and sunset](https://dev.epicgames.com/community/api/documentation/image/9f0986c6-0880-4e1c-80d6-26e77da1d4bf)

The Sky Atmosphere gives an approximation of light scattering through a planetary atmosphere's participating media, giving outdoor levels a more realistic or exotic look by including the following:

- You can have two atmospheric Directional Lights that receive sun disk representation in the atmosphere with sky color that depends on the sunlight and atmosphere properties.
- A sky color that will vary, depending on the altitude of the sun, or in other terms, how close the dominant Directional Light's vector gets to being parallel with the ground.
- Control over scattering and fuzzy settings, allowing for full control of your atmospheric density.
- Aerial perspective that simulates the curvature of the world when transitioning from ground to sky to space views.

## Enabling the Sky Atmosphere Component

Enable the Sky Atmosphere component by following these steps using the **Place Actors** panel in the Level Editor:

1. Place a **Sky Atmosphere** component in the scene. ![Drag a Sky Atmosphere into your scene](https://dev.epicgames.com/community/api/documentation/image/551212a0-30d2-44fb-b458-63995bbbf1ce)
2. Place a **Directional Light** in the scene. ![Drag a Directional Light into your scene](https://dev.epicgames.com/community/api/documentation/image/46567752-2a0d-49dc-aff6-0fcb18ae3f72)
3. From its **Details** panel, enable **Atmosphere Sun Light**. ![Select Directional Light and enable Atmosphere Sun Light](https://dev.epicgames.com/community/api/documentation/image/0d2239e4-97f3-4a5b-8936-430e457b915b) If using multiple **Directional Lights**, set the **Atmosphere Sun Light Index** for each; for instance, 0 for the Sun and 1 for the Moon.
4. Place a **Sky Light** in the scene to capture Sky Atmosphere and have it contribute to the scene lighting. ![Drag a Sky Light into your scene](https://dev.epicgames.com/community/api/documentation/image/3419682b-8ac5-4085-a359-f1072a64da85)

### Adjusting Atmospheric Directional Lights

When you've enabled **Atmosphere Sun Light** on your **Directional Light(s)** and set the **Atmosphere Sun Light Index** for each, you can quickly adjust each light's position using the following keyboard shortcuts:

- **Ctrl + L** with mouse movement will adjust the Directional Light set to index 0. Typically this would be the Sun.
- **Ctrl + Shift + L** with mouse movement will adjust the Directional Light set to index 1. Typically this would be the Moon.

Moving these light sources will affect the atmosphere based on properties set in the Sky Atmosphere component for each Directional Light.

[Video: 1_mranvqz3](https://dev.epicgames.com/community/api/cms/videos/1_mranvqz3/embed.html)

## Sky Atmosphere Model

Simulating the sky and atmosphere requires several properties that mimic the look and feel of a real-world atmosphere. These properties can be used to define the look of the sky and atmosphere by scattering light in an appropriate and accurate manner. By default, the Sky Atmosphere component represents the Earth.

For an Earth-like planet, the atmosphere is made up of multiple layers of gasses. They themselves are made up of particles and molecules that have their own shape, size and density. When photons (or light energy) enter the atmosphere and collide with the particles and molecules there, they are either scattered (reflected) or absorbed (see below).

![Particle Light Interaction](https://dev.epicgames.com/community/api/documentation/image/c477d6cc-74d5-485e-8464-0c9a1afb628e)

*(1) Incident Light from the Sun; (2) Particles in the Atmosphere; (3) Redirected Light Energy.*

The Sky Atmosphere system simulates absorption with Mie scattering and Rayleigh scattering. These scattering effects enable the sky to appropriately change colors during time-of-day transitions by simulating how the incident light interacts with particles and molecules in the atmosphere.

[Video: 1_soahvwan](https://dev.epicgames.com/community/api/cms/videos/1_soahvwan/embed.html)

*The sky color changes depending on the time-of-day simulation when using the Sky Atmosphere component.*

### Rayleigh Scattering

The interaction of light with smaller particles (such as air molecules) results in **Rayleigh scattering**. This type of scattering is highly dependent on the light wavelength. For instance, in the Earth's sky, blue scatters more than other colors, giving the sky its blue color during the daytime. However, at sunset, it appears red because light rays need to travel further in the atmosphere. After long distances, all blue light is scattered away before other colors, resulting in colorful sunsets full of yellow, orange, and red colors.

![Rayleigh Scattering](https://dev.epicgames.com/community/api/documentation/image/dc9c08e6-7fb4-48fe-816d-a005c96d20cd)

*(1) Incident light; (2) Small particles in the atmosphere; (3) Rayleigh scattered light energy.*

In an Earth-like atmosphere, when sunlight interacts with small particles (1) in the atmosphere (2), Rayleigh scattering happens throughout the atmosphere. The upper atmosphere is less dense compared to the lower atmosphere near the Earth's surface (3).

![Rayleigh Atmosphere Interaction](https://dev.epicgames.com/community/api/documentation/image/21e59382-1564-45b1-a80a-cbda3a2df593)

Increasing or decreasing the density of particles in the atmosphere causes light to scatter more or less.

```json
{
  "type": "include",
  "excerpt_id": 2964,
  "excerpt_assignment_id": 4438,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see the effects of decreasing and increasing the Rayleigh Scattering Scale. (Left to right, 1–3)",
      "images": [
        {
          "image_id": 27100111,
          "storage_key": "64b5189b-200a-41fc-b79e-3302e6c385fd",
          "context": "documentation",
          "image": {
            "id": 27100111,
            "file_name": "09-ray-leigh.png",
            "file_size": 465875,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:19.776+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "64b5189b-200a-41fc-b79e-3302e6c385fd",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100112,
          "storage_key": "68506433-34d3-46f3-8846-915420b025fd",
          "context": "documentation",
          "image": {
            "id": 27100112,
            "file_name": "10-ray-leigh2.png",
            "file_size": 465447,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:20.108+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "68506433-34d3-46f3-8846-915420b025fd",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100113,
          "storage_key": "1b6d6ebd-d9b2-482a-8502-6988b4dea1e6",
          "context": "documentation",
          "image": {
            "id": 27100113,
            "file_name": "11-ray-leigh3.png",
            "file_size": 457127,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:20.299+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "1b6d6ebd-d9b2-482a-8502-6988b4dea1e6",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "9kzb",
  "settings": {
    "is_hidden": false
  }
}
```

1. **Decreased** scattering causes light to scatter less through the atmosphere. This is 10x less dense than Earth's atmosphere.
2. This is representative of an Earth-like atmospheric density.
3. **Increased** scattering allows light to scatter more through the atmosphere. This is 10x more dense than Earth's atmosphere.

### Mie Scattering

The interaction of light with larger particles—such as those from dust, pollen, or air pollution—suspended in the atmosphere results in **Mie scattering**. These particles are referred to as aerosols and can be caused naturally or by human activity. Incident light that follows the Mie scattering theory usually absorbs light, causing the clarity of the sky to appear hazy by occluding light. Light also usually scatters more forward, resulting in bright halos around the light's source, such as around the sun disk in the sky.

![Mie Scattering](https://dev.epicgames.com/community/api/documentation/image/d56f66d9-de6c-4370-a656-51f188e775b3)

*(1) Incident light; (2) Large particles in the atmosphere; (3) Mie-scattered light energy.*

Increasing or decreasing the aerosol density causes more or less clarity in the sky, contributing to how hazy it looks.

```json
{
  "type": "include",
  "excerpt_id": 2965,
  "excerpt_assignment_id": 4439,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see the effects of decreasing and increasing the Mie Scattering Scale. (Left to right, 1–3)",
      "images": [
        {
          "image_id": 27100114,
          "storage_key": "e8039b9b-8a82-459e-868a-30779f8de798",
          "context": "documentation",
          "image": {
            "id": 27100114,
            "file_name": "13-mie.png",
            "file_size": 456715,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:20.580+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "e8039b9b-8a82-459e-868a-30779f8de798",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100115,
          "storage_key": "dbd039bb-732e-4015-a48c-69d10fc2cd6d",
          "context": "documentation",
          "image": {
            "id": 27100115,
            "file_name": "14-mie2.png",
            "file_size": 460908,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:20.716+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "dbd039bb-732e-4015-a48c-69d10fc2cd6d",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100116,
          "storage_key": "b05fddcf-0d3c-4b55-a82a-fd16aa2828eb",
          "context": "documentation",
          "image": {
            "id": 27100116,
            "file_name": "15-mie3.png",
            "file_size": 441000,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:20.852+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "b05fddcf-0d3c-4b55-a82a-fd16aa2828eb",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "8WbQ",
  "settings": {
    "is_hidden": false
  }
}
```

1. **Decreased** particle density allows the sky to appear more clearly. It has less haze and light is scattered less directionally.
2. Default Mie scattering scale.
3. **Increased** particle density causes the sky to become occluded. It also causes the sky to appear hazy with the strong forward scattering lob around the incident light direction.

### Mie Phase

The *Mie Phase* controls how uniformly light scatters when interacting with larger aerosol particles in the atmosphere. With Mie scattering, light usually scatters more forward, resulting in bright halos around the light's source, such as around the sun disk in the sky.

![Mie Phase](https://dev.epicgames.com/community/api/documentation/image/670a28c9-d8d4-4663-8003-f03aca10a042)

*(1) Incident Light; (2) Larger particles in the atmosphere; (3) Stronger Mie-scattered light energy.*

Use the **Mie Anisotropy** property to control how uniformly Mie scattering happens across the atmosphere.

```json
{
  "type": "include",
  "excerpt_id": 2966,
  "excerpt_assignment_id": 4440,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see the effects of decreasing and increasing the Mie Anisotropy of the atmosphere. (Left to right, 1–3)",
      "images": [
        {
          "image_id": 27100117,
          "storage_key": "6c4991e6-7318-49a6-b871-bb967ae73cb8",
          "context": "documentation",
          "image": {
            "id": 27100117,
            "file_name": "17-mie-phase.png",
            "file_size": 406065,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:21.027+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "6c4991e6-7318-49a6-b871-bb967ae73cb8",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100118,
          "storage_key": "0a3a4a2d-eded-42a7-96fd-b483c5a7767a",
          "context": "documentation",
          "image": {
            "id": 27100118,
            "file_name": "18-mie-phase2.png",
            "file_size": 438389,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:21.160+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "0a3a4a2d-eded-42a7-96fd-b483c5a7767a",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100119,
          "storage_key": "9cd63b20-006c-4168-9221-175cef9a1683",
          "context": "documentation",
          "image": {
            "id": 27100119,
            "file_name": "19-mie-phase3.png",
            "file_size": 440336,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:21.334+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "9cd63b20-006c-4168-9221-175cef9a1683",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "7jeY",
  "settings": {
    "is_hidden": false
  }
}
```

1. **Decreasing** the Mie Anisotropy scatters light more uniformly across the atmosphere. This example is using a value of 0.
2. Default settings mimic an Earth-like atmosphere. This example is using a value of 0.8.
3. **Increasing** the Mie Anisotropy scatters light more directionally causing it to tighten around the light source. This example is using a value of 0.9.

### Atmospheric Absorption

The amount and colors absorbed are controlled using the **Absorption Scale** and **Absorption** color picker properties. The examples below demonstrate removing a single RGB color through the increased Absorption Scale.

```json
{
  "type": "include",
  "excerpt_id": 2967,
  "excerpt_assignment_id": 4441,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see the effects of decreasing and increasing the Absorption Scale of the atmosphere. (Left to right, 1-3)",
      "images": [
        {
          "image_id": 27100120,
          "storage_key": "fbeb1f61-e271-4ef1-8a11-db9f8fc47d67",
          "context": "documentation",
          "image": {
            "id": 27100120,
            "file_name": "20-absorption.png",
            "file_size": 402765,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:21.517+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "fbeb1f61-e271-4ef1-8a11-db9f8fc47d67",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100121,
          "storage_key": "279c64d1-3a48-4a81-b394-5e4a32a28021",
          "context": "documentation",
          "image": {
            "id": 27100121,
            "file_name": "21-absorption2.png",
            "file_size": 386748,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:21.675+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "279c64d1-3a48-4a81-b394-5e4a32a28021",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100122,
          "storage_key": "f729ea03-00f7-45cd-8f84-069046be92c9",
          "context": "documentation",
          "image": {
            "id": 27100122,
            "file_name": "22-absorption3.png",
            "file_size": 379906,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:21.833+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "f729ea03-00f7-45cd-8f84-069046be92c9",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "k1gW",
  "settings": {
    "is_hidden": false
  }
}
```

1. **No** atmospheric absorption.
2. Default Earth Ozone absorption scale.
3. **Increased** Ozone absorption scale.

The amount and colors absorbed are controlled using the **Absorption Scale** and **Absorption** color picker properties. The examples below demonstrate removal of a single RGB color through an atmosphere with increased absorption.

|   |   |   |
| --- | --- | --- |
| ![Green Absorbed](https://dev.epicgames.com/community/api/documentation/image/b0a4e694-e929-4cfa-8dbb-1f7b635e3139) | ![Red Absorbed](https://dev.epicgames.com/community/api/documentation/image/e1bf9c8c-14b9-4e66-bfd5-d2042ea634b5) | ![Blue Absorbed](https://dev.epicgames.com/community/api/documentation/image/acaa16c8-3d10-417a-a630-67e45c34ece4) |
| Green Absorbed | Red Absorbed | Blue Absorbed |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Absorption of some colors may not be as noticeable during different times of day due to the way light scatters through the atmosphere.",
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

### Altitude Distribution

The Sky Atmosphere component enables you to control the atmosphere from not only a ground perspective but also from an aerial and space one. This means that you can effectively define the curvature of your world so that transitioning from ground to sky to space feels and looks like a real-world atmosphere.

Use the following properties to achieve this use:

- **Ground Radius** to define the planet's size.
- **Atmosphere Height** to define the height of the atmosphere above which we stop evaluating light interactions with the atmosphere.
- **Rayleigh Exponential Distribution** to define the altitude (in kilometers) at which Rayleigh scattering effect is reduced to 40% due to reduced density.
- **Mie Exponential Distribution** to define the altitude (in kilometers) at which Mie scattering effect is reduced to 40% due to reduced density.

```json
{
  "type": "include",
  "excerpt_id": 2968,
  "excerpt_assignment_id": 4442,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see the effects of decreasing and increasing Rayleigh height of the atmosphere. (Left to right, 1–3)",
      "images": [
        {
          "image_id": 27100123,
          "storage_key": "a08a340d-dfe8-4360-8d01-03ac361443a9",
          "context": "documentation",
          "image": {
            "id": 27100123,
            "file_name": "26-alt-dist.png",
            "file_size": 463937,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.018+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "a08a340d-dfe8-4360-8d01-03ac361443a9",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100124,
          "storage_key": "9724eabc-fd1b-4be3-b193-e3a88d2915c7",
          "context": "documentation",
          "image": {
            "id": 27100124,
            "file_name": "27-alt-dist2.png",
            "file_size": 463762,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.161+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "9724eabc-fd1b-4be3-b193-e3a88d2915c7",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100125,
          "storage_key": "bbf0d86f-7d73-41eb-ab1c-21e198246dcd",
          "context": "documentation",
          "image": {
            "id": 27100125,
            "file_name": "28-alt-dist3.png",
            "file_size": 442786,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.309+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "bbf0d86f-7d73-41eb-ab1c-21e198246dcd",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "rBgN",
  "settings": {
    "is_hidden": false
  }
}
```

1. Rayleigh Atmosphere Height is **0.8** kilometers.
2. Default Rayleigh Atmosphere Height of **8** kilometers.
3. Rayleigh Atmosphere Height is **80** kilometers.

### Artistic Direction

Additionally, the Sky Atmosphere component supports artistic control when designing the *look* of your project.

#### Aerial Perspective Scale

The **Aerial Perspective View Distance Scale** property scales distances from the view to surfaces to make them look thicker when viewed from a high enough distance above the ground surface.

```json
{
  "type": "include",
  "excerpt_id": 2969,
  "excerpt_assignment_id": 4443,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to change the Aerial Perspective View Distance Scale property. (Left to right, 1-3)",
      "images": [
        {
          "image_id": 27100126,
          "storage_key": "9638f452-04a1-4648-85ee-645df9998367",
          "context": "documentation",
          "image": {
            "id": 27100126,
            "file_name": "29-aerial-perspective.png",
            "file_size": 435765,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.486+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "9638f452-04a1-4648-85ee-645df9998367",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100127,
          "storage_key": "81abd68e-2778-4daf-a7f4-1d3dcca3d196",
          "context": "documentation",
          "image": {
            "id": 27100127,
            "file_name": "30-aerial-perspective-increased.png",
            "file_size": 425561,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.640+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "81abd68e-2778-4daf-a7f4-1d3dcca3d196",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100128,
          "storage_key": "ab6a2053-3643-41af-9cd3-12cea659ea18",
          "context": "documentation",
          "image": {
            "id": 27100128,
            "file_name": "30-aerial-perspective-increased.png",
            "file_size": 425561,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.772+00:00",
            "height": 503,
            "width": 1155,
            "storage_key": "ab6a2053-3643-41af-9cd3-12cea659ea18",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "degR",
  "settings": {
    "is_hidden": false
  }
}
```

1. Some atmospheric properties were set up for this scene.
2. The same scene with the Aerial Perspective View Distance Scale increased slightly.
3. The same scene with Aerial Perspective View Distance Scale doubled.

#### Exponential Height Fog

Mie scattering is a component of the atmosphere and is a height fog simulation in itself, meaning you can already use it to create height fog in your scene without using the Exponential Height Fog component (see below).

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103605,
  "caption_left": "Sky Atmosphere's Height Fog",
  "image_right_id": 27103606,
  "caption_right": "Sky Atmosphere | with Exponential Height Fog",
  "image_left": {
    "id": 27103605,
    "file_name": "32-sky-atmosphere-height-fog.png",
    "file_size": 2924348,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.181+00:00",
    "height": 1014,
    "width": 1916,
    "storage_key": "2ab1c967-b6da-46ae-8c80-22337007e6e5",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103606,
    "file_name": "33-sky-atmosphere-with-expo-height-fog.png",
    "file_size": 2744450,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.278+00:00",
    "height": 1014,
    "width": 1916,
    "storage_key": "cd510a43-8f03-4b19-99b1-15be3ad71ee9",
    "context": "documentation"
  },
  "image_left_storage_key": "2ab1c967-b6da-46ae-8c80-22337007e6e5",
  "image_right_storage_key": "cd510a43-8f03-4b19-99b1-15be3ad71ee9",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

*Height fog produced from the Sky Atmosphere component without Exponential Height Fog component.*

Should your project require **Exponential Height Fog**, it can be enabled in Project Settings > Engine > Rendering > Optimizations by enabling **Support Sky Atmosphere Affecting Height Fog**.
Contribution from height fog is additive; it applies sky atmosphere height fog on top of the existing faked colors provided by the Exponential Height Fog component. To have Sky Atmosphere component affect and influence Exponential Height Fog, you'll need to set Fog Inscattering Color and Directional Inscattering Color to Black using their respective color pickers.

![Set Fog Inscattering Color and Directional Inscattering Color to Black using their respective color pickers](https://dev.epicgames.com/community/api/documentation/image/f64f851e-be2e-4e26-94dc-47d79e8e394b)

With these set, you can use the Sky Atmosphere's **Height Fog Contribution** setting under the **Art Direction** category to apply artistic control over how much light coming through the atmosphere affects the height fog.
Below is an example of height fog contribution being adjusted.

```json
{
  "type": "include",
  "excerpt_id": 2970,
  "excerpt_assignment_id": 4444,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see the height fog contribution increase and decrease its contribution to the Sky Atmosphere component. (Left to right, 1-3)",
      "images": [
        {
          "image_id": 27100129,
          "storage_key": "67031fee-5024-4076-8e33-cc0adbe411f9",
          "context": "documentation",
          "image": {
            "id": 27100129,
            "file_name": "35-default-height-fog-contribution.png",
            "file_size": 2358043,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:22.979+00:00",
            "height": 1014,
            "width": 1916,
            "storage_key": "67031fee-5024-4076-8e33-cc0adbe411f9",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100130,
          "storage_key": "b8303419-e65a-4a49-b6a6-7554fb1abb16",
          "context": "documentation",
          "image": {
            "id": 27100130,
            "file_name": "36-half-height-fog-contribution.png",
            "file_size": 1794512,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:23.179+00:00",
            "height": 1014,
            "width": 1916,
            "storage_key": "b8303419-e65a-4a49-b6a6-7554fb1abb16",
            "context": "documentation"
          }
        },
        {
          "image_id": 27100131,
          "storage_key": "2bcb30d8-c5b4-4aa8-bacd-7980e1f7ce63",
          "context": "documentation",
          "image": {
            "id": 27100131,
            "file_name": "37-double-height-fog-contribution.png",
            "file_size": 1732266,
            "content_type": "image/png",
            "created_at": "2026-11-09T16:11:23.336+00:00",
            "height": 1014,
            "width": 1916,
            "storage_key": "2bcb30d8-c5b4-4aa8-bacd-7980e1f7ce63",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "N5Lr",
  "settings": {
    "is_hidden": false
  }
}
```

1. Default height fog contribution from the Sky Atmosphere component.
2. Half height fog contribution (0.5) from the Sky Atmosphere component.
3. Double height fog contribution (2.0) from the Sky Atmosphere Component.

## Sky Rendering Options

The sky and aerial perspective is rendered on screen using ray marching. However, doing so for each pixel can be expensive, especially with today's standard pushing towards 4K or 8K resolution. That is why the sky is evaluated in a few lookup tables (LUTs) at low resolution. Those LUTs are:

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "By default, all of these LUTs are all evaluated, but using the examples below you can determine the needs for your own projects.",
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

| Type of LUT Used | Description |
| --- | --- |
| **FastSkyViewLUT** | Stores a latitude/longitude texture of the ray ray marched sky luminance around a point of view. It is applied on the sky pixels only. |
| **AerialPerspectiveLUT** | Stores the transmittance and scattered luminance into froxel (camera frustum voxel). This is used to apply **aerial perspective** on opaque and transparent meshes\*\*. |
| **MultipleScatteringLUT** | During ray marching, used to evaluate the multiple scattering contributions. |
| **TransmittanceLUT** | During ray marching, used to evaluate the remaining illuminance from the sun light for any position within the atmosphere and on the planet. |
| **DistanceSkyLightLUT** | Stores non-occluded luminance after a scatter event with a uniform phase function. |

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Many of these settings allow you to control the LUT's performance and visual quality for your project. For additional details about them, see the <a data-document-id=\"4987147\" href=\"https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-properties-in-unreal-engine?application_version=5.8\">Sky Atmosphere Properties</a> page.",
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

## Rendering the Sky using a Skydome Mesh

For some projects, you will want to position the skydome mesh around the world, enabling artists to control the way the sky is composited with clouds, stars, sun and any other celestial bodies.

To set up a skydome mesh to work with the Sky Atmosphere component, you'll need to set the following in its Material:

- **Blend Mode:** Opaque
- **Shading Model:** Unlit

The *sky* material is rendered as the last opaque mesh during the base pass, meaning that aerial perspective will not be applied on it to avoid double contribution. However, height fog and volumetric fog will continue to be applied, if used.

In this material, you will have the freedom to compose the sky, sun disk, clouds and aerial perspective. Also, you will have to compute lighting on the clouds and other elements in the sky. Several Material Expressions can be used to achieve this in your materials. You can find them by searching the term "SkyAtmosphere" in the Material Editor.

#### Customized Sky Material

When creating your own *sky* material, which has customized clouds, planets, sun, or other object, you should enable the **Is Sky** flag in the **Material** advanced properties. However, keep in mind that it disables contribution from aerial perspective (atmospheric fog) of the Sky Atmosphere component, but does apply height and volumetric fog to the scene from the Exponential Height Fog component.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For additional information about these Material Expressions, see the <a data-document-id=\"4987147\" href=\"https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-properties-in-unreal-engine?application_version=5.8\">Sky Atmosphere Properties</a> page.",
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

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The shape of the skydome mesh is important when using some of these expressions since they will drive evaluation of those values. For example, if you use the functions to evaluate lighting on clouds, you can assume the skydome pixel world position represents the cloud world position in the atmosphere.",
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

### Time of Day Example Level

A working example template map demonstrating a skydome mesh with a material using the Sky Atmosphere Material Expressions is available within Unreal Engine.

![Time of Day Example Level](https://dev.epicgames.com/community/api/documentation/image/6d323b30-ba93-4359-9eb8-ecaac9f41c32)

This Level is located in the Engine Content folder under `Engine/Content/Maps/Templates`, or you can use the main menu to create a new level and select the TimeOfDay\_Default Level.

## Planetary Atmospheres Viewed from Space

In addition to creating beautiful atmospheres from a planet's surface, the Sky Atmosphere system is capable of creating a planetary atmosphere viewed from space. Without any special setup, you can even move seamlessly from the planet's surface through the atmosphere to outer space.

[Video: 1_k5tqphkf](https://dev.epicgames.com/community/api/cms/videos/1_k5tqphkf/embed.html)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This video uses assets and materials that are not part of the Sky Atsmosphere system, such as the star field and meshes that represent the planet surface.",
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

The following properties are useful when setting up a planet to be viewed from outer space (or even just a very high altitude):

- **Ground Radius** define the size of your planet (measured in kilometers).
- **Atmosphere Height** defines the height of the atmosphere above the planet's surface (measured in kilometers).
- **Rayleigh Exponential Distribution** defines the altitude at which the Rayleigh effect is reduced to 40%.

Below are some examples using demonstrating different planetary atmospheres using variations of these three properties:

|   |   |   |   |   |
| --- | --- | --- | --- | --- |
| [REGION:lightbox][/REGION] | [REGION:lightbox][/REGION] | [REGION:lightbox][/REGION] | [REGION:lightbox][/REGION] | [REGION:lightbox][/REGION] |
| **Ground Radius:** 6360 km | **Ground Radius:** 300 km | **Ground Radius:** 300 km | **Ground Radius:** 300 km | **Ground Radius:** 300 km |
| **Atmosphere Height:** 100 km | **Atmosphere Height:** 100km | **Atmosphere Height:** 100 km | **Atmosphere Height:** 100 km | **Atmosphere Height:** 300kn |
| **Rayleigh Distribution:** 8 km | **Rayleigh Distribution:** 8 km | **Rayleigh Distribution:** 2 km | **Rayleigh Distribution:** 32 km | **Rayleigh Distribution:** 32 km |

*Click images for full size.*

### Moving the Atmosphere

The Sky Atmosphere component is freely movable within Level using the selectable **Transform Mode**. Choose from the following options:

- **Planet Top at Absolute World Origin** places the top ground level of the atmosphere at the world origin coordinates (0,0,0) in the scene. The Sky Atmosphere is not movable when this option is selected.
- **Planet Top at Component Transform** places the top ground level of the atmosphere relative to the component's transform origin. Moving the transform of the Sky Atmosphere component, or one that it is a child of, moves the atmosphere within the level.
- **Planet Center at Component Transform** places the atmosphere centered to the component's transform origin. Moving the transform of the Sky Atmosphere component, or one that it is a child of, moves the atmosphere within the level.

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Sky Atmosphere component can be parented to objects in the scene, such as a <em>planet</em> mesh.",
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

### Atmosphere Transmittance

Light transmittance through the atmosphere is optimized for ground-level views; a single transmittance is evaluated for the top of the planet, but for a planetary view, the transmittance should be evaluated per pixel for the atmosphere terminator to look correct. This also enables the atmosphere to cast shadows on nearby moons, or other celestial objects.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103607,
  "caption_left": "Transmittance: | Look-up Table (LUT)",
  "image_right_id": 27103608,
  "caption_right": "Transmittance: | Per Pixel",
  "image_left": {
    "id": 27103607,
    "file_name": "44-transmittance-lut.png",
    "file_size": 203579,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.358+00:00",
    "height": 570,
    "width": 1000,
    "storage_key": "ce2b2fa8-b36e-4aaa-af1e-a5f9b7e8dcd2",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103608,
    "file_name": "45-transmittance-per-pixel.png",
    "file_size": 205114,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.411+00:00",
    "height": 570,
    "width": 1000,
    "storage_key": "73743b84-25db-4d4d-b615-2eac7137acdc",
    "context": "documentation"
  },
  "image_left_storage_key": "ce2b2fa8-b36e-4aaa-af1e-a5f9b7e8dcd2",
  "image_right_storage_key": "73743b84-25db-4d4d-b615-2eac7137acdc",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Per pixel transmittance also enables shadowing of objects in outer space, such as nearby moons and other celestial objects, according to properties set on the Sky Atmosphere component.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103609,
  "caption_left": "Transmittance Disabled",
  "image_right_id": 27103610,
  "caption_right": "Transmittance Enabled",
  "image_left": {
    "id": 27103609,
    "file_name": "46-transmittance-off.png",
    "file_size": 297934,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.508+00:00",
    "height": 675,
    "width": 1000,
    "storage_key": "15ea22ff-5329-4ad7-84f4-e1084fd6b45c",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103610,
    "file_name": "47-transmittance-on.png",
    "file_size": 297472,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.569+00:00",
    "height": 675,
    "width": 1000,
    "storage_key": "a6f65104-7cd1-4df7-b2e7-ddfb0cb0fbd0",
    "context": "documentation"
  },
  "image_left_storage_key": "15ea22ff-5329-4ad7-84f4-e1084fd6b45c",
  "image_right_storage_key": "a6f65104-7cd1-4df7-b2e7-ddfb0cb0fbd0",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Enable per pixel transmittance on your **Directional Light** by ticking the checkbox for **Per Pixel Atmosphere Transmittance**.

### Moving from Ground to Outer Space

The Sky Atmosphere system is optimized for scenes that are on ground level. However, there is nothing preventing you from traveling from the ground to a high aerial view, or even outer space. While the transition through the atmosphere should be seamless—without a noticeable transition—from the look-up tables (LUTs) to per pixel tracing, you may sometimes experience a hitch or when this happens.

This optimization can be disabled by setting the following console command values to **0**:

- r.SkyAtmosphere.FastSkyLUT
- r.SkyAtmosphere.AerialPerspectiveLUT.FastApplyOnOpaque

Once disabled, it is worth noting that you may encounter the following issues. These are some suggestions to help you work around them for your project to find a balance that best fits your project.

- A high-frequency pattern can become visible when it should be absorbed by temporal anti-aliasing (TAA). However, when moving the camera very fast, there is a camera cut that happens—restarting TAA—so it is visible in space views.
- Due to the way samples count is based on distance, samples become visibly large (as circles) in the atmosphere. Visibility of the samples is a side-effect of the density of medium in the atmosphere being higher, and very concentrated, close to the ground, which is a typical ray marching issue. You can solve this in a couple of ways: Trade performance for quality increase by increasing the number of samples with **r.SkyAtmosphere.SampleCountMax** or **r.SkyAtmosphere.DistanceToSampleCountMax**. Set up logic to adjust and tweak atmospheric properties when in outer space to have less particles near the ground, making them more uniform and height distributed.

## Atmosphere Sunlight Shafts and Quality

Shadowing from a **Directional Light** source is used to create sunlight shafts within the atmosphere for ground-level and space views.

**Ground view atmosphere sunlight shafts:**

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103611,
  "caption_left": "Opaque Objects Shadowing | on the Atmosphere",
  "image_right_id": 27103612,
  "caption_right": "Opaque Objects and Cloud Shadowing | on the Atmosphere",
  "image_left": {
    "id": 27103611,
    "file_name": "48-atmosphere-shadowing-opaque-only.png",
    "file_size": 1303360,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.671+00:00",
    "height": 1040,
    "width": 1920,
    "storage_key": "d875242d-18f9-4da5-a849-5835d4ff1f51",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103612,
    "file_name": "49-atmosphere-shadowing-with-clouds.png",
    "file_size": 1338901,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.736+00:00",
    "height": 1040,
    "width": 1920,
    "storage_key": "b65dae86-ad8e-4b87-b1eb-f9e8d8639530",
    "context": "documentation"
  },
  "image_left_storage_key": "d875242d-18f9-4da5-a849-5835d4ff1f51",
  "image_right_storage_key": "b65dae86-ad8e-4b87-b1eb-f9e8d8639530",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

**Space view atmosphere sunlight shafts:**

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103613,
  "caption_left": "Opaque Objects Shadowing | on the Atmosphere",
  "image_right_id": 27103614,
  "caption_right": "Opaque Objects and Cloud Shadowing | on the Atmosphere",
  "image_left": {
    "id": 27103613,
    "file_name": "50-space-shadowing-opaque-only.png",
    "file_size": 1500226,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.822+00:00",
    "height": 1040,
    "width": 1920,
    "storage_key": "45d6afc6-c568-496d-8e18-7073a7f4206f",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103614,
    "file_name": "51-space-shadowing-with-clouds.png",
    "file_size": 1504585,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:32:31.913+00:00",
    "height": 1040,
    "width": 1920,
    "storage_key": "945365e4-6fc2-462c-8f0d-d41b7fb6a027",
    "context": "documentation"
  },
  "image_left_storage_key": "45d6afc6-c568-496d-8e18-7073a7f4206f",
  "image_right_storage_key": "945365e4-6fc2-462c-8f0d-d41b7fb6a027",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

Use the following properties to enable and control sunlight shafts:

- Enable **Cast Shadows on Atmosphere** to cast shadows from opaque objects. Also, enable **Cast Cloud Shadows** to enable shadow casting from cloud materials when using the [Volumetric Cloud](https://dev.epicgames.com/documentation/unreal-engine/volumetric-cloud-component-in-unreal-engine?application_version=5.8) system.
- Set a high value for the Directional Light's **Dynamic Shadow Distance MovableLight** (or **Dynamic Shadow Distance StationaryLight** for a Stationary light). For instance, the examples below used a shadow distance of 100000000 units (or 1000 kilometers).
- For outer space views, enable **Per Pixel Atmosphere Transmittance** to apply accurate planetary shadowing that also casts shadows on nearby celestial objects, such as a moon.

You can further improve the quality of sunlight shafts using the following:

- The tracing quality of the atmosphere is scalable using the Sky Atmosphere component's **Trace Sample Count Scale** property. This property is important when generating LUTS, or when using per pixel tracing. The maximum number of samples is clamped but can be increased by using the console command `r.SkyAtmosphere.SampleCountMax`. Also, keep in mind that the number of samples only reach the specified kilometers set by `r.SkyAtmosphere.DistanceToSampleCountMax`.
- Improving the overall quality of sunlight shafts within the atmosphere is handled by increasing the `r.SkyAtmosphere.FastSkyLUT.Width` and `r.SkyAtmosphere.FastSkyLUT.Height` values. Quality can further be improved for fog on opaque and translucent surfaces by increasing the width of `r.SkyAtmosphere.AerialPerspectiveLUT.Width`.
- Achieving cinematic quality of atmosphere rendering is done by disabling the Sky View and Aerial Perspective LUTs optimizations, which use a lower resolution to be performant. They can be disabled by setting `r.SkyAtmosphere.FastSkyLUT` and `r.SkyAtmosphere.AerialPerspectiveLUT.FastApplyOnOpaque` to **0**. The atmosphere will become slower to render but produces fewer visual artefacts with high-frequency detail that appear in some areas, such as a planet's shadow or its scattering lobe. You'll also want to increase the tracing quality on the Sky Atmosphere component (see above).

## Volumetric Cloud Shadow Quality with a Directional Light

When adjusting the quality of volumetric cloud shadows on a directional light, there are a few things to keep in mind with settings that need to be adjusted.

- The Volumetric Cloud property **Shadow View Sample Count Scale** needs to be increased. This applies when the cloud material uses ray-marched volume shadows.
- The Directional Light property **Cloud Shadow Ray Sample Count Scale** must be increased.
- The console variables `r.SkyAtmosphere.FastSkyLUT.Width` and `r.SkyAtmosphere.FastSkyLUT.Height` need to be compensated to adjust for the low default resolution of the cloud's shadow quality to provide more defined shadows. We recommend using a value of 256 for the width and height as a starting point.

## Visualization and Debugging

The Sky Atmosphere visualization and debugging view enables you to see—in real time—the changes you make to the atmosphere settings.

![The Sky Atmosphere visualization and debugging view is enabled](https://dev.epicgames.com/community/api/documentation/image/99df8f34-3114-46f6-90be-276621521640)

1. The **Hemisphere View** shows a visual representation of your atmosphere, taking into account Rayleigh and Mie scattering along with Absorption.
2. The **Time-of-Day Preview** displays different times of day based on the settings that are applied to the Sky Atmosphere component.
3. The **Graph View** shows a representation of Rayleigh, Mie, and Absorption values within the Sky Atmosphere component's set Ground Level and Atmosphere Height.

Enable the Sky Atmosphere visualization to be drawn on screen using the command:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "ShowFlag.VisualizeSkyAtmosphere 1",
  "lines_of_code": 1,
  "id": 233684,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM2ODQsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyOTo0MyswMDowMCJ9--4e32cd501fa1f403bb82c06c5056778796218b509e81c74f13d2cd80a82df052",
  "settings": {
    "is_hidden": false
  }
}
```

## Supported Platforms

The Sky Atmosphere component supports the following platforms to provide a scalable atmosphere system:

| Feature | Mobile | XB1 / PS4 | XBX / PS5 | Low-end / High-end PC |
| --- | --- | --- | --- | --- |
| **Sky Atmosphere** | YES\* | YES | YES | YES |

\* Requires a skydome mesh with a material that has **Is Sky** enabled.

## Additional Notes

- **Setting up Physically-Based Sky Lighting** When the sun is at its zenith, it should be set to 120000 lux (or cd:sr\*m^2) for an angular diameter of 0.545 degrees. The total Lux on a white diffuse surface with a perpendicular sun at its zenith should be around 150000 Lux. Sky contribution would be 20% of that total. Disable Ambient Occlusion when measuring this value in the Engine using the luminance/illuminance meter that is available in the HDR (Eye Adaptation) Visualization tool (Show > Visualize). **Multiscattering** in the Sky Atmosphere component should be equal to 1 and Ground Albedo is 0.4 (linear) by default. When the moon is at its zenith, it should be set to 0.26 Lux for an angular diameter of 0.568 degrees.
- **Why does the ground/lower hemisphere appear dark?** When you are close to the ground, there isn't any fog, so you don't get the scattering effect nor any fog color. This means for the lower hemisphere of a virtual planet, it is black. To address this, try the following: Populate the scene with a terrain or mesh to represent the planet surface. Use an Exponential Height Fog component as a lower hemisphere color filler. Place your terrain or mesh surface at a higher altitude.
- **Why does the second Directional Light source have a lower impact on the sky?** Currently, multi-scattering is not evaluated for the second light source.
- **Why are texels visible on the skydome?** Try increasing the resolution of the FastSkyViewLUT (`r.SkyAtmosphere.FastSkyLUT.Width` and `r.SkyAtmosphere.FastSkyLUT.Height`) if texels appear on the sky. If texels appear on fogged elements, increase the resolution of the AerialPerspectiveCameraVolumeLUT (`r.SkyAtmosphere.AerialPerspectiveLUT.DepthResolution`).
- **Do atmospheric lights work when the camera is not close to the +Z North Pole of the planet?** As an optimization, sun light transmittance effect on surface lighting is only evaluated as if the camera is at the top of the planet (over +Z position). This will be improved in a future release based on feedback.
- **Can you render multiple planetary atmospheres on screen at once?** This is not currently supported with this version of the Sky Atmosphere system.
- **Noise, aliasing, and some rings of different colors are visible** When you have high-frequency elements or values that generate high spikes in the atmosphere close to the ground that are hard to catch, resolve this using one of two ways: Increase the Sky Atmosphere sample count using `r.SkyAtmosphere.SampleCountMax`. If you're using the FastSky LUT instead of per-pixel ray marching, use `r.SkyAtmosphere.FastSkyLUT.SampleCountMax`. Additional details can be found in the [Sky Rendering Options](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8#sky-rendering-options) section above.
- **Cloud Rendering Expense** Cloud rendering will use the expensive path when `r.PostProcessing.PropagateAlpha` is enabled and when any features, such as Exponential Height Fog, Volumetric Cloud, and Sky Atmosphere, have alpha holdout enabled.
