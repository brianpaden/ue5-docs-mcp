# RemoveMeshOverlaps

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/RemoveMeshOverlaps

> Application Version: 5.8

### Description

RemoveMeshOverlaps (v1)

Cut away any overlaps between input meshes, creating a set of non-overlapping meshes as output
For example, given meshes w/ order [A, B, C], non-overlapping meshes will be [(A-B)-C, B-C, C]

Input(s) :
DynamicMeshes [Intrinsic] - Dynamic Meshes to remove overlaps from
PerMeshTransforms - Optional transforms for input meshes. Will be baked into output. If not provided, meshes will not be transformed.

Output(s):
DynamicMeshes [Passthrough] - Dynamic Meshes to remove overlaps from

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Fracture |
| Type | FRemoveMeshOverlapsDataflowNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SubtractOrder | Ordering to use when applying subtraction operations. Later meshes will be subtracted from earlier meshes in the ordering. | EDataflowRemoveOverlapsMeshSortOrder | InputOrder |
| bSimplifyNewMeshEdges | Whether to simplify along new edges created by the mesh subtraction operations | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| DynamicMeshes | Dynamic Meshes to remove overlaps from | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)>> |  |
| PerMeshTransforms | Optional transforms for input meshes. Will be baked into output. If not provided, meshes will not be transformed. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| DynamicMeshes | Dynamic Meshes to remove overlaps from | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)>> |  |
