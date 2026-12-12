# SetMaterialVectorParameter

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetMaterialVectorParameter

> Application Version: 5.8

### Description

SetMaterialVectorParameter (v1)
Experimental

Add a material vector4 parameter to a parameters object
Material parameters are used to create material instances

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Materials |
| Tags | Instance Value |
| Type | [FMaterialInterfaceSetVectorParameterDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMaterialInterfa-_2?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MaterialParameters |  | [FDataflowMaterialParameters](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowMaterialParameters?application_version=5.8) | (FloatParameters=,VectorParameters=,TextureParameters=) |
| ParameterName |  | [FDataflowStringTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowStringTypes?application_version=5.8) | (Value="") |
| ParameterValue |  | [FDataflowVectorTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVectorTypes?application_version=5.8) | (Value=(X=0.000000,Y=0.000000,Z=0.000000,W=0.000000)) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MaterialParameters |  | [FDataflowMaterialParameters](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowMaterialParameters?application_version=5.8) |  |
