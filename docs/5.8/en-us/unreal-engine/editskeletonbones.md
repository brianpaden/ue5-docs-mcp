# EditSkeletonBones

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/EditSkeletonBones

> Application Version: 5.8

### Description

EditSkeletonBones (v1)
Experimental

Edit skeleton bones properties.

Input(s) :
Skeleton - Skeleton to be edited

Output(s):
Skeleton [Passthrough] - Skeleton to be edited

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Collection |
| Tags | Edit skeleton bones |
| Type | [FDataflowCollectionEditSkeletonBonesNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowCollectionEditSkeletonB-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VertexGroup | Target group in which the attributes are stored | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Skeleton | Skeleton to be edited | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeleton?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Skeleton | Skeleton to be edited | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeleton?application_version=5.8)> |  |
