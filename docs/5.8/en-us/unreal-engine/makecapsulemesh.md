# MakeCapsuleMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/makecapsulemesh

> Application Version: 5.8

MakeCapsuleMesh (v2) Make a capsule mesh Output(s): Mesh - Output mesh

### Description

MakeCapsuleMesh (v2)

Make a capsule mesh

Output(s):
Mesh - Output mesh

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Generators|Mesh |
| Type | FMakeCapsuleMeshDataflowNode\_v2 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Radius | Radius of capsule | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 50.000000 |
| SegmentLength | Length of capsule line segment, so total height is SegmentLength + 2\*Radius | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 100.000000 |
| NumHemisphereArcSteps | Number of vertices along the 90-degree arc from the pole to edge of spherical cap. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 5 |
| NumCircleSteps | Number of vertices along each circle | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 6 |
| NumSegmentSteps | Number of subdivisions lengthwise along the cylindrical section | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
