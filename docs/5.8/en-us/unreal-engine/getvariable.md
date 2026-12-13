# GetVariable

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/getvariable

> Application Version: 5.8

GetVariable (v1) Get Dataflow Variable Node

### Description

GetVariable (v1)

Get Dataflow Variable Node

### Information

|  |  |
| --- | --- |
| Module | [DataflowEngine](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine?application_version=5.8) |
| Category | Dataflow |
| Type | [FGetDataflowVariableNode](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/FGetDataflowVariableNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VariablePropertyBag |  | [FInstancedPropertyBag](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/CoreUObject/FInstancedPropertyBag?application_version=5.8) | (Value=None) |
| VariableName |  | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Category | Category the variable should be displayed under | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| Description | Decsription of this variable, the description will show in the tooltip of overrides | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value |  | [FDataflowAnyType](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowAnyType?application_version=5.8) |  |
