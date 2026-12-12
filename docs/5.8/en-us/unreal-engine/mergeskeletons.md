# MergeSkeletons

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MergeSkeletons

> Application Version: 5.8

### Description

MergeSkeletons (v1)

Merges an array of skeletons into a single skeleton

Input(s) :
Skeletons - Skeletons to merge together
SharedRootPosition - World-space position of the shared root bone added to the merged skeleton
bPreserveBoneNames - Whether to attempt to preserve the names of the bones from the input skeleton. Otherwise, bones will be simply numbered.

Output(s):
MergedSkeleton - The merged skeleton

### Information

|  |  |
| --- | --- |
| Module | [DataflowEngine](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine?application_version=5.8) |
| Category | Skeleton |
| Tags | Append Merge Combine |
| Type | FMergeSkeletonsDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Skeletons | Skeletons to merge together | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FDataflowSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowSkeleton?application_version=5.8)> |  |
| SharedRootPosition | World-space position of the shared root bone added to the merged skeleton | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| bPreserveBoneNames | Whether to attempt to preserve the names of the bones from the input skeleton. Otherwise, bones will be simply numbered. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MergedSkeleton | The merged skeleton | [FDataflowSkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FDataflowSkeleton?application_version=5.8) |  |
