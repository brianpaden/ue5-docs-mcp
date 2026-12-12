# GetNumElementsInSelection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetNumElementsInSelection

> Application Version: 5.8

### Description

GetNumElementsInSelection (v1)

Returns number of elements in a Selection

Output(s):
NumElements - Number of all (selected and non-selected) elements in the Selection
NumSelectedElements - Number of selected elements in the Selection

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | GeometryCollection|Utilities |
| Type | [FGetNumElementsInSelectionDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FGetNumElementsInSelectionDatafl-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Selection |  | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) | (Value=()) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Selection |  | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
| NumElements | Number of all (selected and non-selected) elements in the Selection | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| NumSelectedElements | Number of selected elements in the Selection | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
