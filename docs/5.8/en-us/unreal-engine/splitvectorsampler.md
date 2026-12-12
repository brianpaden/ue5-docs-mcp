# Split Vector Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SplitVectorSampler

> Application Version: 5.8

### Description

Split Vector Sampler (v1)

Split vector sampler
Input(s): a vector sampler to split it into X, Y, Z float samplers
Output(s): 3 float samplers (X, Y, Z)

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Type | FDataflowSplitVectorSamplerNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SamplerX |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) |  |
| SamplerY |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) |  |
| SamplerZ |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) |  |
