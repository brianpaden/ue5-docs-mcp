# Wrap

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Wrap

> Application Version: 5.8

### Description

Wraps the given value to be within minimum and maximum, inclusive
When the value can wrap to both Min and Max, it will wrap to Min if it lies below the range and wrap to Max if it is above the range.

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math |
| Tags | Wrap,Range,Remap |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The number to wrap | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   double | 0.000000 |
| Minimum | The Minimum for the resulting range | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   double | -1.000000 |
| Maximum | The Maximum for the resulting range | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   double | 1.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting wrapped value | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   double |  |
