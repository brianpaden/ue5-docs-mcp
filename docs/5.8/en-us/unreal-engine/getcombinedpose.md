# Get Combined Pose

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetCombinedPose

> Application Version: 5.8

### Description

Returns the transforms and curve values of a set of poses

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | PoseAsset |
| Tags | PoseAsset |
| Type | [FRigUnit\_PoseAssetGetPoseForItems](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseAssetGetPoseForItem-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Poses | The list of poses to retrieve | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigUnit\_PoseAsset\_PoseInfo](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseAsset_PoseInfo?application_version=5.8)> | (()) |
| Items | The optional list of items to retrieve the pose for. If this is empty the pose will be retrieved for all items. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| Mode | The mode to use when retrieving the pose. NOTE: This is only used if the pose asset is additive. | [Pose Asset Get Pose for Items Mode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/EPoseAssetGetPoseForItemsMode?application_version=5.8) | ApplyToInitial |
| PoseAsset | The pose asset to retrieve data from | Pose Asset | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Bones | Only the bones returned from the pose | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
| LocalTransforms | The transforms of the retrieved bones in local space | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
| Curves | Only the curves returned from the pose | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> |  |
| CurveValues | The values of the retrieved curves | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)> |  |
| Success | True if the transforms were retrieved successfully from the pose asset | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
