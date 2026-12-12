# SimulationDefaultConfig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SimulationDefaultConfig

> Application Version: 5.8

### Description

SimulationDefaultConfig (v1)

Add default simulation properties to the cloth collection in the format of the skeletal mesh cloth editor.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Default Config |
| Type | [FChaosClothAssetSimulationDefaultConfigNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_17?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| SimulationConfig | Cloth Simulation Properties. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosClothConfig](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosCloth/UChaosClothConfig?application_version=5.8)> | /Script/ChaosCloth.ChaosClothConfig'/Engine/Transient.ChaosClothConfig\_0' |
| SharedSimulationConfig | Cloth Shared Simulation Properties. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UChaosClothSharedSimConfig](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosCloth/UChaosClothSharedSimConfig?application_version=5.8)> | /Script/ChaosCloth.ChaosClothSharedSimConfig'/Engine/Transient.ChaosClothSharedSimConfig\_0' |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
