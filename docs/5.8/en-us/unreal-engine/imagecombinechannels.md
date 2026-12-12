# ImageCombineChannels

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ImageCombineChannels

> Application Version: 5.8

### Description

ImageCombineChannels (v1)

Combine channels into a single RGBA image
Outputs are single channel images

Input(s) :
Red - Red channel - if not connected, use black color
Green - Green channel - if not connected, use black color
Blue - Blue channel - if not connected, use black color
Alpha - Alpha channel - if not connected, use black color

Output(s):
Image - Output image recombined from input channels

### Information

|  |  |
| --- | --- |
| Module | [DataflowCore](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore?application_version=5.8) |
| Category | Image |
| Type | FDataflowImageCombineChannelsNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| ResolutionOptions | resolution option | EDataflowImageCombineResolutionOption | Highest |
| Resolution | resolution of the output image if the resolution option is set to user defined | [EDataflowImageResolution](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/EDataflowImageResolution?application_version=5.8) | Resolution512 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Red | Red channel - if not connected, use black color | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) | () |
| Green | Green channel - if not connected, use black color | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) | () |
| Blue | Blue channel - if not connected, use black color | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) | () |
| Alpha | Alpha channel - if not connected, use black color | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Image | Output image recombined from input channels | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) |  |
