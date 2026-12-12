# GuidesToJoints

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GuidesToJoints

> Application Version: 5.8

### Description

GuidesToJoints (v1)
Experimental

Generate joints/bones from a guide selection and save the resulting skeleton asset on disk

Input(s) :
Collection [Intrinsic] - Managed array collection source of the guides - Required
SkeletalMeshAssetPath - Path to the skeletal mesh asset to create or update
SkeletonAssetPath - Path to the skeleton asset to create or update
CurveSelection - Curve selection to use to generate bones/joints - if none specified all curve will be considered
BoneBaseName - Base name for the bones created from the curve
ParentBone - Optional name of parent bone from the input skeletal mesh to use as the root of the generate bones
BaseSkeletalMesh - Skeletal Mesh to use a base

Output(s):
SkeletalMeshAsset - Created Skeletal Mesh
SkeletonAsset - Created Skeleton

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Terminal |
| Tags | Bones Rigged SkeletonMesh |
| Type | FDataflowGuidesToJointsNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bCopyGeometryFromBaseSkeletalMesh | Option to copy the geometry from the base skeletal mesh | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection source of the guides - Required | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| CurveSelection | Curve selection to use to generate bones/joints - if none specified all curve will be considered | [FDataflowCurveSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowCurveSelection?application_version=5.8) | () |
| ParentBone | Optional name of parent bone from the input skeletal mesh to use as the root of the generate bones | [FDataflowStringTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowStringTypes?application_version=5.8) | (Value="") |
| BoneBaseName | Base name for the bones created from the curve | [FDataflowStringTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowStringTypes?application_version=5.8) | (Value="Curve") |
| SkeletalMeshAssetPath | Path to the skeletal mesh asset to create or update | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| SkeletonAssetPath | Path to the skeleton asset to create or update | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| BaseSkeletalMesh | Skeletal Mesh to use a base | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMeshAsset | Created Skeletal Mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> |  |
| SkeletonAsset | Created Skeleton | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeleton](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeleton?application_version=5.8)> |  |
