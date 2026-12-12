# GetOrMakeOutfitFromAsset

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetOrMakeOutfitFromAsset

> Application Version: 5.8

### Description

GetOrMakeOutfitFromAsset (v1)

Extract the Outfit from an Outfit Asset.
If the Outfit does not exist (e.g., this OutfitAsset has been cooked), recreate a new one.

Input(s) :
OutfitAsset - The Outfit Asset input.

Output(s):
Outfit - The Outfit output.

### Information

|  |  |
| --- | --- |
| Package | ChaosOutfitAssetDataflowNodes |
| Category | Outfit |
| Tags | Get Make Outfit |
| Type | FChaosOutfitAssetGetOrMakeOutfitFromAssetNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| OutfitAsset | The Outfit Asset input. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfitAsset](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfitAsset?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The Outfit output. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> |  |
