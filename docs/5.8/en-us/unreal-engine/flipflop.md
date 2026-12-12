# FlipFlop

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/FlipFlop

> Application Version: 5.8

### Description

Returns true and false as a sequence.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|Boolean |
| Tags | Toggle,Changed,Different |
| Type | [FRigVMFunction\_MathBoolFlipFlop](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_MathBoolFlipFlop?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| StartValue | The initial value to use for the flag | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| Duration | The duration in seconds at which the result won't change. Use 0 for a different result every time. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting value | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
