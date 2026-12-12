# Interpolate using HSV

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/InterpolateusingHSV

> Application Version: 5.8

### Description

Linearly interpolates between A and B using the ratio T in HSV color space

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|Color |
| Tags | Lerp,Mix,Blend |
| Type | FRigVMFunction\_MathColorLerpUsingHSV |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| A | The first color to interpolate from | [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) | (R=0.000000,G=0.000000,B=0.000000,A=1.000000) |
| B | The second color to interpolate to | [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) | (R=1.000000,G=1.000000,B=1.000000,A=1.000000) |
| T | The blend value for the interpolation | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting interpolated color | [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) |  |
