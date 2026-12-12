# FilterSizedOutfit

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/FilterSizedOutfit

> Application Version: 5.8

### Description

FilterSizedOutfit (v1)

Select a single size for the passed Outfit and filter out all non matching sizes.

Input(s) :
Outfit - The Outfit to filter.
SizeName - The name of the body size to use to filter.
If the input Size Name is empty, the output will be set to a name set from the Target Body's measurements.
TargetBody - The target body Skeletal Mesh containing the measurements to select the required size to use to filter.
The target body is unused if Size Name is a valid name.

Output(s):
Outfit [Passthrough] - The Outfit to filter.
OutfitCollection - The Outfit Collection output, provided for convenience as a view into the Outfit object metadata.
SizeName [Passthrough] - The name of the body size to use to filter.
If the input Size Name is empty, the output will be set to a name set from the Target Body's measurements.

### Information

|  |  |
| --- | --- |
| Package | ChaosOutfitAssetDataflowNodes |
| Category | Outfit |
| Tags | Filter Sized Outfit |
| Type | FChaosOutfitAssetFilterSizedOutfitNode |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The Outfit to filter. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> | None |
| SizeName | The name of the body size to use to filter. If the input Size Name is empty, the output will be set to a name set from the Target Body's measurements. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| TargetBody | The target body Skeletal Mesh containing the measurements to select the required size to use to filter. The target body is unused if Size Name is a valid name. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[USkeletalMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/USkeletalMesh?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | The Outfit to filter. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> |  |
| SizeName | The name of the body size to use to filter. If the input Size Name is empty, the output will be set to a name set from the Target Body's measurements. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| OutfitCollection | The Outfit Collection output, provided for convenience as a view into the Outfit object metadata. | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
