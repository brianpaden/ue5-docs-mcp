# Spline From Transforms

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SplineFromTransforms

> Application Version: 5.8

### Description

Creates a Spline curve from an array of transforms

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigSpline](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigSpline?application_version=5.8) |
| Category | Splines |
| Tags | Spline From Transforms |
| Type | [FRigUnit\_ControlRigSplineFromTransforms](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FRigUnit_ControlRigSplineFromTra-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Transforms | The input transforms to build the spline from | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> | () |
| SplineMode | The mode to use for the spline | [Spline Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/ESplineType?application_version=5.8) | Hermite |
| bClosed | If True the spline will be closed | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| SamplesPerSegment | Specifies the detail per segment of the spline | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 16 |
| Compression | The amount of compression to apply | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Stretch | The amount of stretch to allow for the spline | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Spline | The resulting spline | [Control Rig Spline](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FControlRigSpline?application_version=5.8) |  |
