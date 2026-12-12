# Spline Constraint

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SplineConstraint

> Application Version: 5.8

### Description

Fits a given chain to a spline curve.
Additionally provides rotational control matching the features of the Distribute Rotation node.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigSpline](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigSpline?application_version=5.8) |
| Category | Splines |
| Tags | Fit,Resample,Spline |
| Type | [FRigUnit\_SplineConstraint](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FRigUnit_SplineConstraint?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The items to align | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
| Spline | The curve to align to | [Control Rig Spline](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FControlRigSpline?application_version=5.8) | () |
| Alignment | Specifies how to align the chain on the curve | [Control Rig Curve Alignment](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/EControlRigCurveAlignment?application_version=5.8) | Stretched |
| Minimum | The minimum U value to use on the curve | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Maximum | The maximum U value to use on the curve | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| PrimaryAxis | The primary axis to use when building transforms | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| SecondaryAxis | The secondary axis to use when building transforms | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| bPropagateToChildren | If set to true all of the global transforms of the children of this bone will be recalculated based on their local transforms. Note: This is computationally more expensive than turning it off. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
