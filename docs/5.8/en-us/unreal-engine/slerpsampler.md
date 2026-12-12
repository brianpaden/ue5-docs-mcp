# SLerp Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SLerpSampler

> Application Version: 5.8

### Description

SLerp Sampler (v1)

SLerpSampler
Input(s) : 2 Vector Samplers, optional BlendSampler (if not connected blend value will be used)
Output(s): Vector sampler outputting the spherical linear interpolated value of the incoming vectors

Input(s) :
SamplerA - First vector input for slerp
SamplerB - Second vector input for slerp
BlendSampler - Optional FloatSampler to control blend per sampled vectors
Blend - If BlendSampler is not connected this value controls the blend

Output(s):
SamplerA [Passthrough] - First vector input for slerp

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Tags | Linear Interpolation |
| Type | FDataflowSLerpSamplerNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SamplerA | First vector input for slerp | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) | () |
| SamplerB | Second vector input for slerp | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) | () |
| BlendSampler | Optional FloatSampler to control blend per sampled vectors | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) | () |
| Blend | If BlendSampler is not connected this value controls the blend | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SamplerA | First vector input for slerp | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) |  |
