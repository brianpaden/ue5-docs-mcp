# GetCurveAttributes

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/GetCurveAttributes

> Application Version: 5.8

### Description

GetCurveAttributes (v1)
Experimental

Get the kinematic weights attributes names

Output(s):
AttributeKey - Attribute key to build

### Information

|  |  |
| --- | --- |
| Module | [HairStrandsDataflow](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow?application_version=5.8) |
| Category | Groom |
| Type | [FGetCurveAttributesDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/FGetCurveAttributesDataflowNode?application_version=5.8) |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| AttributeType | Type of attribute to use | [EGroomAttributeType](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/HairStrandsDataflow/EGroomAttributeType?application_version=5.8) | KinematicWeights |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| AttributeKey | Attribute key to build | [FCollectionAttributeKey](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowEnginePlugin/FCollectionAttributeKey?application_version=5.8) |  |
