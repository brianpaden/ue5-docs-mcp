# Get Physics Solver Teleport Detection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetPhysicsSolverTeleportDetection

> Application Version: 5.8

### Description

Gets the solver's teleport-detection thresholds.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_GetPhysicsSolverTeleportDetection](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_GetPhysicsSolverTelepor-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsSolverComponentKey | The physics solver | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsSolver") |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TeleportDetection | The current teleport-detection thresholds | [Rig Physics Teleport Detection Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigPhysicsTeleportDetectionSett-?application_version=5.8) |  |
