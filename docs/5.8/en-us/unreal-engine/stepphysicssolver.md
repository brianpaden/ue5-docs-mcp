# Step Physics Solver

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/StepPhysicsSolver

> Application Version: 5.8

### Description

Steps the specified physics solver

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Simulate |
| Type | [FRigUnit\_StepPhysicsSolver1](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_StepPhysicsSolver1?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsSolverComponentKey | The physics solver that should be stepped | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsSolver") |
| DeltaTimeOverride | If this is zero, then the execute context time will be used. If this is positive then it will override the delta time. A negative value will prevent the solver from stepping, but there will still be update costs associated with the node. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| SimulationSpaceDeltaTimeOverride | If this is zero, then the simulation delta time will be used for evaluating movement of the simulation space. If this is positive then it will override. This may be needed if the component movement is being done in parallel, in which case you might need to pass in the previous time delta here. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Alpha | How much of the simulation is combined with the input bone. This currently happens in component space. Each body additionally has its own PhysicsBlendWeight, and the effective blend per body is Alpha \* PhysicsBlendWeight. When Alpha is zero the simulation is bypassed entirely (pass-through) - see bTrackVelocitiesDuringPassThrough for the resume behaviour. Note that only Alpha triggers the fast pass-through: setting every body's PhysicsBlendWeight to zero leaves the bones at the input animation pose (no hierarchy writeback), but the simulation still runs. Set Alpha to zero if you want to skip the simulation cost entirely. | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
| bTrackVelocitiesDuringPassThrough | When true and Alpha is zero, the solver still tracks source bone transforms each frame so that velocities are valid when Alpha increases (smooth resume), at a small per-body cost. When false and Alpha is zero, the pass-through is near-zero cost but the simulation does a brief warm-up reset (forcing kinematic tracking for a few frames) when Alpha increases. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| VisualizationSettings | Settings that specify how the solver state should be visualized during/after the step | [Rig Physics Visualization Settings 1](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigPhysicsVisualizationSettings-?application_version=5.8) | (LineThickness=1.000000,ShapeSize=1,ShapeDetail=16,bShowBodies=False,bShowCentreOfMass=False,bShowJoints=False,bShowControls=False,bShowWorldObjects=False,bShowWorldOverlapBox=False,bShowActiveContacts=False,bShowInactiveContacts=False) |
