# RBF Quaternion

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/RBFQuaternion

> Application Version: 5.8

### Description

A RBF interpolator from quaternion to float
A RBF interpolator from quaternion to vector
A RBF interpolator from quaternion to color
A RBF interpolator from quaternion to quaternion
A RBF interpolator from quaternion to transform

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|RBF Interpolation |
| Tags | RBF Quaternion,RBF Quaternion to Float,RBF,Interpolate,Quaternion,RBF Quaternion to Vector,RBF Quaternion to Color,RBF Quaternion to Quaternion,RBF Quaternion to Transform |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Targets | The array of targets to interpolate within | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateQuatFloat\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateQuatFloat_Tar-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateQuatVector\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateQuatVector_Ta-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateQuatColor\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateQuatColor_Tar-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateQuatQuat\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateQuatQuat_Targ-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateQuatXform\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateQuatXform_Tar-?application_version=5.8)> | () |
| Input | The input quaternion | [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000,W=1.000000) |
| DistanceFunction | The distance function to use | [RBFQuat Distance Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERBFQuatDistanceType?application_version=5.8) | ArcLength |
| SmoothingFunction | The smoothing function to use | [RBFKernel Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERBFKernelType?application_version=5.8) | Gaussian |
| SmoothingAngle | The smoothing angle | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 45.000000 |
| bNormalizeOutput | If true the resulting output will be normalized | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| TwistAxis | The twist axis of the input quaternion | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=1.000000,Y=0.000000,Z=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Output | The interpolated result | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) |  |
