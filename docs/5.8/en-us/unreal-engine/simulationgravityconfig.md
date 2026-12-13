# SimulationGravityConfig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/simulationgravityconfig

> Application Version: 5.8

SimulationGravityConfig (v1) Gravity properties configuration node.

### Description

SimulationGravityConfig (v1)

Gravity properties configuration node.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Gravity Config |
| Type | [FChaosClothAssetSimulationGravityConfigNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_18?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bUseGravityOverride | Use the config gravity value instead of world gravity. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| GravityScaleWeighted | Scale factor applied to the world gravity and also to the clothing simulation interactor gravity. Does not affect the gravity if set using the override below. | [FChaosClothAssetWeightedValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetWeightedValue?application_version=5.8) | (bIsAnimatable=True,Low=1.000000,High=1.000000,WeightMap="GravityScale",bImportFabricBounds=False,bBuildFabricMaps=False) |
| GravityOverrideImported | The gravitational acceleration vector [cm/s^2]. | [FChaosClothAssetImportedVectorValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetImportedVectorVa-?application_version=5.8) | (ImportedValue=(X=0.000000,Y=0.000000,Z=-980.664978),bUseImportedValue=False) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
