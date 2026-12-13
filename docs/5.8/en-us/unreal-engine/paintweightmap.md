# PaintWeightMap

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/paintweightmap

> Application Version: 5.8

PaintWeightMap (v1) Scalar vertex properties.

### Description

PaintWeightMap (v1)

Scalar vertex properties.

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Collection |
| Tags | Paint a weight map and save it to collection |
| Type | [FDataflowCollectionAddScalarVertexPropertyNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FDataflowCollectionAddScalarVert-?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Name | The name to be set as a weight map attribute. | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| TargetGroup |  | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |
| OverrideType | This type will define how the data are applied to the input data | [EDataflowWeightMapOverrideType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/EDataflowWeightMapOverrideType?application_version=5.8) | ReplaceAll |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| AttributeKey |  | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) | (Attribute="",Group="") |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection |  | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| AttributeKey |  | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
