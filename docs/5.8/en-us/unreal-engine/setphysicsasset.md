# SetPhysicsAsset

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetPhysicsAsset

> Application Version: 5.8

### Description

SetPhysicsAsset (v1)

Replace the current physics assets to collide the simulation mesh against.

Input(s) :
PhysicsAsset - The physics asset to assign to the Cloth Collection.

Output(s):
PhysicsAsset [Passthrough] - The physics asset to assign to the Cloth Collection.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Set Physics Asset |
| Type | [FChaosClothAssetSetPhysicsAssetNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetSetPhysicsAssetN-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| PhysicsAsset | The physics asset to assign to the Cloth Collection. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UPhysicsAsset](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UPhysicsAsset?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| PhysicsAsset | The physics asset to assign to the Cloth Collection. | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UPhysicsAsset](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UPhysicsAsset?application_version=5.8)> |  |
