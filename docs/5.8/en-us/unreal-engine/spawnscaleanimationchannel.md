# SpawnScaleAnimationChannel

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SpawnScaleAnimationChannel

> Application Version: 5.8

### Description

Adds a new animation channel to the hierarchy
Note: This node only runs as part of the construction event.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | DynamicHierarchy |
| Tags | SpawnScaleAnimationChannel,Spawn Scale Float Animation Channel,Construction,Create,New,AddAnimationChannel,NewAnimationChannel,CreateAnimationChannel,AddChannel,NewChannel,CreateChannel,SpawnChannel,Spawn Scale Animation Channel |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| InitialValue | The initial value of the new animation channel | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1.000000 |
| MinimumValue | The minimum value of the new animation channel | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0.000000 |
| MaximumValue | The maximum value for the animation channel | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 10.000000 |
| LimitsEnabled | The enable settings for the limits | [Rig Unit Hierarchy Add Animation Channel Single Limit Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-_9?application_version=5.8)   [FRigUnit\_HierarchyAddAnimationChannelVectorLimitSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-_12?application_version=5.8) | (Enabled=(bMinimum=True,bMaximum=True)) |
| Parent | The parent of the new element to add | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Bone,Name="") |
| Name | The name of the new element to add | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | NewChannel |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Item | The resulting item | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) |  |
