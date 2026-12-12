# Get Interaction

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetInteraction

> Application Version: 5.8

### Description

Returns true if the Control Rig is being interacted

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Execution |
| Tags | IsInteracting,Gizmo,Manipulation,Interaction,Tracking |
| Type | [FRigUnit\_IsInteracting](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_IsInteracting?application_version=5.8) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bIsInteracting | True if there is currently an interaction happening | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bIsTranslating | True if the current interaction is a translation | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bIsRotating | True if the current interaction is a rotation | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bIsScaling | True if the current interaction is scaling | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| Items | The items being interacted on | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
