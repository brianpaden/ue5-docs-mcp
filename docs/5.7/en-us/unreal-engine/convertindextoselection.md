# ConvertIndexToSelection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ConvertIndexToSelection

> Application Version: 5.8

### Description

ConvertIndexToSelection (v1)

Convert Index to Selection

Input(s) :
Collection [Intrinsic] - Collection for the selection
In [Intrinsic] - Input value

Output(s):
Collection [Passthrough] - Collection for the selection
Out - Output value

### Information

|  |  |
| --- | --- |
| Module | [DataflowCore](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore?application_version=5.8) |
| Category | Convert |
| Type | FConvertIndexToSelectionTypesDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| In | Input value | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection for the selection | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| Out | Output value | [FDataflowSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowSelectionTypes?application_version=5.8) |  |
