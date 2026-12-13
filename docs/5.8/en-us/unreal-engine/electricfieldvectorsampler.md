# ElectricField Vector Sampler

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/electricfieldvectorsampler

> Application Version: 5.8

ElectricField Vector Sampler (v1) Output a ElectricField vector sampler

### Description

ElectricField Vector Sampler (v1)

Output a ElectricField vector sampler

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Type | FDataflowElectricFieldVectorSamplerNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ElectricFieldSampler |  | FDataflowElectricFieldVectorSampler | (Charges=,Scalar=0.001000,bClamp=False,MaxMagnitude=10.000000,ChargesFromSampler=(Collection=()),RenderBounds=(Min=(X=-50.000000,Y=-50.000000,Z=-50.000000),Max=(X=50.000000,Y=50.000000,Z=50.000000),IsValid=True)) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Charges |  | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) | (Collection=()) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler |  | [FDataflowVectorSampler](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowVectorSampler?application_version=5.8) |  |
