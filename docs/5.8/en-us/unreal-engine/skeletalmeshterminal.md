# SkeletalMeshTerminal

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SkeletalMeshTerminal

> Application Version: 5.8

### Description

SkeletalMeshTerminal (v1)
Experimental

Terminal to save to skeletal mesh from a mesh
Note : the mesh must have associated skeletal mesh attributes and vbones must be compatible with the existing skeleton

Input(s) :
Mesh [Intrinsic] - Surface mesh to convert
AssetPath - Path to the skeletal mesh asset to create or update

Output(s):
SkeletalMeshAsset - Created Skeletal Mesh

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Terminal |
| Tags | Asset |
| Type | FSkeletalMeshTerminalNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Surface mesh to convert | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| AssetPath | Path to the skeletal mesh asset to create or update | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMeshAsset | Created Skeletal Mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> |  |
