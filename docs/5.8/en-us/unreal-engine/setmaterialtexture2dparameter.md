# SetMaterialTexture2DParameter

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/SetMaterialTexture2DParameter

> Application Version: 5.8

### Description

SetMaterialTexture2DParameter (v1)
Experimental

Add a material texture parameter to a parameters object
Material parameters are used to create material instances

### Information

|  |  |
| --- | --- |
| Module | [GeometryCollectionNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes?application_version=5.8) |
| Category | Materials |
| Tags | Instance Value |
| Type | [FMaterialInterfaceSetTexture2DParameterDataflowNode](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FMaterialInterfa-_1?application_version=5.8) |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MaterialParameters |  | [FDataflowMaterialParameters](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowMaterialParameters?application_version=5.8) | (FloatParameters=,VectorParameters=,TextureParameters=) |
| ParameterName |  | [FDataflowStringTypes](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowStringTypes?application_version=5.8) | (Value="") |
| ParameterValue |  | [TObjectPtr](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/TObjectPtr?application_version=5.8)<[UTexture2D](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Engine/UTexture2D?application_version=5.8)> | None |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| MaterialParameters |  | [FDataflowMaterialParameters](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/GeometryCollectionNodes/FDataflowMaterialParameters?application_version=5.8) |  |
