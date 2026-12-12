# Mesh Vector Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MeshVectorSampler

> Application Version: 5.8

### Description

Mesh Vector Sampler (v1)

Mesh vector sampler
Input: a DataflowMesh
Output: for every sampled point certain data from the mesh (VectorToClosestPoint, ClosestTriangleNormal
ClosestPoint, ClosestPointUV etc)

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Type | FDataflowMeshVectorSamplerNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MeshSampler |  | FDataflowMeshVectorSampler | (Mesh=None,OutputType=VectorToClosestPoint,UVLayer=0) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) |  |
