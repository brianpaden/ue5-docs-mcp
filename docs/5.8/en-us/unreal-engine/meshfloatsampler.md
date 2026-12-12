# Mesh Float Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/MeshFloatSampler

> Application Version: 5.8

### Description

Mesh Float Sampler (v1)

Mesh float sampler
Input: a DataflowMesh
Output: for every sampled point certain data from the mesh (ClosestPointDistance, ClosestTriangleID)

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Type | FDataflowMeshFloatSamplerNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MeshSampler |  | FDataflowMeshFloatSampler | (Mesh=None,OutputType=ClosestPointDistance) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) |  |
