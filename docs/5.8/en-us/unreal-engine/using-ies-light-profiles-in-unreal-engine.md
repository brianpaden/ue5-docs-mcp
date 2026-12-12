# IES Light Profiles

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-ies-light-profiles-in-unreal-engine

> Application Version: 5.8

```json
{
  "type": "include",
  "excerpt_id": 2976,
  "excerpt_assignment_id": 4446,
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Illuminating Engineering Society (IES) has defined a file format which describes a light's distribution from a light source using real world measured data. These IES Photometric files, or <strong>IES Profiles</strong>, are a lighting industry standard method of diagramming the brightness and falloff of light as it exists a particular real world light fixture. It enables them to account for reflective surfaces in the light fixture, the shape of the light bulb, and any lensing effects that happens. This type of photometric lighting is primarily used in Enterprise fields (such as Media and Entertainment or Architecture and Manufacturing), but is often used in games production to achieve realistic lighting effects, too.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "XALW",
  "settings": {
    "is_hidden": false
  }
}
```

IES Light Profiles are a 1D texture (gradient). However, they are not actual texture files. The curve defines light intensity in an arc that "sweeps" around an axis to make Point, Spot, and Rect Lights appear to be casting light realistically based on the provided real-world data. The curve works like a multiplier for the overall brightness of the light, as if you were projecting a texture from a light, but without the overhead of using a texture, or the errors that can occur at some angles.

In the examples below, the IES Profile is assigned to a Point Light and the diagram in the top left of each panel shows the shape of the given IES Profile.

