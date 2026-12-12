# DisplaceDataflowMesh

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/DisplaceDataflowMesh

> Application Version: 5.8

### Description

DisplaceDataflowMesh (v1)

Displace mesh vertices by a sampler
If the connected sampler is a VectorSampler, the selected vertices will be displaced by the sampled vector value.
If the connected sampler is a FloatSampler, the selected vertices will be displaced along the vertex normal by the sampled float value.

Input(s) :
Mesh [Intrinsic] - Output mesh
Selection - VertexSelection to specify which vertices will be displaced. If it is not connected, all vertices will be displaced.
Sampler - Sampler to displace vertices
If the sampler is a VectorSampler, the selected vertices will be displaced by the sampled vector value.
If the sampler is a FloatSampler, the selected vertices will be displaced along the vertex normal by the sampled float value.

Output(s):
Mesh [Passthrough] - Output mesh

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | DataflowMesh|Transform |
| Tags | Offset Deform Sampler Normals |
| Type | FDisplaceDataflowMeshDataflowNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bRecomputeNormals | If it is true, vertex normals will be recomputed after diplacement | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> | None |
| Sampler | Sampler to displace vertices If the sampler is a VectorSampler, the selected vertices will be displaced by the sampled vector value. If the sampler is a FloatSampler, the selected vertices will be displaced along the vertex normal by the sampled float value. | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |
| Selection | VertexSelection to specify which vertices will be displaced. If it is not connected, all vertices will be displaced. | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Mesh | Output mesh | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UDataflowMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine/UDataflowMesh?application_version=5.8)> |  |
