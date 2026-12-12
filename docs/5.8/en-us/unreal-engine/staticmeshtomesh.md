# StaticMeshToMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/StaticMeshToMesh

> Application Version: 5.8

### Description

StaticMeshToMesh (v2)

Converts a StaticMesh into a DataflowMesh

Input(s) :
StaticMesh - StaticMesh to convert

Output(s):
Mesh - Output Dataflow mesh

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Type | [FStaticMeshToMeshDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FStaticMeshToMeshDataflowNode_v2?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bUseHiRes | Output the HiRes representation, if set to true and HiRes doesn't exist it will output empty mesh | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| LODLevel | Specifies the LOD level to use | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| StaticMesh | StaticMesh to convert | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UStaticMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UStaticMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output Dataflow mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
