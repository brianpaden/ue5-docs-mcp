# PathReplace

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/PathReplace

> Application Version: 5.8

### Description

PathReplace (v1)

Replace part of a path
The path is assumed to have the form Path/Names ( Path can have multiple / and folders and Names can have multiple names seperated by a .)

Input(s) :
Path - Path to modify and return

Output(s):
Path [Passthrough] - Path to modify and return

### Information

|  |  |
| --- | --- |
| Module | [DataflowEngine](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine?application_version=5.8) |
| Category | Path |
| Tags | Folder File Name String |
| Type | FDataflowPathReplaceNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PathRules | Rules to apply to the folder part of the path Note that Rules are applied in order | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |
| NameRules | Rules to apply to the name part of the path Note that Rules are applied in order | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Path | Path to modify and return | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Path | Path to modify and return | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
