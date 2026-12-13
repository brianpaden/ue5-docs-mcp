# AddStitch

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/addstitch

> Application Version: 5.8

AddStitch (v1) Chaos Cloth Asset Add Stitch Node

### Description

AddStitch (v1)

Chaos Cloth Asset Add Stitch Node

### Information

|  |  |
| --- | --- |
| Plugin | [ChaosClothAssetDataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/PluginIndex/ChaosClothAssetDataflowNodes?application_version=5.8) |
| Category | Cloth |
| Tags | Cloth Simulation Add Stitch |
| Type | [FChaosClothAssetAddStitchNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetAddStitchNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MergeToSingleVertexSelection | Set of vertices to stitch together. Can be 2D or 3D vertices. A seam will be created by making a chain of stitches (all vertices will merge to a single 3D vertex). | [FChaosClothAssetConnectableIStringValue](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/ChaosClothAssetDataflowNodes/FChaosClothAssetConnectableIStri-?application_version=5.8) | (StringValue="",bBuildFabricMaps=False) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
