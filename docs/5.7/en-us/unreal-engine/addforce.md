# Add Force

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/AddForce

> Application Version: 5.8

### Description

This will add a force (or impulse, torque, velocity change etc) to the body. The force record
will be stored in the physics body component, and then applied next time the solver is stepped,
after which the record will be cleared.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics, Impulse, Torque, Acceleration, Velocity |
| Type | [FRigUnit\_HierarchyAddPhysicsBodyForce](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_HierarchyAddPhysicsBody-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsBodyComponentKey | The Physics Body to be updated | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsBody") |
| ForceAndTorque | The desired force/torque to be applied | [Physics Control Force and Torque Data](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PhysicsControl/FPhysicsControlForceAndTorqueDat-?application_version=5.8) | (LocationSpace=Body,ForceAndTorqueSpace=World,Type=Force,Linear=(X=0.000000,Y=0.000000,Z=0.000000),Angular=(X=0.000000,Y=0.000000,Z=0.000000),Location=(X=0.000000,Y=0.000000,Z=0.000000)) |
| Name | The optional name of this force record. Used to identify the force records, and potentially delete it. Can be blank. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
