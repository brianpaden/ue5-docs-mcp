# MeshToSkeletalMeshTerminal

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MeshToSkeletalMeshTerminal

> Application Version: 5.8

### Description

MeshToSkeletalMeshTerminal (v2)

Terminal node to save a skeletal mesh asset, as converted from a Dataflow mesh.
The mesh must carry skeletal mesh attributes (bones). The terminal node will
create the asset if it does not already exist.

Input(s) :
Mesh [Intrinsic] - Surface mesh to convert (carries materials inline)
SkeletalMeshAssetPath - Path to the skeletal mesh asset to create or update
SkeletonAssetPath - Path to the skeleton asset to create or update

Output(s):
SkeletalMeshAsset - Created Skeletal Mesh
SkeletonAsset - Created Skeleton

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Terminal |
| Tags | Path Asset Mesh Skeletal Skeleton |
| Type | FMeshToSkeletalMeshTerminalNode\_v2 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Surface mesh to convert (carries materials inline) | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| SkeletalMeshAssetPath | Path to the skeletal mesh asset to create or update | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| SkeletonAssetPath | Path to the skeleton asset to create or update | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMeshAsset | Created Skeletal Mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> |  |
| SkeletonAsset | Created Skeleton | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeleton?application_version=5.8)> |  |
