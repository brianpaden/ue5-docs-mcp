# Materials

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-engine-materials

> Application Version: 5.8

Controlling the appearance of surfaces in the world using shaders.

**Materials** in Unreal Engine define the surface properties of the objects in your scene. In the broadest sense, you can think of a Material as the "paint" that is applied to a mesh to control its visual appearance.

In more technical terms, Materials tell the render engine exactly how a surface should interact with the light in your scene. Materials define every aspect of the surface including color, reflectivity, bumpiness, transparency, and so on. These calculations are done using data that is input to the Material from a variety of images (textures) and node-based **Material expressions**, as well as from various [property settings](unreal-engine-material-properties.md) inherent to the Material itself.

## Getting Started

Material creation is a broad topic, and the node-based workflow allows you to create an almost infinite variety of surface types. Beginners are recommended to start with the pages linked in this section. The Essential Material Concepts and Physically Based Materials pages introduce the theory and ideas that form the foundation of Material creation in Unreal Engine. The Material Editor User Guide is a set of tool-based documentation that teaches practical aspects of using the Material Editor.

- [Essential Material Concepts](essential-unreal-engine-material-concepts.md) — An introductory document on Materials in Unreal Engine.

- [Designing Visuals, Rendering, and Graphics](designing-visuals-rendering-and-graphics-with-unreal-engine.md) — Rendering subsystem including lighting and shadowing, materials and textures, visual effects, and post processing.

- [Physically Based Materials](physically-based-materials-in-unreal-engine.md) — An overview of the primary physically based Material inputs and how best to use them.

- [Material Editor Guide](unreal-engine-material-editor-user-guide.md) — Learn about Unreal Engine's node-based material editor to create materials which define the appearance and surface properties of objects in your scene.

- [Material Properties](unreal-engine-material-properties.md) — An introductory document on Material Properties in Unreal Engine.

- [Material Inputs](material-inputs-in-unreal-engine.md) — An in-depth look at the various inputs available on a Material and how they are used.

- [Material Data Types](material-data-types-in-unreal-engine.md) — An introduction to the four types of float data in the Material Editor

## Substrate Material Framework

- [Substrate Materials](substrate-materials-in-unreal-engine.md) — Topics and reference about using the Substrate Materials framework.

- [Substrate Materials](substrate-materials-in-unreal-engine.md) — Topics and reference about using the Substrate Materials framework.

- [Substrate Materials](substrate-materials-in-unreal-engine.md) — Topics and reference about using the Substrate Materials framework.

## Material Workflow Concepts

Once you understand the basic principles behind Material creation, the documents in this section are strongly recommended as a next step. **Material Instances** and **Material Functions** are foundational topics in Material creation, and help you optimize your workflow to save time and avoid doing the same work twice. Material Instances allow you or other artists on your team to quickly and easily customize Materials to produce multiple variations (or instances) from a single parent Material. Material Functions allow you to package parts of a Material graph into a single node, and share it to a common library for reuse in other Materials.

- [Material Instances](instanced-materials-in-unreal-engine.md) — Hierarchical Material relationships help you alter the behavior and appearance of child Materials without recompiling the shader.

- [Material Functions](material-functions-in-unreal-engine.md) — Snippets of Material that you can save in packages and reuse across multiple Materials.

- [Layered Materials](layering-materials-in-unreal-engine.md) — Two methods for layering Materials to create complex, unique surfaces.

## Tutorials Index

The pages in this section are step-by-step, project-based documents that walk you through some specific aspect of Material creation in Unreal Engine. For example: [Animating UV Coordinates](animating-uv-coordinates-in-unreal-engine.md) or [Using Texture Masks](using-texture-masks-in-unreal-engine.md).

- [Materials Tutorials](unreal-engine-materials-tutorials.md) — Tutorials demonstrating various aspects of Material creation in Unreal Engine.

## Material Reference Pages

The [Material Editor](unreal-engine-material-editor-user-guide.md) provides dozens of **Material Expressions** and **Functions**, each meant to perform some specific task in your Material graph. If you are looking for information about how and when to use a specific node, start with the pages linked below. The Material Expression and Function reference pages are organized according to their categories in the Materials palette — for example, Blends, Gradients, Math, Coordinates, and so on.

- [Material Expressions Reference](unreal-engine-material-expressions-reference.md) — Reference for all Material expressions available for use in the Material Editor.

- [Material Functions Reference](unreal-engine-material-functions-reference.md) — Reference pages for each of the default Material Functions, organized by category.

- [Material Editor UI](unreal-engine-material-editor-ui.md) — A breakdown of the Material Editor user interface.

- [Material Instance Editor UI](unreal-engine-material-instance-editor-ui.md) — Guide to using the Material Instance Editor for modifying MaterialInstanceConstants.

## Additional Concepts and Tools

Materials pages that do not fit more precisely into another category are found below. Many of these are intermediate to advanced topics that allow you to progress beyond the basics of Material creation and begin to develop more sophisticated Materials for your projects.

- [Bent Normal Maps](bent-normal-maps-in-unreal-engine.md) — An overview of using Bent Normal maps in Unreal Engine.

- [Bump Mapping Without Tangent Space](bump-mapping-without-tangent-space-in-unreal-engine.md) — How to achieve bump mapping from 3D procedural shaders where classic tangent space does not work.

- [Curve Atlases in Materials](curve-atlases-in-unreal-engine-materials.md) — Curve Atlases store a combination of Curve assets that enables you to access Curve Linear Color data through your Materials.

- [Customized UVs](customized-uvs-in-unreal-engine-materials.md) — Feature that allows running calculations in the vertex shader to increase performance over running them per-pixel.

- [Material Analyzer](unreal-engine-material-analyzer-tool.md) — This page describes how to locate and use the Material Analyzer tool.

- [Refraction Using Pixel Normal Offset](refraction-using-pixel-normal-offset-in-unreal-engine.md) — Overview of the Refraction Mode for Pixel Normal Offset in your Materials.

- [Storing Custom Data in Materials Per-Primitive](storing-custom-data-in-unreal-engine-materials-per-primitive.md) — An overview of the Custom Primitive Data workflow for storing custom data per primitive that's accessible through Blueprint.

- [Lit Translucency](lit-translucency-in-unreal-engine.md) — Explanation of how translucent surfaces are lit and cast shadows including self-shadows.
