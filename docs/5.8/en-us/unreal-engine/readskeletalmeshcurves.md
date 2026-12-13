# ReadSkeletalMeshCurves

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/readskeletalmeshcurves

> Application Version: 5.8

ReadSkeletalMeshCurves (v1) Read Skeletal Mesh Curves Dataflow Node

### Description

ReadSkeletalMeshCurves (v1)

Read Skeletal Mesh Curves Dataflow Node

### Information

|  |  |
| --- | --- |
| Module | [ChaosFleshNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes?application_version=5.8) |
| Category | Flesh |
| Type | [FReadSkeletalMeshCurvesDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes/FReadSkeletalMeshCurvesDataflowN-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ImportSKMCurveNames | Click on this button to import curve names from the skeletal mesh. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| AssignSKMCurveToMuscle | Click on this button to assign curve to muscles by name. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| CurveMuscleNameArray |  | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| SkeletalMesh |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| GeometrySelection |  | [FDataflowGeometrySelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowGeometrySelection?application_version=5.8) |  |
