# TextureToImage

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/TextureToImage

> Application Version: 5.8

### Description

TextureToImage (v1)
Experimental

Import a texture asset as an image. Texture must have CPU availability.

### Information

|  |  |
| --- | --- |
| Module | [DataflowEngine](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine?application_version=5.8) |
| Category | Image |
| Tags | Texture Image |
| Type | FDataflowTextureToImageNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TextureAsset |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UTexture2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UTexture2D?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Image |  | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) |  |
