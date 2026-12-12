# SplitMeshIslands

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SplitMeshIslands

> Application Version: 5.8

### Description

SplitMeshIslands (v1)

Split a mesh into a connected islands

Input(s) :
Mesh [Intrinsic] - Mesh input

Output(s):
Meshes - Meshes output

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Type | [FSplitMeshIslandsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FSplitMeshIslandsDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SplitMethod | Whether to consider coincident vertices as connected even if the topology does not connect them | [EDataflowMeshSplitIslandsMethod](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/EDataflowMeshSplitIslandsMethod?application_version=5.8) | ByMeshTopology |
| ConnectVerticesThreshold | Vertices closer than this distance are considered to be overlapping | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.001000 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Mesh input | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Meshes | Meshes output | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)>> |  |
