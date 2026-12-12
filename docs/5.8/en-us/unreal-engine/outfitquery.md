# OutfitQuery

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/OutfitQuery

> Application Version: 5.8

### Description

OutfitQuery (v1)

Query an Outfit about its properties.

Input(s) :
Outfit - Input/output collection (output is always a passthrough).

Output(s):
Outfit [Passthrough] - Input/output collection (output is always a passthrough).
bHasAnyValidPieces - Whether this Outfit has any valid pieces.
bHasAnyValidBodySizes - Whether this Outfit has any valid body sizes.

### Information

|  |  |
| --- | --- |
| Package | ChaosOutfitAssetDataflowNodes |
| Category | Outfit |
| Tags | Outfit Query |
| Type | FChaosOutfitAssetOutfitQueryNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bBodyPartMustExist | Check that body parts are present in the asset registry when checking for valid body sizes. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bMeasurementsMustExist | Check that measurements are valid when checking for valid body sizes. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bInterpolationDataMustExist | Check that some interpolation data exists when checking for valid body sizes. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | Input/output collection (output is always a passthrough). | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Outfit | Input/output collection (output is always a passthrough). | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosOutfit](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosOutfitAssetEngine/UChaosOutfit?application_version=5.8)> |  |
| bHasAnyValidPieces | Whether this Outfit has any valid pieces. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bHasAnyValidBodySizes | Whether this Outfit has any valid body sizes. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
