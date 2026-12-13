# FBX Morph Target Pipeline

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-morph-target-pipeline-in-unreal-engine

> Application Version: 5.8

Creating and importing Morph Targets for Skeletal Meshes using the FBX content pipeline.

A **Morph Target** is a snapshot of vertex locations for a specific mesh that have been deformed in some way. For instance, you can take a character model, reshape their face to create a facial expression, and then save that edited version as a Morph Target. In Unreal Engine, you can blend the Morph Target to cause the character's face to make that expression. Morph Targets can be imported into Unreal Engine using FBX and will be encapsulated within an Animation Sequence.

This makes it very easy to import complex Morph Target animations into Unreal Engine, since you can have any number of Morph Targets driving a single animation. For instance, you could use Morph Targets in your animation package to animate a character speaking some dialog. This animation may use any number of Morph Targets to capture the full motion of the face. However, when imported, the result will appear to be just a single Animation Sequence. You still have access to the animation data for each Morph Target via [Curves](animation-curves-in-unreal-engine.md).

Morph Target support in the FBX import pipeline provides an easy method for getting morph targets for skeletal meshes from 3D applications into Unreal Engine for use in games. The pipeline allows for any number of morph targets for any number of Skeletal Meshes to be imported within a single file.

This page is a technical overview of using the FBX content pipeline to import morph targets into Unreal Engine.

> [!WARNING]
> The Unreal Engine FBX import pipeline uses **FBX 2020.2**. Using a different version during export may result in incompatibilities.

> [!TIP]
> This page includes information on both Autodesk Maya and Autodesk 3ds Max, please choose your preferred content creation tool below and the information relevant only to the chosen tool will be displayed:

## Naming

When importing morph targets into Unreal Engine using the FBX format, the individual morph targets will be named according to the names of the blend shapes or morphs in the 3D application.

### Autodesk Maya

\* The name will be the name of the blendshape added to the name of the blendshape node, i.e. `[BlendShapeNode]_[BlendShape]`.

### Autodesk 3Ds Max

\* The name will be the name of the channel in the Morpher modifier.

## Setting Up Morph Targets

### Autodesk Maya

Setting up morph targets in Maya to be exported to FBX requires the use of blend shapes. The steps below provide a brief explanation of the steps necessary to set up a morph target for export. Refer to the help files of the application for more detailed information.

