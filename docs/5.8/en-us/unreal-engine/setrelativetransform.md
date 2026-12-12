# Set Relative Transform

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetRelativeTransform

> Application Version: 5.8

### Description

SetRelativeTransform is used to set a single transform from a hierarchy in the space of another item
SetRelativeTranslation is used to set a single translation from a hierarchy in the space of another item
SetRelativeRotation is used to set a single rotation from a hierarchy in the space of another item

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Transforms |
| Tags | Set Relative Transform,Offset,Local,Set Relative Translation,Set Relative Rotation |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Child | The child item to set the transform for | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Bone,Name="") |
| Parent | The parent item to use. The child transform will be set in the space of the parent. | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Bone,Name="") |
| bParentInitial | Defines if the parent's transform should be determined as current (false) or initial (true). Initial transforms for bones and other elements in the hierarchy represent the reference pose's value. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| Value | The transform of the child item relative to the provided parent | [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |
| Weight | Defines how much the change will be applied | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| bPropagateToChildren | If set to true children of affected items in the hierarchy will follow the transform change - otherwise only the parent will move. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
