# CollectionVerticesToPoints

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/CollectionVerticesToPoints

> Application Version: 5.8

### Description

CollectionVerticesToPoints (v1)

Create points from vertices in a collection

Input(s) :
Collection [Intrinsic] - GeometryCollection for the vertices
Selection - If connected, only the selected vertices will be part of the output

Output(s):
Points - Output points

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Points |
| Type | FDataflowCollectionVerticesToPointsNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bCopyAttributes | Copy attributes from vertices to points, it is ignored when ScatterExtraPoints is on | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bScatterExtraPoints | Add extra points | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bDeterministic | Use deterministic noise for the extra points generation | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| RandomSeed | Seed for the noise for the extra points generation | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| PointDensity | Density for the extra points generation | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.100000 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | GeometryCollection for the vertices | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Selection | If connected, only the selected vertices will be part of the output | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points | Output points | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) |  |
