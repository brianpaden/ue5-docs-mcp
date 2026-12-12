# GetOutfitClothCollections

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetOutfitClothCollections

> Application Version: 5.8

### Description

GetOutfitClothCollections (v1)
Experimental

Extract the Cloth Collections contained into the specified source Outfit.

Input(s) :
Outfit - The source Outfit.
LodIndex - The LOD to output in the cloth collections array. Set to -1 to output all LODs

Output(s):
Outfit [Passthrough] - The source Outfit.
ClothCollections - The outfit cloth collections array in group of consecutives LODs for each of the outfit pieces.
NumLods - The number of LODs output in the cloth collections array.
NumPieces - The number of cloth pieces output in the cloth collections array.

### Information

|  |  |
| --- | --- |
| Package | ChaosOutfitAssetDataflowNodes |
| Category | Outfit |
| Tags | Outfit Cloth Collections |
| Type | FChaosGetOutfitClothCollectionsNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The source Outfit. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> | None |
| LodIndex | The LOD to output in the cloth collections array. Set to -1 to output all LODs | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | -1 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The source Outfit. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> |  |
| ClothCollections | The outfit cloth collections array in group of consecutives LODs for each of the outfit pieces. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8)<[FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8)> |  |
| NumLods | The number of LODs output in the cloth collections array. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| NumPieces | The number of cloth pieces output in the cloth collections array. | [int32](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
