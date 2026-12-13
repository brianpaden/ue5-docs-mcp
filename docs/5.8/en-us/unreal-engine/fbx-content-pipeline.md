# FBX Content Pipeline

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/fbx-content-pipeline

> Application Version: 5.8

Information on using the FBX content import pipeline for meshes, animations, materials, and textures.

Unreal Engine supports a variety of file formats for importing content into your project.

FBX is a flexible file format that is owned by Autodesk and provides interoperability between digital content creation (DCC) applications. Some applications such as Autodesk Motionbuilder support the format natively. While others such as Autodesk Maya, Autodesk 3ds Max, and Blender support the format using FBX plugins.

The advantages of the Unreal FBX Import pipeline over other importing methods are:

* Using a single file format for Static Mesh, Skeletal Mesh, animation, and morph targets.
* Importing multiple LODs and Morphs/Blendshapes in one import operation.
* Importing Material and Texture assets, and automatically applying them to Static Meshes.

> [!WARNING]
>
> The Unreal Engine FBX import pipeline uses **FBX 2020.2**. Using a different version during export may result in incompatibilities.

- [FBX Animation Pipeline](fbx-animation-pipeline-in-unreal-engine.md) — Setting up, exporting, and importing animations for Skeletal Meshes using the FBX content pipeline.

- [FBX Asset Metadata Pipeline](fbx-asset-metadata-pipeline-in-unreal-engine.md) — Describes how to get custom user-defined attributes into Unreal Engine through FBX, and how to work with them in the Unreal Editor using Blueprints and Python.

- [FBX Import Options Reference](fbx-import-options-reference-in-unreal-engine.md) — Explanations of the options available in the FBX Import Options dialog.

- [FBX Material Pipeline](fbx-material-pipeline-in-unreal-engine.md) — Guide to transferring basic materials and textures with meshes using the FBX content pipeline.

- [FBX Morph Target Pipeline](fbx-morph-target-pipeline-in-unreal-engine.md) — Creating and importing Morph Targets for Skeletal Meshes using the FBX content pipeline.

- [FBX Scene Import](fbx-scene-import-in-unreal-engine.md) — Using Import Into Level to bring full FBX scenes into Unreal Engine.

- [FBX Skeletal Mesh Pipeline](fbx-skeletal-mesh-pipeline-in-unreal-engine.md) — Setting up, exporting, and importing Skeletal Meshes using the FBX content pipeline.

- [FBX Static Mesh Pipeline](fbx-static-mesh-pipeline-in-unreal-engine.md) — Setting up, exporting, and importing Static Meshes using the FBX content pipeline.

- [FBX Import Errors](fbx-import-errors-in-unreal-engine.md) — Descriptions of errors generated during importing FBX files.
