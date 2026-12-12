# Lerp Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/LerpSampler

> Application Version: 5.8

### Description

Lerp Sampler (v1)

LerpSampler
Input(s) : 2 Float or Vector Sampler, optional BlendSampler (if not connected blend value can be used)
Output(s): Same type of sampler as the input ooutputting the lerped value

Input(s) :
SamplerA - First input for lerp
SamplerB - Second input for lerp
BlendSampler - Optional FloatSampler to control lerp per sampled points
Blend - If BlendSampler is not connected this value controls the lerp

Output(s):
SamplerA [Passthrough] - First input for lerp

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Tags | Linear Interpolation |
| Type | FDataflowLerpSamplerNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SamplerA | First input for lerp | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |
| SamplerB | Second input for lerp | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |
| BlendSampler | Optional FloatSampler to control lerp per sampled points | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) | () |
| Blend | If BlendSampler is not connected this value controls the lerp | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SamplerA | First input for lerp | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) |  |
