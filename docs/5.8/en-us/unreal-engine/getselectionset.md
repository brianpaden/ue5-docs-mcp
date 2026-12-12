# GetSelectionSet

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetSelectionSet

> Application Version: 5.8

### Description

GetSelectionSet (v1)

Get Selection Set Dataflow Node

Input(s) :
Collection [Intrinsic] - Collection to use
Attribute - Attribute used to store the selection in the collection.
To set the selection type rt mouse click on the Selection output

Output(s):
Collection [Passthrough] - Collection to use
Selection - Output selection

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Dataflow |
| Type | FGetSelectionSetDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to use | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Attribute | Attribute used to store the selection in the collection. To set the selection type rt mouse click on the Selection output | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Dummy |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to use | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Selection | Output selection | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
