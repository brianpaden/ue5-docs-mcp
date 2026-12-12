# Hardware Ray Tracing and Path Tracer Features Properties

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ray-tracing-and-path-tracer-features-properties-in-unreal-engine

> Application Version: 5.8

This page contains reference for properties and settings of the features of [Real-Time Ray Tracing](https://dev.epicgames.com/documentation/unreal-engine/hardware-ray-tracing-in-unreal-engine?application_version=5.8) and the [Path Tracer](https://dev.epicgames.com/documentation/unreal-engine/path-tracer-in-unreal-engine?application_version=5.8).

## Post Process Volume

The features of the Path Tracer and those for hardware ray tracing are found in the [Post Process Volume](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8) settings.

Lumen provides ray tracing global illumination and reflections when using hardware ray tracing. Its settings are in the **Global Illumination** and **Reflections** categories of the Post Process Volume.

| Property | Description |
| --- | --- |
| Global Illumination |   |
| **Method** | Choose what global illumination method to use: **None**, **Lumen**, **Screen Space**, or **Plugin**. |
| Reflections |   |
| **Method** | Sets what method of dynamic scene reflections to use: **None**, **Lumen**, or **Screen Space**. |
| Ray Tracing Ambient Occlusion |   |
| **Enabled** | When the checkbox is checked, it enables Ray Tracing Ambient Occlusion (RTAO). RTAO is deprecated, and your project must set the console variable `r.RayTracing.AmbientOcclusion.Supported=1` before you can use it. |
| **Samples Per Pixel** | Sets the number of samples to use per pixel for [ray traced ambient occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8) (RTAO). Additional samples decrease performance while increasing quality and accuracy. Set to 1 sample per pixel by default. |
| **Intensity** | Defines how much ambient occlusion affects non-direct lighting for [ray traced ambient occlusion](https://dev.epicgames.com/documentation/unreal-engine/distance-field-ambient-occlusion-in-unreal-engine?application_version=5.8). Lower values decrease the effect while higher values increase how strong the effect is. |
| **Radius** | Controls the distance in Unreal Units that ambient occlusion affects. |
| Translucency |   |
| **Translucency Method** | Sets the translucency method for this volume: **Raster**, **Ray Traced**, or **Legacy Ray Tracing**. **Ray Traced** uses Lumen to trace translucent surfaces. **Legacy Ray Tracing** is the older standalone method. It's deprecated, and requires the console variable `r.RayTracing.Translucency.Supported=1`. When selecting **Raster**, default translucency methods will be used instead of ray traced ones. |
| Translucency: Legacy Ray Tracing |   |
| **Max Roughness** | Sets the maximum roughness value that Ray Traced Translucency will be visible before falling back to raster methods that are less expensive. Translucency contribution is smoothly faded when close to the roughness threshold and this parameter behaves similarly to SSR's Max Roughness setting. Lower values fall back to other methods more quickly. |
| **Max. Refraction Rays** | Sets the maximum number of refraction rays that Ray Traced Translucency uses. Additional Samples decrease performance while increasing quality and accuracy. Set to 3 refraction rays by default. |
| **Samples Per Pixel** | Sets the number of samples to use per pixel for Ray Traced Translucency. Additional samples decrease performance while increasing quality and accuracy. Set to 1 sample per pixel by default. |
| **Shadows** | Sets how shadows should be reflected. Choose between: **Hard Shadows** which has no soft shadows **Area Shadows** to have soft shadowing like raytraced shadows **Disable** to disable shadowing in Ray Traced Translucency |
| **Refraction** | Sets whether refraction should be enabled or not for Ray Traced Translucency. If disabled, rays will not scatter and only travel in the same direction as before the intersection event. |
| Translucency: Ray Traced |   |
| **Max. Primary Hit Events** | Sets the maximum number of hit events allowed on primary ray paths. |
| **Max. Secondary Hit Events** | Sets the maximum number of hit events allowed on secondary ray paths. |
| **Use Ray Traced Refraction** | Whether to use ray traced refraction, or to simulate refraction with a screen space effect. Ray traced refraction doesn't work well with rough refraction. |
| Path Tracing |   |
| **Max. Bounces** | Sets the maximum possible number of light bounces rays should travel before being terminated. |
| **Samples Per Pixel** | Sets the number of samples used per pixel for convergence. A higher number of samples reduces noise of the rendered image. |
| **Emissive Materials** | Enables bounce lighting for emissive materials. Disabling this property prevents double-counting illumination of surfaces that are also represented by actual light sources, and noise from small emitters. For example, having an emissive material representing a small light bulb while also using a point or spot light source to illuminate the area would be double-counted in this case. |
| **Reference Depth Of Field** | Enables reference-quality depth of field, which replaces the post-process effect. |
| **Reference Atmosphere** | Path traces the atmosphere instead of baking the Sky Atmosphere contribution into a Sky Light. Any Sky Light in the scene is ignored when this is enabled. |
| **Max Path Intensity** | Sets the maximum exposure allowed for path tracing in order to reduce [firefly artifacts](https://en.wikipedia.org/wiki/Fireflies_computer_graphics) from occurring. Adjusting the exposure to a higher value than the scene's exposure helps mitigate these artifacts. (See [Additional Information](https://dev.epicgames.com/documentation/unreal-engine/ray-tracing-and-path-tracer-features-properties-in-unreal-engine?application_version=5.8) section of this page for more details and an example of this type of artifact). |
| **Denoiser** | This toggle uses the currently loaded denoiser plugin on the last sample to remove noise from the rendered output. By default, the NNE Denoiser plugin is used. This toggle has no effect on the rendered output if the denoiser plugin is not enabled. |
| Path Tracing: Lighting Components |   |
| **Emissive** | Whether the render includes directly visible emissive elements. |
| **Diffuse** | Whether the render includes diffuse lighting. |
| **Indirect Diffuse** | Whether the render includes indirect diffuse lighting. |
| **Specular** | Whether the render includes specular lighting. |
| **Indirect Specular** | Whether the render includes indirect specular lighting. |
| **Volume** | Whether the render includes volume lighting. |
| **Indirect Volume** | Whether the render includes indirect volume lighting. |

## Types of Lights

Unreal Engine includes different [types of lights](https://dev.epicgames.com/documentation/unreal-engine/light-types-and-their-mobility-in-unreal-engine?application_version=5.8) which have their own settings that work specifically with ray tracing and path tracing.

### Directional Light

The following properties of [Directional Lights](https://dev.epicgames.com/documentation/unreal-engine/directional-lights-in-unreal-engine?application_version=5.8) affect real-time ray tracing and path tracing. Properties are located in the **Light** and **Ray Tracing** categories of the **Details** panel.

| Property | Description |
| --- | --- |
| Light |   |
| **Source Angle** | The angle subtended by light source in degrees (also known as angular diameter). Lower angles give sharper shadow contacts whereas higher degree angles give softer shadows. |
| **Cast Ray Traced Shadows** | Sets whether shadows from this light are computed with traditional shadow maps or ray-traced. When selecting **Use Project Setting**, the light will default to whether ray traced shadows are enabled or disabled in the Project Settings under Engine > Rendering > Direct Lighting with the property **Ray Traced Shadows**. |
| **Affect Ray Tracing Reflections** | Whether the light affects objects in reflections that are ray traced. |
| **Affect Ray Tracing Global Illumination** | Whether the light affects ray traced global illumination. |
| Ray Tracing |   |
| **Shadow Source Angle Factor** | Adds a scaling factor to the shadow source angle relative to what is specified by **Source Angle**. This property requires that **Cast Ray Traced Shadow** be enabled. |
| **Samples Per Pixel** | Sets the number of samples to use per pixel for Ray Traced Shadows from a Directional Light. Additional samples decrease performance while increasing quality and accuracy. Set to 1 sample per pixel by default. |

### Point and Spot Lights

The following properties of [Point Lights](https://dev.epicgames.com/documentation/unreal-engine/point-lights-in-unreal-engine?application_version=5.8) and [Spot Lights](https://dev.epicgames.com/documentation/unreal-engine/spot-lights-in-unreal-engine?application_version=5.8) affect real-time ray tracing and path tracing. Properties are located in the **Light** and **Ray Tracing** categories of the **Details** panel.

| Property | Description |
| --- | --- |
| Light |   |
| **Source Radius** | The radius of the light source's shape. A smaller radius gives sharper shadow contacts whereas a higher radius gives softer shadows. |
| **Cast Ray Traced Shadows** | Sets whether shadows from this light are computed with traditional shadow maps or ray-traced. When selecting **Use Project Setting**, the light will default to whether ray traced shadows are enabled or disabled in the Project Settings under Engine > Rendering > Direct Lighting with the property **Ray Traced Shadows**. |
| **Affect Ray Tracing Reflections** | Whether the light affects objects in reflections that are ray traced. |
| **Affect Ray Tracing Global Illumination** | Whether the light affects ray traced global illumination. |
| Ray Tracing |   |
| **Samples Per Pixel** | Sets the number of samples to use per pixel for Ray Traced Shadows from Point and Spot Lights. Additional samples decrease performance while increasing quality and accuracy. Set to 1 sample per pixel by default. |

### Rect Light

The following properties of [Rect Lights](https://dev.epicgames.com/documentation/unreal-engine/rectangular-area-lights-in-unreal-engine?application_version=5.8) affect real-time ray tracing and path tracing. Properties are located in the **Light** and **Ray Tracing** categories of the **Details** panel.

| Property | Description |
| --- | --- |
| Light |   |
| **Source Width** | The width of the light source shape. |
| **Source Height** | The height of the light source shape. |
| **Barn Door Angle** | The angle of the winged doors at the edge of the Rect Light's shape. The angle controls the forward direction and spread of the light. |
| **Barn Door Length** | The length of the winged door at the edge of the Rect Light's shape. The length controls the sharpness of the light source's edge, similar to how Source Radius works with Point Lights and Spot Lights. |
| **Cast Ray Traced Shadows** | Sets whether shadows from this light are computed with traditional shadow maps or ray-traced. When selecting **Use Project Setting**, the light will default to whether ray traced shadows are enabled or disabled in the Project Settings under Engine > Rendering > Direct Lighting with the property **Ray Traced Shadows**. |
| **Affect Ray Tracing Reflections** | Whether the light affects objects in reflections that are ray traced. |
| **Affect Ray Tracing Global Illumination** | Whether the light affects ray traced global illumination. |
| Ray Tracing |   |
| **Samples Per Pixel** | Sets the number of samples to use per pixel for Ray Traced Shadows from a Rect Light. Additional samples decrease performance while increasing quality and accuracy. Set to 1 sample per pixel by default. |

### Sky Light

The following properties of [Sky Lights](https://dev.epicgames.com/documentation/unreal-engine/sky-lights-in-unreal-engine?application_version=5.8) affect real-time ray tracing and path tracing. Properties are located in the **Light** and **Ray Tracing** categories of the **Details** panel.

| Property | Description |
| --- | --- |
| Light |   |
| **Cast Ray Traced Shadows** | Sets whether shadows from this light are computed with traditional shadow maps or ray-traced. When selecting **Use Project Setting**, the light will default to whether ray traced shadows are enabled or disabled in the Project Settings under Engine > Rendering > Direct Lighting with the property **Ray Traced Shadows**. |
| **Affect Ray Tracing Reflections** | Whether the light affects objects in reflections that are ray traced. |
| **Affect Ray Tracing Global Illumination** | Whether the light affects ray traced global illumination. |
| Ray Tracing |   |
| **Samples Per Pixel** | Sets the number of samples to use per pixel for Ray Traced Shadows from a Sky Light. Additional samples decrease performance while increasing quality and accuracy. Set to 1 sample per pixel by default. |

## Actors

The following properties of placed **Actors** affect real-time ray tracing and path tracing. Properties are located in the **Rendering** and **Ray Tracing** categories of the **Details** panel.

| Property | Description |
| --- | --- |
| Rendering: Advanced |   |
| **Visible in Ray Tracing** | When enabled, this component will be visible in ray tracing effects. When disabled, it will be removed from ray tracing effects like reflections, translucency, shadows, and more. |
| Ray Tracing: Advanced |   |
| **Evaluate World Position Offset in Ray Tracing** | When enabled, this Actor will be evaluated for ray tracing effects for any assigned Materials that make use of World Position Offset. |
| **Ray Tracing Far Field** | If true, this component is included in the ray tracing far field layer instead of the near field. The far field layer ignores whether the component is hidden. |
| **Ray Tracing Group Id** | Defines the runtime groups of components. For example, it allows assembly of multiple parts of a building at runtime. When set to -1, the component doesn't belong to any group. |
| **Ray Tracing Group Culling Priority** | Defines how quickly this Actor should be culled. For example, buildings and larger objects should have a low priority, but smaller objects should have a higher priority so that they are culled sooner. |

## Materials

The following properties of [Materials](https://dev.epicgames.com/documentation/unreal-engine/unreal-engine-material-editor-user-guide?application_version=5.8) affect real-time ray tracing and path tracing. Properties are located in the **Details** panel of the Material Editor.

| Property | Description |
| --- | --- |
| Material |   |
| **Cast Ray Traced Shadows** | Set whether this Material should allow its assigned Actor to cast ray traced shadows when Ray Tracing features are enabled. Requires that the Light Source casting shadows have **Cast Ray Traced Shadows** enabled. |
