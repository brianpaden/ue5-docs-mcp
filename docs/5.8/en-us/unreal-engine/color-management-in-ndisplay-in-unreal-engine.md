# Color Management in nDisplay

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/color-management-in-ndisplay-in-unreal-engine

> Application Version: 5.8

Using nDisplay color management tools.

nDisplay includes color management tools so you can apply color grading and OpenColorIO (OCIO) configurations to your displays without modifying the overall look of the project itself. These color settings can be applied to the entire nDisplay cluster, or to individual viewports and cluster nodes.

> [!TIP]
> Typically, you'll want to use these nDisplay-specific color management tools after you've achieved the desired look for the project. These tools are useful for tuning the look of the content as it appears on specific displays.

The settings are exposed in the nDisplay 3D Config Editor, and also in the nDisplay Root Actor for rapid iterations. Changes made to the nDisplay Root Actor can be tracked by [Level Snapshots](level-snapshots-in-unreal-engine.md).

> [!NOTE]
> Changes made to the nDisplay Config Asset are saved in the UAsset. Changes made to the nDisplay Root Actor are only on the instance of the config asset, and won't be saved in the UAsset.

The following sections describe how you can use color grading and OpenColorIO with your nDisplay setup.

## Color Grading

The overall behavior of the color grading settings is identical to [Post Process Volume](color-grading-and-the-filmic-tonemapper-in-unreal-engine.md), with additional options provided for more specific control between nDisplay viewports and cluster nodes. For more information on the settings exposed in nDisplay, see [nDisplay Root Actor Reference](ndisplay-root-actor-reference-for-unreal-engine.md).

Color grading is additive: when multiple color grading settings are enabled, they are applied in order like a stack. For example, if one color grading setting applies red, and another applies blue, the resulting color will be purple, a mix of the two.

The following sections describe the behavior of color grading when it's applied to different parts of the nDisplay cluster.

### Viewports

Color grading is applied to a viewport in the following order if they're enabled:

1. Post Process Volume
2. nDisplay Root Actor's Entire Cluster Color Grading
3. nDisplay Root Actor's Per-Viewport Color Grading

When color grading is enabled for the entire cluster on the nDisplay Root Actor, the settings will be applied consistently to every viewport and inner frustum. The example below shows a before and after: the nDisplay cluster with color grading disabled, and the nDisplay cluster with a blue color applied.

