# MedialToAnimSkeleton

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MedialToAnimSkeleton

> Application Version: 5.8

### Description

MedialToAnimSkeleton (v2)

Convert Medial Skeleton to Animation Skeleton Dataflow Node V 2

Input(s) :
MedialSkeleton [Intrinsic] - Medial skeleton of input mesh
AvoidIntersectingMesh - If provided, edges not intersecting this mesh will be preferred for inclusion in the skeleton
RootSelectionPoint - When SelectRootMethod is ClosestToPoint, find the closest cluster to this point
RootSelectionDirection - When SelectRootMethod is FarthestInDirection, the direction to search along
RootClusterIndex - If non-negative, the index of the medial axis cluster (sphere) to use as the root of the Skeleton
bAddCustomAnimationRoot - If true, add an extra root bone at CustomAnimationRootPosition, unrelated to any medial skeleton cluster
CustomAnimationRootPosition - The world-space position for the custom root bone. Only used when bAddCustomAnimationRoot is true.

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | SkeletonUtil |
| Tags | Skeletal Conversion |
| Type | FConvertMedialSkeletonToAnimationSkeletonDataflowNode\_v2 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| EdgeWeightMethod |  | EDataflowMedialSkeletonConversionEdgeWeightMethod | ArrayOrder |
| MergeDisconnectedMethod |  | EDataflowMedialSkeletonConversionMergeDisconnectedMethod | ConnectClosestBones |
| SelectRootMethod | Method to automatically select the root cluster when RootClusterIndex is not specified | EDataflowMedialSkeletonConversionSelectRootMethod | ArrayOrder |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MedialSkeleton | Medial skeleton of input mesh | [FDataflowMedialSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowMedialSkeleton/FDataflowMedialSkeleton?application_version=5.8) | () |
| AvoidIntersectingMesh | If provided, edges not intersecting this mesh will be preferred for inclusion in the skeleton | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| RootSelectionPoint | When SelectRootMethod is ClosestToPoint, find the closest cluster to this point | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| RootSelectionDirection | When SelectRootMethod is FarthestInDirection, the direction to search along | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=-1.000000) |
| RootClusterIndex | If non-negative, the index of the medial axis cluster (sphere) to use as the root of the Skeleton | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | -1 |
| bAddCustomAnimationRoot | If true, add an extra root bone at CustomAnimationRootPosition, unrelated to any medial skeleton cluster | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| CustomAnimationRootPosition | The world-space position for the custom root bone. Only used when bAddCustomAnimationRoot is true. | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Skeleton |  | [FDataflowSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowSkeleton?application_version=5.8) |  |
