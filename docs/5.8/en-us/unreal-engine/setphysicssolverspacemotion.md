# Set Physics Solver Space Motion

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetPhysicsSolverSpaceMotion

> Application Version: 5.8

### Description

Sets the solver's simulation space motion settings (conditioning + nested inertial-force / drag).
Note: Solver settings are pushed to the simulation each step, so this can be modified after physics instantiation.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_SetPhysicsSolverSpaceMotion](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_SetPhysicsSolverSpaceMo-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsSolverComponentKey | The physics solver | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsSolver") |
| SpaceMotion | The new simulation space motion settings | [Rig Physics Simulation Space Motion](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigPhysicsSimulationSpaceMotion?application_version=5.8) | (ScaleAndClampingSpace=Component,LinearMotionScale=(X=1.000000,Y=1.000000,Z=1.000000),bClampLinearVelocity=False,MaxLinearVelocityClamp=(X=10000.000000,Y=10000.000000,Z=10000.000000),bClampLinearAcceleration=False,MaxLinearAccelerationClamp=(X=10000.000000,Y=10000.000000,Z=10000.000000),AngularMotionScale=1.000000,bClampAngularVelocity=False,MaxAngularVelocityClamp=720.000000,bClampAngularAcceleration=False,MaxAngularAccelerationClamp=7200.000000,InertialForces=(Amount=1.000000,LinearEulerAmount=1.000000,AngularEulerAmount=1.000000,CentrifugalAmount=1.000000,CoriolisAmount=1.000000),Drag=(LinearDragMultiplier=1.000000,AngularDragMultiplier=1.000000,ExternalLinearDrag=(X=0.000000,Y=0.000000,Z=0.000000),ExternalVelocitySpace=World,ExternalLinearVelocity=(X=0.000000,Y=0.000000,Z=0.000000),ExternalAngularVelocity=(X=0.000000,Y=0.000000,Z=0.000000),ExternalTurbulenceVelocity=(X=0.000000,Y=0.000000,Z=0.000000))) |
