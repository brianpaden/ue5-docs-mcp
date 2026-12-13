# Get Pose Cache

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/getposecache

> Application Version: 5.8

2 nodes with name Get Pose Cache

## Get Pose Cache (FRigUnit\_HierarchyGetPoseItemArray)

Returns the hierarchy's pose

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Pose Cache |
| Tags | Hierarchy,Pose,State |
| Type | [FRigUnit\_HierarchyGetPoseItemArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchyGetPoseItemArr-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Initial | If True the pose will use the initial transforms | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| ElementType | The element type to retrieve the pose for | [Rig Element Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigElementType?application_version=5.8) | All |
| ItemsToGet | An optional collection to filter against | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Pose | The resulting pose | [Rig Pose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigPose?application_version=5.8) |  |

## Get Pose Cache (FRigUnit\_PoseAssetGetRigPose)

Returns a pose from a pose asset as a rig pose

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | PoseAsset |
| Tags | PoseAsset |
| Type | [FRigUnit\_PoseAssetGetRigPose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseAssetGetRigPose?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Poses | The list of poses to retrieve | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigUnit\_PoseAsset\_PoseInfo](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseAsset_PoseInfo?application_version=5.8)> | (()) |
| Items | The optional list of items to apply the pose to. If this is empty the pose will be retrieved for all items. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| Mode | The mode to use when retrieving the pose. NOTE: This is only used if the pose asset is additive. | [Pose Asset Get Pose for Items Mode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/EPoseAssetGetPoseForItemsMode?application_version=5.8) | ApplyToInitial |
| PoseAsset | The pose asset to retrieve data from | Pose Asset | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| RigPose | The retrieved rig pose if successful | [Rig Pose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigPose?application_version=5.8) |  |
| Success | True if the transforms were retrieved successfully from the pose asset | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
