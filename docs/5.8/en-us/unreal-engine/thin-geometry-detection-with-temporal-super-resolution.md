# Thin Geometry Detection with Temporal Super Resolution

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/thin-geometry-detection-with-temporal-super-resolution

> Application Version: 5.8

A detection system that deals with sub-pixel geometry to improve image stability.

Temporal Super Resolution (TSR) tries to balance ghosting and flickering when shading changes between frames. While effective for most surfaces, the rejection is overly aggressive on sub-pixel geometry — thin structures like Nanite foliage, hair, and fine mesh edges that only partially cover a pixel. The result is flickering.

This happens because the partially-covered pixel’s color oscillates between foreground and background as the jitter pattern shifts. Neighbor clamping rejects the history each frame rather than allowing it to converge when the current frame’s bounding box is totally different from the history. The flickering also becomes patchy when it fails since TSR also uses a cascading chain of manual 3x3 convolution operators.

**Thin Geometry Detection** is meant to deal with sub-pixel geometry “boiling” artifacts. It approaches this problem by identifying regions that contain depth-varying sub-pixel geometry. When found, it selectively relaxes the history rejection based on lighting and translucency overlay, thus preserving sharp and stable response.

Thin geometry detection identifies sub-pixel geometry (left, `r.tsr.visualize 15`) and relaxes history rejection, preserving sharp, stable detail (middle) versus baseline TSR (right). Red indicates edge line segments.

![Image](https://dev.epicgames.com/community/api/documentation/image/53d6face-0069-4993-aeff-62ed6e44cc10)

_Red = depth-edge pixels without coverage history; Green = cluster regions with partial coverage (relaxation applied); Yellow = cluster regions without relaxation._

Thin geometry detection primarily focuses on improving quality for projects using Nanite foliage and scenes with high-contrast silhouette edges with relatively stable lighting conditions. Dithered hair card rendering also benefits from this.

[Video: V_sZwDvF](https://dev.epicgames.com/community/api/cms/videos/V_sZwDvF/embed.html)

Thin geometry detection is automatically enabled when Nanite foliage is turned on. Alternatively, you can use the console command `r.TSR.ThinGeometryDetection 1` to manually set it.

The solution details below can help you create cleaner, more stable content with significantly reduced flickering across different platforms supporting TSR. The pipeline below demonstrates how this works.

![Image](https://dev.epicgames.com/community/api/documentation/image/9d2f5ec9-d8aa-4a43-b6aa-393d5a69a99b)

_Overview of how the thin geometry detection works._

The detection algorithm estimates a coverage map for thin geometry clusters and detects geometry edge and high contrast intensity lines separately. Both produce a per-pixel relaxation weight that loosens the neighbor clamping bounds in the reject shading pass. To deal with any over-relaxation, several controls through the `bHasPixelAnimation` and Temporal Responsiveness node can be used. Thin geometry detection handles the after-DoF translucency automatically.

## Coverage Map Estimation

The coverage map is derived from depth and GBuffer shading model ID based on `r.TSR.ThinGeometryDetection.Coverage.ShadingRange` setting that controls which shading models are eligible for thin geometry detection, and classifies each pixel as sub-pixel geometry cluster or general lit geometry, and is used for weight computation.

The image below shows how it affects the final weights under different settings.

![Image](https://dev.epicgames.com/community/api/documentation/image/9aff1445-a2e0-4d8b-82d6-2856be798e61)

The **varying-range** mode is the default. It applies stronger relaxation to foliage while using lighter relaxation for other materials. This mode only supports contrast line detection. Foliage only (or Foliage + hair) mode is more performant and a preferable configuration if high contrast artifacts are not severe.

The coverage map tracks how often each pixel is covered by thin geometry across frames, using a temporal moving average that converges to the true sub-pixel coverage ratio. A statistical test validates whether the scene has changed at each pixel. If coverage history no longer matches the current frame, it resets to prevent ghosting from stale relaxation, giving each pixel a stable coverage estimate that adapts quickly to scene changes but remains smooth during normal rendering.

## Relaxation Weight Computation

![Image](https://dev.epicgames.com/community/api/documentation/image/37b871cc-0722-485a-a0b2-da6e0fb290f7)

The relaxation weight is derived from the accumulated coverage map where partial coverage receives more relaxation than full or zero coverage. Since sub-pixel geometry like Nanite foliage has local correlations and reject shading heuristics uses convolutions, a gated spatial diffusion process is conservatively applied to suppress flickering of cluster regions rather than a pixel.

The max relaxation weight each sub-pixel coverage contributes is set by `r.TSR.ThinGeometryDetection.Coverage.MaxRelaxationWeight` (default 0.037).

![Image](https://dev.epicgames.com/community/api/documentation/image/9fdd2ef2-5ab6-4f4b-92d9-f198b3388bcd)

_Temporal Stability with Thin Geometry Detection on Foliage._

> [!NOTE]
> Because of the max relaxation weight, when there are both sub-pixel geometries and highly dynamic changing lighting and shadows, the relaxation would prefer higher stability.

## Edge and Line Detection

The spatial weight diffusion works well for sub-pixel geometry clusters. However, with 3D applications, such as those for games, are regular repeating structures — windows, railings, fences, and rooftops — that the diffusion alone doesn’t detect reliably.

The Temporal Analysis heuristic operates globally and has no knowledge of whether flickering originates from geometry or shading, so it can’t adapt its behavior to the source. This is addressed by running a dedicated geometry edge and contrast line detection. This improves stability on its own and lets the Temporal Analysis anti-flickering heuristic further resolve geometry aliasing without introducing ghosting on flat shading regions.

|   |   |
| --- | --- |
| 1. No Anti-Aliasing ![Image](https://dev.epicgames.com/community/api/documentation/image/086f8840-dfea-4d19-9c3f-251643cef2b8) | 2. Plus Shading Anti-Aliasing ![Image](https://dev.epicgames.com/community/api/documentation/image/e1244d91-8bb4-4610-b01f-eea8a55dee35) |
| 3. Plus Weight Diffusion ![Image](https://dev.epicgames.com/community/api/documentation/image/e26d25db-9cba-4dd2-8089-adea86df75c6) | 4. Plus Edge and Line Detection ![Image](https://dev.epicgames.com/community/api/documentation/image/602b1844-d862-4abb-8640-87fc625bf8ba) |

Edges and lines share the same detection kernels but with different error thresholds: depth error for edges, and luma contrasts for lines. Neighboring pixels along the detected edge direction are then checked for consistency to confirm the edge is spatially coherent rather than noise. This supports both axis-aligned and diagonal edges.

The weight from edge detection is consumed per frame to deal with direct shading noise and provide hints to the shading anti-aliasing logic for relaxation. High contrast thin lines flicker in and out across frames (for example, specular aliasing). The edge detection is not enough to resolve it. To handle this, the detection result is accumulated using stochastic OR. Namely, once a line is detected, the flag persists with a random per-pixel decay. The decay rate is slower inside thin geometry regions so that real detections persist longer, while isolated false positives clear more quickly.

![Image](https://dev.epicgames.com/community/api/documentation/image/cb47bb73-18c4-46c4-9b2a-e6ef137fe166)

_Contrast line detection improves specular aliasing. (No line detection versus detection with r.TSR.ThinGeometryDetection.Coverage.MinKeepLineContrast 0.1, 50% DynamicRes)._

## Handling Over-Relaxation

Relaxing history rejection creates a risk of over-relaxation when other rendering features overlay thin-geometry regions. Apart from the benefit of Parallax disocclusion heuristics that prevents ghosting of disocclusion, two cases require special handling: those with after-DoF translucency, and those before-DoF translucency.

### After-DoF Translucency

Translucent effects rendered after depth of field (such as, particles, fog, and volumetrics) composite on top of the scene color that TSR operates on. When translucency dominates the pixel color, relaxing the history rejection is troublesome – the relaxation was intended for the opaque thin geometry underneath, not the translucent overlay. It could cause smearing to occur.

|   |   |
| --- | --- |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/e27285d4-2952-43b1-a2cb-f6b86cc097db) | ![Image](https://dev.epicgames.com/community/api/documentation/image/8a78eac1-a26c-4e0b-9e5c-c923384280d9) |
| *Rooftop Smoke After-DoF Translucency* | *No relaxation for smoke covered region with r.TSR.Visualize 15.* |

The `WeightRelaxation` pass addresses this by computing the ratio of translucent contribution to total pixel luminance. When this ratio exceeds a threshold (`r.TSR.ThinGeometryDetection.RejectTranslucency`, default 0.6), the relaxation weight is attenuated toward zero.

For transient translucency (such as a muzzle flash), the pass writes a translucency bit into the coverage texture. On the next frame, the `DetectThinGeometry` pass reads this bit and zeroes out the relaxation weight entirely, preventing a single-frame burst of translucency from causing a ghosting streak.

|   |   |
| --- | --- |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/87ef7bd2-1c3a-46f0-a402-54f41845a498) | ![Image](https://dev.epicgames.com/community/api/documentation/image/38a277b8-b8ce-4960-945d-da5ec9c104d8) |
| *Muzzle flash with transient translucency lagging artifact.* | *With translucency rejection.* |

### Before-DoF Translucency

Translucent objects rendered before depth of field (such as glass and VFX) write into the scene color before TSR processes it. These are not visible in the separate translucency texture, so the luminance-ratio approach cannot detect them.

![Image](https://dev.epicgames.com/community/api/documentation/image/05dcf7d6-a938-4b5f-a719-e89ac7e5a0bd)

For these cases, the Temporal Responsiveness material node can be used to mark pixels that should use strict history rejection regardless of thin geometry detection. The node can be enabled with `r.Velocity.TemporalResponsiveness.Supported 1`. It requires the platform support for uint64 image atomics.

With this node, we can get both stable nanite foliages and better temporal responsiveness.

|   |   |
| --- | --- |
| ![Thin Geometry Detection Off](https://dev.epicgames.com/community/api/documentation/image/2924c109-593d-4362-81f9-280bbb1ce28d) | ![Thin Geometry Detection On](https://dev.epicgames.com/community/api/documentation/image/43fb6c53-51f6-4135-9ec3-fdf07badc559) |

![Image](https://dev.epicgames.com/community/api/documentation/image/19bbf462-dac3-4f7b-9e55-d7ab6a909adf)

_Thin Geometry Detection with BeforeDoF Translucency setting medium Temporal Responsiveness. We get both stable Nanite foliage and better temporal responsiveness._

For translucent regions where the depth and velocity are clipped away (such as translucent hair cards supporting partially blurred DOF) can possibly cause ghosting in regular gameplay. This node can also be used to combat the ghosting by:  enabling the clipped depth pass with `r.Velocity.OutputTranslucentClippedDepth.Supported 1`, and setting it conditionally based on an **Opacity Mask Clip Value** as shown in the material graph below.

![Image](https://dev.epicgames.com/community/api/documentation/image/f73c4750-c4af-42b0-9dab-350a37907f6e)

This node then adds another translucency pass to write the temporal responsiveness bit for translucency material with opacity lower than the Opacity Mask Clip Value.

## Performance

Thin geometry detection is not free. It adds compute passes to the TSR pipeline: coverage measurement from the GBuffer, the main detection and edge analysis pass, and the weight relaxation pass. The before-DoF translucency handling introduces a significant performance impact. When translucency needs to write depth or the responsiveness, TSR's async compute overlap with the GPU timeline is constrained. It cannot begin until after translucency completes.

To mitigate the performance impact for 60 frames per second (fps) on platforms support async compute, you can use **early translucency velocity** (`r.Translucency.EarlyVelocityPass`) to allow the translucency velocity pass to run well before the main translucency rendering, decoupling TSR’s scheduling dependency.

Below are the pass location options available:

- `0` is disabled. Velocity renders in the standard translucency block.
- `1` is after deferred lighting, with maximum TSR async overlap.
- `2` is after volumetric cloud reconstruction, avoiding TSR and cloud bandwidth contention. (Default)
- `3` is at the beginning of translucency. This is best if translucency occupancy is low but has high rendering cost. When the present single layer water depth prepass does not write velocity, the early velocity location 1 and 2 will fallback to run at the beginning of translucency (3)

![Image](https://dev.epicgames.com/community/api/documentation/image/650992c8-1201-4520-8664-fdb2279eb388)

## Console Variables

| Console Variable | Description | Default Value |
| --- | --- | --- |
| `r.TSR.ThinGeometryDetection` | Define if we should perform another pass to detect thin geometries (sub-pixel in frame buffer) either due to sampling algorithm before TSR or the geometry being too thin (Default = 0). When enabled thin geometry pixels will relax history rejection based on the types. Edge line: single pixel line over non foliage (Red in `r.TSR.Visualize 15`) Cluster hole region: foliage pixels with partial coverage against background material (Green) Other: no history relaxation (Yellow). > [!NOTE] > When Nanite Foliage is enabled in the Project Settings, this option is enabled by default, and a value < 0 must be used to disable it. | 0 |
| `r.TSR.ThinGeometryDetection.AntiFlickering` | Thin geometry detection can sometimes fail. Whether the anti-flickering logic considers the thin geometry detection pass. | 1 |
| `r.TSR.ThinGeometryDetection.Coverage. MaxRelaxationWeight` | The max history clamping box relaxation weight due to thin geometry detection (0 to 1) | 0.037 |
| `r.TSR.ThinGeometryDetection.Coverage. MinKeepLineContrast` | The minimum luminance contrast needed to keep a detected intensity line after normalization | 0.3 |
| `r.TSR.ThinGeometryDetection. Coverage.ShadingRange` | The shading model range regarded as thin geometry and accumulate the coverage. 0: Two-sided foliage only. 1: Two-sided foliage and hair. 2: All shading models except unlit. 3: All shading models except unlit participate in coverage. Foliage gets full relaxation dilation. Regular materials get lightweight edge-only relaxation (no dilation). Requires `r.TSR.ShadingRejection.Flickering 1` or `r.TSR.ThinGeometryDetection.Coverage.MinKeepLineContrast` > 0. Otherwise falls back to 0 (foliage only). (Default) | 3 |
| `r.TSR.ThinGeometryDetection.ErrorMultiplier` | Scales the depth-based edge detection threshold. Higher values require larger depth discontinuities to classify as thin geometry edges. Reduce for more sensitive detection at higher upscale ratios | 200 |
| `r.TSR.ThinGeometryDetection. HighContrastLineFadeRate` | How quickly reprojected high contrast line markers fade out outside validated thin geometry regions. 0=never, 1=instant. | 0.1 |
| `r.TSR.ThinGeometryDetection. HighContrastLineFadeRateInsideRegion` | How quickly reprojected high contrast line markers fade out inside validated thin geometry regions. 0=never, 1=instant. | 0.03 |
| `r.TSR.ThinGeometryDetection. HighContrastLineWeight` | Relaxation weight applied to detected high contrast lines when no cluster-based relaxation is active. | 0.6 |
| `r.TSR.ThinGeometryDetection.RejectTranslucency` | Translucency ratio threshold above which all thin geometry detection is rejected for a pixel in the next frame (0 to disable). | 0.6 |
| `r.TSR.ThinGeometryDetection.WeightRelaxation` | Adaptively trim the history relaxation to avoid ghosting. | 1 |

## Known Constraints

Thin geometry detection relies on depth discontinuities and coverage variation within a local neighborhood. It does not cover all thin-geometry scenarios:

- **Normal-map detail on flat surfaces.** Moiré from sub-pixel detail encoded in normal maps produces no depth or coverage signal because the surface is geometrically flat, so there is nothing for the detector to latch onto.
- **Spatially uniform coverage loss.** When all pixels in the local neighborhood lose coverage under the same jitter offset, there is no local contrast to distinguish thin geometry from a scene change. This can happen with dense parallel lines whose spacing causes an entire patch to go dark or white at once.

As a content guideline, avoid geometry with dense, uniformly sub-pixel parallel lines. Slight variation in angle, curvature, or spacing ensures that at least some pixels in the neighborhood retain partial coverage, giving the detection a signal to work with.

When neither detection nor content adjustment is viable, shading rejection temporal analysis (`r.TSR.ShadingRejection.Flickering`) can reduce the flickering in the shading domain as a last resort.

|   |   |
| --- | --- |
| ![Thin Geometry Detection: On](https://dev.epicgames.com/community/api/documentation/image/c857ba73-dc68-4eb5-bfba-e3f1b6c9710c) | ![Thin Geometry + Temporal Analysis](https://dev.epicgames.com/community/api/documentation/image/5f09e7ca-54f9-48be-8d17-ad273e6c1828) |
