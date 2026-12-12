# MeshMedialSkeletonSampling

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MeshMedialSkeletonSampling

> Application Version: 5.8

### Description

MeshMedialSkeletonSampling (v2)

Sample the medial skeleton of a target Dataflow mesh

Input(s) :
TargetMesh [Intrinsic] - Dataflow mesh to sample skeleton on
MaxSpheres - Stop at this sphere count
MinClusterErrorToSplit - Do not split a cluster if its max error is below this threshold
MinClusterSizeToKeep - Clusters with fewer vertices than this will be discarded
bSplitClustersIfEdgesIntersectSurface - Whether to test medial skeleton edges for intersection w/ the input surface, and try to refine where these intersections are found
ErrorScaleNearEdgeSurfaceIntersection - Factor to scale vertex error near skeleton-edge/input-surface intersections
PosErrorWt - Weight for the position error term. Relative to plane error term, so normal and position error weights sum to 1. Should be in the (0,1] range.

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | MedialSkeletonSampling |
| Type | [FMeshMedialSkeletonSamplingDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMeshMedialSkeletonSamplingDataf-_1?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TargetMesh | Dataflow mesh to sample skeleton on | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| MaxSpheres | Stop at this sphere count | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1000 |
| MinClusterErrorToSplit | Do not split a cluster if its max error is below this threshold | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 10.000000 |
| MinClusterSizeToKeep | Clusters with fewer vertices than this will be discarded | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 4 |
| bSplitClustersIfEdgesIntersectSurface | Whether to test medial skeleton edges for intersection w/ the input surface, and try to refine where these intersections are found | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| ErrorScaleNearEdgeSurfaceIntersection | Factor to scale vertex error near skeleton-edge/input-surface intersections | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 10.000000 |
| PosErrorWt | Weight for the position error term. Relative to plane error term, so normal and position error weights sum to 1. Should be in the (0,1] range. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.200000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MedialSkeleton |  | [FDataflowMedialSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowMedialSkeleton/FDataflowMedialSkeleton?application_version=5.8) |  |
| MedialSpheres |  | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FSphere](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
