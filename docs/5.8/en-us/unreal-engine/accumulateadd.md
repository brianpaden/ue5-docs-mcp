# AccumulateAdd

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/accumulateadd

> Application Version: 5.8

Adds a value over time over and over again Adds a vector over time over and over again

### Description

Adds a value over time over and over again
Adds a vector over time over and over again

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Simulation|Accumulate |
| Tags | AccumulateAdd,Accumulate Add (Float),Simulate,++,Accumulate Add (Vector) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Increment | The value added on every iteration (depending on the IntegrateDeltaTime flag) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0.000000 |
| InitialValue | The initial value to start at | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0.000000 |
| bIntegrateDeltaTime | If True, the increment will be multiplied by the delta time as it is accumulated, treating it as a rate of change. This is advisable when dealing with variable frame rates. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting accumulated value | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
