# Draw Arc

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/DrawArc

> Application Version: 5.8

### Description

Draws an arc in the viewport, can take in different min and max degrees

### Information

|  |  |
| --- | --- |
| Plugin | [RigVM](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/RigVM?application_version=5.8) |
| Category | Debug |
| Tags | Draw Ellipse, Draw Circle |
| Type | [FRigVMFunction\_DebugArcNoSpace](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMFunction_DebugArcNoSpace?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable nodes together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Transform | The transform of the arc to draw | [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |
| Color | The color to use for the debug draw | [Linear Color](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FLinearColor?application_version=5.8) | (R=1.000000,G=0.000000,B=0.000000,A=1.000000) |
| Radius | The radius of the arc to draw | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 10.000000 |
| MinimumDegrees | The minimum angle in degrees of the arc | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| MaximumDegrees | The maximum angle in degrees of the arc | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 360.000000 |
| Thickness | The line thickness to use for the debug draw | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Detail | The detail to use when drawing the arc | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 16 |
| WorldOffset | The world offset to pre-multiply the positions with | [Transform](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (Rotation=(X=0.000000,Y=0.000000,Z=0.000000,W=1.000000),Translation=(X=0.000000,Y=0.000000,Z=0.000000),Scale3D=(X=1.000000,Y=1.000000,Z=1.000000)) |
| bEnabled | If set to False the debug drawing will be skipped | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| DebugDrawSettings | The debug draw settings for this node | [Rig VMDebug Draw Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMDebugDrawSettings?application_version=5.8) | (DepthPriority=SDPG\_Foreground,Lifetime=-1.000000) |
