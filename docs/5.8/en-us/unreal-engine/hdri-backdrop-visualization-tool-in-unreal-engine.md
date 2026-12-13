# HDRI Backdrop Visualization Tool

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/hdri-backdrop-visualization-tool-in-unreal-engine

> Application Version: 5.8

A Blueprint tool to quickly set up product visualization using an HDR image projection with real-time lighting and shadowing.

It's often desirable to showcase a model in a visually rich context with minimal effort, and using a High Dynamic Range (HDR) image as a backdrop is a common technique to achieve this.The key benefits of using an HDR image as a backdrop for product visualization is that it's relatively quick to set up, it's customizable, and provides beautiful illumination and reflections. However, using an HDR image as a background is not sufficient on its own. For the result to be plausible, there needs to be a fake ground plane that acts as a shadow catcher to ground the object in the HDR image's environment when being lit, creating consistency between the place object for visualization with the background.

The **HDRI Backdrop** Actor enables you to do all of this and more, improving your product visualization workflow. It automatically handles the following:

- Background mesh (such as a sky dome or custom geometry)
- Ambient lighting from a Dynamic Sky Light
- Dynamic reflections
- Ground projection with shadow catching

[Video: 1_zk8n11al](https://dev.epicgames.com/community/api/cms/videos/1_zk8n11al/embed.html)

## Enabling HDRI Backdrop

Before you can use this Asset, you need to enable the **HDRI Backdrop** Plugin for your Project.

1. Open your Project in the **Unreal Editor**.
2. Click the **Edit** in the **Main** menu panel and select **Plugins**.
3. Under the **Rendering** category, locate the **HDRIBackdrop** plugin and check its **Enabled** box. ![Image](https://dev.epicgames.com/community/api/documentation/image/3c0f5618-3210-466f-b1e3-d285235daba5) *Click image for full size.*
4. Click **Restart Now** to restart your Project and apply the changes. ![Image](https://dev.epicgames.com/community/api/documentation/image/51247038-e6ad-418a-8f11-15ab9009f077) *Click image for full size.*

## Workflow

1. Import a spherical HDR image that uses latitude and longitude into the **Content Browser**. You can do this by using the Import Button, Right-Click context menu, or Drag-and-Drop methods. > [!NOTE] > Once imported, be sure to set the appropriate **Maximum Texture Size** and **Mip Gen Settings** for the HDR image in the Texture Editor. For additional information, see the [HDR Image Setup](hdri-backdrop-visualization-tool-in-unreal-engine.md#hdr-image-setup) section of this page. > [!TIP] > Use [HDRI Haven's](https://hdrihaven.com) site to download some interesting HDR images for free, or you can use some of the ones available that work well with the HDRI Backdrop Actor. Use the Content Browser's **View Options** to enable **Show Engine Content** and **Show Plugin Content** to display **Cubemap** Assets available for use. The HDRI Backdrop plugin includes several in its `HDRIBackdrop Content/Textures` folder.
2. Click the **File** in the **Main** menu panel and select **New Level**. Then, in the **New Level** window, select **Empty Level**. ![Image](https://dev.epicgames.com/community/api/documentation/image/ce2f4ab5-e065-4447-b3cd-cc944bd2fe02)
3. In the **Place Actors** panel under **Lights**, click and drag the **HDRI Backdrop** asset into the **Level Viewport**. ![Image](https://dev.epicgames.com/community/api/documentation/image/653a99de-6bdb-49e2-b546-d9124afecf70)
4. With the HDRI Backdrop asset selected in your level, use the **Details** panel to set the following: ![Image](https://dev.epicgames.com/community/api/documentation/image/ca116493-6b78-46fa-b882-62be9ecdf0a0) *Click image for full size.* **Cubemap:** Choose a cubemap from the available options or drag one from the **Content Browser** onto this slot. > [!TIP] > Use the **Mesh** assignment parameter to select an appropriate mesh when using cubemaps that don't display well with a dome or spherical shaped mesh, such as a warehouse or boxed style space. **Size:** Adjust the value here to set the size of the mesh that the HDR image is being projected onto. **Projection Center:** Select the 3D gizmo to move the projection center to match your camera placement and adjust as needed to reduce skewing and stretching of the HDR image on the backdrop. > [!NOTE] > See the [HDRI Backdrop Settings](hdri-backdrop-visualization-tool-in-unreal-engine.md#hdri-backdrop-settings) section of this page for further details about these and other settings you can adjust.
5. Optionally, add a **Light Source** and set it to **Movable** if you want dynamic shadows in your visualization. ![Image](https://dev.epicgames.com/community/api/documentation/image/00eb4abb-c29f-41b7-b30c-856527b76105) *Click image for full size.*

### HDR Image Setup

When you import an HDR image as an Unreal Asset, it isn't modified by the HDRI Backdrop Actor. You need to manually apply several settings in the [Texture Editor](texture-asset-editor-in-unreal-engine.md) first.

![Image](https://dev.epicgames.com/community/api/documentation/image/d2b7d82e-1294-4404-b938-4e10d378a63f)

*Click image for full size.*

1. The **Imported**, **Displayed**, and **Max-In-Game** resolution of this HDR image.
2. The **Mip Gen Settings** should be set to **NoMipmaps** to use the full quality.
3. The **Maximum Texture Size** should match the larger resolution value of the imported HDR image — 4096 in this example.

> [!WARNING]
> If you do not change these values, your HDR image will not appear correctly. It will have low resolution and look muddy.

### HDR Image Backdrop Mesh Setup

Not all HDR images are created equal and may require their own custom geometry to project onto. In the Editor, there are several backdrop meshes to choose from, in addition to the HDR images provided.

> [!NOTE]
> Before you can see the available Static Meshes in the asset selection drop-down window, you must first use the **Settings** to enable **Show Engine Content** and **Show Plugin Content**.
>
> ![Image](https://dev.epicgames.com/community/api/documentation/image/e7d28558-ec98-43d2-a370-13967b2a1a1c)
>
> *Click image for full size.*

Use the asset selection box next to **Mesh** to choose an environment mesh to project the HDR image onto. This can be any Static Mesh, such as custom geometry you've created or one of the three that are provided in the engine.

![Image](https://dev.epicgames.com/community/api/documentation/image/af8f50d3-b1cd-4f29-9d5c-cef6193170ff)

| Backdrop Mesh | Mesh | Description |
| --- | --- | --- |
| **EnviroDome** | ![Image](https://dev.epicgames.com/community/api/documentation/image/6cff8100-c9a7-4e8f-af16-57ca720d9ee7) | A sky dome mesh with a ground plane that is ideal for large exterior environment HDR images. |
| **EnviroBoxSharp** | ![Image](https://dev.epicgames.com/community/api/documentation/image/6fd0152d-9804-4fb5-a98a-6e445203966c) | A box environment with hard edges that is ideal for interior environments, like a warehouse or space with walls that are well defined. |
| **EnviroBox** | ![Image](https://dev.epicgames.com/community/api/documentation/image/ace46e99-a283-4982-811e-7a1729f57743) | A box environment with smoothed edges that is ideal for studio-like environments, often ones like those with single color backdrop cloths. |

Below, these examples demonstrate each Mesh backdrop included with the Engine.

|   |   |   |
| --- | --- | --- |
| ![Image](https://dev.epicgames.com/community/api/documentation/image/647cac31-e81c-4b84-8297-ae63c5c964b4) | ![Image](https://dev.epicgames.com/community/api/documentation/image/9865e544-7411-4dda-a112-31f01b7b98f3) | ![Image](https://dev.epicgames.com/community/api/documentation/image/02fcf165-d809-4177-acf0-76638de78873) |
| Default EnviroDome | EnviroBoxSharp | EnviroBox |

## HDRI Backdrop Settings

The following settings can be set, enabled, and adjusted from the **Details** panel of the HDRI Backdrop asset when selected in your level.

| Property | Description |
| --- | --- |
| **Cubemap** | Assign an imported HDR image that will be projected onto the ground and backdrop, and is used by the built-in Sky Light source. |
| **Intensity** | Sets the intensity of the embedded Sky Light and how emissive the backdrop HDR image is. Higher values result in brighter ambient lighting being samples from the HDR image (cd/m2). > [!NOTE] > Note that the physical lighting units are measured in cd/m2, like the Sky Light or Emissive Materials. Sun and Sky sources have that range in the thousands of units, which it does hand-in-hand with physical cameras where the Exposure Value (EV) are in the range of EV100:14 (see the "Sunny 16" rule). However, with the HDRI Backdrop asset, it is not required to use physically correct values, but you may need to set the EV to something significantly lower than the EV100:14. It's also worth noting that some HDR images range from 0 to 5.0 or greater than 5 cd/m2 while others are ranging from 0 to 100K units. This means that when you swap HDR images, there may be a noticeable difference in brightness changing. |
| **Size** | Sets the size (in meters) of the mesh used to project the HDR image. It controls the diameter of the backdrop mesh and should be adjusted based on the HDR image used, the horizon height, and the content in the scene. For most exterior scenes, a typical size should be approximately 100 meters. |
| **Projection Center** | Defines the projection point of the HDR image. |
| **Lighting Distance Factor** | Specifies the ground area that will be affected by lighting and shadows. Lit areas will have slightly different shading depending on the intensity and other lighting parameters in the scene. This enables the lit area range to blend smoothly around the camera to reduce shading differences with the background HDR projection. |
| **Use Camera Projection** | Disables ground tracking and enables the HDR image to follow the camera. |
| **Mesh** | Specify a custom Static Mesh object to use as a backdrop from which the HDR image is projected. |

### Projection Center

The Projection Center of the HDR image on the backdrop should be set to match the height of the camera used to capture the image.

Select the 3D gizmo to define the central location of the projection in 3D space.

[Video: 1_ixf0uqso](https://dev.epicgames.com/community/api/cms/videos/1_ixf0uqso/embed.html)

Or, you can manually enter these values in the transform text boxes (however, for the smoothest interaction, it's recommended to use the 3D gizmo in the **Viewport**).

![Image](https://dev.epicgames.com/community/api/documentation/image/688a6034-cc22-4c75-96e5-b6c3d2b67eae)

- Z (Height) should be approximately 90 centimeters (cm), which is the average height of a camera tripod used to capture the HDR image. However, the height depends on the height of the camera that was used to capture the image, so you may need a different value.
- X and Y enables you to offset the projection origin. In most instances, this shouldn't be changed.

### Lighting Distance Factor

You can add your own lighting to your scene and adjust any of the parameters, however, there may be instances where the lighting and shadow intensity differs from the backdrop. The **Lighting Distance Factor** enables you to define the ground area around the camera to blend the scene's lighting and shadows to reduce these differences.

![Lighting Distance Factor: 0](https://dev.epicgames.com/community/api/documentation/image/db85716b-51c7-4f38-96e4-c357a3531a0f)

_Lighting Distance Factor: 0_

![Lighting Distance Factor: 0.5 (Default)](https://dev.epicgames.com/community/api/documentation/image/ea0fd345-c283-482f-8f3c-5e4e5325a99f)

_Lighting Distance Factor: 0.5 (Default)_

The **Lighting Distance Factor** value is a percentage of the Dome's **Size** value. A typical value would be around 0.5, or a little higher. Artifacts can happen if this is not used carefully. When set too high, a horizontal line will appear at the backdrop edge, and lower values will help to resolve these artifacts.

> [!TIP]
> In instances where compositing shadows and ambient occlusion (AO) on the backdrop is not needed, you can set the value to 0.

## Additional Notes

Below are some additional notes and suggestions when working with the HDRI Backdrop asset:

- **Interaction with the Sky Light Actor** When adding the HDRI Backdrop to your scene, it creates a dynamic [Sky Light](sky-lights-in-unreal-engine.md) as a sub-component. If a regular Sky Light exists, it should be deleted. Otherwise, the scene will have multiple Sky Lights which will affect performance, quality, and the desired result in the scene.
- **HDR Image Stretching** To achieve the best result with minimal stretching, the Camera should be placed and looking around the origin of the projection. Adjusting the [Projection Center](hdri-backdrop-visualization-tool-in-unreal-engine.md#projection-center) reduces the stretching in favor of relative scaling.
- **Ray Tracing Features** The HDRI Backdrop works with all of Unreal Engine's light types along with supported [Hardware Ray Tracing](hardware-ray-tracing-in-unreal-engine.md) features. The HDRI Backdrop Blueprint includes a Sky Light component by default with **Cast Ray Traced Shadows** enabled, which is the prerequisite to do proper image-based lighting (IBL) with ray tracing. Also, keep in mind that additional Ray Tracing features can be enabled and set in a Post Process Volume, when adding one to your scene. For example, you can control ray traced Translucency, along with the Lumen Global Illumination and Lumen Reflections settings, which use hardware ray tracing when it's enabled for the project.
- **Intensity, HDR Content, and Exposure** The HDR image is fed into and driven by a Sky Light. The content of the HDR image will greatly affect the brightness of the scene. The HDRI Backdrop asset doesn't attempt to perform normalizations of the pixel values in the HDR image to provide a *stable* intensity regardless of its content. This means that when you switch between different HDR images, you will need to adjust the Intensity since this is not handled automatically. However, this may be added in a future release.
- **High Precision Normals** Changing this G Buffer format option encodes the `Default` format at 16 bits per-channel. It produces higher quality reflections along smooth, high-poly geometry. When using the default format, you may see artifacts that present themselves as wavy reflections across these smooth, reflective surfaces. In the **Project Settings** under **Rendering > Optimizations**, use the **GBuffer Format** dropdown to select **High Precision Normals**. ![High Precision Normals: Disabled](https://dev.epicgames.com/community/api/documentation/image/96613379-5f2d-4934-b12b-464d423ca107) _High Precision Normals: Disabled_ ![High Precision Normals: Enabled](https://dev.epicgames.com/community/api/documentation/image/e86d95eb-254d-4cb6-a0c6-330d4dab1718) _High Precision Normals: Enabled_
- **Reflection Capture Resolution** Changing this value enables you to have high quality reflections from Cubemaps and HDR images projected onto the skydome and Reflection Capture Actors in the scene. In the **Project Settings** under the **Rendering > Reflections** category, set a power of 2 value for your desired **Reflection Capture Resolution**. This resolution will automatically apply to all reflection captures placed in your scene. For the **Sky Light**, you can set the maximum resolution value you want to use. ![Reflection Capture Resolution: 128 (Default)](https://dev.epicgames.com/community/api/documentation/image/c5eba770-8a50-4003-9101-bfbde7bc9cc6) _Reflection Capture Resolution: 128 (Default)_ ![Reflection Capture Resolution: 1024](https://dev.epicgames.com/community/api/documentation/image/16fbfa6d-baa0-44d1-b1b8-1cecbc9c204a) _Reflection Capture Resolution: 1024_

## Additional Resources

- NASA's Juno 3D Model provided by "[NASA 3D Resources](https://nasa3d.arc.nasa.gov/detail/eoss-juno)."
- HDR Images provided by "[HDRI Haven](https://hdrihaven.com)."
