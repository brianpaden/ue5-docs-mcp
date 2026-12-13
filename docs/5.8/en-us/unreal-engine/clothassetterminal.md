# ClothAssetTerminal

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/clothassetterminal

> Application Version: 5.8

ClothAssetTerminal (v2) Cloth terminal node to generate a cloth asset from a cloth collection.

### Description

ClothAssetTerminal (v2)

Cloth terminal node to generate a cloth asset from a cloth collection.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Terminal |
| Type | [FChaosClothAssetTerminalNode\_v2](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetTerminalNode_v2?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Refresh | Refresh the asset even if the ClothCollection hasn't changed. Note that it is not required to manually refresh the cloth asset, this is done automatically when there is a change in the Dataflow. This function is a developper utility used for debugging. | [FDataflowFunctionProperty](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowFunctionProperty?application_version=5.8) | () |
