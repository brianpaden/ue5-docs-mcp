# SetAnimationChannel

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetAnimationChannel

> Application Version: 5.8

### Description

Set Bool Channel is used to set a control's animation channel value
Set Float Channel is used to set a control's animation channel value
Set Int Channel is used to set a control's animation channel value
Set Vector2D Channel is used to set a control's animation channel value
Set Vector Channel is used to set a control's animation channel value
Set Rotator Channel is used to set a control's animation channel value
Set Transform Channel is used to set a control's animation channel value

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Controls |
| Tags | SetAnimationChannel,Set Bool Channel,Animation,Channel,Set Float Channel,Set Int Channel,Set Vector2D Channel,Set Vector Channel,Set Rotator Channel,Set Transform Channel |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This pin is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The new value of the animation channel | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Rotator](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector 2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| Control | The name of the Control to retrieve the value for. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Channel | The name of the animation channel to retrieve the value for. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| bInitial | If set to true the initial value will be returned / set | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
