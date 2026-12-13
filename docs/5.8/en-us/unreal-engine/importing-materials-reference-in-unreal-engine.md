# Importing Materials Reference

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/importing-materials-reference-in-unreal-engine

> Application Version: 5.8

Reference guide for importing materials.

We're using reference images from **3DS Max** and **Maya** throughout this reference guide. Although there are other 3D modeling applications available for your use, this reference guide only covers 3DS Max and Maya.

> [!WARNING]
> The Unreal Engine FBX import pipeline uses **FBX 2020.2**. Using a different version during export may result in incompatibilities.

## Supported Materials

Unreal Engine's FBX pipeline supports the following materials:

### Autodesk Maya

*Surface* Anisotropic
 *Blinn* Lambert
 *Phong* Phone E

### Autodesk 3Ds Max

*Standard* Multi/Sub-Object

> [!WARNING]
> Only basic materials are supported by Unreal Engine's FBX pipeline. Uncommon map (texture) types will not be imported.

## Material Naming

The engine names materials in correlation with the originating application.

### Autodesk Maya

For Maya, the material name in Unreal Editor is transferred from the name of the shading engine applied to the mesh in Maya.

![mat_name_maya.jpg](https://dev.epicgames.com/community/api/documentation/image/b65db7a7-6979-483a-bb14-451978537a64)

### Autodesk 3Ds Max

For 3dsMax, the material name in Unreal Editor is transferred directly from the name of the material applied to the mesh in 3dsMax.

![mat_name_max.jpg](https://dev.epicgames.com/community/api/documentation/image/6cc89a09-ee8a-41b6-8877-7a27451edf00)

## Material Ordering

If material order is important, content creators can specify imported material order by using the **\*\_skin##** naming convention.

For example, order can be established by naming materials accordingly:

- `M_ExampleMesh_skin00`
- `M_ExampleMesh_skin01`

## Importing Meshes with Multiple Materials

Unreal Engine's FBX pipeline can import meshes with multiple materials.

### Autodesk Maya

Maya is pretty straightforward when it comes to the use of multiple materials on a mesh. You simply select the faces of the mesh you want to have the material applied to and then apply the material.

![mat_mult_maya.jpg](https://dev.epicgames.com/community/api/documentation/image/c3909d6b-87c2-49d6-bd3f-f8b6524b491d)

![mat_mult_maya_result.jpg](https://dev.epicgames.com/community/api/documentation/image/7f95b4c5-9266-4b61-867e-28e210bd8e19)

A material will be created in Unreal Editor for each material applied to the mesh in Maya, and the imported mesh will have material slots for each of these materials. When applied to the mesh, the materials will only affect the corresponding polygons of the mesh (just as they did in Maya).

### Autodesk 3Ds Max

In 3dsMax, multiple materials are handled by the use of a **Multi/Sub-Object** material. Each face of a mesh has a *Material ID* and each Standard material within the Multi/Sub-Object material is applied to the corresponding *Material ID*.

![mat_multi_max.jpg](https://dev.epicgames.com/community/api/documentation/image/310e0589-cbc7-48a0-bab4-4fd868279a67)

![mat_multi_max_result.jpg](https://dev.epicgames.com/community/api/documentation/image/0722cc36-00d8-4735-a7e6-e48fb8d8c48b)

A material will be created in Unreal Editor for each of the Standard materials within the Multi/Sub-Object material and the imported mesh will have material slots for each of these materials. When applied to the mesh, the materials will only affect the corresponding polys of the mesh, just as they did in 3dsMax.

## Importing Textures

If the material has a texture assigned as either a diffuse or normal map in the 3D application, those textures will be imported into Unreal Engine as long as the **Import Textures** setting is enabled.
