# SetMaterialFloatParameter

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetMaterialFloatParameter

> Application Version: 5.8

### Description

SetMaterialFloatParameter (v1)
Experimental

Add a material float parameter to a parameters object
Material parameters are used to create material instances

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Materials |
| Tags | Instance Value |
| Type | [FMaterialInterfaceSetFloatParameterDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMaterialInterfa-?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MaterialParameters |  | [FDataflowMaterialParameters](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowMaterialParameters?application_version=5.8) | (FloatParameters=,VectorParameters=,TextureParameters=) |
| ParameterName |  | [FDataflowStringTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowStringTypes?application_version=5.8) | (Value="") |
| ParameterValue |  | [FDataflowNumericTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowNumericTypes?application_version=5.8) | (Value=0.000000) |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MaterialParameters |  | [FDataflowMaterialParameters](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowMaterialParameters?application_version=5.8) |  |
