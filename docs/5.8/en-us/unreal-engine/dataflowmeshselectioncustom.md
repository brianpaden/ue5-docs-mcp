# DataflowMeshSelectionCustom

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/DataflowMeshSelectionCustom

> Application Version: 5.8

### Description

DataflowMeshSelectionCustom (v1)

Creates any type of selection from a DataflowMesh by using a comma separated list
Currentlly supperted types: Vertex/Face

Input(s) :
Mesh [Intrinsic] - DataflowMesh for the selection
Indices - Comma separated list of indices (example: "0, 2, 5-10, 12-15") to specify the selection

Output(s):
Mesh [Passthrough] - DataflowMesh for the selection
Selection - Selection from the indices. To set the selection type rt mouse click on the Selection output

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | DataflowMesh|Selection |
| Type | FDataflowMeshSelectionCustomDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | DataflowMesh for the selection | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| Indices | Comma separated list of indices (example: "0, 2, 5-10, 12-15") to specify the selection | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | DataflowMesh for the selection | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
| Selection | Selection from the indices. To set the selection type rt mouse click on the Selection output | [FDataflowMeshSelectionTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowMeshSelectionTypes?application_version=5.8) |  |
