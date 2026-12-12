# Sky Atmosphere Component Properties

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/sky-atmosphere-component-properties-in-unreal-engine

> Application Version: 5.8

This page includes reference information for the Sky Atmosphere system. It includes information about Project Settings, component properties, console commands and the SkyAtmosphere Material Expressions.

## Project Settings

The following Project Settings are used to affect the Sky Atmosphere component in your project. You can find them in **Project Settings > Engine > Rendering > Optimizations**. Changing either one requires restarting the editor.

![Sky Atmosphere in Project Settings](https://dev.epicgames.com/community/api/documentation/image/efc6abf3-880e-4408-a584-354c03f7bfd5)

| Property | Description |
| --- | --- |
| **Support Sky Atmosphere** | The Sky Atmosphere component requires extra samplers/textures in order to be bound to apply aerial perspective on transparent surfaces (and all surfaces on mobile via per-vertex evaluation). |
| **Support Sky Atmosphere Affecting Height Fog** | The Sky Atmosphere component can light up the height fog but it requires extra samplers/textures to be bound to apply aerial perspective on transparent surfaces (and all surfaces on mobile via per-vertex evaluation). It requires that **Support Sky Atmosphere** be enabled. |

## Sky Atmosphere Properties

The following settings can be found on the Sky Atmosphere component in the Level Details panel.

![Sky Atmosphere Properties in the Level Details panel](https://dev.epicgames.com/community/api/documentation/image/aae63476-15b0-42e8-bac7-458d187ac9f1)

| Property | Description |
| --- | --- |
| Planet |   |
| **Transform Mode** | Choose how the Sky Atmosphere component's transform placement and movement in the level. Choose one of the following from the dropdown menu: **Planet Top at Absolute World Origin:** Places the top ground level of the atmosphere at the world origin coordinates (0,0,0) in the scene. The Sky Atmosphere is not movable when this option is selected. **Planet Top at Component Transform:** Places the top ground level of the atmosphere relative to the component's transform origin. Moving the transform of the Sky Atmosphere component, or one that it is a child of, moves the atmosphere within the level. **Planet Center at Component Transform:** Places the atmosphere centered to the component's transform origin. Moving the transform of the Sky Atmosphere component, or one that it is a child of, moves the atmosphere within the level. |
| **Ground Radius** | The planet radius measured in kilometers from the center to the ground level. |
| **Ground Albedo** | The ground albedo that tints the atmosphere when the sun light bounces on it. This is only taken into account when **MultiScattering** is greater than 0. |
| Atmosphere |   |
| **Atmosphere Height** | The height of the atmosphere above the ground surface, measured in kilometers. |
| **MultiScattering** | Render multi-scattering as if sun light bounces around in the atmosphere. It is achieved using dual scattering approach. A value of 2 better represents the default Earth atmosphere when `r.SkyAtmosphere.MultiScatteringLUT.HighQuality` is 0. |
| **Trace Sample Count Scale** | The scale of the Atmosphere tracing sample count. |
| Atmosphere — Rayleigh |   |
| **Rayleigh Scattering Scale** | Rayleigh scattering coefficient scale. |
| **Rayleigh Scattering** | The Rayleigh scattering coefficients resulting from molecules in the air at an altitude of 0 kilometers. |
| **Rayleigh Exponential Distribution** | The altitude in kilometers at which Rayleigh scattering effect is reduced to 40%. |
| Atmosphere — Mie |   |
| **Mie Scattering Scale** | Mie scattering coefficient scale. |
| **Mie Scattering** | The Mie scattering coefficients resulting from particles in the air at an altitude of 0 kilometers. Light is scattered more as it increases. |
| **Mie Absorption Scale** | Mie absorption coefficient scale. |
| **Mie Absorption** | The Mie absorption coefficients resulting from particles in the air at an altitude of 0 kilometers. Light is absorbed more as it increases. |
| **Mie Anisotropy** | A value of 0 means light is uniformly scattered. A value closer to 1 means light will scatter more forward, resulting in halos around light sources. |
| **Mie Exponential Distribution** | The altitude in kilometers at which Mie effects are reduced to 40%. |
| Atmosphere — Absorption |   |
| **Absorption Scale** | Absorption coefficients for another atmosphere layer. Density increases from 0 to 1 between 10 to 25 kilometers and decreases from 1 to 0 between 25 to 40 kilometers. This approximates ozone molecule distribution in the Earth atmosphere. |
| **Absorption** | Absorption coefficients for another atmosphere layer. Density increases from 0 to 1 between 10 to 25 kilometers and decreases from 1 to 0 between 25 to 40 kilometers. The default values represent ozone molecules absorption in the Earth atmosphere. |
| **Tent Distribution** | Represents the altitude-based tent distribution of absorption particles in the atmosphere. **Tip Altitude:** The altitude at which the tent function reaches its peak. **Tip Value:** The density at the tent tip altitude. **Width:** The width, or variation of altitude, over which the tent function linearly decreases to reach 0. |
| Art Direction |   |
| **Sky Luminance Factor** | Scales the luminance of pixels representing the sky, that is, pixels that don't belong to any surface. This also affects the sky captured by the Sky Light. |
| **Sky and Aerial Perspective Luminance Factor** | Scales the luminance of pixels representing the sky and the aerial perspective on surfaces. This also affects the sky captured by the Sky Light. |
| **Aerial Perspective View Distance Scale** | Makes the aerial perspective look thicker by scaling distances from view to surfaces (opaque and translucent). |
| **Height Fog Contribution** | Scale the sky and atmosphere lights contribution to the height fog when **Support Sky Atmosphere Affecting Height Fog** is enabled in the Project Settings. |
| **Transmittance Min Light Elevation Angle** | The minimum elevation angle in degrees that should be used to evaluate the sun transmittance to the ground. Useful to maintain a visible sun light and shadow on meshes even when the sun has started going below the horizon. This does not affect the aerial perspective. |
| **Aerial Perspective Start Depth** | The distance in kilometers at which to start evaluating the aerial perspective. By default it is set to 100 meters. Starting the aerial perspective away from the camera can help performance, because pixels closer than this distance skip the computation. |
| Rendering |   |
| **Holdout** | When enabled, the sky and atmosphere render black with an alpha of 0, but their secondary effects, such as lighting, remain. This is used for compositing. It requires the **Alpha Output** project setting, and also **Support Primitive Alpha Holdout** when using the deferred renderer. |
| **Render in Main Pass** | Whether the Sky Atmosphere renders in the main pass. Disable it to hide the sky and aerial perspective from the view while keeping the component in the level. |

## Sky Atmosphere Material Expressions

The following Material Expressions are used when creating a sky material where you want to compose the sky, sun disk, clouds, and aerial perspective. Computing the lighting on the clouds and other elements in the sky is assisted with these expressions.

To explore a working example using these expressions within a material that are applied to a skydome mesh, see the **TimeOfDay\_default** map found in the `Engine/Content/Maps/Templates` folder.

![TimeOfDay_default map located in the Content Drawer](https://dev.epicgames.com/community/api/documentation/image/a6ff3297-eee1-46d6-9729-98bf199cfde9)

*Click image for full size.*

Also, for additional details, see the "Rendering a Skydome Mesh" section of the [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8) page.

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

### SkyAtmosphereViewLuminance

The **SkyAtmosphereViewLuminance** expression outputs the sky luminance resulting from the interaction with atmospheric lights in the atmosphere.

![The SkyAtmosphereViewLuminance expression](https://dev.epicgames.com/community/api/documentation/image/8128ec5d-7f7b-45f5-8c8e-c5b49a6b8c4f)

### SkyAtmosphereAerialPerspective

The **SkyAtmosphereAerialPerspective** expression outputs RGBA-colored in-scattered luminance in RGB and grayscale transmittance over the skydome world position in A.

![The SkyAtmosphereAerialPerspective expression](https://dev.epicgames.com/community/api/documentation/image/fbdba1f4-058c-4e7b-919f-13327460ede3)

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The shape of the skydome mesh is important because it drives the evaluation of these values. For instance, if you use these functions to evaluate the lighting on clouds, you can assume that the skydome pixel world position represents the cloud world position in the atmosphere. However, there is an override to provide the sampled position.",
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

### SkyAtmosphereLightDirection

The **SkyAtmosphereLightDirection** expression takes in the Atmospheric Light Index for a Directional Light and outputs the light direction from the light.

![The SkyAtmosphereLightDirection expression](https://dev.epicgames.com/community/api/documentation/image/6506049b-ae63-465b-a336-01bf1a64ff1c)

In the **Details** panel, set the **Light Index** for the Directional Light being referenced. This should match the Directional Light's **Atmosphere Sun Light Index** property.

### SkyAtmosphereLightIlluminance

The **SkyAtmosphereLightIlluminance** expression takes in the Atmospheric Light Index for a Directional Light and outputs illuminance reaching the skydome world position (see note below). This is illuminance, so it needs to be integrated against a BxD/phase function to get luminance to accumulate. A multiplication with a uniform phase function of 1/(4π) is a good starting point.

![The SkyAtmosphereLightIlluminance expression](https://dev.epicgames.com/community/api/documentation/image/c37d6578-1972-4d45-b9fd-6f1a2ed846ea)

In the **Details** panel, set the **Light Index** for the Directional Light being referenced. This should match the Directional Light's **Atmosphere Sun Light Index** property.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "The shape of the skydome mesh is important because it drives the evaluation of these values. For instance, if you use these functions to evaluate the lighting on clouds, you can assume that the skydome pixel world position represents the cloud world position in the atmosphere. However, there is an override to provide the sampled position.",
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

### SkyAtmosphereLightIlluminanceOnGround

The **SkyAtmosphereLightIlluminanceOnGround** expression takes in the Atmospheric Light Index for a Directional Light and outputs the light's illuminance on the ground, at ground level, at the top of the planet. It's cheaper than **SkyAtmosphereLightIlluminance** because it doesn't sample the transmittance texture. Set the **Light Index** to match the Directional Light's **Atmosphere Sun Light Index** property.

### SkyAtmosphereDistantLightScatteredLuminance

The SkyAtmosphereDistantLightScatteredLuminance expression outputs the sky scattered luminance integrated over the unit sphere, assuming a uniform phase function. The sample is taken at the specified altitude of the DistantSkyLight LUT (r.SkyAtmosphere.DistantSkyLightLUT.Altitude).

![The SkyAtmosphereDistanceLightScatteredLuminance expression](https://dev.epicgames.com/community/api/documentation/image/f18fb5d7-bb00-461f-b7b4-4f78fd4f9429)

### SkyAtmosphereLightDiskLuminance

The SkyAtmosphereLightDiskLuminance expression takes in the Atmospheric Light index for a Directional Light and outputs the light sun disk luminance with atmosphere transmittance applied.

![The SkyAtmosphereLightDiskLuminance expression](https://dev.epicgames.com/community/api/documentation/image/3e05c822-7890-461b-86fb-5fb55515cedc)

In the **Details** panel, set the **Light Index** for the Directional Light being referenced. This should match the Directional Light's **Atmosphere Sun Light Index** property.

## Console Commands

The following console commands enable you to control the performance and visual quality of your atmosphere.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "For additional details, see the \"Sky Rendering Options\" section of the <a data-document-id=\"4987146\" href=\"https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine?application_version=5.8\">Sky Atmosphere</a> page.",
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

| Console Variable | Description |
| --- | --- |
| System |   |
| `r.SkyAtmosphere` | Sky Atmosphere components are rendered when this is not 0, otherwise ignored. |
| `r.SupportSkyAtmosphere` | Enables Sky Atmosphere rendering and shader code. |
| `r.SupportSkyAtmosphereAffectsHeightFog` | Enables Sky Atmosphere affecting height fog. It requires r.SupportSkyAtmosphere to be true. |
| `r.SkyAtmosphere.LUT32` | Uses the full 32-bit per-channel precision for all sky look-up tables (LUT). |
| `r.SkyAtmosphere.EditorNotifications` | Enables the rendering of in-editor notification to warn the user about missing sky dome pixels on screen. It is better to keep it enabled and will be removed when shipping. |
| `r.SkyAtmosphereASyncCompute` | SkyAtmosphere on async compute. Default is false. |
| Fast Sky View LUT |   |
| `r.SkyAtmosphere.FastSkyLUT` | When enabled, a lookup texture is used to render the sky. It is faster, but can result in visual artifacts if there are some high-frequency details in the sky such as Earth shadow or scattering lob. |
| `r.SkyAtmosphere.FastSkyLUT.SampleCountMin` | Fast sky minimum sample count used to compute sky/atmosphere scattering and transmittance. The minimal value is clamped to 1. |
| `r.SkyAtmosphere.FastSkyLUT.SampleCountMax` | Fast sky maximum sample count used to compute sky/atmosphere scattering and transmittance. The minimal value is clamped to r.SkyAtmosphere.FastSkyLUT.SampleCountMin +1. |
| `r.SkyAtmosphere.FastSkyLUT.DistanceToSampleCountMax` | Fast sky distance in kilometers after which at which SampleCountMax samples is used to ray march the atmosphere. |
| `r.SkyAtmosphere.FastSkyLUT.Width` | The width of the FastSky LUT. |
| `r.SkyAtmosphere.FastSkyLUT.Height` | The height of the FastSky LUT. |
| Aerial Perspective |   |
| `r.SkyAtmosphere.AerialPerspective.DepthTest` | When enabled, a depth test is used to not write pixel closer to the camera than StartDepth, effectively improving performance. |
| Aerial Perspective LUT |   |
| `r.SkyAtmosphere.AerialPerspectiveLUT.DepthResolution` | The number of depth slices to use for the aerial perspective volume texture. |
| `r.SkyAtmosphere.AerialPerspectiveLUT.Depth` | The length of the LUT in kilometers (default is 96 kilometers to get nice cloud/atmosphere interactions in the distance for the default sky). Further than this distance, the last slice is used. |
| `r.SkyAtmosphere.AerialPerspectiveLUT.SampleCountMaxPerSlice` | The sample count used per slice to evaluate aerial perspective. The effective sample count is usually lower and depends on SampleCountScale on the component as well as `.ini` files, scattering and transmittance in camera frustum space froxel. |
| `r.SkyAtmosphere.AerialPerspectiveLUT.Width` | The width and height on screen of the AerialPerspective LUT. |
| `r.SkyAtmosphere.AerialPerspectiveLUT.FastApplyOnOpaque` | When enabled, the low resolution camera frustom/froxel volume containing the atmospheric fog, which is usually used for fog on translucent, is used to render fog on opaque. It is faster but can result in visual artefacts if there are some high frequency details, such as earth shadow or scattering lob. |
| Raymarching Sky |   |
| `r.SkyAtmosphere.SampleCountMin` | The minimum sample count used to compute sky/atmosphere scattering and transmittance. The minimal value will be clamped to 1. |
| `r.SkyAtmosphere.SampleCountMax` | The maximum sample count used to compute sky/atmosphere scattering and transmittance. The minimal value will be clamped to r.SkyAtmosphere.SampleCountMin +1. |
| `r.SkyAtmosphere.SampleLightShadowmap` | Enables the sampling of atmospheric lights shadow map in order to produce volumetric shadows. |
| `r.SkyAtmosphere.DistanceToSampleCountMax` | The distance in kilometers after which at which SampleCountMax samples is used to ray march the atmosphere. |
| Transmittance LUT |   |
| `r.SkyAtmosphere.TransmittanceLUT` | Enables the generation of the sky transmittance. |
| `r.SkyAtmosphere.TransmittanceLUT.SampleCount` | The sample count used to evaluate transmittance. |
| `r.SkyAtmosphere.TransmittanceLUT.UseSmallFormat` | If true, the transmittance LUT uses a small R8BG8B8A8 format to store data at lower quality. |
| `r.SkyAtmosphere.TransmittanceLUT.Width` | The width of the Transmittance LUT. |
| `r.SkyAtmosphere.TransmittanceLUT.Height` | The height of the Transmittance LUT. |
| Multi-Scattering LUT |   |
| `r.SkyAtmosphere.MultiScatteringLUT.SampleCount` | The sample count used to evaluate multi-scattering. |
| `r.SkyAtmosphere.MultiScatteringLUT.HighQuality` | When enabled, 64 samples are used instead of 2, resulting in a more accurate multi-scattering approximation (but also a bit more expensive.) |
| `r.SkyAtmosphere.MultiScatteringLUT.Width` | The width of the MultiScattering LUT. |
| `r.SkyAtmosphere.MultiScatteringLUT.Height` | The height of the MultiScattering LUT. |
| Distance Sky Light LUT |   |
| `r.SkyAtmosphere.DistantSkyLightLUT` | Enable the generation of the sky ambient lighting value. |
| `r.SkyAtmosphere.DistantSkyLightLUT.Altitude` | The altitude at which the sky samples are taken to integrate the sky lighting. Defaults to 6 kilometers, typically cirrus clouds altitude. |
