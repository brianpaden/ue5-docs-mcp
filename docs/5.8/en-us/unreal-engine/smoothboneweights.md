# SmoothBoneWeights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SmoothBoneWeights

> Application Version: 5.8

### Description

SmoothBoneWeights (v1)

Smooth bone weights on a dynamic mesh using Laplacian weight smoothing.

Input(s) :
Mesh [Intrinsic] - Mesh with skin weights to smooth
Strength - Blend factor between original and smoothed weights (0=no change, 1=fully smoothed)
NumIterations - Number of smoothing iterations to apply
WeightProfile - Name of the skin weight profile to smooth.

Output(s):
Mesh [Passthrough] - Mesh with skin weights to smooth

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | SkeletonUtil |
| Tags | Relax Blend |
| Type | FSmoothMeshBoneWeightsDataflowNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Mesh with skin weights to smooth | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> | None |
| Strength | Blend factor between original and smoothed weights (0=no change, 1=fully smoothed) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.500000 |
| NumIterations | Number of smoothing iterations to apply | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 1 |
| WeightProfile | Name of the skin weight profile to smooth. | [FName](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FName?application_version=5.8) | Default |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Mesh with skin weights to smooth | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDynamicMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/GeometryFramework/UDynamicMesh?application_version=5.8)> |  |
