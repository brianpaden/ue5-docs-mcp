# ExtractBodyPartsArrayFromBodySizeParts

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ExtractBodyPartsArrayFromBodySizeParts

> Application Version: 5.8

### Description

ExtractBodyPartsArrayFromBodySizeParts (v1)

Extract the array of Skeletal Mesh body parts for a single body size.

Input(s) :
BodySizeParts - The source Outfit body parts for a single body size.

Output(s):
BodyParts - The Outfit body part Skeletal Meshes for the input body size.

### Information

|  |  |
| --- | --- |
| Package | ChaosOutfitAssetDataflowNodes |
| Category | Outfit |
| Tags | Extract Outfit Body Parts Skeletal Mesh |
| Type | FChaosExtractBodyPartsArrayFromBodySizePartsNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BodySizeParts | The source Outfit body parts for a single body size. | FChaosOutfitBodySizeBodyParts | (BodyParts=) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BodyParts | The Outfit body part Skeletal Meshes for the input body size. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)>> |  |
