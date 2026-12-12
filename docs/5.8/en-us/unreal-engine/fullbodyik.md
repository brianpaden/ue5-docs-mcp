# Full Body IK

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/ControlRig/FullBodyIK

> Application Version: 5.8

### Description

Based on a Position Based solver at core, this node can solve multi chains within a root using multi effectors

### Information

|  |  |
| --- | --- |
| Module | [PBIK](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PBIK?application_version=5.8) |
| Category | Debug |
| Type | [FRigUnit\_PBIK](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PBIK/FRigUnit_PBIK?application_version=5.8) |

### IO

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ExecutePin | This property is used to chain multiple mutable units together | [Execute Context](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/RigVM/FRigVMExecuteContext?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Root | This is usually the top-most skinned bone; often the "Pelvis" or "Hips", but can be set to any bone. Bones above the root will be ignored by the solver. Bones that are located *between* the Root and the effectors will be included in the solve. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | None |
| Effectors | An array of effectors. These specify target transforms for different parts of the skeleton. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FPBIKEffector](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PBIK/FPBIKEffector?application_version=5.8)> | () |
| BoneSettings | Per-bone settings to control the resulting pose. Includes limits and preferred angles. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FPBIKBoneSetting](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PBIK/FPBIKBoneSetting?application_version=5.8)> | () |
| ExcludedBones | These bones will be excluded from the solver. They will not bend and will not contribute to the constraint set. Use the ExcludedBones array instead of setting Rotation Stiffness to very high values or Rotation Limits with zero range. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8)> | () |
| Settings | Global solver settings. | [PBIKSolver Settings](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PBIK/FPBIKSolverSettings?application_version=5.8) | (Iterations=20,SubIterations=0,MassMultiplier=1.000000,bAllowStretch=False,RootBehavior=PrePull,PrePullRootSettings=(RotationAlpha=0.000000,RotationAlphaX=1.000000,RotationAlphaY=1.000000,RotationAlphaZ=1.000000,PositionAlpha=1.000000,PositionAlphaX=1.000000,PositionAlphaY=1.000000,PositionAlphaZ=1.000000),GlobalPullChainAlpha=1.000000,MaxAngle=30.000000,OverRelaxation=1.300000) |
| Debug | Debug drawing options. | [PBIKDebug](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/PBIK/FPBIKDebug?application_version=5.8) | (DrawScale=1.000000,bDrawDebug=False) |
