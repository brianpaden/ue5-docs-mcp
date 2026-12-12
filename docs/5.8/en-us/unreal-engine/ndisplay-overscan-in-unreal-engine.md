# nDisplay Overscan

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/ndisplay-overscan-in-unreal-engine

> Application Version: 5.8

Achieve pixel perfect render continuity across multiple render nodes when cluster rendering with nDisplay and with post effects enabled. By overscanning in configurable direction(s), and then cropping out the extra rendered pixels with an exposed amount, users can decide on a (visual accuracy vs performance) ratio that works best for their project.

Visually impactful effects such as bloom, ambient occlusion or motion blur can now be enabled to some extent when range is kept relatively small in most nDisplay projects - at some configurable performance cost.

## Limitations

* Auto-exposure should remain disabled as overscan cannot fix this.
* This technique works well when the range of the post effect doesn't exceed the set overscan percentage. It is designed to help reduce or minimise visual discrepancy since the percentage is arbitrary.
* This implementation works with all projection policies.

## Supported Rendering Features

| Feature | nDisplay Compatibility | Solution | Notes\* | Visual Impact | Accumulation Buffer | In-Camera VFX Compatible |
| --- | --- | --- | --- | --- | --- | --- |
| Rendering / Post Effects |  |  |  |  |  |  |
| [Bloom](https://dev.epicgames.com/documentation/unreal-engine/bloom-in-unreal-engine?application_version=5.8) | Yes\* | Overscan | Keep radius small | High | No | Yes |
| [Lens Flare](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8) | No | Avoid |  | High | No | Yes |
| [Auto Exposure (Eye Adaptation)](https://dev.epicgames.com/documentation/unreal-engine/auto-exposure-in-unreal-engine?application_version=5.8) | No | Avoid | Will separate type of logic. | High | Yes | Yes |
| [Motion Blur](https://dev.epicgames.com/documentation/unreal-engine/content-examples-sample-project-for-unreal-engine?application_version=5.8) | Yes\* | Overscan |  | Medium | No | Yes but not working well for cinematography. |
| [Depth of Field (DoF)](https://dev.epicgames.com/documentation/unreal-engine/depth-of-field-in-unreal-engine?application_version=5.8) | No | Avoid |  |  |  |  |
| [Screen Space Ambient Occlusion (SSAO)](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8#ambientocclusion) | Yes\* | Overscan | Keep radius small | Medium | No | Yes |
| [Temporal Anti Aliasing (TAA)](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8) | Yes\* | Overscan |  | Low | Yes | Yes |
| [Screen Space Reflections (SSR)](https://dev.epicgames.com/documentation/404) | No | Avoid |  | High | Yes | Yes |
| [Screen Space Global Illumination (SSGI)](https://dev.epicgames.com/documentation/404) | No | Avoid |  | High | Yes | Yes |
| [Vignetting](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8) | Yes\* | N/A |  | Medium | No | Yes |
| [Scene Fringe (Chromatic Aberrations)](https://dev.epicgames.com/documentation/unreal-engine/post-process-effects-in-unreal-engine?application_version=5.8) | Yes\* | Avoid | Keep radius small | Low | No | Yes |
| [Raytracing (Denoiser)](https://dev.epicgames.com/documentation/404) | No |  |  | Low | No | Should work but noise is non-deterministic. |
| Rendering / Other |  |  |  |  |  |  |
| [Planar Reflections](https://dev.epicgames.com/documentation/404) | Yes\* | N/A | Users can customize the FOV setting. | High | No | Yes |
| [Sky Atmosphere](https://dev.epicgames.com/documentation/404) | Yes | N/A | Fixed | High | No | Yes |
| [Material (shader) time based animations](https://dev.epicgames.com/documentation/unreal-engine/constant-material-expressions-in-unreal-engine?application_version=5.8#time) | Yes |  |  |  | Sometimes |  |
| [Shadows](https://dev.epicgames.com/documentation/404) | Yes |  |  |  | No |  |
| [Culling](https://dev.epicgames.com/documentation/unreal-engine/visibility-and-occlusion-culling-in-unreal-engine?application_version=5.8) | Yes |  |  |  | No |  |
| [UMG - 2D](https://dev.epicgames.com/documentation/unreal-engine/umg-editor-reference-for-unreal-engine?application_version=5.8) | No |  |  |  | No |  |
| Gameplay |  |  |  |  |  |  |
| [Sequencer](https://dev.epicgames.com/documentation/unreal-engine/real-time-compositing-with-sequencer-in-unreal-engine?application_version=5.8) | Yes | N/A | N/A | High | No | Yes |
| [Blueprints](https://dev.epicgames.com/documentation/unreal-engine/blueprints-visual-scripting-in-unreal-engine?application_version=5.8) | Yes/No | Avoid randoms | Works if using seeded randoms. There is also the BeginPlay issue not running when BP is reconstructed. | High | Sometimes | Yes |
| [Physics (Chaos solver) IKRigid bodiesCloth](https://dev.epicgames.com/documentation/unreal-engine/clothing-tool-in-unreal-engine?application_version=5.8) | Yes | Yes |  | High | No | Yes |
| [Particle System Cascade / Niagara](https://dev.epicgames.com/documentation/unreal-engine/creating-visual-effects-in-niagara-for-unreal-engine?application_version=5.8) | Yes | N/A | Deterministic setting must be set to ON for emitters. | High | Sometimes | Yes |
| Media / Playback |  |  |  |  |  |  |
| [Video / Image sequence](https://dev.epicgames.com/documentation/unreal-engine/media-framework-in-unreal-engine?application_version=5.8) | N/A | N/A | Video engine currently not frame accurate. | High | No |  |
| [Video I/O, BM, Aja](https://dev.epicgames.com/documentation/unreal-engine/professional-video-io-in-unreal-engine?application_version=5.8) | N/A | N/A | N/A | High | No |  |
| [NDI/SMPTE 2110](https://dev.epicgames.com/documentation/unreal-engine/media-framework-overview-for-unreal-engine?application_version=5.8#streammediasource) | N/A | N/A | Need to test for frame accuracy. | High | No |  |

\* The feature functions within limits. For example, Bloom functions for small/medium bloom radiuses as opposed to large blooms which would not make sense or function well in terms of the performance - visual ratio. Refer to the Notes for further details for individual features.
