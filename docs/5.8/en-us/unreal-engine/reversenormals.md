# ReverseNormals

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ReverseNormals

> Application Version: 5.8

### Description

ReverseNormals (v1)

Reverse the geometry's normals or/and winding order of the simulation or/and render meshes stored in the cloth collection.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Reverse Simulation Render Mesh Normals |
| Type | [FChaosClothAssetReverseNormalsNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetReverseNormalsNo-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SimPatterns | List of sim patterns to apply the operation on. All patterns will be used if left empty. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |
| bReverseSimMeshNormals | Whether to reverse the simulation mesh normals. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bReverseSimMeshWindingOrder | Whether to reverse the simulation mesh triangles' winding order. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| RenderPatterns | List of render patterns to apply the operation on. All patterns will be used if left empty. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |
| bReverseRenderMeshNormals | Whether to reverse the render mesh normals. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bReverseRenderMeshWindingOrder | Whether to reverse the render mesh triangles' winding order. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
