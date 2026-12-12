# Interpolate Array

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/InterpolateArray

> Application Version: 5.8

### Description

Interpolates along an array of transforms, treating them as sequential control points.
The parameter T (0-1) determines the position along the array.
Interpolates along an array of vectors, treating them as sequential control points.
The parameter T (0-1) determines the position along the array.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Tests |
| Tags | Interpolate Array,Lerp,Blend,Array,Interpolate |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Values | Array of transforms to interpolate along. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)>   [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> | () |
| T | Parameter from 0.0 (first element) to 1.0 (last element). | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The interpolated transform at parameter T. | [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
