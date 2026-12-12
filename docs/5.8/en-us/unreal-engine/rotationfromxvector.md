# Rotation From X Vector

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/RotationFromXVector

> Application Version: 5.8

### Description

Return the Quaternion orientation corresponding to the direction in which the vector points.
Similar to the blueprint "Rotation From X Vector" version, returns a result without roll such that it preserves the up vector.

@note If you don't care about preserving the up vector and just want the most direct rotation, you can use the faster "From Two Vectors"

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Math|Quaternion |
| Tags | Orientation, From Axis |
| Type | [FRigVMFunction\_MathQuaternionFromXVector](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_MathQuaternionFro-_5?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Value | The input direction vector | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=1.000000,Y=0.000000,Z=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Result | The resulting rotation | [Quat](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
