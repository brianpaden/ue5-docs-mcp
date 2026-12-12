# Get Pose Cache Delta

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetPoseCacheDelta

> Application Version: 5.8

### Description

Compares two pose caches and compares their values.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Pose Cache |
| Tags | Hierarchy,Pose,State |
| Type | [FRigUnit\_PoseGetDelta](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseGetDelta?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PoseA | The first pose to compare | [Rig Pose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigPose?application_version=5.8) | (Elements=,HierarchyTopologyVersion=-1,PoseHash=-1) |
| PoseB | The second pose to compare | [Rig Pose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigPose?application_version=5.8) | (Elements=,HierarchyTopologyVersion=-1,PoseHash=-1) |
| PositionThreshold | The delta threshold for a translation / position difference. 0.0 disables position differences. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.100000 |
| RotationThreshold | The delta threshold for a rotation difference (in degrees). 0.0 disables rotation differences. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| ScaleThreshold | The delta threshold for a scale difference. 0.0 disables scale differences. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| CurveThreshold | The delta threshold for curve value difference. 0.0 disables curve differences. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| ElementType | The type of elements to compare | [Rig Element Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/ERigElementType?application_version=5.8) | All |
| Space | Defines in which space transform deltas should be computed | [Rig VMTransform Space](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigVMTransformSpace?application_version=5.8) | LocalSpace |
| ItemsToCompare | An optional list of items to compare | [Rig Element Key Collection](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKeyCollection?application_version=5.8) | (Keys=) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PosesAreEqual | True if the poses A and B are equal | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| ItemsWithDelta | An array of items with a difference in them between poses A and B | [Rig Element Key Collection](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKeyCollection?application_version=5.8) |  |
