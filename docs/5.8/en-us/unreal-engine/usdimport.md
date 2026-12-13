# USDImport

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/usdimport

> Application Version: 5.8

USDImport (v3) Import a USD file from a third party garment construction software.

### Description

USDImport (v3)

Import a USD file from a third party garment construction software.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetUsdDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetUsdDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth USD Import |
| Type | FChaosClothAssetUSDImportNode\_v3 |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bImportSimMesh | Only import the simulation mesh data from the USD file. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bImportRenderMesh | Only import the render mesh data from the USD file. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bImportWithOpacity | Importing the render mesh with opacity requires transluscency to be enable in the project settings. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| UsdFile | Path of the USD file to import. | [FChaosClothAssetImportFilePath](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetImportFilePath?application_version=5.8) | (FilePath="") |
| ReimportUsdFile | Click on this button to reimport the specified USD file and regenerate the intermediary assets. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| ReloadSimStaticMesh | The USD import process generates an intermediary simulation static mesh. Click on this button to reimport it without reimporting the USD file. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| ReloadRenderStaticMesh | The USD import process generates an intermediary render static mesh. Click on this button to reimport it without reimporting the USD file. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
| PackagePath | Content folder where all the USD assets are imported. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| ImportedSimStaticMesh | The static mesh created from the USD import process used as simulation mesh. Note that this property can still be empty after successfully importing a simulation mesh depending on whether the simulation mesh is imported from an older version of USD cloth schema. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UStaticMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UStaticMesh?application_version=5.8)> | None |
| ImportedUVScale | The UV scale used to import the patterns from the imported static mesh UV coordinates. | [FVector2f](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | (X=1.000000,Y=1.000000) |
| ImportedRenderStaticMesh | The static mesh created from the USD import process used as render mesh. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UStaticMesh](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UStaticMesh?application_version=5.8)> | None |
| ImportedSimAssets | List of all the simulation static mesh's dependent assets. This does not include any Engine, or Engine plugin content. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |
| ImportedRenderAssets | List of all the render static mesh's dependent assets. This does not include any Engine, or Engine plugin content. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
