# FilterPointsByAttribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/FilterPointsByAttribute

> Application Version: 5.8

### Description

FilterPointsByAttribute (v1)

Selects specified points from an incoming point set by an attribute value
Currently supported attribute types: float, int32, bool

Input(s) :
Points [Intrinsic] - Points to filter
Attribute - Attribute used for the filtering operation

Output(s):
Attribute [Passthrough] - Attribute used for the filtering operation
FilteredPoints - Points after filtering with the operation
PointSelection - VertexSelection storing the filtered points

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Points|Filter |
| Type | FFilterPointsByAttributeDataflowNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Operation | Operation | [EFilterByAttributeOperation](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/EFilterByAttributeOperation?application_version=5.8) | Equal |
| Value | Attribute value for the operation | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |
| Value2 | Attribute value for the operation | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 0.000000 |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Points | Points to filter | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) | (Collection=()) |
| Attribute | Attribute used for the filtering operation | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) | Dummy |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| FilteredPoints | Points after filtering with the operation | [FDataflowPoints](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowPoints?application_version=5.8) |  |
| PointSelection | VertexSelection storing the filtered points | [FDataflowVertexSelection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/FDataflowVertexSelection?application_version=5.8) |  |
| Attribute | Attribute used for the filtering operation | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
