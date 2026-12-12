# DataflowSelectionToolNode

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/DataflowSelectionToolNode

> Application Version: 5.8

### Description

DataflowSelectionToolNode (v1)

Dataflow selection tool node
When selected this node opens a selection tool to select vertex or face selection

Input(s) :
Collection - Collection to use for selecting on

Output(s):
Collection [Passthrough] - Collection to use for selecting on
Selection - Output selection - this supports many types and will convert the internal vertex selection to the concrete type of the output

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Tools |
| Tags | Vertex Face Collection |
| Type | [FDataflowSelectionToolNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSelectionToolNode?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to use for selecting on | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to use for selecting on | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Selection | Output selection - this supports many types and will convert the internal vertex selection to the concrete type of the output | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
