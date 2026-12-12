# SetVertexTetrahedraPositionTargetBinding

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetVertexTetrahedraPositionTargetBinding

> Application Version: 5.8

### Description

SetVertexTetrahedraPositionTargetBinding (v1)

Set Vertex Tetrahedra Position Target Binding Dataflow Node

### Information

|  |  |
| --- | --- |
| Module | [ChaosFleshNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes?application_version=5.8) |
| Category | Flesh |
| Type | [FSetVertexTetrahedraPositionTargetBindingDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes/FSetVertexTetrahedraPositionTarg-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PositionTargetStiffness |  | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 10000.000000 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| TargetIndicesIn |  | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8)> |  |
| GeometryGroupGuidsIn |  | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8)> |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
