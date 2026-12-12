# GetCollectionBoundingBoxRatio

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetCollectionBoundingBoxRatio

> Application Version: 5.8

### Description

GetCollectionBoundingBoxRatio (v1)

Get the bounding box a collection and compute its box ratio from a reference size
The reference size is the length of a perfect cube representing a reference volume

Input(s) :
Collection - Collection to compute the bounding box and ratio from
ReferenceBoxSize - Reference box size to use to compute the ratio

Output(s):
BoundingBox - Geometric bounding box of the input collection
Dimensions - Dimensions of the resulting bounding box in centimers

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Utilities|Box |
| Tags | Collection Reference Resolution Bounds Size Dimensions Extents Center |
| Type | [FBoundingBoxRatioDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FBoundingBoxRatioDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to compute the bounding box and ratio from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| ReferenceBoxSize | Reference box size to use to compute the ratio | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 100.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingBox | Geometric bounding box of the input collection | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Dimensions | Dimensions of the resulting bounding box in centimers | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| BoxRatio |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
