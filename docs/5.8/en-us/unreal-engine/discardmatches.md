# Discard Matches

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/DiscardMatches

> Application Version: 5.8

### Description

Discards matches during a connector event

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Modules |
| Tags | Connection,Resolve,Match |
| Type | [FRigUnit\_DiscardMatches](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_DiscardMatches?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Excluded | The items being interacted on | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| Message | The message to send to the user interface when discarding matches | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
