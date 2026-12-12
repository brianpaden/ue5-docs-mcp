# CollectionToMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionToMesh

> Application Version: 5.8

### Description

CollectionToMesh (v2)

Converts a Collection to a DataflowMesh

Input(s) :
Collection [Intrinsic] - Collection to convert
Materials - Material array from the static mesh
TransformSelection - Geometry on or under selected bones will be appended to the output mesh. If not connected, all geometry will be processed.

Output(s):
Mesh - Output dataflow mesh

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Type | [FCollectionToMeshDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FCollectionToMeshDataflowNode_v2?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bCenterPivot | Whether to translate the mesh geometry to be centered around its bounding box. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bWeldVertices | Whether the processed mesh will have edges at normal/UV/color seams welded so they are treated as one edge during processing. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bPreserveIsolatedVertices | Whether to preserve isolated vertices which aren't used by any triangles. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to convert | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Materials | Material array from the static mesh | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UMaterialInterface](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UMaterialInterface?application_version=5.8)>> |  |
| TransformSelection | Geometry on or under selected bones will be appended to the output mesh. If not connected, all geometry will be processed. | [FDataflowTransformSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowTransformSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output dataflow mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
