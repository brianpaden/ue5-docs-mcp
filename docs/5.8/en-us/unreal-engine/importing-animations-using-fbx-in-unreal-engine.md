# Importing Animations Using FBX

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-animations-using-fbx-in-unreal-engine

> Application Version: 5.8

Learn how to import animations.

We can import animations into Unreal Engine from external 3D modeling applications, such as **3DS Max**, **Maya** or **Blender**. Although we're using 3DS Max and Maya to illustrate this lesson's goal, you can import animations into Unreal Engine from any 3D modeling application with a save feature.

> [!NOTE]
> Before getting started: Please make sure you have access to a 3D modeling application.

## Goals

The focus of this guide is to show you how to import animations from external 3D modeling programs.

## Objectives

After going through this guide, you'll know:

- How to export animations from external 3D modeling applications.
- How to import animations into Unreal Editor from external 3D modeling applications.

> [!WARNING]
> The Unreal Engine FBX import pipeline uses **FBX 2020.2**. Using a different version during export may result in incompatibilities.

## Exporting Animations

Animations must be exported individually with one animation per skeletal mesh in a single file.

### Autodesk Maya

1. Select the joints to be exported in the viewport. ![maya_export_1.jpg](https://dev.epicgames.com/community/api/documentation/image/1506f7dc-acf0-43d1-848a-ffeebed1c97f)
2. In the **File** menu, choose **Export Selection** (or **Export All** if you want to export everything in the scene regardless of selection). ![maya_export_2.jpg](https://dev.epicgames.com/community/api/documentation/image/c467b476-d15b-4b7f-a0d4-943b0826c5f5)
3. Choose the location and name for the FBX file to export the animation to and set the appropriate options in the **FBX Export** dialog. For the purposes of exporting animations, you must enable the **Animations** checkbox. ![maya_export_3.jpg](https://dev.epicgames.com/community/api/documentation/image/e529e645-35be-495b-a873-7e0b5b6ecdef)
4. Click the button to create the FBX file containing the mesh(es).

### Autodesk 3Ds Max

1. Select the bones corresponding to the animation to be exported in the viewport. ![max_export_1.jpg](https://dev.epicgames.com/community/api/documentation/image/844f1c59-4570-42f9-b853-a69886809865)
2. In the **File** menu, choose **Export Selected** (or **Export All** if you want to export everything in the scene regardless of selection). ![max_export_2.jpg](https://dev.epicgames.com/community/api/documentation/image/020a6290-3c31-419c-85b5-d601d2215941)
3. Choose the location and name for the FBX file to export the animation to and click the button. ![max_export_3.jpg](https://dev.epicgames.com/community/api/documentation/image/bf26f665-8cea-4fa6-b942-44477daace70)
4. Set the appropriate options in the **FBX Export** dialog. For the purposes of exporting animations, you must enable the **Animations** checkbox. ![max_export_4.jpg](https://dev.epicgames.com/community/api/documentation/image/95209939-1aa1-48cf-81ad-14434dec25d7)
5. Click the button to create the FBX file containing the mesh(es).

## Importing Animations

Unreal Engine's FBX animation import pipeline allows content developers to import animations with or without skeletal meshes.

### Importing Animation with Skeletal Mesh

1. In the **Content Browser**, click the **Import** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/e1ad16be-6320-4f93-91e7-74a18feb2074)
2. Locate and select the FBX file you want to import. ![Image](https://dev.epicgames.com/community/api/documentation/image/6e3376a2-9f9f-44fb-afc3-7ccafe68f2f5)
3. Click **Open** to begin importing the FBX file you want to import to your project.
4. Update the appropriate settings in the **FBX Import Options** dialog. > [!NOTE] > Default settings should be sufficient when importing a mesh that doesn't share an existing skeleton. When importing LODs, the name of the imported mesh will follow default [Naming Conventions](working-with-content/fbx-content-pipeline/fbx-import-options-reference#NamingConventions). Refer to our [FBX Import Dialog](working-with-content/fbx-content-pipeline/fbx-import-options-reference) documentation for additional information about all of the settings. ![Image](https://dev.epicgames.com/community/api/documentation/image/307d2f66-7f8a-4e4e-ba6f-f9bbb76afc7a) There are two import buttons available to us in the FBX Importer. The first option we have is the Import button, allowing us to import the currently selected FBX file with our specified settings. The second option we have is the Import All button, allowing us to import all of the currently selected FBX files with our specified settings. > [!NOTE] > For more information on the settings available to us in the FBX Importer, go to the [FBX Import Options Reference](working-with-content/fbx-content-pipeline/fbx-import-options-reference) page.
5. Clicking **Import** or **Import All** adds your meshes to the project.
6. The imported skeletal mesh and animations appear inside the **Content Browser** if the process succeeded. ![Image](https://dev.epicgames.com/community/api/documentation/image/b7cbbb30-eb8e-44d8-8adc-16c62bfe2345) > [!NOTE] > By default, the AnimationSequence created to hold the imported animation is named after the skeleton's root bone.

### Importing Animation without Skeletal Mesh

> [!NOTE]
> Unreal Engine allows content creators to import multiple animations in a single FBX file; however, many DCC tools (such as 3ds Max and Maya) do no support the saving of multiple animations to a single file. If you export from supporting applications (such as Motion Builder), Unreal Engine will import all of the animations contained in that file.

Before beginning this section, you'll need an **AnimationSequence** to import the animation into. Animation sequences can be created through the **Content Browser** or directly in the **AnimationSequence Editor**.

1. Inside the editor, click the **Import** button. ![Image](https://dev.epicgames.com/community/api/documentation/image/95bcea72-e3c3-4fd1-9759-37fd2d48997b)
2. Locate and **select** the FBX file you want to import. ![Image](https://dev.epicgames.com/community/api/documentation/image/ddfbbced-0d7f-4344-b813-3ff5a2f8c682)
3. Click **Open** to begin importing the FBX file you want to import to your project.
4. Update the appropriate settings in the **FBX Import Options** dialog. > [!NOTE] > Default settings should be sufficient when importing a mesh that doesn't share an existing skeleton. When importing LODs, the name of the imported mesh will follow default naming conventions. Refer to our [FBX Import Dialog](working-with-content/fbx-content-pipeline/fbx-import-options-reference) documentation for additional information about all of the settings. ![Image](https://dev.epicgames.com/community/api/documentation/image/fe35374d-cd0d-464e-9e13-50d3c56fd3e4) > [!WARNING] > You must specify an existing skeleton when importing animations individually.
5. The imported skeletal mesh and animations appear inside the **Content Browser** if the process succeeded. ![Image](https://dev.epicgames.com/community/api/documentation/image/611d9df6-4a17-404b-871d-7d5a4edef7d8) > [!NOTE] > By default, the AnimationSequence created to hold the imported animation is named after the skeleton's root bone.

Now that we've reached the end of this guide, you've learned:

✓ How to export animations from external 3D modeling applications.  
✓ How to import animations into Unreal Editor from external 3D modeling applications.
