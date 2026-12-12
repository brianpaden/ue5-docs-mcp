# SpawnAnimationChannel

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SpawnAnimationChannel

> Application Version: 5.8

### Description

Adds a new animation channel to the hierarchy
Note: This node only runs as part of the construction event.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | DynamicHierarchy |
| Tags | SpawnAnimationChannel,Spawn Bool Animation Channel,Construction,Create,New,AddAnimationChannel,NewAnimationChannel,CreateAnimationChannel,AddChannel,NewChannel,CreateChannel,SpawnChannel,Spawn Float Animation Channel,Spawn Vector2D Animation Channel,Spawn Vector Animation Channel,Spawn Rotator Animation Channel |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| InitialValue | The initial value of the new animation channel | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Rotator](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector 2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| MinimumValue | The minimum value of the new animation channel | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Rotator](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector 2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| MaximumValue | The maximum value for the animation channel | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Rotator](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector 2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| LimitsEnabled | The enable settings for the limits | [Rig Unit Hierarchy Add Animation Channel Empty Limit Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-_2?application_version=5.8)   [Rig Unit Hierarchy Add Animation Channel Single Limit Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-_9?application_version=5.8)   [FRigUnit\_HierarchyAddAnimationChannel2DLimitSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-?application_version=5.8)   [FRigUnit\_HierarchyAddAnimationChannelVectorLimitSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-_12?application_version=5.8)   [FRigUnit\_HierarchyAddAnimationChannelRotatorLimitSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyAddAnimationCh-_6?application_version=5.8) | () |
| Parent | The parent of the new element to add | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Bone,Name="") |
| Name | The name of the new element to add | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | NewChannel |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Item | The resulting item | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) |  |
