# Get Pose Cache Curve

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetPoseCacheCurve

> Application Version: 5.8

### Description

Returns the hierarchy's pose curve value

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Pose Cache |
| Tags | Hierarchy,Pose,State |
| Type | [FRigUnit\_PoseGetCurve](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_PoseGetCurve?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Pose | The pose to retrieve the curve value from | [Rig Pose](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigPose?application_version=5.8) | (Elements=,HierarchyTopologyVersion=-1,PoseHash=-1) |
| Curve | The name of the curve to retrieve | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Valid | True if the curve value has been retrieved successfully | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| CurveValue | The resulting curve value | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
