# SkeletonAssetTerminal

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SkeletonAssetTerminal

> Application Version: 5.8

### Description

SkeletonAssetTerminal (v1)

Dataflow terminal node to save a skeleton asset

Input(s) :
SourceSkeleton - Source Skeleton used to override the skeleton asset
SkeletonAsset - Skeleton Asset to be saved

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Terminal |
| Type | FSkeletonAssetTerminalNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SourceSkeleton | Source Skeleton used to override the skeleton asset | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeleton?application_version=5.8)> | None |
| SkeletonAsset | Skeleton Asset to be saved | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeleton?application_version=5.8)> | None |
