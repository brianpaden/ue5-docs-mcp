# RadialTetrahedron

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/radialtetrahedron

> Application Version: 5.8

RadialTetrahedron (v1) @todo(deprecate), rename to FRadialTetrahedronDataflowNode

### Description

RadialTetrahedron (v1)

@todo(deprecate), rename to FRadialTetrahedronDataflowNode

### Information

|  |  |
| --- | --- |
| Module | [ChaosFleshNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes?application_version=5.8) |
| Category | Flesh |
| Type | [FRadialTetrahedronDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosFleshNodes/FRadialTetrahedronDataflowNodes?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| InnerRadius |  | double | 1.000000 |
| OuterRadius |  | double | 2.000000 |
| Height |  | double | 1.000000 |
| RadialSample |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 2 |
| AngularSample |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 4 |
| VerticalSample |  | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 2 |
| BulgeRatio |  | double | 0.000000 |
| bDiscardInteriorTriangles |  | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
