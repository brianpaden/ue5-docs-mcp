# ClothCollectionQuery

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/ClothCollectionQuery

> Application Version: 5.8

### Description

ClothCollectionQuery (v1)

Query a Managed Array Collection about its Cloth Collection properties.

Input(s) :
Collection - Input/output collection (Output is always a passthrough)

Output(s):
Collection [Passthrough] - Input/output collection (Output is always a passthrough)
bIsClothCollection - Is this collection a valid cloth collection
bHasClothSimMesh - Does this collection have a cloth sim mesh
bHasClothRenderMesh - Does this collection have a cloth render mesh
bHasClothProxyDeformer - Does this collection have proxy deformer data
bBooleanPropertyValue - Result of querying BooleanPropertyName. Default value if property doesn't exist matches node value.

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Collection Query |
| Type | [FChaosClothAssetCollectionQueryNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetCollectionQueryN-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| BooleanPropertyName | Name of boolean property to query | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | PropertyName |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Input/output collection (Output is always a passthrough) | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Input/output collection (Output is always a passthrough) | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| bIsClothCollection | Is this collection a valid cloth collection | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bHasClothSimMesh | Does this collection have a cloth sim mesh | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bHasClothRenderMesh | Does this collection have a cloth render mesh | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bHasClothProxyDeformer | Does this collection have proxy deformer data | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
| bBooleanPropertyValue | Result of querying BooleanPropertyName. Default value if property doesn't exist matches node value. | [bool](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core?application_version=5.8) |  |
