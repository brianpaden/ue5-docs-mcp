# Get Euler Angles From Animation

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetEulerAnglesFromAnimation

> Application Version: 5.8

### Description

This node provides access to the preferred euler angles provided by Sequencer.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Controls |
| Tags | GetControlRotator,PreferredEulerAngles |
| Type | [FRigUnit\_GetControlPreferredEulerAngles](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_GetControlPreferredEule-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Control | The name of the Control to retrieve the rotation for. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Angles | The euler angles provided by sequencer | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| RotationOrder | The rotation order used to represent the rotation | [Euler Rotation Order](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/AnimationCore/EEulerRotationOrder?application_version=5.8) |  |
