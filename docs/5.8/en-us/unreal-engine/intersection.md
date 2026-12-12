# Intersection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Intersection

> Application Version: 5.8

### Description

Creates a new array containing the intersection between the two input arrays.
Intersection here means elements that are contained in both A and B.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Array |
| Tags | List,Collection |
| Type | [FRigVMDispatch\_ArrayIntersection](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDispatch_ArrayIntersection?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Array | The first array to compare the other array with. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigVMUnknownType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8)> |  |
| Other | The second array to compare the other array with. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigVMUnknownType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8)> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting intersecting array. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigVMUnknownType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMUnknownType?application_version=5.8)> |  |
