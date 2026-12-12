# SamplerToAttribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SamplerToAttribute

> Application Version: 5.8

### Description

SamplerToAttribute (v1)

Use a float or vector sampler to generate the value of an attribute

Input(s) :
Collection [Intrinsic] - Collection to set the attribute data to
Sampler - Sampler to use to set the value of the attribute
AttributeName - Name of the attribute to set the value on
VertexSelection - Select vertices to sample value on them

Output(s):
Collection [Passthrough] - Collection to set the attribute data to
AttributeName [Passthrough] - Name of the attribute to set the value on

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Dataflow |
| Tags | Transfer Generate |
| Type | FDataflowSamplerToAttributeNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bSaveAsColor | If Sampler input is a FloatSampler and this flag is on then data will be saved as LinearColor using the sampled float values to create grayscale colors, If Sampler input is a VectorSampler type and this flag is on then data will be saved as LinearColor using the sampled vector values to set the colors | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| VertexGroup | Vertex group to use | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |
| bUseDefaultValue |  | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| DefaultValue | This value gets assigned to the non-selected vertices, when the input sampler is a FloatSampler | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| DefaultVectorValue | This value gets assigned to the non-selected vertices, when the input sampler is a VectorSampler | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to set the attribute data to | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Sampler | Sampler to use to set the value of the attribute | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |
| AttributeName | Name of the attribute to set the value on | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Dummy |
| VertexSelection | Select vertices to sample value on them | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to set the attribute data to | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| AttributeName | Name of the attribute to set the value on | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
