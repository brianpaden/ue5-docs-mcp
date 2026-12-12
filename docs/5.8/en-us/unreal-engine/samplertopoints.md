# SamplerToPoints

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SamplerToPoints

> Application Version: 5.8

### Description

SamplerToPoints (v1)

Use a sampler to generate an attribute on points

Input(s) :
Sampler - Sampler to use to set the value of the attribute
Attribute - Name of the attribute to set the value on

Output(s):
Attribute [Passthrough] - Name of the attribute to set the value on

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Tags | Transfer Generate |
| Type | FDataflowSamplerToPointsNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points |  | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) | (Collection=()) |
| Sampler | Sampler to use to set the value of the attribute | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |
| Attribute | Name of the attribute to set the value on | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Dummy |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points |  | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) |  |
| Attribute | Name of the attribute to set the value on | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
