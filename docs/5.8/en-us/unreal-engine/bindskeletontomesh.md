# BindSkeletonToMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/BindSkeletonToMesh

> Application Version: 5.8

### Description

BindSkeletonToMesh (v2)

Bind Skeleton to Mesh Dataflow Node V 2

Input(s) :
Mesh [Intrinsic] - Mesh to add an animation skeleton to
Stiffness - Stiffness of binding. Lower values allow more distant bones to contribute more
MaxInfluences - Maximum bones that will influence each vertex
VoxelResolution - The resolution of the voxel grid if doing geodesic voxel binding

Output(s):
Mesh [Passthrough] - Mesh to add an animation skeleton to

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | SkeletonUtil |
| Tags | Skeletal Conversion |
| Type | FBindSkeletonToMeshDataflowNode\_v2 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BindMethod | Binding method to use | EDataflowBindSkeletonMethod | DirectDistance |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Mesh to add an animation skeleton to | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| Skeleton |  | [FDataflowSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowSkeleton?application_version=5.8) | () |
| Stiffness | Stiffness of binding. Lower values allow more distant bones to contribute more | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.200000 |
| MaxInfluences | Maximum bones that will influence each vertex | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 5 |
| VoxelResolution | The resolution of the voxel grid if doing geodesic voxel binding | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 256 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Mesh to add an animation skeleton to | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
