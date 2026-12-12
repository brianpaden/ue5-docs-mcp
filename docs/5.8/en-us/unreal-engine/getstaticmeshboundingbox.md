# GetStaticMeshBoundingBox

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetStaticMeshBoundingBox

> Application Version: 5.8

### Description

GetStaticMeshBoundingBox (v1)

Get the local geometric bounding box a static mesh

Input(s) :
StaticMesh - Static Mesh to compute the bouning box from

Output(s):
BoundingBox - Geometric bounding box of the input Static Mesh
Center - Center of the resulting bounding box
Dimensions - Dimensions of the resulting bounding box in centimers

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Static Mesh |
| Tags | Bounds Size Dimensions Extents Center |
| Type | FGetStaticMeshBoundingBoxDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| StaticMesh | Static Mesh to compute the bouning box from | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UStaticMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UStaticMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingBox | Geometric bounding box of the input Static Mesh | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Center | Center of the resulting bounding box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Dimensions | Dimensions of the resulting bounding box in centimers | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
