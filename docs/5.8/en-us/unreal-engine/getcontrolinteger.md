# Get Control Integer

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetControlInteger

> Application Version: 5.8

### Description

GetControlInteger is used to retrieve a single Integer from a hierarchy.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Controls |
| Tags | GetControlInteger,GetControlEnum |
| Type | [FRigUnit\_GetControlInteger](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_GetControlInteger?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Control | The name of the Control to retrieve the Integer for. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| IntegerValue | The current value of the control. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Minimum | The minimum value of the control. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Maximum | The maximum value of the control. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