1. Start with the base mesh. ![maya_setup_1.png](https://dev.epicgames.com/community/api/documentation/image/fb85cbb8-49f5-402b-b39c-4e1418e618cf)
2. Duplicate the mesh that will be modified to create the target pose. In this case, it is the head. Create the target pose. For this example, the target pose is the character winking. ![maya_setup_2.png](https://dev.epicgames.com/community/api/documentation/image/2ac5906e-1ce3-49fd-b01c-eed29475d832)
3. Select the target mesh and then the base mesh in that order. ![maya_setup_3.png](https://dev.epicgames.com/community/api/documentation/image/539ce040-fec3-46d8-83a6-ca2cc8508812)
4. In the **Create Deformers** menu of the **Animation** menu set, select **Blend Shape**. The target mesh can be deleted after this step if desired. ![maya_setup_4.jpg](https://dev.epicgames.com/community/api/documentation/image/bff88aef-3b2f-4baa-a1fe-3eef92eea132)
5. The blend shape node is now visible in the base mesh's properties. These are the names that will be used in Unreal Engine. You can change the names of the blendshape node and the blendshape here. ![maya_setup_5.png](https://dev.epicgames.com/community/api/documentation/image/6d57739b-520b-4e27-973d-792a2910fded)
6. Adjusting the blendshape's weight up to 1.0 causes the base mesh to interpolate toward the target pose. ![maya_setup_6.png](https://dev.epicgames.com/community/api/documentation/image/b094b9fa-0fe1-433e-a05c-47557b75c800)

### Autodesk 3Ds Max

Setting up morph targets in 3dsMax to be exported to FBX requires the use of the Morpher modifier. The steps below provide a brief explanation of the steps necessary to set up a morph target for export. Refer to the help files of the application for more detailed information.

1. Start with the base mesh. ![max_setup_1.jpg](https://dev.epicgames.com/community/api/documentation/image/ae4336bc-35f6-4809-ae23-c691c05a5094)
2. Duplicate the mesh that will be modified to create the target pose. In this case, it is the head. Create the target pose. For this example, the target pose is the character winking. ![max_setup_2.jpg](https://dev.epicgames.com/community/api/documentation/image/0815d53b-c092-4751-aaea-9595715d4b5e)
3. Add a **Morpher** modifier to the base mesh. It needs to be before the **Skin** modifier in the stack. ![max_setup_3.jpg](https://dev.epicgames.com/community/api/documentation/image/5e70a46c-cea7-4df9-902b-7d508e05bbc2)
4. With the morph channel you want to populate selected, press the in the **Morpher** modifier's properties rollout or **right-click** on the channel and choose *Pick Object From Scene*. ![max_setup_4.jpg](https://dev.epicgames.com/community/api/documentation/image/1f33b66d-d422-479f-817c-72683f552ea8)
5. In the viewport, click on the target mesh. ![max_setup_5.jpg](https://dev.epicgames.com/community/api/documentation/image/12b3e1be-10fd-4811-8fe2-882827fc46bd)
6. The morph channel is now populated and displays the name of the target mesh. This is the name that will be given to the morph target in Unreal Engine. You can change it in the **Channel Parameters** section of the **Morpher** modifier's rollout. ![max_setup_6.jpg](https://dev.epicgames.com/community/api/documentation/image/93c166ee-8da6-41c2-8837-b079a0ea9e5e)
7. Adjusting the channel's weight up to 100.0 causes the base mesh to interpolate toward the target pose. ![max_setup_7.jpg](https://dev.epicgames.com/community/api/documentation/image/d241b203-f770-4bdc-96af-336ed4ecf5f7)

## Exporting Morph Targets

### Autodesk Maya

1. Select the base mesh(es) and joints to be exported in the viewport. ![maya_export_1.png](https://dev.epicgames.com/community/api/documentation/image/5628bedd-1506-4163-970d-6924c9deae4b)
2. In the *File* menu, choose *Export Selection* (or *Export All* if you want to export everything in the scene regardless of selection). ![maya_export_2.jpg](https://dev.epicgames.com/community/api/documentation/image/93f22430-6bcf-464a-ac51-4b70e6077320)
3. Choose the location and name for the FBX file to export the morph target to and set the appropriate options in the **FBX Export** dialog. For the purposes of exporting morph targets, you must enable the **Animations** checkbox and all of the **Deformed Models** options. ![maya_export_3.jpg](https://dev.epicgames.com/community/api/documentation/image/ef8dd328-b3da-4347-a15c-44ccfa87681a)
4. Click the button to create the FBX file containing the morph target(s).

### Autodesk 3Ds Max

1. Select the base mesh(es) and bones to be exported in the viewport. ![max_export_1.jpg](https://dev.epicgames.com/community/api/documentation/image/dff77161-01fb-4007-80a9-0a2555931b14)
2. In the *File* menu, choose *Export Selected* (or *Export All* if you want to export everything in the scene regardless of selection). ![max_export_2.jpg](https://dev.epicgames.com/community/api/documentation/image/e56308b7-d101-450e-a81b-fa4436d8f3e7)
3. Choose the location and name for the FBX file to export the morph target to and click the button. ![max_export_3.jpg](https://dev.epicgames.com/community/api/documentation/image/e198d92b-e246-4fb6-ac62-927fcc35e249)
4. Set the appropriate options in the **FBX Export** dialog. For the purposes of exporting morph targets, you must enable the **Animations** checkbox and all of the **Deformations** options. ![max_export_4.jpg](https://dev.epicgames.com/community/api/documentation/image/1c4c15c7-b2fd-49ad-866c-bb76cbd13d82)
5. Click the button to create the FBX file containing the morph target(s).

## Importing Morph Targets

The FBX morph target import pipeline allows for importing both a *SkeletalMesh* and morph target all at once. If you import and add morph targets to an existing Skeleton with morph targets already applied, the existing ones will be overridden.

**Skeletal Mesh with Morph Targets**

1. Click the **Import** button in the **Content Browser**. Navigate to and select the FBX file you want to import in the file browser that opens. **Note:** you may want to select in the dropdown to filter out unwanted files. ![Image](https://dev.epicgames.com/community/api/documentation/image/bcbd7dda-cd56-4902-8dd3-3a4f44211ce4)
2. Choose the appropriate settings in the **Import** dialog. Make sure that *Import Morph Targets* is enabled. **Note:** The name of the imported mesh will follow the default [**Naming Rules**](working-with-content/fbx-content-pipeline/fbx-import-options-reference#NamingConventions). See the [**FBX Import Dialog**](working-with-content/fbx-content-pipeline/fbx-import-options-reference) section for complete details of all of the settings. ![Image](https://dev.epicgames.com/community/api/documentation/image/6cb037b6-8079-4b0f-92e4-6994364fa63d)
3. Click the **OK** button to import the mesh and LODs. The resulting mesh, morph target (MorphTargetSet), material(s), and texture(s) will be displayed in the **Content Browser** if the process was successful. You can see the MorphTargetSet that was created to hold the morph target was named after the root bone of the skeleton by default. ![Image](https://dev.epicgames.com/community/api/documentation/image/831578b0-9a69-4ec2-9c50-df4060ac48af) By viewing the imported mesh in Persona and using the **Morph Target Previewer** tab, you can adjust the strength of the imported morph target and see that it is working as expected.

![Image](https://dev.epicgames.com/community/api/documentation/image/5fdf110e-ec21-4498-8350-57eab6cdf52d)

The effect of **Morph Targets** is often subtle, but the control it offers the animator and the believability it adds to a character cannot be overstated.
