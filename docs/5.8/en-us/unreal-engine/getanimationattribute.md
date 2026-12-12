# Get Animation Attribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetAnimationAttribute

> Application Version: 5.8

### Description

Get the value of an animation attribute from the skeletal mesh

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Animation Attribute |
| Type | [FRigDispatch\_GetAnimAttribute](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigDispatch_GetAnimAttribute?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Name | The name of the animation attribute | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| BoneName | The name of the bone that stores the attribute, default to root bone if set to none | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Default | The default value used as a fallback if the animation attribute does not exist | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8),[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8),[FQuat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),User Defined Structs,[FPoseHistoryAnimationAttribute](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PoseSearch/FPoseHistoryAnimationAttribute?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The value to get / set | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8),[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8),[FQuat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),User Defined Structs,[FPoseHistoryAnimationAttribute](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PoseSearch/FPoseHistoryAnimationAttribute?application_version=5.8) |  |
| Found | Returns true if the animation attribute exists with the specific type | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
