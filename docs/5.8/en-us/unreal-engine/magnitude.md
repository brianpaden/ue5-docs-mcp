# Magnitude

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Magnitude

> Application Version: 5.8

### Description

Computes the magnitude/length of various input types, returning a float result.
Supports bool (0/1), float, double, int32 (absolute value), FName/FString (length),
and FVector2D/FVector (size).

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Math |
| Tags | magnitude,length,size,abs |
| Type | FRigDispatch\_Magnitude |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The input value to compute magnitude from | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8),double,[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8),[FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8),[FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8),[FVector2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The computed magnitude as a float | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
