# MakePlane

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MakePlane

> Application Version: 5.8

### Description

MakePlane (v2)

Make a plane

Input(s) :
BasePoint - Base point
Normal - Normal vector

Output(s):
Plane - Output plane

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Generators|Plane |
| Type | [FMakePlaneDataflowNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMakePlaneDataflowNode_v2?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BasePoint | Base point | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| Normal | Normal vector | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=1.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Plane | Output plane | [FDataflowPlane](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPlane?application_version=5.8) |  |
