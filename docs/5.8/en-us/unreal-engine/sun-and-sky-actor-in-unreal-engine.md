# Sun and Sky Actor

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sun-and-sky-actor-in-unreal-engine

> Application Version: 5.8

The **Sun Position Calculator** plugin includes a [Geographically Accurate Sun Positioner](https://dev.epicgames.com/documentation/unreal-engine/geographically-accurate-sun-positioning-tool-in-unreal-engine?application_version=5.8) that gives you fine control over the Sun's position based on a geographic location and date in time. The **SunSky** Actor is part of this same plugin. It uses the same mathematical equations to govern the position of the Sun in the sky and includes a bundle of components—a **Directional Light**, **Sky Light**, **SkyAtmosphere**, and **Volumetric Cloud**—to produce true-to-life renderings that show realistic patterns of sunlight and shadow.

The **SunSky** Actor makes it simple and quick to set up your scenes no matter your aesthetic choice, with settings for Daylight Saving Time (DST), the date, and the time of day. It's designed to work well within games and other industries, like our Architectural, Engineering and Construction (AEC), or Automotive, Product Design and Manufacturing.

[Video: 1_pb275rkq](https://dev.epicgames.com/community/api/cms/videos/1_pb275rkq/embed.html)

## Project Templates and Setup

When [creating a new project,](https://dev.epicgames.com/documentation/unreal-engine/creating-a-new-project-in-unreal-engine?application_version=5.8) you can select from different industry types and templates relevant to your needs.

```json
{
  "type": "callout",
  "callout_type": "warning",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Depending on the template you choose, some properties are enabled/disabled by default. These properties affect the look and functionality of the SunSky Actor.",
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

Keep the following in mind when choosing a **Template Category** and **Template**:

- The project setting for **Extend default luminance range in Auto Exposure settings** is required for this SunSky Actor to display correctly without editing its properties. New projects have this setting enabled by default, and turning it off is deprecated.
- Some templates for each template category enable the Sun Position Calculator by default. You can verify this by going to the **main menu** and selecting **Edit > Plugins** and searching for the plugin once you've opened a new project.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "This page demonstrates how to use the Sun and Sky Actors within the ArchVis Unreal Engine (UE) Template. To use this template, simply create a new project, select the <strong>Architecture, Engineering, and Construction & Operations</strong> New Project Category, and select the ArchVis template.",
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

## Enabling the Sun Position Calculator Plugin

1. From the main menu, choose **Edit > Plugins**.
2. Find the **Sun Position Calculator** plugin under the **Misc** category and check its **Enabled** checkbox. ![Enable Sun Postion Calculator plugin](https://dev.epicgames.com/community/api/documentation/image/a9d70494-72f5-4342-bfd1-8324fa9258c8) *Click image for full size.*
3. Click the **Restart Now** button to apply your changes and re-open the Unreal Editor. ![Restart the Unreal Editor for changes to take effect](https://dev.epicgames.com/community/api/documentation/image/4ac201e0-f673-41c3-8558-a80157f7cc74) *Click image for full size.*

## Using the Sun and Sky Actor

Once you've enabled the Sun Position Calculator plugin, you'll find a new Actor called **Sun and Sky** available in the Editor **Place Actors** panel in the **Lights** tab.

![New Actor called Sun and Sky available in the Place Actors panel](https://dev.epicgames.com/community/api/documentation/image/f681b5df-cf00-49a3-b8f2-a60ad719f6b3)

Drag it into the Level viewport.

![Drag the Sun and Sky Actor to the Level Viewport](https://dev.epicgames.com/community/api/documentation/image/aac075c2-cc64-464c-bfba-87a7d0a6e9de)

*Click image for full size.*

```json
{
  "type": "callout",
  "callout_type": "tip",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When adding a SunSky Actor to your scene, it's best to remove any Directional Light, Sky Light, or SkyAtmosphere components that are already there. Otherwise, it's best to start with a new Blank Level if you're starting from scratch.",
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
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "When you drag a SunSky Actor into the Level and it appears bright white, you can do one of two things:",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "enhanced_list",
      "style": "unordered",
      "items": [
        [
          {
            "type": "paragraph",
            "content": "Enable <strong>Extend default luminance range in Auto Exposure settings</strong> in the Project Settings under the Rendering category (under the Default Settings section).",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 27104278,
            "caption": "",
            "alt_text": "Enable Extend default luminance range in Auto Exposure settings in the Project Settings",
            "image": {
              "id": 27104278,
              "file_name": "05-sunsky-plugin-project-settings.png",
              "file_size": 37969,
              "content_type": "image/png",
              "created_at": "2026-11-09T23:10:22.782+00:00",
              "height": 400,
              "width": 850,
              "storage_key": "548058cf-6d27-4d91-8d00-f7de94f6f5ef",
              "context": "documentation"
            },
            "storage_key": "548058cf-6d27-4d91-8d00-f7de94f6f5ef",
            "context": "documentation",
            "width": 700,
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "paragraph",
            "content": "<em>Click image for full size.</em>",
            "settings": {
              "is_hidden": false
            }
          }
        ],
        [
          {
            "type": "paragraph",
            "content": "Or, if you don't want this project setting to affect the look of your project, you can select the SunSky Actor's Directional Light and use a lower Lux intensity (open the SunSky actor, select the Directional Light under Components, locate the Light section in the Details pane, lower the Intensity until you're happy).",
            "settings": {
              "is_hidden": false
            }
          },
          {
            "type": "image",
            "image_id": 27104279,
            "caption": "",
            "alt_text": "Set up an Intensity of the Directional Light",
            "image": {
              "id": 27104279,
              "file_name": "06-sunsky-plugin-intensity.png",
              "file_size": 41718,
              "content_type": "image/png",
              "created_at": "2026-11-09T23:10:22.845+00:00",
              "height": 605,
              "width": 500,
              "storage_key": "2526bb80-532a-4016-876f-468d4b3771c6",
              "context": "documentation"
            },
            "storage_key": "2526bb80-532a-4016-876f-468d4b3771c6",
            "context": "documentation",
            "width": null,
            "settings": {
              "is_hidden": false
            }
          }
        ]
      ],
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

The SunSky Actor contains movable Actors for Directional Light, SkyLight, SkyAtmosphere, and Volumetric Cloud components as part of its Blueprint. When the scene component **SunSky(Self)** is selected, the exposed Blueprint properties that can be set—such as those for date, time of day, latitude and longitude—are displayed. Selecting the individual components—like those for the Directional Light or SkyAtmosphere—displays their own properties. These properties—like mobility and intensity—can also be set.

![Components of the SunSky Actor](https://dev.epicgames.com/community/api/documentation/image/9c66cd6e-3923-404e-a0bb-edf3cae7f193)

## Properties and Settings

The following adjustable properties are found in the SunSky Actor **Details** panel.

![Set of the properties for the SunSky Actor components](https://dev.epicgames.com/community/api/documentation/image/c1dc29ec-f981-4807-8e16-e1667c88a722)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Since <strong>Transformation</strong> properties are pretty standard for all Actors, we've skipped them below.",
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

| Property | Description |
| --- | --- |
| Location |   |
| **Latitude** | The degree north or south of the equator. |
| **Longitude** | The degree east or west of the prime meridian. |
| **Time Zone** | The specified time for a given region of the world. The time zone uses GMT as a basis. |
| **North Offset** | Sets the directional position of North for the SunSky Actor and its components. |
| Date |   |
| **Year** | Sets the current year. |
| **Month** | Set the current month. |
| **Day** | Set the current day. |
| **Use Daylight Saving Time** | Enables Daylight Saving Time (DST). |
| **DST Start Month** | Sets the Month at which DST starts in the current year. |
| **DST Start Day** | Sets the Day at which DST starts in the current year. |
| **DST End Month** | Sets the Month at which DST ends in the current year. |
| **DST End Day** | Sets the Day at which DST ends in the current year. |
| **DST Switch Hour** | Sets the beginning and ending hours of DST. |
| Time |   |
| **Solar Time** | Sets the time of day. |
| Clouds |   |
| **Cloud Material** | The material used by the SunSky Actor's Volumetric Cloud component. |

## ArchVis Template Level Examples

When you create a project, the template category for **Architecture, Engineering, and Construction** includes a template called **ArchVis**.

![Image](https://dev.epicgames.com/community/api/documentation/image/0ae6b425-ff73-4bb6-8d23-028edf5b0964)

This template project is dedicated to architecture visualization workflows, with examples for sun studies, interior rendering, and non-photorealistic stylized renderings. It includes the following assets already set up for you to use:

- Multiple Levels that contain scenes set up to demonstrate visualization with physically accurate lighting using the SunSky Actor.
- Lighting configuration and Post Process Volume with ray-tracing features already set for those projects that have enabled ray tracing.
- Example Cameras and Sequencers used to render out the scene. These also include dynamic time-of-day transitions.

This template also enables the [Datasmith plugin](https://dev.epicgames.com/documentation/unreal-engine/datasmith-import-process-in-unreal-engine?application_version=5.8), which is a collection of tools and plugins designed to import scenes and assets created in offline rendering applications, like 3ds Max and CAD software, into a real-time engine.

### Exterior

The **Exterior** Level demonstrates usage of the SunSky Actor with multiple cameras used with Sequencer to demonstrate a time-of-day sequence while moving through the scene in various locations. It can be found in the `Content/ArchVisProject` folder.

It's also a use of the SunSky Actor components [lighting the scene dynamically](https://dev.epicgames.com/documentation/unreal-engine/movable-light-mobility-in-unreal-engine?application_version=5.8), as well as a demonstration of the various real-time [Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) when they are enabled for the project.

### Interior

The **Interior** Level demonstrates usage of the SunSky Actor components to light the scene with [precomputed static lighting](https://dev.epicgames.com/documentation/unreal-engine/static-light-mobility-in-unreal-engine?application_version=5.8). It can be found in the `Content/ArchVisProject` folder.

This includes:

- Using [Lightmass](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.8) to generate baked global illumination and lighting for the scene.
- Using [Lightmass Importance Volumes](https://dev.epicgames.com/documentation/unreal-engine/lightmass-basics-in-unreal-engine?application_version=5.8) and [Lightmass Portals](https://dev.epicgames.com/documentation/unreal-engine/lightmass-portals-in-unreal-engine?application_version=5.8) to control and focus the area from where Lightmass emits photons in.

## Additional Notes

- [Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) features enabled by default on the SunSky Actor for the Directional Light and Sky Light to both support casting of ray-traced shadows.
- It's possible to manually change rotational values of the Directional Light in the SunSky Actor. However, when you change other settings that affect other parts of the SunSky Actor, your manually adjusted rotational values will be reset to the default position. This prevents contradicting values incorporated with the idea of a geolocated calculation.
- SkyLight Actors can use Real Time Capture mode. This should help you better capture your SkyAtmosphere Component, Volumetric Clouds, Height Fog, and more. Just remember that this mode is only available when the Sky Light's mobility is Movable or Stationary. If you'd like to disable the Real Time Capture mode, simply select the SkyLight Actor, navigate to the Details panel, and uncheck the Real Time Capture box at the top of the Light section.

## Additional Resources

- When you input a location by name at the website [LatLong.net](http://www.LatLong.net), it returns a map view, along with latitude, and longitude coordinates.
- The website [TimeAndDate.com](http://www.TimeAndDate.com) has a section of their site dedicated to the [Time Zone Map](https://www.timeanddate.com/time/map/), which can be useful when figuring out what time zone you want to set the SunSky Actor to use. By default, it uses -5 GMT.
