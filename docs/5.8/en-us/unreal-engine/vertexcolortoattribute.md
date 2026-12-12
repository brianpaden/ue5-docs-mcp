# VertexColorToAttribute

> Source: https://dev.epicgames.com/documentation/en-us/unreal-engine/node-reference/Dataflow/VertexColorToAttribute

> Application Version: 5.8

### Description

VertexColorToAttribute (v1)

Transfer data from a vertex color to a an attribute in a collection

Input(s) :
Collection - Collection to transfer the attribute data to
ColorChannel - Color channel to use as attribute value
AttributeName - Name of the attribute to to transfer the vertex color to
ScalingFactor - Scaling factor applied to vertex colours (in range 0-1)

Output(s):
Collection [Passthrough] - Collection to transfer the attribute data to

### Information

|  |  |
| --- | --- |
| Module | [DataflowNodes](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes?application_version=5.8) |
| Category | Dataflow |
| Tags | Transfer |
| Type | FDataflowVertexColorToAttributeNode |

### Parameters

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| VertexGroup | Vertex group to use | [FScalarVertexPropertyGroup](https://dev.epicgames.com/documentation/unreal-engine/API/Plugins/DataflowNodes/FScalarVertexPropertyGroup?application_version=5.8) | (Name="Vertices") |

### Inputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to transfer the attribute data to | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) | () |
| ColorChannel | Color channel to use as attribute value | [EDataflowImageChannel](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/DataflowCore/EDataflowImageChannel?application_version=5.8) | Red |
| AttributeName | Name of the attribute to to transfer the vertex color to | [FString](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Core/FString?application_version=5.8) |  |
| ScalingFactor | Scaling factor applied to vertex colours (in range 0-1) | [float](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/uLangCore?application_version=5.8) | 1.000000 |

### Outputs

| Name | Description | Permitted Types | Default Value |
| --- | --- | --- | --- |
| Collection | Collection to transfer the attribute data to | [FManagedArrayCollection](https://dev.epicgames.com/documentation/unreal-engine/API/Runtime/Chaos/FManagedArrayCollection?application_version=5.8) |  |
