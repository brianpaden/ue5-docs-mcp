# GetAnimationChannelFromItem

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetAnimationChannelFromItem

> Application Version: 5.8

### Description

Get Bool Channel is used to retrieve a control's animation channel value
Get Float Channel is used to retrieve a control's animation channel value
Get Int Channel is used to retrieve a control's animation channel value
Get Vector2D Channel is used to retrieve a control's animation channel value
Get Vector Channel is used to retrieve a control's animation channel value
Get Rotator Channel is used to retrieve a control's animation channel value
Get Transform Channel is used to retrieve a control's animation channel value

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Controls |
| Tags | GetAnimationChannelFromItem,Get Bool Channel,Animation,Channel,Get Float Channel,Get Int Channel,Get Vector2D Channel,Get Vector Channel,Get Rotator Channel,Get Transform Channel |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Item | The item representing the channel | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Control,Name="") |
| bInitial | If set to true the initial value will be returned | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The current value of the animation channel | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Rotator](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector 2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
