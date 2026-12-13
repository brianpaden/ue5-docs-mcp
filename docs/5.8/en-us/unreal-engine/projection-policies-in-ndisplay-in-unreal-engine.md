# Projection Policies in nDisplay

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/projection-policies-in-ndisplay-in-unreal-engine

> Application Version: 5.8

Reference for policies supported in Unreal Engine for multiple screen displays

## Projection Policies in nDisplay

As part of the development strategy for new features, Epic Games is constantly evaluating existing tools that could add functionality to Unreal Engine. After much research, we found the following technologies to help us achieve our goals for scaled displays.

## Simple

*Simple* refers to the standard policy used to render on regular 2D flat displays. This policy requires a rectangle in 3D space to be used to build camera frustum. The rectangle (*screen*) must be defined in the Components panel, then referenced in the simple projection policy section on the viewport's Details panel.

Follow the steps below to use the Simple policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Components** panel, select **Add Component** and choose **NDisplay Screen**. ![Add nDisplay Screen component](https://dev.epicgames.com/community/api/documentation/image/d0c7ec4b-2d8e-4a49-9dcd-f327da71c3cc)
3. In the **Cluster** panel, select **Add New Viewport**.
4. In the Add New Viewport window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **simple**. Set **Screen** to the screen component that you created in Step 2. In this example, the screen was named nDisplayScreen. ![Configuration Projection Policy settings](https://dev.epicgames.com/community/api/documentation/image/0122905c-b467-4691-88d3-c368a61c7ccb)
5. Verify the screen is rendering the Viewport correctly. You may need to set the **View Origin** in the Viewport's **Details** panel to see the test scene. ![Set View Origin in VIewport details](https://dev.epicgames.com/community/api/documentation/image/763c937e-9181-4923-b15d-36ecd28c0ef7) *Click image to expand*

## Camera

Since it is impossible to get a view from a regular Unreal Engine camera or cine camera with nDisplay, the camera policy was introduced. This policy allows you to map a view of any UE4 camera to the nDisplay viewport.

Follow the steps below to use the Camera policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Components** panel, select **Add Component** and choose one of the Camera components: **ICVFX Camera**, **Camera**, or **Cine Camera**. ![Add a Camera component](https://dev.epicgames.com/community/api/documentation/image/e102a4eb-a97b-4cdd-8202-e427e9ca712a)
3. In the **Cluster** panel, select **Add New Viewport**.
4. In the Add New Viewport window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **camera**. Set **Camera** to the camera that you created in Step 2. In this example, the camera was named ICVFXCamera. Choose the setting for Use nDisplay Renderer. By default, this enables the nDisplay render path for clustered rendering. When disabled, the nDisplay renderer is bypassed and displays native UE pixels for this specific camera. Disable this for debugging purposes or to compare native camera rendering vs nDisplay cluster rendering. ![Configure the Projection Policy for your camera](https://dev.epicgames.com/community/api/documentation/image/324a70dd-458e-441b-b965-44d6e4ae0740)
5. Verify the camera is rendering the viewport correctly. ![Camera rendering the Viewport](https://dev.epicgames.com/community/api/documentation/image/8b8fea36-7173-449b-aced-60be0b14cf58)

## Manual

As a generic solution for those systems that are not yet supported by nDisplay, a new *manual projection policy* was introduced. The key idea is that the user explicitly sets a view frustum for a particular viewport.
For stereo rendering, two frustums are required. This can be done either via projection matrix or frustum angles. For more details on the difference between Mono and Stereo Rendering in nDisplay, see [Stereoscoping Rendering in nDisplay](stereoscopic-rendering-with-ndisplay-in-unreal-engine.md).

Follow the steps below to use the Manual policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Cluster** panel, select **Add New Viewport**.
3. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **Manual**. Set **Rendering** to **Mono**, **Stereo**, or **Mono&Stereo**. Set **Frustum** to **Matrix** or **Angles** For **Frustum Matrix**: Set the **Rotation** and **Matrix** fields (or **MatrixLeft** and **MatrixRight** if you picked **Stereo** instead of **Mono**). ![Frustrum Matrix settings](https://dev.epicgames.com/community/api/documentation/image/b70b18b2-9407-4c5d-9f66-4988d596fd51) For **Frustum Angles**: Set the **Rotation** and **Frustum** fields (or **FrustumLeft** and **FrustumRight** if you picked **Stereo** instead of **Mono**). ![Frustrum Angles settings](https://dev.epicgames.com/community/api/documentation/image/51b6f9c8-fadd-442c-b067-3e19e9860356)
4. Verify the viewport is rendering correctly.

## Mesh

This projection policy simplifies warp-rendering workflows. Instead of a *PFM (portable float map) workflow*, it is now possible to simply assign a mesh to effectively warp the rendered output. You can use either an **NDisplayScreen**, which creates a 2D display regardless of ratio and pixel density, or a **StaticMesh** Component, which can be a screen of an arbitrary shape and form, to specify the shape of the rendered output. The UV channel 0 is used for warp mapping.

Follow the steps below to use the Mesh policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Components** panel, select **Add Component** and choose either **NDisplayScreen** or **StaticMesh**.
3. In the **Cluster** panel, select **Add New Viewport**.
4. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **Mesh** Set **Mesh** to the Component you created in Step 2. In this example, it's assigned to a StaticMesh with the name SM\_Screen\_0. ![Configure the Projection Policy for your mesh](https://dev.epicgames.com/community/api/documentation/image/56db69f1-d659-4b41-abd8-5b763e57f710)
5. Verify the viewport is rendering correctly on the mesh. You may need to set the **View Origin** in the Viewport's **Details** panel to see the test scene. ![View Origin for a mesh](https://dev.epicgames.com/community/api/documentation/image/4d1f77f5-c468-48b6-8849-3670c5f951db) *Click image to expand*

## MPCDI

An integration of the MPCDI standard is used for complex projects that rely on this industry protocol.

The *MPCDI (Multiple Projection Common Data Interchange)* standard was developed by the VESA Multi-Projector Automatic Calibration (MPAC) Task Group. This is a standard data format for projection calibration systems to communicate with devices in a multi-display configuration.

The standard provides a way for multi-projector systems to generate the data needed to combine individual display components into a single, seamless image by a variety of devices. Any new hardware introduced into a system can be easily integrated with the standard.

MPCDI is used throughout the industry by content producers and vendors such as:

- Scalable Display Technologies
- VIOSO
- Dataton Watchout
- 7thSense Design

Support for the MPCDI standard enables nDisplay to read and store data describing a complex projector system in a standardized and formalized fashion, so that we can easily communicate and interface with various other tools from within the industry. MPDCI is supported in the Editor Preview and Overscan.

There are two ways to use mpcdi projection policy. The first is a native approach where the user has to specify the .mpcdi file, buffer, and region to use. The second is where the user explicitly specifies files stored in .mpcdi (which is basically a file archive).

### Using the .mpcdi File

Follow the steps below to use a native approach for the MPCDI policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Cluster** panel, select **Add New Viewport**.
3. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **MPCDI**. Set **MPCDI Type** to **MPCDI**. Next to **File**, browse to the `.mpcdi` file on your computer. Set **Buffer** to the name of the buffer in the `.mpcdi` file. Set **Region** to the name of a region within the `.mpcdi` file's buffer. ![Configure the Projection Policy for MPCDI](https://dev.epicgames.com/community/api/documentation/image/d9f7bfa1-e5f2-4a6e-a086-7560df47e0db)
4. Verify the viewport is rendering correctly.

### Explicit Specification

Follow the steps below to explicitly specify how to use the MPCDI policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Cluster** panel, select **Add New Viewport**.
3. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **MPCDI**. Set **MPCDI Type** to **Explicit PFM**. Next to **File**, browse to the `.pfm` file that represents warp geometry on your computer. Next to **Alpha Mask**, browse to the `.png` file that represents the alpha mask on your computer. Set the **Alpha Gamma** field to the associated alpha masks's gamma value. Alpha masks with no gamma can use a value of 1.0, which would be equivalent to linear. Next to **Beta Mask**, browse to the `.png` file that represents the beta mask on your computer. Set the **Scale** field to the geometry scale used in the `.pfm` file. Enable **Use Unreal Axis** if you want to use Unreal Engine's axis. ![Configure the Projection Policy for Explicit MPCDI](https://dev.epicgames.com/community/api/documentation/image/933f20ca-be9f-4b18-a261-d17b76065533)
4. Verify the viewport is rendering correctly.

## EasyBlend (Scalable Display)

Integration of *EasyBlend* calibration data is done with a *Scalable SDK* that enables warp, blend, and keystoning features. This meets the requirement to display on non-planar and complex display surfaces, such as curved or dome-shaped surfaces, using multi-projectors.

*Scalable Display Technologies* is a company that focuses on software and SDKs for complex projection systems. Their SDK is designed to provide a solution for large displays of a single image through warping and blending. Since Scalable Display Technologies already had the EasyBlend solution in place to handle warping and blending of large images, we chose to integrate it with Unreal Engine.

The Unreal Engine nDisplay supports warp and blend through the integration of the industry-standard middlewares Scalable SDK and EasyBlend for all supported modes, native warp and blend with MPCDI, and custom implementations.

We implemented the integration of EasyBlend to provide a seamless experience in configuring a complex projective system. Once calibration is completed using the third-party tool or software, the user only needs to specify a few parameters in the nDisplay configuration file to get it running.

Follow the steps below to use the EasyBlend policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Cluster** panel, select **Add New Viewport**.
3. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **EasyBlend**. Next to **File**, browse to the `.pol` file on your computer. Set the **Origin** and **Scale** fields. ![Configure your Projection Policy for EasyBlend](https://dev.epicgames.com/community/api/documentation/image/8263fd20-8b08-4e06-9cc6-80cc34faff44)
4. Verify that the viewport rendering is properly deformed in regards to the provided EasyBlend calibration files. The render result should match the reference images from the vendor.

## VIOSO

Native SDK integration of VIOSO calibration data is available for projector warping and soft edge blending on complex surfaces.

Once calibration is completed using VIOSO's tools and software, follow the steps below to use the VIOSO policy in your project.

1. Open your nDisplay Config Asset in the [nDisplay 3D Config Editor](working-with-media/integrating-media/nDisplay/ConfigurationViewer).
2. In the **Cluster** panel, select **Add New Viewport**.
3. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **VIOSO**. Next to **File**, browse to the `.vwf` file on your computer. Set the **Origin** and **Matrix** fields. ![Configure the Projection Policy for VIOSO](https://dev.epicgames.com/community/api/documentation/image/a8925897-3329-4929-a2d3-2cc933af08ae)
4. Verify that the viewport rendering is properly deformed in regards to the provided VIOSO calibration files. The render result should match the reference images from the vendor.

## DomeProjection

Native SDK integration of *DomeProjection* calibration data is available for projector warping and soft edge blending on massive dome surfaces. Once calibration is completed using DomeProjection's tools and software, add a couple parameters to the nDisplay configuration file to use it in your project.

1. Open your nDisplay Config Asset in the nDisplay 3D Config Editor.
2. In the **Cluster** panel, select **Add New Viewport**.
3. In the **Add New Viewport** window under **Configuration > Projection Policy**, modify the following fields: Set **Type** to **DomeProjection**. Next to **File**, browse to the `.xml` file exported from DomeProjection's software on your computer. Set the **Origin** and **Channel** fields. ![Configure the Projection Policy for DomeProjection](https://dev.epicgames.com/community/api/documentation/image/bf650c19-f8d6-465b-989b-4df45f9464c6)
4. Verify that the viewport rendering is properly deformed in regards to the provided DomeProjection calibration files. The render result should match the reference images from the vendor.
