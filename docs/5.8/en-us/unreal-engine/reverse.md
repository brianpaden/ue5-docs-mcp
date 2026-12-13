# Reverse

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/reverse

> Application Version: 5.8

2 nodes with name Reverse

## Reverse (FRigVMFunction\_StringReverse)

Returns the reverse of the input string

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Core|String |
| Type | [FRigVMFunction\_StringReverse](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_StringReverse?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The input string to reverse | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Reverse | The resulting reversed string | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

## Reverse (FRigVMDispatch\_ArrayReverse)

Reverses the order of the elements of an array.
Modifies the input array.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Array |
| Tags | List,Collection |
| Type | [FRigVMDispatch\_ArrayReverse](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDispatch_ArrayReverse?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | This pin is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |
| Array | The array to reverse. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigVMUnknownType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8)> |  |
