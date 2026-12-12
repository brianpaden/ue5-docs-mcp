# Vector Deviation Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/VectorDeviationSampler

> Application Version: 5.8

### Description

Vector Deviation Sampler (v1)

Dataflow Vector Deviation Sampler Node

Input(s) :
ReferenceVector - If BlendSampler is not connected this value controls the lerp

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Type | FDataflowVectorDeviationSamplerNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) | () |
| ReferenceVector | If BlendSampler is not connected this value controls the lerp | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=1.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VectorDeviationSampler |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) |  |
