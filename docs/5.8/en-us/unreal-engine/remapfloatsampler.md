# Remap Float Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/remapfloatsampler

> Application Version: 5.8

Remap Float Sampler (v1) Output an Remap float sampler

### Description

Remap Float Sampler (v1)

Output an Remap float sampler

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Tags | map |
| Type | FDataflowRemapFloatSamplerNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| RemapSampler |  | FDataflowRemapFloatSampler | (OriginalMin=0.000000,OriginalMax=1.000000,NewMin=0.000000,NewMax=2.000000,Power=1.000000,bClamp=False) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowFloatSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowFloatSampler?application_version=5.8) |  |
