# BreakBox

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/BreakBox

> Application Version: 5.8

### Description

BreakBox (v1)

Break a bounding box into individual components ( Min/Max corners, Center, HalfExtents and Volume )

Input(s) :
BoundingBox - Bounding box to get the information from

Output(s):
Min - Minimum corner ofthe bounding box
Max - Maximum corner ofthe bounding box
Center - Center point of the bounding box
HalfExtents - Distances from the center to any corner along the three axis
Dimensions - Dimensions of the bounding box
Volume - Total volume of the bounding box

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Utilities|Box |
| Tags | Bounds Bounding Expand Min Max Center Half Extents Volume |
| Type | [FExpandBoundingBoxDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FExpandBoundingBoxDataflowNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BoundingBox | Bounding box to get the information from | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Min=(X=0.000000,Y=0.000000,Z=0.000000),Max=(X=0.000000,Y=0.000000,Z=0.000000),IsValid=False) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Min | Minimum corner ofthe bounding box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Max | Maximum corner ofthe bounding box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Center | Center point of the bounding box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| HalfExtents | Distances from the center to any corner along the three axis | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Dimensions | Dimensions of the bounding box | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Volume | Total volume of the bounding box | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
