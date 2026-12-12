# Fit Spline Curve on Chain

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/FitSplineCurveonChain

> Application Version: 5.8

### Description

Fits a given spline curve to a chain.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigSpline](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigSpline?application_version=5.8) |
| Category | Splines |
| Tags | Fit,Resample,Spline |
| Type | [FRigUnit\_FitSplineCurveToChainItemArray](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FRigUnit_FitSplineCurveToChainIt-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Spline | The curve to align | [Control Rig Spline](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigSpline/FControlRigSpline?application_version=5.8) | () |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Items | The items to align to | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigElementKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8)> | () |
