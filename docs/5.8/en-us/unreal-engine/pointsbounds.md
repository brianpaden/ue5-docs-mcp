# PointsBounds

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/PointsBounds

> Application Version: 5.8

### Description

PointsBounds (v1)

Get the bounds of the points

Input(s) :
Points - Collection to compute the bounds from
Selection - Selection input. To set the selection type rt mouse click on the Selection output

Output(s):
Points [Passthrough] - Collection to compute the bounds from
Bounds - resulting bounding box of the collection
Sphere - resulting bounding sphere of the collection

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Points|Utilities |
| Tags | BoundingBox Size Limits |
| Type | FDataflowGetPointsBoundsNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points | Collection to compute the bounds from | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) | (Collection=()) |
| Selection | Selection input. To set the selection type rt mouse click on the Selection output | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points | Collection to compute the bounds from | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) |  |
| Bounds | resulting bounding box of the collection | [FBox](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Sphere | resulting bounding sphere of the collection | [FSphere](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
