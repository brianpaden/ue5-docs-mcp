# SimulationCollisionConfig

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/simulationcollisionconfig

> Application Version: 5.8

SimulationCollisionConfig (v1) Chaos Cloth Asset Simulation Collision Config Node

### Description

SimulationCollisionConfig (v1)

Chaos Cloth Asset Simulation Collision Config Node

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Collision Config |
| Type | [FChaosClothAssetSimulationCollisionConfigNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_15?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| CollisionThicknessImported | The added thickness of collision shapes. | [FChaosClothAssetImportedFloatValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetImportedFloatVal-?application_version=5.8) | (ImportedValue=1.000000,bUseImportedValue=False) |
| FrictionCoefficientWeighted | Friction coefficient for cloth - collider interaction. Currently only Skinned Triangle Meshes use the weighted value. All other collisions only use the Low value. | [FChaosClothAssetWeightedValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetWeightedValue?application_version=5.8) | (bIsAnimatable=True,Low=0.800000,High=0.800000,WeightMap="FrictionCoefficient",bImportFabricBounds=False,bBuildFabricMaps=False) |
| bEnableSimpleColliders | Enable colliding against any simple (e.g., capsules, convexes, spheres, boxes) colliders.. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bUsePlanarConstraintForSimpleColliders | Use Planar Constraints for simple (e.g., capsules, convexes, spheres, boxes) colliders when doing multiple iterations. Planar constraints are cheaper than full collision detection, but less accurate. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bEnableComplexColliders | Enable colliding against any complex (e.g., SkinnedLevelSet, MLLevelSet) colliders. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bUsePlanarConstraintForComplexColliders | Use Planar Constraints for complex (e.g., SkinnedLevelSet, MLLevelSet) colliders when doing multiple iterations. Planar constraints are cheaper than full collision detection, but less accurate. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bEnableSkinnedTriangleMeshCollisions | Enable colliding against any Skinned Triangle Mesh colliders. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| bUseSelfCollisionSubstepsForSkinnedTriangleMeshes | Use 'NumSelfCollisionSubsteps' (Located on SimulationSolverConfig) to also control Skinned Triangle Mesh collision updates | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | True |
| ClothCollisionThicknessImported | Thickness added to the cloth when colliding against collision shapes. | [FChaosClothAssetWeightedValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetWeightedValue?application_version=5.8) | (bIsAnimatable=True,Low=0.000000,High=0.000000,WeightMap="ClothCollisionThickness",bImportFabricBounds=False,bBuildFabricMaps=False) |
| bUseCCD | Use continuous collision detection (CCD) to prevent any missed collisions between fast moving particles and colliders. This has a negative effect on performance compared to when resolving collision without using CCD. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| InnerCollisionThickness | Experimental feature, use at your own risk. Improve collision behavior by running the CCD code path, but only where particles penetration exceeds the given inner thickness value. This is using a faster collision code path than CCD, but unlike CCD it does not resolve fast moving objects. Use an inner thickness that is about a few centimeters to start with, up to a quarter of your collider diameter for best results. If the inner thickness is too large (e.g. more than half the collider's diameter), the CCD code path won't ever be activated. This property can be used in conjunction with a weight map to selectively allow certain particles to use the extra calculations or to locally adjust the effect. Set both the low and high values to 0 to disable. | [FChaosClothAssetWeightedValueNonAnimatable](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAsset-_43?application_version=5.8) | (Low=0.000000,High=0.000000,WeightMap="InnerCollisionThickness",bImportFabricBounds=False,bBuildFabricMaps=False) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
