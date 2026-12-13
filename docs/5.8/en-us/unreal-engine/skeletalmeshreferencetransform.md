# SkeletalMeshReferenceTransform

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletalmeshreferencetransform

> Application Version: 5.8

SkeletalMeshReferenceTransform (v1) Skeletal Mesh Reference Transform Dataflow Node

### Description

SkeletalMeshReferenceTransform (v1)

Skeletal Mesh Reference Transform Dataflow Node

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | General |
| Tags | Skeletal Mesh |
| Type | [FSkeletalMeshReferenceTransformDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FSkeletalMeshReferenceTransformD-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMeshIn |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |
| BoneIndexIn |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | -1 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TransformOut |  | [FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
