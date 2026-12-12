# Set Physics Body Enable CCD

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/SetPhysicsBodyEnableCCD

> Application Version: 5.8

### Description

Enable/disable CCD. Note that this can be expensive, so disable it when not needed!
Requires CCD to be allowed in the solver.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_HierarchySetPhysicsBodyEnableCCD](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_HierarchySetPhysicsBody-_2?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsBodyComponentKey | The Physics Body to be updated | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsBody") |
| bEnableCCD | Enable / disable CCD. Note that this can be expensive, so disable it when not needed! Requires CCD to be allowed in the solver. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
