# SimulationLongRangeAttachmentConfig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SimulationLongRangeAttachmentConfig

> Application Version: 5.8

### Description

SimulationLongRangeAttachmentConfig (v2)

Long range attachment constraint property configuration node.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Long Range Attachment Config |
| Type | [FChaosClothAssetSimulationLongRangeAttachmentConfigNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_19?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| TetherStiffness | The tethers' stiffness of the long range attachment constraints. The long range attachment connects each of the cloth particles to its closest fixed point with a spring constraint. This can be used to compensate for a lack of stretch resistance when the iterations count is kept low for performance reasons. Can lead to an unnatural pull string puppet like behavior. If a valid weight map is found with the given Weight Map name, then both Low and High values are interpolated with the per particle weight to make the final value used for the simulation. Otherwise all particles are considered to have a zero weight, and only the Low value is meaningful. | [FChaosClothAssetWeightedValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetWeightedValue?application_version=5.8) | (bIsAnimatable=True,Low=1.000000,High=1.000000,WeightMap="TetherStiffness",bImportFabricBounds=False,bBuildFabricMaps=False) |
| TetherScale | The limit scale of the long range attachment constraints (aka tether limit). If a valid weight map is found with the given Weight Map name, then both Low and High values are interpolated with the per particle weight to make the final value used for the simulation. Otherwise all particles are considered to have a zero weight, and only the Low value is meaningful. | [FChaosClothAssetWeightedValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetWeightedValue?application_version=5.8) | (bIsAnimatable=True,Low=1.000000,High=1.000000,WeightMap="TetherScale",bImportFabricBounds=False,bBuildFabricMaps=False) |
| bUseGeodesicTethers | Use geodesic instead of euclidean distance calculations for the Long Range Attachment constraint, which is slower at setup but more accurate at establishing the correct position and length of the tethers, and therefore is less prone to artifacts during the simulation. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bEnableCustomTetherGeneration | Enable more granular control over tether generation via the custom selection sets CustomTetherData. When using custom tether generation, FixedEndSet is still required to contain all kinematic vertices. It is also not possible to provide CustomFixedEndSet indices that are not part of the FixedEndSet. Similarly, it is not possible to provide CustomDynamicEndSet indices that are part of the FixedEndSet. Any fixed tether end provided to a CustomFixedEndSet must be directly connected to a dynamic particles group (island) where at least one of the CustomDynamicEndSet particles resides in order to be valid. When enabling this option, the default tether generation is completely disabled (dynamic particles are no longer connected to their closest kinematic vertex as defined by FixedEndSet). | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| FixedEndSet | The name of the vertex selection set used as fixed tether ends. When using custom tether generation, this set is still needed to contain all kinematic vertices. | [FChaosClothAssetConnectableIStringValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetConnectableIStri-?application_version=5.8) | (StringValue="KinematicVertices3D",bBuildFabricMaps=False) |
| CustomTetherData | Pairs of vertex selections used for custom tether generation. See EnableCustomTetherGeneration. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) | (()) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
