# Calculate Physics Collision

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/CalculatePhysicsCollision

> Application Version: 5.8

### Description

Discards any existing collision data and replaces it with a shape based on the joint positions.
Note: This node only runs during the construction event (before physics instantiation,
after which this data is frozen).

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRigPhysics](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRigPhysics?application_version=5.8) |
| Category | RigPhysics |
| Tags | Physics |
| Type | [FRigUnit\_HierarchyAutoCalculateCollision](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRigPhysics/FRigUnit_HierarchyAutoCalculateC-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PhysicsBodyComponentKey | The Physics Body to be updated | [Rig Component Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigComponentKey?application_version=5.8) | (ElementKey=(Type=Bone,Name=""),Name="PhysicsBody") |
| MinAspectRatio | For boxes: The minimum box extent, as a proportion of the maximum box extent. For capsules: The minimum radius, as a proportion of the length (not including the radius) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.250000 |
| MinSize | For boxes: The minimum side length. For capsules: The minimum radius | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
