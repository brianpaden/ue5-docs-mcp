# Get Physics Body Point Velocity

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/GetPhysicsBodyPointVelocity

> Application Version: 5.8

### Description

Retrieves the current linear velocity of the body at a point in space.

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_HierarchyGetPhysicsBodyPointVelocity](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_HierarchyGetPhysicsBody-_3?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsBodyComponentKey | The Physics Body to be queried | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsBody") |
| Position | The position to calculate the velocity at. | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| Space | The space that Position is specified in. | [Physics Control Space](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PhysicsControl/EPhysicsControlSpace?application_version=5.8) | Body |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Velocity | The current velocity at Position. | [Vector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
