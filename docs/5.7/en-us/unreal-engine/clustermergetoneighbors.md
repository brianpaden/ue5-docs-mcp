# ClusterMergeToNeighbors

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ClusterMergeToNeighbors

> Application Version: 5.8

### Description

ClusterMergeToNeighbors (v1)

Merge selected bones to their neighbors

Input(s) :
Collection [Intrinsic] - Collection on which to merge bones into a neighboring cluster
TransformSelection - Bone selection
MinVolumeCubeRoot - Size (cube root of volume) of minimum desired post-merge clusters; if > 0, selected clusters may be merged multiple times until the cluster size is above this value
bOnlyToConnected - Whether to only allow clusters to merge if their bones are connected in the proximity graph
bOnlySameParent - Whether to only allow clusters to merge if they have the same parent bone

Output(s):
Collection [Passthrough] - Collection on which to merge bones into a neighboring cluster

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Cluster |
| Type | [FClusterMergeToNeighborsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FClusterMergeToNeighborsDataflow-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| NeighborSelectionMethod | Method to choose which neighbor to merge | [EClusterNeighborSelectionMethodEnum](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/EClusterNeighborSelectionMethodE-?application_version=5.8) | Dataflow\_ClusterNeighborSelectionMethod\_LargestNeighbor |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection on which to merge bones into a neighboring cluster | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| TransformSelection | Bone selection | [FDataflowTransformSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowTransformSelection?application_version=5.8) | () |
| MinVolumeCubeRoot | Size (cube root of volume) of minimum desired post-merge clusters; if > 0, selected clusters may be merged multiple times until the cluster size is above this value | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| bOnlyToConnected | Whether to only allow clusters to merge if their bones are connected in the proximity graph | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bOnlySameParent | Whether to only allow clusters to merge if they have the same parent bone | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection on which to merge bones into a neighboring cluster | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
