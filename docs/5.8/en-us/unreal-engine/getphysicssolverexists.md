# Get Physics Solver Exists

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetPhysicsSolverExists

> Application Version: 5.8

### Description

Indicates whether the component exists and is a Physics Solver

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Query,Simulation |
| Type | [FRigUnit\_GetPhysicsSolverExists](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_GetPhysicsSolverExists?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsSolverComponentKey | The component key to check | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name="Root"),Name="PhysicsSolver") |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bExists | Whether the component exists and is a Physics Solver | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
