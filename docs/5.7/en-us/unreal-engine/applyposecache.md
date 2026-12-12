# Apply Pose Cache

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/ApplyPoseCache

> Application Version: 5.8

### Description

Sets the hierarchy's pose

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Pose Cache |
| Tags | Hierarchy,Pose,State |
| Type | [FRigUnit\_HierarchySetPoseItemArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_HierarchySetPoseItemArr-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Pose | The pose to apply to the hierarchy | [Rig Pose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigPose?application_version=5.8) | (Elements=,HierarchyTopologyVersion=-1,PoseHash=-1) |
| ElementType | The types of element to apply the pose for | [Rig Element Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigElementType?application_version=5.8) | All |
| Space | The space to use to apply the pose in | [Rig VMTransform Space](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigVMTransformSpace?application_version=5.8) | LocalSpace |
| ItemsToSet | An optional collection to filter against | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| Weight | The weight to use when applying the transforms | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
