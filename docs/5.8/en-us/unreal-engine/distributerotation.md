# Distribute Rotation

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/DistributeRotation

> Application Version: 5.8

### Description

Distributes rotations provided across a array of items.
Each rotation is expressed by a quaternion and a ratio, where the ratio is between 0.0 and 1.0
Note: This node adds rotation in local space of each item!

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Hierarchy |
| Tags | TwistBones |
| Type | [FRigUnit\_DistributeRotationForItemArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_DistributeRotationForIt-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The items to use to distribute the rotation | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| Rotations | The list of rotations to be applied | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigUnit\_DistributeRotation\_Rotation](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_DistributeRotation_Rota-?application_version=5.8)> | () |
| RotationEaseType | The easing to use between to rotations. | [Rig VMAnim Easing Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigVMAnimEasingType?application_version=5.8) | Linear |
| Weight | The weight of the solver - how much the rotation should be applied | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
