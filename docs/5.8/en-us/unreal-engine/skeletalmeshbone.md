# SkeletalMeshBone

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletalmeshbone

> Application Version: 5.8

SkeletalMeshBone (v1) Skeletal Mesh Bone Dataflow Node

### Description

SkeletalMeshBone (v1)

Skeletal Mesh Bone Dataflow Node

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | General |
| Tags | Skeletal Mesh |
| Type | [FSkeletalMeshBoneDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FSkeletalMeshBoneDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoneName |  | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| PropertyName |  | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | Overrides |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoneIndexOut |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
