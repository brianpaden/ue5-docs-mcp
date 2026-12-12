# Add Spaces

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/AddSpaces

> Application Version: 5.8

### Description

Adds available spaces for a given control. This is used for the space switching widget.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | DynamicHierarchy |
| Tags | Children,AddParent,Constraint,Space |
| Type | [FRigUnit\_AddAvailableSpaces](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_AddAvailableSpaces?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Control | The available spaces to add for a given control | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Control,Name="") |
| Spaces | The spaces to add | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKeyWithLabel](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKeyWithLabel?application_version=5.8)> | ((Key=(Type=Control))) |
