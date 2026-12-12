# Set Physics Body Solver Settings

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetPhysicsBodySolverSettings

> Application Version: 5.8

### Description

Sets the body solver settings etc for a physics component body.
Note: This node only runs during the construction event (before physics instantiation,
after which this data is frozen).

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_HierarchySetBodySolverSettings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_HierarchySetBodySolverS-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsBodyComponentKey | The Physics Body to be updated | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsBody") |
| BodySolverSettings | Sets the body solver settings of the Physics Body | [Rig Physics Body Solver Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigPhysicsBodySolverSettings?application_version=5.8) | (PhysicsSolverComponentKey=(ElementKey=(Type=None,Name=""),Name=""),bUseAutomaticSolver=True,SourceBone=(Type=None,Name=""),TargetBone=(Type=None,Name=""),bIncludeInChecksForReset=True) |
