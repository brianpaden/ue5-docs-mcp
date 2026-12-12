# GetMeshBoundingSphere

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetMeshBoundingSphere

> Application Version: 5.8

### Description

GetMeshBoundingSphere (v1)

Get the local geometric bounding sphere of a dataflow mesh

Input(s) :
Mesh [Intrinsic] - Dataflow mesh to compute the bounding sphere from

Output(s):
BoundingSphere - Geometric bounding sphere of the input dataflow mesh
Center - Center of the resulting bounding sphere
Radius - Radius of the resulting bounding sphere in centimers

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Mesh |
| Tags | Bounds Size Dimensions Extents Center |
| Type | [FGetMeshBoundingSphereDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FGetMeshBoundingSphereDataflowNo-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Dataflow mesh to compute the bounding sphere from | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingSphere | Geometric bounding sphere of the input dataflow mesh | [FSphere](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Center | Center of the resulting bounding sphere | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Radius | Radius of the resulting bounding sphere in centimers | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
