# Lightmass Portals

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/lightmass-portals-in-unreal-engine

> Application Version: 5.8

![Banner image](https://dev.epicgames.com/community/api/documentation/image/0ab4f6e1-4e2b-44ec-a425-44f3381d63c3)

When gathering lighting, Lightmass can backtrack to Point, Spot and Directional light sources using photons from the Photon Mapping technique.
This means that it can find small windows where light is entering from these light types and resolve the incoming lighting with high-quality.
However, SkyLights and Emissive meshes don't support photon emission efficiently, so Lightmass can only find the small important lighting features with brute force.
This manifests as splotchy artifacts around indoor corners. To help Lightmass better understand where the light should be coming from, you can place **Lightmass Portals** Actors around the areas that are critical to lighting.
In the following document, we will take a look at setting up and using Lightmass Portals in your Unreal Engine projects.

## How It Works

From a high-level, Lightmass Portals work in the following manner:

- Lightmass Portals are most useful when a scene is lit using a [Skylight](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8), HDR image or a Static Mesh that is set to [Use Emissive for Static Lighting](designing-visuals-rendering-and-graphics\materials\tutorials\emissive-glow#usingemissivematerialstolighttheworld) checked. ![Setting up Lights options for Skylights](https://dev.epicgames.com/community/api/documentation/image/793e6713-d2ac-48e3-986a-b22040a8ca94) *Click for full image.*
- Lightmass Portals are placed and in the level and scaled to fit any open areas that are important to the final lighting. ![Example of the scene with Lightmass Portals](https://dev.epicgames.com/community/api/documentation/image/43a6ca42-5b91-435b-ac52-4a8e56382c3d)
- When Lightmass is building the light, the Lightmass Portals tell Lightmass that more light rays should come from this area yielding higher quality light and shadows.

## Steps

To use Lightmass Portals in your projects, you will need to do the following.

1. From the **Place Actors** panel, search for **Lightmass Portal** and then drag the **Lightmass Portal Actor** into your **Level** to place it. ![Adding the Lightmass Portal Actor](https://dev.epicgames.com/community/api/documentation/image/1e959c7f-f4ed-4c71-9cb0-159086e11c1d) *Click for full image.*
2. Using the **Move**, **Rotate** and **Scale** tools, position and scale the Lightmass Portal to be about the same size or slightly smaller than the opening or area you want Lightmass to focus more rays towards. ![Adjusting position and scaleof the Lightmass Portal Actor](https://dev.epicgames.com/community/api/documentation/image/fab48ab6-644e-4578-aff9-a0cbfe3082a9)
3. Click **Build** in the main menu bar, and under **Lighting Quality**, select **Production**. ![Enable production lighting quality](https://dev.epicgames.com/community/api/documentation/image/584a8ce0-05c1-4dbd-9173-7ebc4d7b6760)
4. When that has all been completed, click **Build** in the main menu bar and select **Build All Levels** to start the Lightmass lighting build. ![Build the Lightmass lighting](https://dev.epicgames.com/community/api/documentation/image/688e53e9-0077-42ca-b65c-8d95c5e1e62a)

## End Result

Once your Lightmass build has completed, you will have something similar to the following image.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104015,
  "caption_left": "Scene without Portals",
  "image_right_id": 27104016,
  "caption_right": "Scene with Portals",
  "image_left": {
    "id": 27104015,
    "file_name": "09-lightmass-portals-off.png",
    "file_size": 2211560,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:55:04.096+00:00",
    "height": 1400,
    "width": 2560,
    "storage_key": "1fc48e61-3f44-42d7-9977-3e2839366c5c",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104016,
    "file_name": "10-lightmass-portals-on.png",
    "file_size": 3350280,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:55:04.171+00:00",
    "height": 1400,
    "width": 2560,
    "storage_key": "0ce8b592-152b-406d-b43a-f34c1cd0b211",
    "context": "documentation"
  },
  "image_left_storage_key": "1fc48e61-3f44-42d7-9977-3e2839366c5c",
  "image_right_storage_key": "0ce8b592-152b-406d-b43a-f34c1cd0b211",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

If you take a close look at the **Without Portals** image, you will notice that there is a lot of noise in the image, especially in the darker areas when compared to the **With Portals** image.

## Known Issues and Limitations

- Lightmass Portals work by forcing Lightmass to send rays toward the portal. Because of this, you should only use Lightmass Portals on small levels and only for lighting that is critical to the scene. Failing to do this (and adding too many Lightmass Portals) can drastically increase your Lightmass build times.
- Only use Lightmass Portals on very small levels as Lightmass Portals are not occluded by anything. Using them in big open world-type levels will result in longer-than-needed light baking times.
- If you are using Static Meshes for Emissive light casters and the results are noisy, place a Lightmass Portal around the area where the Static Meshes' light is supposed to be emitted from.
- Lightmass Portals only affect CPU Lightmass. GPU Lightmass ignores them, but its **Use First Bounce Ray Guiding** setting serves a similar purpose.
