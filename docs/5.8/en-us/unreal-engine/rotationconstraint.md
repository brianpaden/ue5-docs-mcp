# Rotation Constraint

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/RotationConstraint

> Application Version: 5.8

### Description

Constrains an item's rotation to multiple items' rotations

### Information

|  |  |
| --- | --- |
| Plugin | [ControlRig](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ControlRig?application_version=5.8) |
| Category | Constraints |
| Tags | Parent,Orientation,Orient,Rotate |
| Type | [FRigUnit\_RotationConstraintLocalSpaceOffset](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_RotationConstraintLocal-?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Child | The child to constrain | [Rig Element Key](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigElementKey?application_version=5.8) | (Type=Bone,Name="") |
| bMaintainOffset | If True the offset will be computed based on the current delta between each child and parent | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| Filter | The filter to apply on the transform | [Filter Option Per Axis](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/AnimationCore/FFilterOptionPerAxis?application_version=5.8) | (bX=True,bY=True,bZ=True) |
| Parents | The array of parents to constrain the child to | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FConstraintParent](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FConstraintParent?application_version=5.8)> | (()) |
| AdvancedSettings | The advanced settings of the constraint operation | [Rig Unit Rotation Constraint Advanced Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ControlRig/FRigUnit_RotationConstraint_Adva-?application_version=5.8) | (InterpolationType=Average,RotationOrderForFilter=XZY) |
| Weight | The weight to use when applying the resulting transform to the child | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |
