# TextureToAttribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/TextureToAttribute

> Application Version: 5.8

### Description

TextureToAttribute (v1)

Transfer data from a texture to a an attribute in a collection
The texture is sampled at the specific UVs (UVChannel parameter) and is transfered to an float attribute in the selected vertex group
Sampling is done using bilinear filtering

Input(s) :
Collection - Collection to transfer the attribute data to
Texture - Texture to transfer the attribute from
UVChannel - UV channel to use to sample the texture
AttributeName - Name of the attribute to to transfer the texture color to

Output(s):
Collection [Passthrough] - Collection to transfer the attribute data to
AttributeName [Passthrough] - Name of the attribute to to transfer the texture color to

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Dataflow |
| Tags | Transfer UVs Projection |
| Type | FDataflowTextureToAttributeNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VertexGroup | Vertex group to use | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |
| bMultithreadProcessing | transfers texture data to vertices using Parallelfor | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to transfer the attribute data to | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| Texture | Texture to transfer the attribute from | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UTexture2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UTexture2D?application_version=5.8)> | None |
| UVChannel | UV channel to use to sample the texture | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| AttributeName | Name of the attribute to to transfer the texture color to | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to transfer the attribute data to | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| AttributeName | Name of the attribute to to transfer the texture color to | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
