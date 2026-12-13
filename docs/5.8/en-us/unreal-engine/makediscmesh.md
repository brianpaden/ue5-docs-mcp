# MakeDiscMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/makediscmesh

> Application Version: 5.8

MakeDiscMesh (v2) Make a disc mesh Output(s): Mesh - Output mesh

### Description

MakeDiscMesh (v2)

Make a disc mesh

Output(s):
Mesh - Output mesh

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Generators|Mesh |
| Type | FMakeDiscMeshDataflowNode\_v2 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Radius | Radius | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 50.000000 |
| Normal | Normal vector of all vertices will be set to this value. Default is +Z axis. | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=1.000000) |
| AngleSamples | Number of vertices around circumference | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 12 |
| RadialSamples | Number of vertices along radial spokes | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 2 |
| StartAngle | Start of angle range spanned by disc, in degrees | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| EndAngle | End of angle range spanned by disc, in degrees | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 360.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
