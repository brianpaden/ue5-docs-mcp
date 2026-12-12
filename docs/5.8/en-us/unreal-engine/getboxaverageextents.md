# GetBoxAverageExtents

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetBoxAverageExtents

> Application Version: 5.8

### Description

GetBoxAverageExtents (v1)

Get the bounding box average extents information

Input(s) :
BoundingBox - Bounding box to get the information from

Output(s):
AverageExtents - Average of the 3 axis extents
AverageHalfExtents - Average of the 3 axis half extents
MinLength - Minimum edge length of the box
MaxLength - Maximum edge length of the box
LengthRatio - Ratio of the min edge length over the max edge length

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Utilities|Box |
| Tags | BoundingBox size extent ratio length min max |
| Type | [FBoundingBoxAverageExtentsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FBoundingBoxAverageExtentsDatafl-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingBox | Bounding box to get the information from | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Min=(X=0.000000,Y=0.000000,Z=0.000000),Max=(X=0.000000,Y=0.000000,Z=0.000000),IsValid=False) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| AverageExtents | Average of the 3 axis extents | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| AverageHalfExtents | Average of the 3 axis half extents | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| MinLength | Minimum edge length of the box | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| MaxLength | Maximum edge length of the box | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| LengthRatio | Ratio of the min edge length over the max edge length | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
