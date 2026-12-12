# Set Control Color

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetControlColor

> Application Version: 5.8

### Description

SetControlColor is used to change the control's color

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Controls |
| Tags | SetControlColor,SetGizmoColor |
| Type | [FRigUnit\_SetControlColor](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_SetControlColor?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Control | The name of the Control to set the color for. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Color | The color to set for the control | [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) | (R=0.000000,G=0.000000,B=0.000000,A=1.000000) |
