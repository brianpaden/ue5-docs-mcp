# Sampler To Image

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SamplerToImage

> Application Version: 5.8

### Description

Sampler To Image (v1)

Sampler to Image
Input(s) : Float or Vector Sample
Output(s): an image created from the sampled values

Input(s) :
Sampler - Sampler input

Output(s):
Image - Output image

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Samplers |
| Tags | Texture, Slice |
| Type | FDataflowSamplerToImageNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Center | Center of the render bounds | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=0.000000,Y=0.000000,Z=0.000000) |
| Extent | Extent of the render bounds | [FVector](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=50.000000,Y=50.000000,Z=50.000000) |
| Plane | Slice plane orientation | EDataflowSlicePlaneOrientation | XYPlane |
| Offset | Relative offset of the slice plane inside the render bounds. The offset is beetween -1 and 1 | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| bNormalize | Normalize the incoming vector data, if incoming vector data represents colors this must be turned off | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| Resolution | Output image resolution | [EDataflowImageResolution](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/EDataflowImageResolution?application_version=5.8) | Resolution256 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Sampler | Sampler input | [FDataflowSamplerTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowSamplerTypes?application_version=5.8) | (Value=()) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Image | Output image | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) |  |
