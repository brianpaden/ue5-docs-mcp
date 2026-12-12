# Harmonics

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/Harmonics

> Application Version: 5.8

### Description

Drives an array of items through a harmonics spectrum

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Simulation |
| Tags | Sin,Wave |
| Type | [FRigUnit\_ItemHarmonics](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_ItemHarmonics?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Targets | The items to drive. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FRigUnit\_Harmonics\_TargetItem](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_Harmonics_TargetItem?application_version=5.8)> | () |
| WaveSpeed | The speed of the wave to use | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=1.000000,Y=1.000000,Z=1.000000) |
| WaveFrequency | The frequency of the wave to use | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=1.000000,Y=0.600000,Z=0.800000) |
| WaveAmplitude | The amplitude in degrees per axis | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=70.000000,Z=0.000000) |
| WaveOffset | The positional offset of the wave | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=1.000000,Z=2.000000) |
| WaveNoise | The amount of noise to apply to the wave | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| WaveEase | The easing function to apply to the wave | [Rig VMAnim Easing Type](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigVMAnimEasingType?application_version=5.8) | Linear |
| WaveMinimum | The minimum value for the wave | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.500000 |
| WaveMaximum | The maximum value for the wave | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| RotationOrder | The rotation order to use when encoding the rotation | [Euler Rotation Order](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/AnimationCore/EEulerRotationOrder?application_version=5.8) | YZX |
