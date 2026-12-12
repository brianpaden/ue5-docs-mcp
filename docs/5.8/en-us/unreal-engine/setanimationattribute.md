# Set Animation Attribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetAnimationAttribute

> Application Version: 5.8

### Description

Modify an animation attribute if one is found, otherwise add a new animation attribute

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Animation Attribute |
| Type | [FRigDispatch\_SetAnimAttribute](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigDispatch_SetAnimAttribute?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecuteContext | This pin is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Name | The name of the animation attribute | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| BoneName | The name of the bone that stores the attribute, default to root bone if set to none | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Value | The value to get / set | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8),[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8),[FQuat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),User Defined Structs,[FPoseHistoryAnimationAttribute](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PoseSearch/FPoseHistoryAnimationAttribute?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Success | Returns true if the animation attribute was successfully stored | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
