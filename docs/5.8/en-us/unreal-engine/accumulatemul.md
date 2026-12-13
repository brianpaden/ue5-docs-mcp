# AccumulateMul

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/accumulatemul

> Application Version: 5.8

2 nodes with name AccumulateMul

## AccumulateMul ()

Multiplies a value over time over and over again
Multiplies a vector over time over and over again

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Simulation|Accumulate |
| Tags | AccumulateMul,Accumulate Mul (Float),Simulate,\*\*,Accumulate Mul (Vector) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Multiplier | The multiplier to apply on every iteration (depending on the IntegrateDeltaTime flag) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1.000000 |
| InitialValue | The initial value to start at | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1.000000 |
| bIntegrateDeltaTime | If True, the multiplier will be scaled depending on the delta time as it is accumulated, making the resulting accumulation less sensitive to varying frame rates. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting accumulated value | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8)   [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |

## AccumulateMul ()

Multiplies a quaternion over time over and over again
Multiplies a transform over time over and over again

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Simulation|Accumulate |
| Tags | AccumulateMul,Accumulate Mul (Quaternion),Simulate,\*\*,Accumulate Mul (Transform) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Multiplier | The multiplier to apply on every iteration (depending on the IntegrateDeltaTime flag) | [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000,W=1.000000) |
| InitialValue | The initial value to start at | [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000,W=1.000000) |
| bFlipOrder | If True the multiplier will be pre-multiplied, otherwise post-multiplied | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bIntegrateDeltaTime | If True, the multiplier will be scaled depending on the delta time as it is accumulated, making the resulting accumulation less sensitive to varying frame rates. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting accumulated value | [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)   [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
