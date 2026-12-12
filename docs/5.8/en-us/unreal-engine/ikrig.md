# IK Rig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/IKRig

> Application Version: 5.8

### Description

Supply an IK Rig asset and provide goal transforms to run IK on the skeleton.

### Information

|  |  |
| --- | --- |
| Plugin | [IKRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/IKRig?application_version=5.8) |
| Category | Hierarchy |
| Tags | IK Rig, IK |
| Type | [FRigUnit\_IKRig](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/IKRig/FRigUnit_IKRig?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| IKRigAsset | An IK Rig asset to be evaluated. | IKRig Definition | None |
| Goals | A list of Goals to solve. These must match what is in the IK Rig, any missing Goals will have their alphas set to zero. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FIKRigGoalInput](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/IKRig/FIKRigGoalInput?application_version=5.8)> | () |
