# Set At

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/setat

> Application Version: 5.8

Sets an element of an array by index. Modifies the input array.

### Description

Sets an element of an array by index.
Modifies the input array.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Array |
| Tags | List,Collection |
| Type | [FRigVMDispatch\_ArraySetAtIndex](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDispatch_ArraySetAtIndex?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | This pin is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |
| Array | The array to set an element for. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigVMUnknownType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8)> |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Index | The index of the element to set. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| Element | The new value for element to set. | [Wildcard](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8) |  |
