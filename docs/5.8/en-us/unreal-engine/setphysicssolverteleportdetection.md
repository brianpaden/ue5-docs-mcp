# Set Physics Solver Teleport Detection

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetPhysicsSolverTeleportDetection

> Application Version: 5.8

### Description

Sets the solver's teleport-detection thresholds.
Note: Solver settings are pushed to the simulation each step, so this can be modified after physics instantiation.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_SetPhysicsSolverTeleportDetection](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_SetPhysicsSolverTelepor-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsSolverComponentKey | The physics solver | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsSolver") |
| TeleportDetection | The new teleport-detection thresholds | [Rig Physics Teleport Detection Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigPhysicsTeleportDetectionSett-?application_version=5.8) | (bFromPositionChange=True,PositionChangeThreshold=100.000000,bFromLinearAcceleration=True,LinearAccelerationThreshold=100000.000000,bFromOrientationChange=True,OrientationChangeThreshold=30.000000,bFromAngularAcceleration=True,AngularAccelerationThreshold=100000.000000) |
