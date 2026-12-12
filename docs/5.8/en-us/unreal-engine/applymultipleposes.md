# Apply Multiple Poses

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/ApplyMultiplePoses

> Application Version: 5.8

### Description

Applies multiple poses to the hierarchy.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | PoseAsset |
| Tags | PoseAsset |
| Type | [FRigUnit\_PoseAssetApplyMultiplePoses](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseAssetApplyMultipleP-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Poses | The list of poses to apply | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigUnit\_PoseAsset\_PoseInfo](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseAsset_PoseInfo?application_version=5.8)> | (()) |
| Items | The optional list of items to apply the pose to. If this is empty the pose will be applied to all items. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| ApplyTransforms | If True the bone transforms will be applied | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| ApplyCurves | If True the curve values will be applied | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bPropagateToChildren | If set to true the transforms of the children of affected bones will be recalculated based on their local transforms. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| PoseAsset | The pose asset to retrieve data from | Pose Asset | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Success | True if the transforms were retrieved successfully from the pose asset | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