![Enable color grading for the entire cluster](https://dev.epicgames.com/community/api/documentation/image/99d40113-5443-4345-b554-5bd65806b6f0)

![Enitire Cluster Color Grading Disabled](https://dev.epicgames.com/community/api/documentation/image/0b0e2d52-cfaa-4255-937e-06bf076e159b)

_Enitire Cluster Color Grading Disabled_

![Entire Cluster Color Grading Enabled](https://dev.epicgames.com/community/api/documentation/image/831d721f-9ba2-425e-81ca-a6d20f7e247f)

_Entire Cluster Color Grading Enabled_

You can also apply color grading to specific viewports in the nDisplay cluster. This is useful for when content appears to have different colors across different models and brands of displays.

In the example below, a separate color grading is only applied to the viewport rendered on the ceiling panel. The resulting color is purple because color grading is additive. The red color applied to the viewport is mixed with the blue color applied to the entire cluster.

![Enable color grading on a per-viewport basis](https://dev.epicgames.com/community/api/documentation/image/618a9cb3-613b-43c2-9e75-6b7970ff30b2)

![image alt text](https://dev.epicgames.com/community/api/documentation/image/feea64be-17f6-4893-9e5f-8549a5d0702f)

You can choose to not include the color grading settings from the entire cluster on a per-viewport scope as well. In the example below, the **Include Entire Cluster Color Grading** is unchecked for the ceiling viewport. The color of the ceiling panel turns red, because it still applies the Per-Viewport Color Grading even when the Entire Cluster Color Grading is not included.

![Disabling Entire Cluster Color Grading for one viewport](https://dev.epicgames.com/community/api/documentation/image/443ca907-5244-4685-83b0-1e7988687239)

![image alt text](https://dev.epicgames.com/community/api/documentation/image/6d274b93-33b8-4246-b49a-f5a0dccd20f4)

### Inner Frustum

Color grading is applied to the inner frustum in the following order if they're enabled:

1. Post Process Volume
2. nDisplay Root Actor's Entire Cluster Color Grading
3. ICVFX Camera Component's All Nodes Color Grading
4. ICVFX Camera Component's Per-Node Color Grading

> [!NOTE]
> The nDisplay Root Actor's Per-Viewport Color Grading settings will only be applied to the outer frustum. It will not affect the inner frustum.

When color grading is enabled for All Nodes on the ICVFX Camera Component, the settings will be applied to the inner frustum consistently across all cluster nodes and viewports.

![Enabling inner frustum color grading for all nodes](https://dev.epicgames.com/community/api/documentation/image/592ee147-54dd-4e60-ab07-e44876dd50e6)

![image alt text](https://dev.epicgames.com/community/api/documentation/image/bd30b2a8-415e-42d5-bcad-6ab5f7d9da1f)

You can also apply color grading to specific cluster nodes in the nDisplay cluster. This is useful for when content appears to have different colors across different models and brands of displays.

> [!NOTE]
> The finest granularity of control for the inner frustum in the nDisplay cluster is per-node. This is because the inner frustum can be shared across multiple viewports when mGPU is enabled.

In the example below, a separate color grading is applied to the cluster node containing the ceiling panels. When the inner frustum moves from the back panel to the ceiling, you can see the change in color on the inner frustum.

![Enabling per-node inner frustum color grading](https://dev.epicgames.com/community/api/documentation/image/1e58b82d-ed44-4a48-b711-ad055d06766e)

![image alt text](https://dev.epicgames.com/community/api/documentation/image/386b24b0-1be2-44c7-a231-59a276d22135)

## OpenColorIO (OCIO)

The overall behavior of the OCIO settings for nDisplay is identical to [OCIO](working-with-media/managing-color/OpenColorIO) for the Editor, with additional options provided for more specific control between nDisplay viewports and cluster nodes. For more information on the settings exposed in nDisplay, see [nDisplay Root Actor Reference](ndisplay-root-actor-reference-for-unreal-engine.md).

Unlike color grading, OCIO settings are not additive. Typically, you will set a base OCIO profile for all viewports and the inner frustum, but can override these settings per-viewport or per-node. The OCIO profile you set for nDisplay renders will also override the OCIO profile set for the Editor.

A general OpenColorIO config is provided in the OpenColorIO Plugin's content as a starting point for using OCIO in your project. This config should be useful for most combinations of cameras and panels, but you may need to modify it for your project's needs. For in-camera VFX scenarios, you'll typically want a different **Destination Color Space** value for each combination of camera and panel that you use in your set up.

The example below shows an nDisplay cluster before applying an OCIO config to the entire cluster and the nDisplay cluster after applying the config.

![Viewport OCIO Disabled](https://dev.epicgames.com/community/api/documentation/image/0660fb8d-5abf-4893-b8c8-913d0b1c4459)

_Viewport OCIO Disabled_

![Viewport OCIO Enabled](https://dev.epicgames.com/community/api/documentation/image/f4640de9-1ace-47cc-b94d-337ac60d647a)

_Viewport OCIO Enabled_

Similar to the functionality for Color Grading, you can apply an OCIO configuration per viewport on the nDisplay Root Actor, in addition to the entire cluster. You can also apply an OCIO configuration on the inner frustum for all, or a subset of all, cluster nodes on the ICVFX Camera Component.

> [!TIP]
> Ensure that the same viewport or node is not included in multiple OCIO overrides, since only one OCIO profile can be applied. If you do have multiple overrides connected to a viewport or node, the OCIO profile from the last override listed will be the one that is applied.
