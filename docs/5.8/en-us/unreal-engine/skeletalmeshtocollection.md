# SkeletalMeshToCollection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/skeletalmeshtocollection

> Application Version: 5.8

SkeletalMeshToCollection (v1) Skeletal Mesh to Collection Dataflow Node

### Description

SkeletalMeshToCollection (v1)

Skeletal Mesh to Collection Dataflow Node

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection |
| Type | [FSkeletalMeshToCollectionDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FSkeletalMeshToCollectionDataflo-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bImportTransformOnly |  | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SkeletalMesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
