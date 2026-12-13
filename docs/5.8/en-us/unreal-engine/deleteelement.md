# DeleteElement

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/deleteelement

> Application Version: 5.8

DeleteElement (v1) For EChaosClothAssetElementType

### Description

DeleteElement (v1)

For EChaosClothAssetElementType

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Delete Element |
| Type | [FChaosClothAssetDeleteElementNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetDeleteElementNod-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| bDeleteSimMesh | Delete the sim mesh. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| bDeleteRenderMesh | Delete the render mesh. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) | False |
| Group | Delete specific elements. | [FChaosClothAssetNodeSelectionGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetNodeSelectionGro-?application_version=5.8) | (Name="SimVertices3D") |
| Elements | List of Elements to delete from Group. All Elements will be used if left empty. | [TArray](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TArray?application_version=5.8) |  |
| SelectionName | Set of Elements to delete. This selection set will be deleted from the downstream collection since it will now be empty. | [FChaosClothAssetConnectableIStringValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetConnectableIStri-?application_version=5.8) | (StringValue="",bBuildFabricMaps=False) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
