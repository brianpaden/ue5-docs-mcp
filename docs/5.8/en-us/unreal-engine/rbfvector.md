# RBF Vector

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/RBFVector

> Application Version: 5.8

### Description

A RBF interpolator from vector to float
A RBF interpolator from vector to vector
A RBF interpolator from vector to color
A RBF interpolator from vector to quaternion
A RBF interpolator from vector to transform

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|RBF Interpolation |
| Tags | RBF Vector,RBF Vector to Float,RBF,Interpolate,Vector,RBF Vector to Vector,RBF Vector to Color,RBF Vector to Quat,RBF Vector to Transform |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Targets | The array of targets to interpolate within | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateVectorFloat\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateVectorFloat_T-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateVectorVector\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateVectorVector_-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateVectorColor\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateVectorColor_T-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateVectorQuat\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateVectorQuat_Ta-?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FMathRBFInterpolateVectorXform\_Target](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FMathRBFInterpolateVectorXform_T-?application_version=5.8)> | () |
| Input | The input vector | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| DistanceFunction | The distance function to use | [RBFVector Distance Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERBFVectorDistanceType?application_version=5.8) | Euclidean |
| SmoothingFunction | The smoothing function to use | [RBFKernel Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERBFKernelType?application_version=5.8) | Gaussian |
| SmoothingRadius | The radius to apply for the smoothing function | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 5.000000 |
| bNormalizeOutput | If true the resulting output will be normalized | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Output | The interpolated result | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) |  |
