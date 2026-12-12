# Ease

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Ease

> Application Version: 5.8

### Description

Returns the eased version of the input value

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Animation |
| Tags | Easing,Profile,Smooth,Cubic |
| Type | [FRigVMFunction\_AnimEasing](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_AnimEasing?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The value to ease using the easing functions | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Type | The type of easing to apply | [Rig VMAnim Easing Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigVMAnimEasingType?application_version=5.8) | CubicEaseInOut |
| SourceMinimum | The minimum value of the input | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| SourceMaximum | The maximum value of the input | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| TargetMinimum | The minimum value of the output | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| TargetMaximum | The maximum value of the output | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting eased output value | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
