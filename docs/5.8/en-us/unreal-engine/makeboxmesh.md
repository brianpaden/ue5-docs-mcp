# MakeBoxMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/makeboxmesh

> Application Version: 5.8

MakeBoxMesh (v2) Make a box mesh Output(s): Mesh - Output mesh

### Description

MakeBoxMesh (v2)

Make a box mesh

Output(s):
Mesh - Output mesh

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Generators|Mesh |
| Type | FMakeBoxMeshDataflowNode\_v2 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Center | Center of box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| Size | Size of box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=100.000000,Y=100.000000,Z=100.000000) |
| SubdivisionsX | Subdivisions in X | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 3 |
| SubdivisionsY | Subdivisions in Y | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 3 |
| SubdivisionsZ | Subdivisions in Z | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 3 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
