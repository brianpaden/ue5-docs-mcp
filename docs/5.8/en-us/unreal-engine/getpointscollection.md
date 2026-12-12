# GetPointsCollection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetPointsCollection

> Application Version: 5.8

### Description

GetPointsCollection (v1)

Adds access to the collection of the DataflowPoints

Input(s) :
Points [Intrinsic] - FDataflowPoints for the information

Output(s):
Points [Passthrough] - FDataflowPoints for the information
Collection - Formatted string containing the groups and attributes

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Points | Utilities |
| Type | FGetPointsCollectionDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points | FDataflowPoints for the information | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) | (Collection=()) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points | FDataflowPoints for the information | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) |  |
| Collection | Formatted string containing the groups and attributes | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
