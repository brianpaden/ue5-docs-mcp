# ComputeVolumeStatsData

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ComputeVolumeStatsData

> Application Version: 5.8

### Description

ComputeVolumeStatsData (v1)

Compute information about the volume of a collection specific transform or root

Input(s) :
Collection [Intrinsic] - Collection to collect the stats from
TransformIndex - Selection to consider , if set to -1 or not a valid transform in the collection, the root will be considered

Output(s):
Collection [Passthrough] - Collection to collect the stats from
GeometryVolume - Volume of the geometry in cm3
ConvexVolume - Volume of the single wrapping convex around the geometry in cm3
VolumeRatio - Ratio of the geometry volume in relation to the wrapping convex volume ( GeometryVolume / ConvexVolume )
VolumePercentage - Percentage of the geometry volume in relation to the wrapping convex volume ( GeometryVolume / ConvexVolume \* 100 )
EmptySpaceCubeSize - Cube size of the empty space volume (cubic root of the volume = Edge size of a cube of similar volume)

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Utilities |
| Tags | collection empty space percent size convex geometry |
| Type | [FComputeVolumeStatsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FComputeVolumeStatsDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to collect the stats from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| TransformIndex | Selection to consider , if set to -1 or not a valid transform in the collection, the root will be considered | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | -1 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to collect the stats from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| GeometryVolume | Volume of the geometry in cm3 | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| ConvexVolume | Volume of the single wrapping convex around the geometry in cm3 | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| VolumeRatio | Ratio of the geometry volume in relation to the wrapping convex volume ( GeometryVolume / ConvexVolume ) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| VolumePercentage | Percentage of the geometry volume in relation to the wrapping convex volume ( GeometryVolume / ConvexVolume \* 100 ) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| EmptySpaceCubeSize | Cube size of the empty space volume (cubic root of the volume = Edge size of a cube of similar volume) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
