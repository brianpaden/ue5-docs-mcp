# LinearToSplineSkinWeights

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/LinearToSplineSkinWeights

> Application Version: 5.8

### Description

LinearToSplineSkinWeights (v1)
Experimental

Convert linear skinning data to spline skinning data

Input(s) :
Collection - Managed array collection to be used to store datas
VertexSelection - Vertex selection to process vertices subset

Output(s):
Collection [Passthrough] - Managed array collection to be used to store datas
SplineParamKey - Spline skinning parameter key
SplineBonesKey - Spline bones key. Used for storing root and end spline bone for each vertex.

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Type | [FLinearToSplineSkinWeightsDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/FLinearToSplineSkinWeightsDatafl-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| VertexSelection | Vertex selection to process vertices subset | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) | () |
| BoneIndicesKey | Bone indices key to be used in other nodes if necessary | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) | (Attribute="",Group="") |
| BoneWeightsKey | Bone weights key to be used in other nodes if necessary | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) | (Attribute="",Group="") |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Managed array collection to be used to store datas | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
| SplineParamKey | Spline skinning parameter key | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
| SplineBonesKey | Spline bones key. Used for storing root and end spline bone for each vertex. | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
