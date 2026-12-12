# Reflections Captures

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/reflections-captures-in-unreal-engine

> Application Version: 5.8

**Reflection Capture** Actors are probes that can be placed around the world to capture a static image of the area they cover. This reflection method reprojects the captured cubemap onto surrounding reflective materials. It is a low-cost method of reflections with no runtime performance cost.

```json
{
  "type": "callout",
  "callout_type": "note",
  "blocks": [
    {
      "type": "paragraph",
      "content": "Reflection Captures only contribute when Lumen isn't providing your project's indirect lighting. When Lumen Global Illumination is enabled, which is the default for new projects, Lumen provides all indirect specular lighting and Reflection Captures aren't used. They still matter for projects that use static lighting, and when scalability settings turn Lumen off.",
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

## Reflection Capture Shapes

There are currently two reflection capture shapes: sphere and box. The shape is very important because it controls what part of the level is captured into the cubemap, what shape the level is reprojected onto in reflections, and which part of the level can receive reflections from that cubemap (area of influence).

### Sphere shape

The sphere shape is currently the most useful. It never matches the shape of the geometry being reflected but has no discontinuities or corners, therefore, the error is uniform.

![Sphere Shape](https://dev.epicgames.com/community/api/documentation/image/2658210d-7c1e-4366-9f90-e01d019e250c)

The sphere shape has an orange influence radius that controls which pixels can be affected by that cubemap, and the sphere that the level will be reprojected onto.

Smaller captures will override larger ones, so you can provide refinement by placing smaller captures around the level.

### Box shape

The box shape is very limited in usefulness and generally only works for hallways or rectangular rooms. The reason is that only pixels inside the box can see the reflection, and at the same time all geometry inside the box is projected onto the box shape, creating significant artifacts in many cases.

![Box Shape](https://dev.epicgames.com/community/api/documentation/image/662e7bed-31a7-4a26-a3a3-db4b69e77999)

The box has an orange preview for the projection shape when selected. It only captures the level within **Box Transition Distance** outside this box. The influence of this capture fades in over the transition distance as well, inside the box.

## Reflection Capture Properties

Sphere and Box Reflection Captures share most of their settings, which are in the **Reflection Capture** category of the **Details** panel. These settings choose where the reflection comes from and how strongly it's applied.

| Property | Description |
| --- | --- |
| **Reflection Source Type** | Where the capture gets its reflection from. **Captured Scene** captures the level around the capture, and **Specified Cubemap** uses the cubemap set in **Cubemap**. |
| **Cubemap** | The cubemap to use when **Reflection Source Type** is set to **Specified Cubemap**. |
| **Source Cubemap Angle** | Rotates the specified cubemap, in degrees. |
| **Brightness** | Scales the intensity of the captured reflection. |
| **Influence Radius** | Sphere captures only. The radius of the area that can receive reflections from this capture. |
| **Box Transition Distance** | Box captures only. The distance over which the capture's influence fades in, inside the box. The capture also includes the level within this distance outside the box. |
| **Runtime Skylight Scale** | For runtime captures, how much sky light to add where the sky isn't otherwise visible, so that pitch-black areas still get some light. |
| **Capture Offset** | A world space offset applied to the capture position before capturing. This is in the category's advanced section. |

### Runtime Capture

Runtime captures render their cubemap while the game runs, instead of being built in the editor, so they can reflect changes to the level. A capture only renders when its **Runtime Capture** setting matches the `r.ReflectionCapture.Runtime` console variable: `0` (the default) renders only baked captures, and `1` renders only runtime captures. The **Details** panel shows a warning when a capture won't render in the current mode.

| Property | Description |
| --- | --- |
| **Runtime Capture** | Whether this capture is generated at runtime instead of being built in the editor. |
| **Post Process Material** | A post process material applied to the runtime capture. The material must use the **Scene Color Before Bloom** blendable location. |
| **Max View Distance** | When greater than 0, the maximum render distance for the runtime capture. Use it to cull distant objects when the capture is in an enclosed area like a hallway or room. |
| **Finite Far Plane** | Requires **Max View Distance** to be greater than 0. Renders the capture with a finite far clipping plane, which excludes distant geometry such as a translucent sky from the cubemap. |

## Setting Up a Level to use the Reflection Environment

The first step toward having good reflections is setting up diffuse lighting including indirect lighting
through the use of lightmaps. The [Lightmass](https://dev.epicgames.com/documentation/unreal-engine/global-illumination-in-unreal-engine?application_version=5.8#precomputed-global-illumination) page contains more info on how to accomplish this if you are unfamiliar with using it. Common errors preventing Lightmass indirect lighting from working after a build include but are not limited to the following:

- A shadow casting skybox.
- Lack of a **LightmassImportanceVolume**.
- Missing or incorrectly setup lightmap UVs.
- Having **Force No Precomputed Lighting** enabled in the **World Settings** (**Window > World Settings**).

Since the level's diffuse color is what will be reflected through the Reflection Environment you will need to do the following for the best results.

- Ensure significant contrast between directly lit and shadowed areas.
- Remember that the bright diffuse lit areas are what will show up clearly in reflections.
- Darker shadowed areas are where the reflections will be most visible.
- Use the Lit viewmode together with the Specular show flag disabled to see the level as the reflection captures see it.

It is also extremely important to set up your level's Materials to work well with the Reflection Environment by keeping the following in mind.

- A flat, mirror surface will reveal the inaccuracies of combining cubemaps projected onto simple shapes.
- Curvy geometry or rough surfaces can both obscure these artifacts and provide convincing results.
- It is important to use detailed Normal maps and specify some degree of roughness on materials that will be used in flat areas as this will help them better show off reflections.

|   |   |   |
| --- | --- | --- |
| ![Curvy and Sharp](https://dev.epicgames.com/community/api/documentation/image/32425c7e-7117-4b25-a6aa-7bc6d378012e) | ![Flat and Rough](https://dev.epicgames.com/community/api/documentation/image/13805334-c333-4391-8263-72bf1ccdc2b6) | ![Flat and Sharp](https://dev.epicgames.com/community/api/documentation/image/f46ecd6c-e0c0-427a-bc67-1e0957eeafcd) |
| Smooth surface but curvy geometry: Good quality reflections | Rough surface but flat geometry: Good quality reflections | Smooth surface AND flat geometry: Evident that reflections do not match up |

Place reflection captures in the areas that you want to have reflections. Try to place the sphere captures such that the part of the level you want to reflect is contained just inside their radius since the level will be reprojected onto that sphere shape. Try to avoid placing captures too close to any level geometry, as that nearby geometry will dominate and block important details behind it.

## Glossy Indirect Specular

In technical terms, the Reflection Environment provides indirect specular. We get direct specular through analytical lights, but that only provides reflections in a few bright directions. We also get specular from the sky through a Sky Light, but that does not provide local reflections since the Sky Light cubemap is infinitely far away. Indirect specular allows all parts of the level to reflect on all other parts, which is especially important for materials like metal which have no diffuse response.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104657,
  "caption_left": "Diffuse Only",
  "image_right_id": 27104658,
  "caption_right": "Reflection Only",
  "image_left": {
    "id": 27104657,
    "file_name": "06-capt-refl-diffuse-only.png",
    "file_size": 251131,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.090+00:00",
    "height": 355,
    "width": 585,
    "storage_key": "6d38b492-db90-4b3e-be18-b29fa3bbfa32",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104658,
    "file_name": "07-capt-refl-reflection-only.png",
    "file_size": 228285,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.159+00:00",
    "height": 355,
    "width": 585,
    "storage_key": "f5526f3a-ee9d-42fd-b7b9-81da64ebc147",
    "context": "documentation"
  },
  "image_left_storage_key": "6d38b492-db90-4b3e-be18-b29fa3bbfa32",
  "image_right_storage_key": "f5526f3a-ee9d-42fd-b7b9-81da64ebc147",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

**Full lighting**

![Full Scene](https://dev.epicgames.com/community/api/documentation/image/5df7d925-72ed-4cee-994d-13a5fc049487)

```json
{
  "type": "include",
  "excerpt_id": 2985,
  "excerpt_assignment_id": 4473,
  "blocks": [
    {
      "type": "paragraph",
      "content": "The Reflection Environment works by capturing the static level at many points and reprojecting it onto simple shapes like spheres in reflections. Artists choose the capture points by placing <strong>Reflection Capture</strong> Actors. Reflections update in real time during editing to aid in placement but are static at runtime.\nProjecting the captured level onto simple shapes gives approximate parallax for the reflection. Each pixel blends between multiple cubemaps to get the final result.  Smaller ReflectionCapture Actors override larger ones, so you can refine reflection parallax accuracy in areas as needed.  For example, you might place a capture at the center of a room and then refine the reflection by placing smaller captures at the corners of the room.",
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "xNag",
  "settings": {
    "is_hidden": false
  }
}
```

Materials with varying glossiness are supported by generating blurry mipmaps from the captured cubemaps.

![Varying Glossiness](https://dev.epicgames.com/community/api/documentation/image/c2348274-b8c3-477c-b00d-c236e339549f)

However, just using the cubemap reflections on a very rough surface results in an overly bright reflection that has significant leaking due to lack of local occlusion. This is solved by reusing the lightmap data generated by Lightmass. The cubemap reflection is mixed together with the lightmap indirect specular based on how rough the material is. A very rough material (fully diffuse) will converge on the lightmap result.
This mixing is essentially combining the high detail part of one set of lighting data (cubemaps) with the low-frequency part of another set of lighting data (lightmaps).

For this to work correctly, though, only indirect lighting can be in the lightmap. This means that only the indirect lighting from Stationary lights can improve the quality of reflections on rough surfaces. **Static light types should not be used together with the Reflection Environment as they will put direct lighting in the lightmap.** Note that this mixing with the lightmap also means that the map must have meaningful indirect diffuse lighting and that lighting must already be built to see results.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104659,
  "caption_left": "Reflections on a rough surface with no shadowing",
  "image_right_id": 27104660,
  "caption_right": "Rough with Shadowing",
  "image_left": {
    "id": 27104659,
    "file_name": "10-capt-refl-rough-with-no-shadow.png",
    "file_size": 269089,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.215+00:00",
    "height": 448,
    "width": 585,
    "storage_key": "3914b1c8-23b7-488e-8faa-3a10416a6cae",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104660,
    "file_name": "11-capt-refl-rough-with-shadow.png",
    "file_size": 220798,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.266+00:00",
    "height": 446,
    "width": 585,
    "storage_key": "b7d2e33a-0b75-4371-97a1-b106cd739280",
    "context": "documentation"
  },
  "image_left_storage_key": "3914b1c8-23b7-488e-8faa-3a10416a6cae",
  "image_right_storage_key": "b7d2e33a-0b75-4371-97a1-b106cd739280",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

## Reflection Capture Lightmap Mixing

When you use Reflection Capture Actors, UE mixes the indirect Specular from the Reflection Capture with the indirect Diffuse lighting from lightmaps. This helps to reduce leaking since the reflection cubemap was only captured at one point in space, but the lightmaps were computed on all the receiver surfaces and contain local shadowing information.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104661,
  "caption_left": "Reduce Lightmap Mixing On Smooth Surfaces Off",
  "image_right_id": 27104662,
  "caption_right": "Reduce Lightmap Mixing On Smooth Surfaces On.png",
  "image_left": {
    "id": 27104661,
    "file_name": "12-capt-refl-rlm-on-sm-off.png",
    "file_size": 420122,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.328+00:00",
    "height": 446,
    "width": 1000,
    "storage_key": "c5f35883-9c57-4e2f-9dd7-53e59eb59aef",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104662,
    "file_name": "13-capt-refl-rlm-on-sm-on.png",
    "file_size": 403399,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.392+00:00",
    "height": 446,
    "width": 1000,
    "storage_key": "d865913c-f677-41a1-a4db-d2033886356a",
    "context": "documentation"
  },
  "image_left_storage_key": "c5f35883-9c57-4e2f-9dd7-53e59eb59aef",
  "image_right_storage_key": "d865913c-f677-41a1-a4db-d2033886356a",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

While lightmap mixing works well for rough surfaces, this method breaks down on smooth surfaces as reflections from Reflection Capture Actors no longer match reflections from other methods like Screen Space Reflections or Planar Reflections. Because of this, lightmap mixing is no longer applied to very smooth surfaces. A surface with Roughness value of 0.3 will get full lightmap mixing, fading out to no lightmap mixing by Roughness 0.1 and below. This also allows Reflection Captures and Screen Space Reflections to match better and make it harder to spot transitions between the two.

### Lightmap Mixing and Existing Content

By default, lightmap mixing will be enabled which means it will affect existing content. In cases where you had reflections leaking on smooth surfaces, that leaking will be more apparent. To solve this, you can either place additional Reflection Capture Actors around the level to help reduce the leaking. Or you can revert to the old lightmap mixing behavior. For this click **Edit** on the **Main** menu panel and select **Project Settings**.

![Open Project Settings](https://dev.epicgames.com/community/api/documentation/image/9b8f74b1-4871-4599-893b-d53cfbd27c8c)

Navigate to the **Engine > Rendering > Reflections** and then un-check **Reduce lightmap mixing on smooth surfaces**.

![Un-check Reduce lightmap mixing on smooth surfaces in the Project Settings](https://dev.epicgames.com/community/api/documentation/image/a2f5db29-ead0-4b57-82c8-a85d83a077b3)

*Click image for full size.*

You can fine tune the amount of lightmap mixing that will take place by adjusting the following commands using the UE console.

- `r.ReflectionEnvironmentBeginMixingRoughness` (default = 0.1)
- `r.ReflectionEnvironmentEndMixingRoughness` (default = 0.3)
- `r.ReflectionEnvironmentLightmapMixBasedOnRoughness` (default = 1)
- `r.ReflectionEnvironmentLightmapMixLargestWeight` (default = 10000)

## Editing Reflection Probes

When making edits to Reflection Probes there are a number of different things that you must remember to do to ensure that you get the results you are after. In the following section we will cover what these things are and how you can make sure you are getting the best quality reflections in your projects.

### Using a Custom HDRI Cubemap in a Reflection Probe

Reflection Probes have the ability to not only specify which cubemap they should be using for reflection data but also what size that cubemap should be. Previously UE hard-coded the resolution of the cooked cubemaps reflection probes would use. Now developers can choose the resolution that best suits their needs based on performance, memory, and quality tradeoffs. Below is a comparison image that shows the difference between using the **Captured Scene** option versus the **Specified Cubemap** option.

```json
{
  "type": "comparison_slider",
  "image_left_id": 27104663,
  "caption_left": "Captured Scene",
  "image_right_id": 27104664,
  "caption_right": "Specified Cubemap",
  "image_left": {
    "id": 27104663,
    "file_name": "16-capt-refl-capture-scene.png",
    "file_size": 720874,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.452+00:00",
    "height": 903,
    "width": 900,
    "storage_key": "9d02b425-07e6-49d0-bde1-52dbb645ca0e",
    "context": "documentation"
  },
  "image_right": {
    "id": 27104664,
    "file_name": "17-capt-refl-specified-cubemap.png",
    "file_size": 995216,
    "content_type": "image/png",
    "created_at": "2026-11-09T23:33:52.513+00:00",
    "height": 903,
    "width": 900,
    "storage_key": "44c02256-59a5-4808-9b3d-52fdf38719fa",
    "context": "documentation"
  },
  "image_left_storage_key": "9d02b425-07e6-49d0-bde1-52dbb645ca0e",
  "image_right_storage_key": "44c02256-59a5-4808-9b3d-52fdf38719fa",
  "context": "documentation",
  "settings": {
    "is_hidden": false
  }
}
```

To specify a custom HDRI Cubemap for your project's Reflection Probes to use you will need to do the following:

1. First, make sure that you have an HDRI Cubemap Texture available for use. If you do not have an HDRI Cubemap Texture in your project, one comes bundled with the Starter Content called **HDRI\_Epic\_Courtyard\_Daylight**. ![Select HDRI Asset in the Content Browser](https://dev.epicgames.com/community/api/documentation/image/5dd199ec-7e11-4efd-ab1a-8d45edf060cf)
2. Navigate to the **Place Actors** panel and in the **Visual Effects** tab, select and drag a **Sphere Reflection Capture** Actor to the Level. ![Add Sphere Reflection Capture Actor to the Level](https://dev.epicgames.com/community/api/documentation/image/747524cf-1702-4e08-8b56-e3306206e67a) *Click image for full size.*
3. Select a **Reflection Probe** Actor that has been placed in the Level and in the **Details** panel under the **Reflection Capture** section change the **Reflection Source Type** from **Captured Scene** to **Specified Cubemap** ![Change the Source Type for Reflection Probe](https://dev.epicgames.com/community/api/documentation/image/141ffbbc-2bab-4797-a373-beb2ce8e23a2) *Click image for full size.*
4. With the Reflection Probe still selected in the Level, go to the **Content Browser** and select the HDRI Texture you want to use. Then in the **Reflection Capture** Actor, under the **Reflection Capture** drag the HDRI Texture from the **Content Browser** to the **Cubemap** input. ![Drag the HDRI Texture from the Content Browser to the Cubemap input](https://dev.epicgames.com/community/api/documentation/image/6028d629-15f4-40b0-b053-587efdd47434) *Click image for full size.*
5. Click **Build** on the **Main** menu panel and select **Build Reflection Captures** to use the new HDRI Cubemap Texture that was just specified. ![Scene with builded reflection using the HDRI Cubemap Texture](https://dev.epicgames.com/community/api/documentation/image/df711904-e659-4460-8bfb-091d42cfe651) *Click image for full size.*

### Adjusting Reflection Probe Resolution

You can globally adjust the resolution of the HDRI Cubemaps that are used for the Reflection Capture Actors by doing the following:

1. Open up your **Project settings** by going to the **Main Toolbar** and then selecting **Edit > Project Settings**. ![Open Project Settings](https://dev.epicgames.com/community/api/documentation/image/471cc701-10d8-486d-aaee-eb9a5e4f6f14)
2. From the **Project Settings** menu go to the **Engine > Rendering** section and then look for the **Reflections** option. By adjusting the **Reflection Capture Resolution** option you can increase or decrease the size of the HDRI Cubemap Texture that was specified. ![Size adjusting of the HDRI Cubemap Texture specified](https://dev.epicgames.com/community/api/documentation/image/b507942e-e808-48f4-a6f7-acbbd892ec6b) *Click image for full size.*

The following images show what the reflections will look like when the Reflection Capture Resolution is set to **1**, **4**, **8**, **16**, **32**, **64**, **128**, **256**, **512** and **1024**.

```json
{
  "type": "include",
  "excerpt_id": 2986,
  "excerpt_assignment_id": 4474,
  "blocks": [
    {
      "type": "sequence_slider",
      "caption": "Drag the slider to see how the different resolutions affect the look of the reflection.",
      "images": [
        {
          "image_id": 27103274,
          "storage_key": "0f0e2431-7f72-4d5e-b76e-e5eac74833f8",
          "context": "documentation",
          "image": {
            "id": 27103274,
            "file_name": "33-capt-refl-rcr-1.png",
            "file_size": 325616,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:27.334+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "0f0e2431-7f72-4d5e-b76e-e5eac74833f8",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103275,
          "storage_key": "ab728a0f-c35c-4450-af76-1610f5709d60",
          "context": "documentation",
          "image": {
            "id": 27103275,
            "file_name": "34-capt-refl-rcr-2.png",
            "file_size": 331369,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:27.537+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "ab728a0f-c35c-4450-af76-1610f5709d60",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103276,
          "storage_key": "47af0d60-82f4-42b4-9b8d-9394aa1e5b64",
          "context": "documentation",
          "image": {
            "id": 27103276,
            "file_name": "35-capt-refl-rcr-3.png",
            "file_size": 331771,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:27.679+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "47af0d60-82f4-42b4-9b8d-9394aa1e5b64",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103277,
          "storage_key": "339dc371-8d5a-4c20-8b3c-18ef14bf4e3d",
          "context": "documentation",
          "image": {
            "id": 27103277,
            "file_name": "36-capt-refl-rcr-4.png",
            "file_size": 344237,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:27.833+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "339dc371-8d5a-4c20-8b3c-18ef14bf4e3d",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103278,
          "storage_key": "69e35e96-966e-4113-9a34-10d97289e716",
          "context": "documentation",
          "image": {
            "id": 27103278,
            "file_name": "37-capt-refl-rcr-5.png",
            "file_size": 359836,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:27.980+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "69e35e96-966e-4113-9a34-10d97289e716",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103279,
          "storage_key": "5fcd7373-f409-4993-8699-556d45ab8ac4",
          "context": "documentation",
          "image": {
            "id": 27103279,
            "file_name": "38-capt-refl-rcr-6.png",
            "file_size": 386066,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:28.112+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "5fcd7373-f409-4993-8699-556d45ab8ac4",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103280,
          "storage_key": "b5d26563-3619-4ab0-bb68-828d1722f31e",
          "context": "documentation",
          "image": {
            "id": 27103280,
            "file_name": "39-capt-refl-rcr-7.png",
            "file_size": 421466,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:28.244+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "b5d26563-3619-4ab0-bb68-828d1722f31e",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103281,
          "storage_key": "4904515b-6a0f-421d-8c9e-4a4910cbb7b6",
          "context": "documentation",
          "image": {
            "id": 27103281,
            "file_name": "40-capt-refl-rcr-8.png",
            "file_size": 445169,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:28.379+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "4904515b-6a0f-421d-8c9e-4a4910cbb7b6",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103282,
          "storage_key": "fe5d4520-febe-466c-9b5b-87d7a7bb3c4b",
          "context": "documentation",
          "image": {
            "id": 27103282,
            "file_name": "41-capt-refl-rcr-9.png",
            "file_size": 455607,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:28.530+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "fe5d4520-febe-466c-9b5b-87d7a7bb3c4b",
            "context": "documentation"
          }
        },
        {
          "image_id": 27103283,
          "storage_key": "e6ebe94c-6a21-44fd-9a03-43b365a899a0",
          "context": "documentation",
          "image": {
            "id": 27103283,
            "file_name": "42-capt-refl-rcr-10.png",
            "file_size": 456179,
            "content_type": "image/png",
            "created_at": "2026-11-09T22:04:28.657+00:00",
            "height": 493,
            "width": 900,
            "storage_key": "e6ebe94c-6a21-44fd-9a03-43b365a899a0",
            "context": "documentation"
          }
        }
      ],
      "settings": {
        "is_hidden": false
      }
    }
  ],
  "excerpt_hash_id": "BLna",
  "settings": {
    "is_hidden": false
  }
}
```

### Adjusting Skylight Reflection Resolution

Like with the Reflection Probes, Skylights also have the ability to define and adjust the resolution of the HDRI cubemap that they use for reflections. To utilize this functionality in your UE project you will need to do the following:

1. From the **Place Actors** panel in the **Lights** tab, select and then drag a **Skylight** into your Level. ![Place SkyLight Actor to the Level](https://dev.epicgames.com/community/api/documentation/image/9a0881e9-2df0-411e-b365-c06c2209b35a) *Click image for full size.*
2. Select the Skylight and in the **Details** panel under the **Light** section, disable the **Real Time Capture** and then change the **Source Type** to **SLS Specified Cubemap**. ![Disable the Real Time Capture and then change the Source Type to SLS Specified Cubemap](https://dev.epicgames.com/community/api/documentation/image/08f818ba-8eef-49c9-86a4-0555a1d3c0b6) *Click image for full size.*
3. Click on the drop down box in the **Cubemap** section and select an HDRI cube map from the list. ![Select HDRI cubemap texture](https://dev.epicgames.com/community/api/documentation/image/c1b27d72-4c86-4f59-bec8-24bad661bfe2)
4. After the cubemap has been selected you can adjust its resolution by changing the value in the **Cubemap Resolution** input. ![Change Cubemap Resolution](https://dev.epicgames.com/community/api/documentation/image/912c9750-efe9-40ff-b976-44ecfcc22a3f)

### Blending Multiple Reflection Probe Data

You can blend between multiple different cubemap reflections by providing the Reflection Capture Actors with different HDRI cubemaps. To accomplish this in your UE project all you need to is the following:

1. First, make sure that you have at least one **Reflection Probe** added to your Level and that you have changed the **Reflection Source Type** to **Specified Cubemap** and input an HDRI Texture into the **Cubemap** input. ![Setting up the level scene](https://dev.epicgames.com/community/api/documentation/image/0f3ba2d0-f379-46d4-aacd-9613bacc9588) *Click image for full size.*
2. Duplicate or add a new Reflection Probe to the Level and position / adjust its **Influence Radius** it so that part of it's yellow influence radius is intersecting with the first Reflection Probe. ![Duplication and adjustment of the Reflection Probe in the Level](https://dev.epicgames.com/community/api/documentation/image/b0c1360c-1f47-44db-abc8-3e08643bb8fd) *Click image for full size.*
3. Select the newly duplicated / created Reflection Probe Actor and in the **Details** panel under the **Cubemap** section change the HDRI cubemap to a different one. ![Change HDRI cubemap texture for added Reflection Probe](https://dev.epicgames.com/community/api/documentation/image/109071f8-5ebd-405a-b434-bac69dd8578d) *Click image for full size.*
4. Click **Build** on the **Main** menu panel and select **Build Reflection Captures** to use the new HDRI Cubemap Textures that were just specified. ![Change HDRI cubemap texture for added Reflection Probe](https://dev.epicgames.com/community/api/documentation/image/9bd5307a-bdb7-42d0-9c8f-f5cc2ad811c7) *Click image for full size.*

### Visualizing

The Reflection Override viewmode has been added to make it easier to see how well the reflections are set up.
This viewmode overrides all normals to be the smooth vertex normal, and makes all surfaces fully specular and
completely smooth (mirror like). Limitations and artifacts of the Reflection Environment are also clearly
visible in this mode so it is important to switch to Lit periodically to see what the reflections look like in
normal conditions (bumpy normals, varying glossiness, dim specular).

![Reflection Override](https://dev.epicgames.com/community/api/documentation/image/55c7232b-9092-4d31-acae-9dc76587e620)

Some new show flags have been added which are useful for isolating down the components of the lighting:

| Flag | Description |
| --- | --- |
| **Lighting Components > Diffuse** | Disabling diffuse will hide diffuse contribution from all lighting methods. |
| **Lighting Components > Specular** | Disabling specular will hide specular contributions from all reflection methods. |
| **Lighting Features > Reflection Environment** | This will disable the Reflection Environment feature, but other reflection features will still be active (SSR, analytical specular). |

## Performance Considerations

The Reflection Environment cost is only dependent on how many captures influence the pixels on the screen.
It is very similar to deferred lighting in this sense. Reflection captures are bounded by their influence
radius and therefore they are culled very efficiently. Glossiness is implemented through the cubemap mipmaps
so there is little performance difference between sharp or rough reflections.

## Limitations

- Reflections through this method are approximate. Specifically, the reflection of an object will rarely match up with the actual object in the level due to projection onto simple shapes. This tends to create multiple versions of that object in reflections as many cubemaps are being blended together. Flat, smooth surfaces that cause mirror reflections will show the error very noticeably. Use normal maps and roughness for detail to help break up the reflection and these artifacts.
- Capturing the level into cubemaps is a slow process which must be done outside of the game session. This means dynamic objects cannot be reflected, although they can receive reflections from the static level. To reflect a level that changes, you can use runtime captures instead (see Runtime Capture above). If quality is a consideration, light functions can be enabled (`r.reflectioncapture.enablelightfunctions 1`) to improve volume and complex lighting capture at lighting build, or level start.
- Only the level's diffuse is captured to reduce error. Purely specular surfaces (metals) will have their specular applied as if it were diffuse during the capture.
- There can be significant leaking when there are different lighting conditions on both sides of a wall. One side can be set up to have correct reflections, but it will always leak into the other side.
- All captures use the same cubemap resolution, set by **Reflection Capture Resolution** in the Project Settings (128 by default). A world can have at most 341 reflection captures enabled at one time, or 100 on mobile platforms.
