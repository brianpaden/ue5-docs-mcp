# Lightmass Basics

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/lightmass-basics-in-unreal-engine

> Application Version: 5.8

![Banner Image](https://dev.epicgames.com/community/api/documentation/image/2516cd07-cddc-4ec2-8918-a979e5d12a7c)

```json
{
  "type": "include",
  "excerpt_id": 2977,
  "excerpt_assignment_id": 4458,
  "blocks": [
    {
      "type": "paragraph",
      "content": "<strong>Lightmass</strong> creates lightmaps with complex light interactions like area shadowing and diffuse interreflection.  It is used to precompute portions of the lighting contribution of lights with stationary and static mobility.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "17WG",
  "settings": {
    "is_hidden": false
  }
}
```

## Lightmass Importance Volume

```json
{
  "type": "include",
  "excerpt_id": 2978,
  "excerpt_assignment_id": 4459,
  "blocks": [
    {
      "type": "paragraph",
      "content": "Many maps have meshes out to the edge of the grid in the editor, but the actual playable area that needs high quality lighting is much smaller. Lightmass emits photons based on the size of the level, so those background meshes will greatly increase the number of photons that need to be emitted, and lighting build times will increase. The Lightmass Importance Volume controls the area that Lightmass emits photons in, allowing you to concentrate it only on the area that needs detailed indirect lighting. Areas outside the importance volume get only one bounce of indirect lighting at a lower quality.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "gXv9",
  "settings": {
    "is_hidden": false
  }
}
```

![Example of the Lightmas Importance Volume](https://dev.epicgames.com/community/api/documentation/image/beba63fc-4fd5-4860-9006-e3ae3ac8e149)

```json
{
  "type": "include",
  "excerpt_id": 2979,
  "excerpt_assignment_id": 4460,
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can add a Lightmass Importance Volume to a level by dragging a <strong>Lightmass Importance Volume</strong> object from the <strong>Volumes</strong> tab of the <strong>Place Actors</strong> panel into the level then scaling it to the needed size.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27102753,
      "caption": "",
      "alt_text": "Adding a Lightmass Importance Volume to a level",
      "image": {
        "id": 27102753,
        "file_name": "37-lightmass-global-illum-add-lightmass-volume.png",
        "file_size": 304855,
        "content_type": "image/png",
        "created_at": "2026-11-09T21:52:09.214+00:00",
        "height": 400,
        "width": 900,
        "storage_key": "9d2edac5-2226-497c-9995-c691d9018078",
        "context": "documentation"
      },
      "storage_key": "9d2edac5-2226-497c-9995-c691d9018078",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "You can also convert a Brush into a Lightmass Importance Volume by clicking the <strong>Convert Actor</strong> drop down box inside the <strong>Details</strong> panel under <strong>Actor</strong>.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27102754,
      "caption": "",
      "alt_text": "Convert a Bush into a Lightmass Importance Volume",
      "image": {
        "id": 27102754,
        "file_name": "38-lightmass-global-illum-convert-brush-actor.png",
        "file_size": 29177,
        "content_type": "image/png",
        "created_at": "2026-11-09T21:52:09.493+00:00",
        "height": 410,
        "width": 450,
        "storage_key": "6c3a4af3-5dc2-48db-85b1-81875937daa7",
        "context": "documentation"
      },
      "storage_key": "6c3a4af3-5dc2-48db-85b1-81875937daa7",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "After clicking the drop down box, a menu will appear where you can select the type of Actor to replace the Brush with.",
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "image",
      "image_id": 27102755,
      "caption": "",
      "alt_text": "The drop down box of convert settings",
      "image": {
        "id": 27102755,
        "file_name": "39-lightmass-global-illum-convert-dropdown.png",
        "file_size": 21119,
        "content_type": "image/png",
        "created_at": "2026-11-09T21:52:09.568+00:00",
        "height": 494,
        "width": 280,
        "storage_key": "32ca1b3d-7514-4f18-9c4c-da8deb5c2945",
        "context": "documentation"
      },
      "storage_key": "32ca1b3d-7514-4f18-9c4c-da8deb5c2945",
      "context": "documentation",
      "width": null,
      "settings": {
        "is_hidden": false
      }
    },
    {
      "type": "paragraph",
      "content": "If you place multiple Lightmass Importance Volumes, most of the lighting work will be done with a bounding box that contains all of them.  However, Volume Lighting Samples are only placed inside the smaller volumes.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "Mg7o",
  "settings": {
    "is_hidden": false
  }
}
```

## Building

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "You can only build lighting when <strong>Allow Static Lighting</strong> is enabled in <strong>Project Settings &gt; Engine &gt; Rendering</strong>. Projects created without a template have it disabled, and changing it requires an editor restart.",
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

1. Click **Build** in the main menu bar and select **Build Lighting Only**. You can also choose **Build All Levels**. ![Select Build Lighting Only option](https://dev.epicgames.com/community/api/documentation/image/748f5ce5-c306-42b5-9846-375f011d711e)
2. A dialog like this will appear at the bottom right of the screen. ![Lighting Build process in progress](https://dev.epicgames.com/community/api/documentation/image/4ed69243-91ba-4e4c-880f-a954cd40eeb7)
3. When the build finishes, the new lighting is applied to the level automatically. If you've turned off **Apply Lighting Automatically** in the Editor Preferences, click **Apply Now** instead. ![Lighting Build process completed](https://dev.epicgames.com/community/api/documentation/image/8740e389-28e8-4803-a4fa-c914b721105a)

And that is it. Depending on the number of lights, quality mode, the size of the level, what portions are contained within a Lightmass Importance Volume, and if other computers are available for the Swarm client to use, this process could take a few minutes or possibly substantially longer.

## Quality Modes

![Lighting quality build modes](https://dev.epicgames.com/community/api/documentation/image/50b4e756-bb95-4d48-84a2-1bcf92b1d4bc)

You choose a preset under **Build > Lighting Quality**. These presets are about time versus quality. The **Preview** setting will render quickly and will give an ok representation of most baked direct lighting, while the **Production** setting renders more slowly, but gives a more realistic look while also correcting for various light bleed errors.

- **Production** - Looks awesome, takes a while.
- **High** - Looks good, takes some time.
- **Medium** - Looks better, takes a bit longer to calculate.
- **Preview** - Gets the point across, but at least it is fast.

These are just the presets, there are a vast number of settings that can be tweaked to get the desired lighting for your game. See the [Lightmass](https://dev.epicgames.com/documentation/unreal-engine/cpu-lightmass-global-illumination-in-unreal-engine?application_version=5.8) documentation for more info on how to fine tune **Lightmass** settings.
