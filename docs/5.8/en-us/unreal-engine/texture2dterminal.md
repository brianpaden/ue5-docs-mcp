# Texture2DTerminal

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/Texture2DTerminal

> Application Version: 5.8

### Description

Texture2DTerminal (v1)

Terminal node to a save a dependent 2D texture
The terminal node will create an asset if it does not exists yet

Input(s) :
Image - Image data to store in the texture
AssetPath - Path to the texture asset to create or update

Output(s):
TextureAsset - Texture asset matching AssetPath and updated with the image data

### Information

|  |  |
| --- | --- |
| Module | [DataflowEngine](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowEngine?application_version=5.8) |
| Category | Terminal |
| Tags | Path Asset Image |
| Type | FDataflowTexture2DTerminalNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Image | Image data to store in the texture | [FDataflowImage](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowImage?application_version=5.8) | () |
| AssetPath | Path to the texture asset to create or update | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TextureAsset | Texture asset matching AssetPath and updated with the image data | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UTexture2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UTexture2D?application_version=5.8)> |  |
