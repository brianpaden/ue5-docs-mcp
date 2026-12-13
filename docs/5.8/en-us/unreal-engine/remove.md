# Remove

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/remove

> Application Version: 5.8

Removes an element from an array by index. Modifies the input array.

### Description

Removes an element from an array by index.
Modifies the input array.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Array |
| Tags | List,Collection |
| Type | [FRigVMDispatch\_ArrayRemove](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDispatch_ArrayRemove?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | This pin is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |
| Array | The array to remove an element from. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigVMUnknownType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8)> |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Index | The index at which to remove the element. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
