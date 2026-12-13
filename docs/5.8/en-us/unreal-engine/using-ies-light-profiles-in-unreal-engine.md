# IES Light Profiles

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/using-ies-light-profiles-in-unreal-engine

> Application Version: 5.8

An overview of setting up and using IES textures with lights.

The Illuminating Engineering Society (IES) has defined a file format which describes a light's distribution from a light source using real world measured data. These IES Photometric files, or **IES Profiles**, are a lighting industry standard method of diagramming the brightness and falloff of light as it exists a particular real world light fixture. It enables them to account for reflective surfaces in the light fixture, the shape of the light bulb, and any lensing effects that happens. This type of photometric lighting is primarily used in Enterprise fields (such as Media and Entertainment or Architecture and Manufacturing), but is often used in games production to achieve realistic lighting effects, too.

IES Light Profiles are a 1D texture (gradient). However, they are not actual texture files. The curve defines light intensity in an arc that "sweeps" around an axis to make Point, Spot, and Rect Lights appear to be casting light realistically based on the provided real-world data. The curve works like a multiplier for the overall brightness of the light, as if you were projecting a texture from a light, but without the overhead of using a texture, or the errors that can occur at some angles.

In the examples below, the IES Profile is assigned to a Point Light and the diagram in the top left of each panel shows the shape of the given IES Profile.

![Examples of using IES Profiles](https://dev.epicgames.com/community/api/documentation/image/0c4a9808-e1ac-4f49-9002-501d1a4d9d02)

*Click the image for full size.*

If you were to open an IES Profile in a text editor, you would find that it is an ASCII file containing a wide array of metadata, like this example for a Lithonia TE\_150S\_E17\_C:

```cpp
IESNA:LM-63-2002
	[TEST] 11915
	[TESTDATE] 1/31/2008
	[ISSUEDATE] 1/24/2014
	[TESTLAB] ACUITY BRANDS LIGHTING CONYERS LAB
	[TESTMETHOD] IES LM-46:2004
	[MANUFAC] Lithonia Lighting
	[LUMCAT] TE 150S E17 C (SC=1.0)
	[LUMINAIRE] PREMIUM ENCLOSED HIGHBAY INDUSTRIAL WITH ALUMINUM REFLECTOR, CLEAR TEMPERED GLASS LENS, AND CONCENTRATING DISTRIBUTION
	[LAMPCAT] LU150
```

<!-- truncated: 10 of 31 lines --> — see [source](using-ies-light-profiles-in-unreal-engine.md)

## Usage

Use the following steps to use your own IES Profiles:

### Importing and Assigning to Lights

1. Import an IES Profile by using one of the available [import methods for textures](datasmith-import-options-in-unreal-engine.md): using the **Add** button, drag-and-drop, or context menu.
2. Select a [Point](point-lights-in-unreal-engine.md), [Spot](spot-lights-in-unreal-engine.md), or [Rect Light](rectangular-area-lights-in-unreal-engine.md) from your scene. Under the **Details** panel, assign the light profile to the **IES Texture** slot under **Light Profiles**. Directional Lights and Sky Lights don't support light profiles. ![Assigning the light profile to the IES Texture](https://dev.epicgames.com/community/api/documentation/image/798cb675-6eaa-4c32-9721-7e41542c77af)

> [!NOTE]
> Using a light profile with precomputed **Static** lighting builds can potentially produce poor results due to the light profile's mask and a low lightmap resolution. Increasing the lightmap resolution of the receiving surface or using **Stationary** or **Movable** Lights produce the best result.

### Profile Light Intensity

Optionally, you can choose to use IES Profile's light intensity over the Light's **Intensity**:

![Setting up IES intensity options](https://dev.epicgames.com/community/api/documentation/image/bd8c837c-6579-485c-a067-bcc68679aa37)

- **Use IES Intensity** uses the light brightness from the profile, and when disabled will use the selected light's intensity value.
- **IES Intensity Scale** globally scales the profile's brightness contribution. This value can only be set when **Use IES Intensity** is enabled.

### Texture Properties

When opening an IES Profile, the [Texture Editor](texture-asset-editor-in-unreal-engine.md) provides a couple of options under **Texture Light Profile** that you can set:

![Setting up Texture Editor options](https://dev.epicgames.com/community/api/documentation/image/b92e6ae8-fcc5-4b7c-8df0-0ceca3d10a4c)

*Click the image for full size.*

| Property | Description |
| --- | --- |
| **Brightness** | The light brightness in candelas imported from the IES Profile. When enabling **Use IES Intensity** on the light and this value is less than or equal to 0, the profile will be used for masking only, causing the light to be completely masked by the profile. Also, this should be used in conjunction with the light's **Use Inverse Squared Falloff** setting. |
| **Texture Multiplier** | This uneditable value is the multiplier used to map texture value to a result that is integrated over a sphere to 1.0f. |

### 3D Light Profile Visualization

When selecting a light that has an IES Texture assigned, a visualization of the light's representation will be shown.

![Without Light Selected](https://dev.epicgames.com/community/api/documentation/image/c572df3c-47c0-413b-8817-eab381468778)

_Without Light Selected_

![With Light Selected](https://dev.epicgames.com/community/api/documentation/image/faa48f2e-d883-4aeb-bc21-cb892ca279ab)

_With Light Selected_

## Additional Notes

### Performance

IES Profiles render very fast and do not have a significant effect on performance, making them a more ideal option for shaping your light than a [Light Function](using-light-functions-in-unreal-engine.md).

### Spot Lights

Using IES Profiles on any Point or Rect Lights turns them—visually speaking—into Spot Lights and using them on a Spot Light will operate the same way except the Spot Light's cones will mask the IES Profile effect. However, since the projection area of a Spot Light is a 179 degree arc (at its maximum), any IES data past that point is lost.

![Lights Selected](https://dev.epicgames.com/community/api/documentation/image/acc215bf-8735-41fd-987d-410bba776dfa)

_Lights Selected_

![Lights Unselected](https://dev.epicgames.com/community/api/documentation/image/47e0b7c9-a0d9-4420-8a1f-e0cce962621a)

_Lights Unselected_

In this comparison, the IES profile emits light in all directions. When used by a Spot Light, the IES data is clipped to the Spot Light's **Cone Angle**. When used by a Point Light, the IES profile is unclipped.

### Acquiring and Previewing Light Profiles

The easiest way to acquire IES Profiles is to visit the manufacturer's website and download them, as almost all major lighting manufacturers provide them free of charge. For example, you can download IES profiles from [Philips website](http://www.usa.lighting.philips.com/support/support/literature/photometric-data).

To visualize the light's IES Profile, you can use photometric viewers, such as IESviewer, which is freely available. With it, you can select a light profile, visualize the profile and preview what it would look like before you decide to import it.

![IESviewer](https://dev.epicgames.com/community/api/documentation/image/0e207eef-774c-483a-bfee-3fd746739feb)

*Image credit to Andrey Legotin.*

> [!NOTE]
> Some manufacturer sites, such as Lithonia's site, have a built-in profile viewer that can be used in your web browser without needing to download the profile to preview it.
