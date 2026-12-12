# GetOutfitRBFInterpolationData

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetOutfitRBFInterpolationData

> Application Version: 5.8

### Description

GetOutfitRBFInterpolationData (v1)

Extract the Body Part RBF Interpolation Data from an Outfit.

Input(s) :
Outfit - The source Outfit.
BodySizeIndex - The body size index.
BodyPartIndex - The body part (sub) index.

Output(s):
Outfit [Passthrough] - The source Outfit.
InterpolationData - The interpolation data.

### Information

|  |  |
| --- | --- |
| Package | ChaosOutfitAssetDataflowNodes |
| Category | Outfit |
| Tags | Outfit RBF Interpolation Data |
| Type | FChaosGetOutfitRBFInterpolationDataNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The source Outfit. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> | None |
| BodySizeIndex | The body size index. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |
| BodyPartIndex | The body part (sub) index. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | 0 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The source Outfit. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> |  |
| InterpolationData | The interpolation data. | [FMeshResizingRBFInterpolationData](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/MeshResizingCore/FMeshResizingRBFInterpolationDat-?application_version=5.8) |  |
