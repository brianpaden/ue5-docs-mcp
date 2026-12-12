# MakeDataflowMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MakeDataflowMesh

> Application Version: 5.8

### Description

MakeDataflowMesh (v1)

Create a UDataflow mesh from an input UDynamicMesh and material array

Input(s) :
InMesh [Intrinsic] - DynamicMesh input
InMaterials [Intrinsic] - Materials input

Output(s):
Mesh - DataflowMesh output

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh|Utilities |
| Type | [FMakeDataflowMeshDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMakeDataflowMeshDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| InMesh | DynamicMesh input | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> | None |
| InMaterials | Materials input | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UMaterialInterface](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UMaterialInterface?application_version=5.8)>> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | DataflowMesh output | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
