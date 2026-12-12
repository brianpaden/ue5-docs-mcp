# Draw Transform Array

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/DrawTransformArray

> Application Version: 5.8

### Description

Given a transform array, will draw a point, axis, or a box in the viewport

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Debug |
| Type | [FRigVMFunction\_DebugTransformArrayMutableNoSpace](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_DebugTransformArr-_1?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable nodes together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Transforms | An array of input transforms to draw | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FTransform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> | () |
| ParentIndices | An array of parent indices for each transform. If this is specified lines will be drawn from each child to parent to represent a hierarchy. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> | () |
| Mode | The mode to use when drawing the transforms | [Rig Unit Debug Transform Mode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/ERigUnitDebugTransformMode?application_version=5.8) | Axes |
| Color | The debug color to use | [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) | (R=1.000000,G=1.000000,B=1.000000,A=1.000000) |
| Thickness | The line thickness to use | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Scale | The scale to scale the transforms by | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 10.000000 |
| WorldOffset | The world offset to pre-multiply the transforms with | [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |
| bEnabled | If False the debug drawing will be skipped | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| DebugDrawSettings | The debug draw settings for this node | [Rig VMDebug Draw Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDebugDrawSettings?application_version=5.8) | (DepthPriority=SDPG\_Foreground,Lifetime=-1.000000) |
