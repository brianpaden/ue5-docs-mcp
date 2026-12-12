# WeightMap

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/WeightMap

> Application Version: 5.8

### Description

WeightMap (v1)

For Name implicit operators.

Input(s) :
TransferCollection - The collection used to transfer weight map from.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Weight Map |
| Type | [FChaosClothAssetWeightMapNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetWeightMapNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| OutputName | The name to be set as a weight map attribute. | [FChaosClothAssetConnectableOStringValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetConnectableOStri-?application_version=5.8) | (StringValue="") |
| InputName | The name to populate this map from and override based on Map Override Type. Output Name will be used if Input Name is empty. | [FChaosClothAssetConnectableIStringValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetConnectableIStri-?application_version=5.8) | (StringValue="",bBuildFabricMaps=False) |
| MeshTarget |  | [EChaosClothAssetWeightMapMeshTarget](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAssetWeightMapMeshTar-?application_version=5.8) | Simulation |
| MapOverrideType | How to apply this node's weight values onto existing maps. Changing this value will change the output map. To change how the node's stored weights are calculated, change the equivalent value on the Weight Map Paint Tool context. | [EChaosClothAssetWeightMapOverrideType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAssetWeightMapOverrid-?application_version=5.8) | ReplaceChanged |
| TransferType | The type of transfer used to transfer the weight map when a TransferCollection is connected and MeshTarget is Simulation. Use "Use Render Mesh" to transfer from an imported render mesh into the sim mesh via 3D spatial mapping. Render weight maps (MeshTarget == Render) always do a 3D transfer regardless of this setting. This property is disabled when no TransferCollection input has been connected. | [EChaosClothAssetWeightMapTransferType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/EChaosClothAssetWeightMapTransfe-?application_version=5.8) | Use2DSimMesh |
| Transfer | Transfer the weight map from the connected Transfer Collection containing a weight map with Input Name (or Output Name if Input Name is empty). | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| TransferCollection | The collection used to transfer weight map from. | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| OutputName.StringValue | The value for this property. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
