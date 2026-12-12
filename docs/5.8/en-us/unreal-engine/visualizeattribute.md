# VisualizeAttribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/VisualizeAttribute

> Application Version: 5.8

### Description

VisualizeAttribute (v1)

Node to visualize a specific attribute in the construction viewport as vertex color
it supports a number of attribute type ( decimal, vector or boolean )

Input(s) :
Collection - Collection to read the data from
AttributeName - Name of the attribute to visualize

Output(s):
Collection [Passthrough] - Collection to read the data from

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Dataflow |
| Tags | Debug Render Vertex Color View |
| Type | FDataflowVisualizeAttributeNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VertexGroup | Vertex group matching the attribute | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to read the data from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| AttributeName | Name of the attribute to visualize | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to read the data from | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
