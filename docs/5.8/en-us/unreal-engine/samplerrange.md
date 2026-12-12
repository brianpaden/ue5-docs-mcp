# SamplerRange

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SamplerRange

> Application Version: 5.8

### Description

SamplerRange (v1)

If the input is a FloatSampler, it samples a 3D grid of points into the input samplers RenderBounds, samples
the the input sampler using these points and computes the Min/Max values of the sampled values.
If the input is a VectorSampler, it samples a 3D grid of points into the input samplers RenderBounds, samples
the the input sampler using these points and computes the Min/Max values of the sampled vectors length values.

Input(s) :
Sampler [Intrinsic] - Input sampler

Output(s):
Sampler [Passthrough] - Input sampler
NumSamplePoints - Number of sampled points output
MinSampledValue - Minimum value of the sampled points output
MaxSampledValue - Maximum value of the sampled points output

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers|Utility |
| Type | FSamplerRangeDataflowNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| PointSeparation | PointSeparation used for the 3D grid point generation in the input sampler's RenderBounds | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 2.000000 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler | Input sampler | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler | Input sampler | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) |  |
| NumSamplePoints | Number of sampled points output | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| MinSampledValue | Minimum value of the sampled points output | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
| MaxSampledValue | Maximum value of the sampled points output | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) |  |