![Examples of using IES Profiles](https://dev.epicgames.com/community/api/documentation/image/0c4a9808-e1ac-4f49-9002-501d1a4d9d02)

*Click the image for full size.*

If you were to open an IES Profile in a text editor, you would find that it is an ASCII file containing a wide array of metadata, like this example for a Lithonia TE\_150S\_E17\_C:

```json
{
  "type": "code_snippet",
  "description": "",
  "snippet_type": "cpp_programming",
  "title": "",
  "code_preview": "IESNA:LM-63-2002\n\t[TEST] 11915\n\t[TESTDATE] 1/31/2008\n\t[ISSUEDATE] 1/24/2014\n\t[TESTLAB] ACUITY BRANDS LIGHTING CONYERS LAB\n\t[TESTMETHOD] IES LM-46:2004\n\t[MANUFAC] Lithonia Lighting\n\t[LUMCAT] TE 150S E17 C (SC=1.0)\n\t[LUMINAIRE] PREMIUM ENCLOSED HIGHBAY INDUSTRIAL WITH ALUMINUM REFLECTOR, CLEAR TEMPERED GLASS LENS, AND CONCENTRATING DISTRIBUTION\n\t[LAMPCAT] LU150\n",
  "lines_of_code": 31,
  "id": 233686,
  "url_signature": "eyJzbmlwcGV0X2lkIjoyMzM2ODYsInVybF9leHBpcmVzX2F0IjoiMjAyNi0xMi0wNlQwMjoyOTo1MCswMDowMCJ9--28c1dbd05b159a0378723faae357a2499614263a93fb68d846bdeeb2839d289f",
  "settings": {
    "is_hidden": false
  }
}
```

## Usage

Use the following steps to use your own IES Profiles:

### Importing and Assigning to Lights

1. Import an IES Profile by using one of the available [import methods for textures](https://dev.epicgames.com/documentation/unreal-engine/datasmith-import-options-in-unreal-engine?application_version=5.8): using the **Add** button, drag-and-drop, or context menu.
2. Select a [Point](https://dev.epicgames.com/documentation/unreal-engine/point-lights-in-unreal-engine?application_version=5.8), [Spot](https://dev.epicgames.com/documentation/unreal-engine/spot-lights-in-unreal-engine?application_version=5.8), or [Rect Light](https://dev.epicgames.com/documentation/unreal-engine/rectangular-area-lights-in-unreal-engine?application_version=5.8) from your scene. Under the **Details** panel, assign the light profile to the **IES Texture** slot under **Light Profiles**. Directional Lights and Sky Lights don't support light profiles. ![Assigning the light profile to the IES Texture](https://dev.epicgames.com/community/api/documentation/image/798cb675-6eaa-4c32-9721-7e41542c77af)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Using a light profile with precomputed <strong>Static</strong> lighting builds can potentially produce poor results due to the light profile's mask and a low lightmap resolution. Increasing the lightmap resolution of the receiving surface or using <strong>Stationary</strong> or <strong>Movable</strong> Lights produce the best result.",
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

### Profile Light Intensity

Optionally, you can choose to use IES Profile's light intensity over the Light's **Intensity**:

![Setting up IES intensity options](https://dev.epicgames.com/community/api/documentation/image/bd8c837c-6579-485c-a067-bcc68679aa37)

- **Use IES Intensity** uses the light brightness from the profile, and when disabled will use the selected light's intensity value.
- **IES Intensity Scale** globally scales the profile's brightness contribution. This value can only be set when **Use IES Intensity** is enabled.

### Texture Properties

When opening an IES Profile, the [Texture Editor](https://dev.epicgames.com/documentation/unreal-engine/texture-asset-editor-in-unreal-engine?application_version=5.8) provides a couple of options under **Texture Light Profile** that you can set:

![Setting up Texture Editor options](https://dev.epicgames.com/community/api/documentation/image/b92e6ae8-fcc5-4b7c-8df0-0ceca3d10a4c)

*Click the image for full size.*

| Property | Description |
| --- | --- |
| **Brightness** | The light brightness in candelas imported from the IES Profile. When enabling **Use IES Intensity** on the light and this value is less than or equal to 0, the profile will be used for masking only, causing the light to be completely masked by the profile. Also, this should be used in conjunction with the light's **Use Inverse Squared Falloff** setting. |
| **Texture Multiplier** | This uneditable value is the multiplier used to map texture value to a result that is integrated over a sphere to 1.0f. |

### 3D Light Profile Visualization

When selecting a light that has an IES Texture assigned, a visualization of the light's representation will be shown.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103719,
  "caption_left": "Without Light Selected",
  "image_right_id": 27103720,
  "caption_right": "With Light Selected",
  "image_left": {
    "id": 27103719,
    "file_name": "05-ies-light-profiles-visualization-1.png",
    "file_size": 510754,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:41:47.289+00:00",
    "height": 683,
    "width": 1047,
    "storage_key": "c572df3c-47c0-413b-8817-eab381468778",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103720,
    "file_name": "06-ies-light-profiles-visualization-2.png",
    "file_size": 521621,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:41:47.374+00:00",
    "height": 683,
    "width": 1047,
    "storage_key": "faa48f2e-d883-4aeb-bc21-cb892ca279ab",
    "context": "documentation"
  },
  "image_left_storage_key": "c572df3c-47c0-413b-8817-eab381468778",
  "image_right_storage_key": "faa48f2e-d883-4aeb-bc21-cb892ca279ab",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Additional Notes

### Performance

IES Profiles render very fast and do not have a significant effect on performance, making them a more ideal option for shaping your light than a [Light Function](https://dev.epicgames.com/documentation/unreal-engine/using-light-functions-in-unreal-engine?application_version=5.8).

### Spot Lights

Using IES Profiles on any Point or Rect Lights turns them—visually speaking—into Spot Lights and using them on a Spot Light will operate the same way except the Spot Light's cones will mask the IES Profile effect. However, since the projection area of a Spot Light is a 179 degree arc (at its maximum), any IES data past that point is lost.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27103721,
  "caption_left": "Lights Selected",
  "image_right_id": 27103722,
  "caption_right": "Lights Unselected",
  "image_left": {
    "id": 27103721,
    "file_name": "07-ies-light-profiles-spot-light-visual-1.png",
    "file_size": 291934,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:41:47.442+00:00",
    "height": 382,
    "width": 794,
    "storage_key": "acc215bf-8735-41fd-987d-410bba776dfa",
    "context": "documentation"
  },
  "image_right": {
    "id": 27103722,
    "file_name": "08-ies-light-profiles-spot-light-visual-2.png",
    "file_size": 241522,
    "content_type": "image/png",
    "created_at": "2026-11-09T22:41:47.494+00:00",
    "height": 382,
    "width": 794,
    "storage_key": "47e0b7c9-a0d9-4420-8a1f-e0cce962621a",
    "context": "documentation"
  },
  "image_left_storage_key": "acc215bf-8735-41fd-987d-410bba776dfa",
  "image_right_storage_key": "47e0b7c9-a0d9-4420-8a1f-e0cce962621a",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

In this comparison, the IES profile emits light in all directions. When used by a Spot Light, the IES data is clipped to the Spot Light's **Cone Angle**. When used by a Point Light, the IES profile is unclipped.

### Acquiring and Previewing Light Profiles

The easiest way to acquire IES Profiles is to visit the manufacturer's website and download them, as almost all major lighting manufacturers provide them free of charge. For example, you can download IES profiles from [Philips website](http://www.usa.lighting.philips.com/support/support/literature/photometric-data).

To visualize the light's IES Profile, you can use photometric viewers, such as IESviewer, which is freely available. With it, you can select a light profile, visualize the profile and preview what it would look like before you decide to import it.

![IESviewer](https://dev.epicgames.com/community/api/documentation/image/0e207eef-774c-483a-bfee-3fd746739feb)

*Image credit to Andrey Legotin.*

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Some manufacturer sites, such as Lithonia's site, have a built-in profile viewer that can be used in your web browser without needing to download the profile to preview it.",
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
