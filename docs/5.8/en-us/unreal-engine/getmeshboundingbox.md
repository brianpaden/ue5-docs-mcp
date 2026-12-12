# GetMeshBoundingBox

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetMeshBoundingBox

> Application Version: 5.8

### Description

GetMeshBoundingBox (v2)

Get the local geometric bounding box of a dataflow mesh

Input(s) :
Mesh - dynamic mesh to compute the bouning box from

Output(s):
BoundingBox - Geometric bounding box of the input dynamic mesh
Center - Center of the resulting bounding box
Dimensions - Dimensions of the resulting bounding box in centimers

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh |
| Tags | Bounds Size Dimensions Extents Center |
| Type | [FGetMeshBoundingBoxDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FGetMeshBoundingBoxDataflowNode_-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | dynamic mesh to compute the bouning box from | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingBox | Geometric bounding box of the input dynamic mesh | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Center | Center of the resulting bounding box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Dimensions | Dimensions of the resulting bounding box in centimers | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
